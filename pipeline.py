#!/usr/bin/env python3
"""Alzheimer's GWAS pipeline: GWAS Catalog -> VEP -> candidate genes -> g:Profiler -> tables, charts, report."""
import csv, datetime as dt, json, math, re, sys, time
from pathlib import Path
import requests
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openpyxl import Workbook

# ---------- settings (record any change in your report) ----------
TRAIT_ID = "MONDO_0004975"      # Alzheimer disease; confirm on the GWAS Catalog website
STUDY_ACCESSION = ""            # e.g. "GCST..." to analyse one study; "" = all studies
P_MAX = 5e-8
MAX_VARIANTS = 25
LOCUS_KB = 500                  # keep one variant per window so APOE does not dominate; 0 = off
POOL = 200                      # most significant rsIDs considered before locus filtering
FDR = 0.05
SOURCES = ["GO:BP", "GO:MF", "GO:CC", "REAC", "KEGG", "WP"]
EXCLUDE = r"proxy|family history|age (at|of) onset|biomarker|cognit|patholog|interaction|amyloid|tau\b|progression"

GWAS = "https://www.ebi.ac.uk/gwas/rest/api/v2"
VEP = "https://rest.ensembl.org/vep/human/id"
GPROF = "https://biit.cs.ut.ee/gprofiler/api/gost/profile/"

ROOT = Path(__file__).resolve().parent
RAW, OUT = ROOT / "data" / "raw", ROOT / "results"
TODAY = dt.date.today().isoformat()


def call(method, url, **kw):
    for attempt in range(4):
        r = requests.request(method, url, timeout=120, **kw)
        if r.status_code not in (429, 500, 502, 503, 504):
            break
        time.sleep(5 * (attempt + 1))
    r.raise_for_status()
    return r.json()


def save_raw(name, obj):
    (RAW / name).write_text(json.dumps(obj, indent=1), encoding="utf-8")


def write_csv(name, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        if rows:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


def first(d, *keys):
    for k in keys:
        if d.get(k) not in (None, "", [], "-"):
            return d[k]
    return ""


def text(v):
    if isinstance(v, list):
        return "; ".join(text(x) for x in v)
    if isinstance(v, dict):
        return "; ".join(text(x) for x in v.values())
    return str(v)


# ---------- 1. GWAS Catalog ----------
def fetch_associations():
    params = {"size": 200, "page": 0}
    if STUDY_ACCESSION:
        params["accession_id"] = STUDY_ACCESSION
    else:
        params["efo_id"] = TRAIT_ID
    rows = []
    while True:
        js = call("GET", f"{GWAS}/associations", params=params)
        rows += js.get("_embedded", {}).get("associations", [])
        params["page"] += 1
        if params["page"] >= js.get("page", {}).get("totalPages", 0):
            break
        time.sleep(0.2)
    save_raw("gwas_associations.json", rows)
    return rows


def pvalue(a):
    """Return (-log10 p, printable p). Uses mantissa/exponent so tiny values do not become 0."""
    m, e = a.get("pvalue_mantissa"), a.get("pvalue_exponent")
    if m and e is not None:
        return -(math.log10(float(m)) + int(e)), f"{m}e{e}"
    p = float(a.get("p_value") or 0)
    return (-math.log10(p), f"{p:.3g}") if p > 0 else (None, "")


def filter_associations(assocs):
    studies, kept, dropped = {}, [], []
    for a in assocs:
        score, p_text = pvalue(a)
        if score is None or score < -math.log10(P_MAX):
            continue
        acc = a.get("accession_id", "")
        if acc not in studies:
            studies[acc] = call("GET", f"{GWAS}/studies/{acc}") if acc else {}
            time.sleep(0.2)
        s = studies[acc]
        trait = text(first(s, "disease_trait") or first(a, "reported_trait", "disease_trait"))
        if "alzheimer" not in trait.lower() or re.search(EXCLUDE, trait, re.I):
            dropped.append({"accession": acc, "trait": trait, "p_value": p_text})
            continue
        alleles = text(first(a, "snp_effect_allele", "snp_allele"))
        for rsid in sorted(set(re.findall(r"rs\d+", alleles))):
            allele = re.search(rsid + r"-([ACGT?]+)", alleles)
            kept.append({
                "rsID": rsid, "trait": trait, "p_value": p_text, "neg_log10_p": round(score, 2),
                "effect_allele": allele.group(1) if allele else "",
                "odds_ratio": text(first(a, "or_value", "or_per_copy_num")),
                "beta": text(first(a, "beta")),
                "chromosome": "", "position_GRCh38": "",
                "study_accession": acc,
                "first_author": text(first(a, "first_author") or first(s, "first_author")),
                "pubmed_id": text(first(a, "pubmed_id") or first(s, "pubmed_id")),
                "ancestry": text(first(s, "discovery_ancestry", "ancestries")),
                "sample_size": text(first(s, "initial_sample_size")),
                "catalog_mapped_genes": text(first(a, "mapped_genes")),
                "source_url": f"https://www.ebi.ac.uk/gwas/variants/{rsid}",
                "accessed": TODAY,
            })
    save_raw("gwas_studies.json", studies)
    write_csv("excluded_associations.csv", dropped)
    return kept


# ---------- 2. Ensembl VEP ----------
def annotate(rsids):
    records = call("POST", VEP, json={"ids": rsids},
                   headers={"Content-Type": "application/json", "Accept": "application/json"})
    save_raw("vep_response.json", records)
    return {r["id"]: r for r in records}


def pick_variants(assocs, vep):
    best = {}
    for a in sorted(assocs, key=lambda x: -x["neg_log10_p"]):
        best.setdefault(a["rsID"], a)
    chosen, loci = [], []
    for rsid in best:
        v = vep.get(rsid)
        if not v:
            continue
        chrom, pos = v["seq_region_name"], v["start"]
        if LOCUS_KB and any(c == chrom and abs(p - pos) <= LOCUS_KB * 1000 for c, p in loci):
            continue
        chosen.append(rsid)
        loci.append((chrom, pos))
        if len(chosen) == MAX_VARIANTS:
            break
    return chosen


def vep_rows(chosen, vep):
    rows = []
    for rsid in chosen:
        v = vep[rsid]
        hits = v.get("transcript_consequences") or v.get("intergenic_consequences") or [{}]
        for t in hits:
            rows.append({
                "rsID": rsid, "location": f"{v['seq_region_name']}:{v['start']}",
                "allele_string": v.get("allele_string", ""), "allele": t.get("variant_allele", ""),
                "gene_symbol": t.get("gene_symbol", ""), "ensembl_gene_id": t.get("gene_id", ""),
                "transcript_id": t.get("transcript_id", ""),
                "consequence": ",".join(t.get("consequence_terms", [])),
                "most_severe": v.get("most_severe_consequence", ""),
                "impact": t.get("impact", ""), "distance": t.get("distance", ""),
                "source_url": f"https://www.ensembl.org/Homo_sapiens/Variation/Explore?v={rsid}",
            })
    return rows


# ---------- 3. Candidate genes ----------
def candidate_genes(variants, annotations):
    """direct overlap > mapped nearby (Catalog) > hypothesis only (VEP up/downstream)."""
    rank = {"direct overlap": 0, "mapped nearby": 1, "hypothesis only": 2}
    genes = {}

    def add(symbol, gid, rsid, tier, reason):
        g = genes.setdefault(symbol, {"gene_symbol": symbol, "ensembl_id": gid, "variants": set(),
                                      "confidence_tier": tier, "reasons": set()})
        g["ensembl_id"] = g["ensembl_id"] or gid
        g["variants"].add(rsid)
        g["reasons"].add(reason)
        if rank[tier] < rank[g["confidence_tier"]]:
            g["confidence_tier"] = tier

    for r in annotations:
        if not r["gene_symbol"]:
            continue
        near = set(r["consequence"].split(",")) <= {"upstream_gene_variant", "downstream_gene_variant"}
        add(r["gene_symbol"], r["ensembl_gene_id"], r["rsID"],
            "hypothesis only" if near else "direct overlap",
            "VEP nearby" if near else "VEP transcript overlap")
    for v in variants:
        for symbol in re.split(r"[;,]\s*", v["catalog_mapped_genes"]):
            if symbol and symbol != "NR":
                add(symbol, "", v["rsID"], "mapped nearby", "GWAS Catalog mapped")
    return [{**g, "variants": "; ".join(sorted(g["variants"])), "reasons": "; ".join(sorted(g["reasons"]))}
            for g in sorted(genes.values(), key=lambda g: (rank[g["confidence_tier"]], g["gene_symbol"]))]


# ---------- 4. g:Profiler ----------
def enrich(symbols, label):
    if not symbols:
        return [], []
    js = call("POST", GPROF, json={
        "organism": "hsapiens", "query": symbols, "sources": SOURCES, "user_threshold": FDR,
        "significance_threshold_method": "fdr", "no_evidences": False})
    save_raw(f"gprofiler_{label}.json", js)
    q = next(iter(js["meta"]["genes_metadata"]["query"].values()))
    names = {ids[0]: s for s, ids in q["mapping"].items() if ids}
    missing = [s for s in symbols if s not in q["mapping"]]
    rows = []
    for t in js["result"]:
        hit = [names.get(g, g) for g, ev in zip(q["ensgs"], t["intersections"]) if ev]
        rows.append({
            "gene_list": label, "source": t["source"], "term_id": t["native"], "term_name": t["name"],
            "adjusted_p_FDR": t["p_value"], "term_size": t["term_size"],
            "intersection_size": t["intersection_size"], "overlapping_genes": "; ".join(hit),
            "gprofiler_version": js["meta"].get("version", ""), "date": TODAY})
    return sorted(rows, key=lambda r: r["adjusted_p_FDR"]), missing


# ---------- 5. Workbook, charts, report ----------
def workbook(tabs):
    wb = Workbook()
    wb.remove(wb.active)
    for name, rows in tabs.items():
        ws = wb.create_sheet(name)
        if not rows:
            ws.append(["No rows"])
            continue
        head = list(rows[0])
        extra = name == "Pathway_results"
        ws.append(head + (["neg_log10_FDR"] if extra else []))
        for i, row in enumerate(rows, start=2):
            values = [row[k] for k in head]
            if extra:
                col = chr(ord("A") + head.index("adjusted_p_FDR"))
                values.append(f"=-LOG10({col}{i})")
            ws.append(values)
        ws.freeze_panes = "A2"
    wb.save(OUT / "alzheimers_gwas.xlsx")


def bar(labels, values, title, ylabel, name, horizontal=False):
    if not labels:
        return
    plt.figure(figsize=(9, 5))
    if horizontal:
        plt.barh(labels[::-1], values[::-1])
        plt.xlabel(ylabel)
    else:
        plt.bar(labels, values)
        plt.ylabel(ylabel)
        plt.xticks(rotation=35, ha="right")
    plt.title(f"{title} ({TODAY})")
    plt.tight_layout()
    plt.savefig(OUT / name, dpi=150)
    plt.close()


def counts(items):
    d = {}
    for i in items:
        d[i] = d.get(i, 0) + 1
    return dict(sorted(d.items(), key=lambda x: -x[1]))


def report(variants, chosen, genes, broad, strict, missing, consequences):
    top = "\n".join(f"| {r['term_name']} | {r['source']} | {r['adjusted_p_FDR']:.2e} | {r['overlapping_genes']} |"
                    for r in broad[:10]) or "| No term passed the FDR threshold | | | |"
    tiers = counts(g["confidence_tier"] for g in genes)
    (OUT / "report_draft.md").write_text(f"""# Alzheimer's disease GWAS: draft report

## Abstract
_Write 100-150 words after reading the results._

## Introduction
_Explain Alzheimer's disease and GWAS. Cite the studies in GWAS_variants._

## Methods
Accessed {TODAY}. GWAS Catalog REST API v2, {'study ' + STUDY_ACCESSION if STUDY_ACCESSION else 'trait ' + TRAIT_ID};
p <= {P_MAX}; reported traits matching /{EXCLUDE}/ excluded. One variant per {LOCUS_KB} kb, maximum {MAX_VARIANTS}
(from the {POOL} most significant rsIDs). Ensembl VEP REST (GRCh38, default options).
g:Profiler g:GOSt, hsapiens, sources {', '.join(SOURCES)}, Benjamini-Hochberg FDR < {FDR}, default background.

## Results
- Variants: {len(chosen)} (from {len({v['rsID'] for v in variants})} significant rsIDs)
- Most severe consequences: {consequences}
- Candidate genes: {tiers}
- Significant terms: {len(broad)} (all candidates), {len(strict)} (direct overlap only)
- Genes not recognised by g:Profiler: {', '.join(missing) or 'none'}

| Term | Source | FDR | Genes |
|---|---|---|---|
{top}

## Discussion
_Compare with published literature. Separate evidence from hypotheses._

## Limitations
Ancestry and sample size differ between studies; linkage disequilibrium (a distance window is not true LD
clumping); non-coding variants; uncertain gene mapping; small gene list; pathway database bias;
no experimental validation. This is not a diagnostic or predictive test.

## Conclusion
_Answer the question cautiously and name one follow-up analysis._
""", encoding="utf-8")


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)
    print("1/5 GWAS Catalog ...")
    variants = filter_associations(fetch_associations())
    if not variants:
        sys.exit("No associations passed the filters. Check TRAIT_ID and results/excluded_associations.csv")
    print("2/5 Ensembl VEP ...")
    best = {}
    for a in variants:
        best[a["rsID"]] = max(a["neg_log10_p"], best.get(a["rsID"], 0))
    vep = annotate(sorted(best, key=best.get, reverse=True)[:POOL])
    chosen = pick_variants(variants, vep)
    selected = [v for v in variants if v["rsID"] in chosen]
    for v in selected:
        v["chromosome"], v["position_GRCh38"] = vep[v["rsID"]]["seq_region_name"], vep[v["rsID"]]["start"]
    annotations = vep_rows(chosen, vep)
    print("3/5 candidate genes ...")
    genes = candidate_genes(selected, annotations)
    print("4/5 g:Profiler ...")
    broad, missing = enrich([g["gene_symbol"] for g in genes], "broad")
    strict, _ = enrich([g["gene_symbol"] for g in genes if g["confidence_tier"] == "direct overlap"], "strict")
    print("5/5 tables, charts, report ...")
    tabs = {"GWAS_variants": selected, "VEP_annotations": annotations,
            "Candidate_genes": genes, "Pathway_results": broad + strict}
    for name, rows in tabs.items():
        write_csv(f"{name}.csv", rows)
    workbook(tabs)
    top = broad[:10]
    bar([r["term_name"][:60] for r in top], [-math.log10(r["adjusted_p_FDR"]) for r in top],
        "Top enriched terms", "-log10 adjusted p-value", "chart_pathways.png", horizontal=True)
    cons = counts(vep[r]["most_severe_consequence"] for r in chosen)
    bar(list(cons), list(cons.values()), "Variants by most severe consequence", "variants", "chart_consequences.png")
    tiers = counts(g["confidence_tier"] for g in genes)
    bar(list(tiers), list(tiers.values()), "Candidate genes by evidence", "genes", "chart_evidence.png")
    report(variants, chosen, genes, broad, strict, missing, cons)
    print(f"Done. {len(chosen)} variants, {len(genes)} genes. See {OUT}")


if __name__ == "__main__":
    main()
