# Alzheimer's disease GWAS: draft report

## Abstract
_Write 100-150 words after reading the results._

## Introduction
_Explain Alzheimer's disease and GWAS. Cite the studies in GWAS_variants._

## Methods
Accessed 2026-12-27. GWAS Catalog REST API v2, trait MONDO_0004975;
p <= 5e-08; reported traits matching /proxy|family history|age (at|of) onset|biomarker|cognit|patholog|interaction|amyloid|tau\b|progression/ excluded. One variant per 500 kb, maximum 25
(from the 200 most significant rsIDs). Ensembl VEP REST (GRCh38, default options).
g:Profiler g:GOSt, hsapiens, sources GO:BP, GO:MF, GO:CC, REAC, KEGG, WP, Benjamini-Hochberg FDR < 0.05, default background.

## Results
- Variants: 25 (from 1315 significant rsIDs)
- Most severe consequences: {'intron_variant': 15, 'intergenic_variant': 4, 'missense_variant': 3, 'downstream_gene_variant': 1, 'upstream_gene_variant': 1, '3_prime_UTR_variant': 1}
- Candidate genes: {'mapped nearby': 18, 'direct overlap': 16, 'hypothesis only': 4}
- Significant terms: 1341 (all candidates), 1247 (direct overlap only)
- Genes not recognised by g:Profiler: HLA-DQA1

| Term | Source | FDR | Genes |
|---|---|---|---|
| protein-lipid complex assembly | GO:BP | 1.90e-07 | ABCA1; ABCA7; APOE; BIN1; APOC1 |
| phospholipid efflux | GO:BP | 3.76e-07 | ABCA1; ABCA7; APOE; APOC1 |
| response to other organism | GO:BP | 3.76e-07 | ABCA1; APOE; CD2AP; CLU; CR1; GRN; IL6R; SPI1; TREM2; HLA-C; HLA-DRB1; MMP12; MMP3 |
| cholesterol transport | GO:BP | 3.76e-07 | ABCA1; ABCA7; APOE; CLU; TREM2; APOC1 |
| response to external biotic stimulus | GO:BP | 3.76e-07 | ABCA1; APOE; CD2AP; CLU; CR1; GRN; IL6R; SPI1; TREM2; HLA-C; HLA-DRB1; MMP12; MMP3 |
| response to biotic stimulus | GO:BP | 3.77e-07 | ABCA1; APOE; CD2AP; CLU; CR1; GRN; IL6R; SPI1; TREM2; HLA-C; HLA-DRB1; MMP12; MMP3 |
| sterol transport | GO:BP | 4.19e-07 | ABCA1; ABCA7; APOE; CLU; TREM2; APOC1 |
| regulation of sterol transport | GO:BP | 4.53e-07 | ABCA1; ABCA7; APOE; TREM2; APOC1 |
| negative regulation of amyloid precursor protein catabolic process | GO:BP | 4.53e-07 | ABCA7; APOE; CLU; BIN1 |
| negative regulation of amyloid-beta formation | GO:BP | 4.53e-07 | ABCA7; APOE; CLU; BIN1 |

## Discussion
_Compare with published literature. Separate evidence from hypotheses._

## Limitations
Ancestry and sample size differ between studies; linkage disequilibrium (a distance window is not true LD
clumping); non-coding variants; uncertain gene mapping; small gene list; pathway database bias;
no experimental validation. This is not a diagnostic or predictive test.

## Conclusion
_Answer the question cautiously and name one follow-up analysis._
