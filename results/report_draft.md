# Genome-wide Association Analysis of Alzheimer's Disease: Variant Annotation, Candidate Gene Prioritisation and Functional Pathway Enrichment

## Abstract
Alzheimer's disease (AD) is a genetically complex neurodegenerative disorder involving multiple molecular and cellular pathways. This study investigated AD-associated genetic variants using data retrieved from the NHGRI-EBI GWAS Catalog, followed by functional annotation using Ensembl Variant Effect Predictor (VEP) and gene-set enrichment analysis using g:Profiler. The initial pipeline identified 1,315 unique significant rsIDs, from which 25 variants were selected for further analysis. Functional annotation identified predominantly intronic and intergenic variants, alongside three missense variants. A total of 38 candidate genes were prioritised across three evidence categories. Functional enrichment highlighted lipid transport, cholesterol metabolism, immune-related processes and amyloid-beta regulation. These findings support the involvement of multiple biological pathways in AD susceptibility. However, phenotype filtering, gene assignment and ancestry-related limitations require further investigation before definitive conclusions can be drawn.

## Introduction
Alzheimer's disease (AD) is a progressive neurodegenerative disorder and the most common cause of dementia. It is characterised by progressive cognitive impairment and pathological changes involving extracellular amyloid-beta plaques and intracellular neurofibrillary tangles composed of hyperphosphorylated tau protein. The development of AD involves interactions between genetic susceptibility, ageing, environmental influences and multiple cellular processes.

Genetic studies have demonstrated that AD has a substantial hereditary component. Genome-wide association studies (GWAS) have become important tools for identifying common genetic variants associated with disease susceptibility. GWAS systematically examine genetic variation across the genome to identify statistical associations between specific variants and phenotypic traits.

Although the APOE locus represents a major genetic determinant of late-onset AD, numerous additional susceptibility loci have been identified. These include genes involved in lipid metabolism, immune regulation, microglial activity, intracellular trafficking and amyloid processing.

Recent large-scale studies have further expanded the understanding of AD genetics. Uffelmann et al. (2026) conducted a multi-ancestry GWAS involving more than 100,000 clinically diagnosed cases and identified 118 associated loci, including several previously unreported loci. Their findings also highlighted the involvement of microglial and neuronal biological processes [1]. A separate consensus meta-analysis identified 91 genetic loci associated with AD and related dementias, emphasising the importance of distinguishing clinically diagnosed AD from broader dementia phenotypes [2].

Furthermore, multi-ancestry investigations have demonstrated the importance of including genetically diverse populations to identify shared and ancestry-specific susceptibility loci [3,4].

Despite these advances, identifying the biological mechanisms through which genetic variants influence AD susceptibility remains challenging. Many associated variants occur in non-coding genomic regions, making functional annotation and candidate gene prioritisation essential steps in downstream interpretation.

The present study aimed to investigate significant AD-associated genetic variants, annotate their functional consequences, prioritise candidate genes and identify biological pathways potentially involved in AD susceptibility.

## Methods
### GWAS Catalog Data Retrieval
Genetic association data were retrieved from the NHGRI-EBI GWAS Catalog using its REST API version 2.
The disease trait was specified using MONDO identifier MONDO_0004975, corresponding to Alzheimer's disease.
Associations were initially screened using a genome-wide significance threshold of:
P ≤ 5 × 10⁻⁸.
The pipeline was designed to exclude reported phenotypes involving proxy diagnoses, family history, age at onset, biomarkers, cognition, pathology, interactions, amyloid, tau and disease progression.
The implementation currently prioritises the study-level disease trait when determining phenotype eligibility. Consequently, association-level phenotype exclusions were not consistently enforced, and this filtering step requires correction before the final analysis is considered definitive.

### Variant Selection and Annotation
Significant associations were prioritised according to their statistical significance.
The pipeline considered the 200 most significant unique rsIDs and selected a maximum of 25 variants. To reduce the dominance of multiple nearby associations within a single genomic region, a physical-distance window of 500 kb was applied.
Selected variants were annotated using the Ensembl Variant Effect Predictor (VEP) REST API, using human GRCh38 coordinates and default annotation options [8].
The functional consequences were classified into categories including:
Intron variants
Intergenic variants
Missense variants
Upstream and downstream gene variants
Three-prime untranslated region variants

### Candidate Gene Prioritisation
Candidate genes were prioritised using GWAS Catalog mapped-gene annotations and VEP transcript consequences.
Genes were assigned to three evidence categories:
Direct overlap: Genes with variants overlapping annotated transcripts, excluding variants classified exclusively as upstream or downstream.
Mapped nearby: Genes mapped to significant variants by the GWAS Catalog.
Hypothesis only: Genes associated with upstream or downstream VEP annotations without direct transcript overlap.
The highest available evidence category was retained when a gene received multiple classifications.
These categories represent computational prioritisation rather than experimentally validated causal gene assignments.

### Functional Enrichment Analysis
Functional enrichment analysis was performed using g:Profiler g:GOSt for Homo sapiens [7].
The analysis included the following annotation sources:
Gene Ontology Biological Process (GO:BP)
Gene Ontology Molecular Function (GO:MF)
Gene Ontology Cellular Component (GO:CC)
Reactome (REAC)
KEGG
WikiPathways (WP)
Multiple-testing correction was performed using the Benjamini-Hochberg false discovery rate (FDR) procedure, with a significance threshold of FDR < 0.05.
Two enrichment analyses were conducted: 
Broad analysis incorporating all prioritised candidate genes.
Strict analysis incorporating genes classified as direct transcript overlaps.

### Data Visualization and Reporting
The pipeline generated CSV files and an Excel workbook containing GWAS associations, VEP annotations, candidate genes and pathway enrichment results.
Visualisations were generated to represent variant consequences, candidate gene evidence categories and enriched biological pathways.
A draft research report was generated using the processed results.

## Results
### Identification of Significant Genetic Variants
The pipeline reported 1,315 unique significant rsIDs following its current filtering procedure. A subset of 25 variants was selected for downstream functional annotation.
The selected variants included associations involving APOE, ABCA7, BIN1, CLU, CR1 and TREM2.
Among the strongest reported associations was rs429358 in APOE, with a reported P-value of 1 × 10⁻⁹⁸⁷. This variant was annotated as a missense variant by VEP.
Other notable associations included rs6733839 in the BIN1 region, rs75932628 in TREM2, rs4236673 in CLU and rs12037841 in CR1.
The exported association table contained multiple records for some selected variants because the same rsID was reported across different studies and phenotype analyses. Accordingly, the 25 selected rsIDs should be distinguished from the larger number of association records.

### Functional Consequences of Selected Variants
VEP annotation identified six categories of most-severe variant consequences among the selected variants.
Consequence
Number
Intron variant
15
Intergenic variant
4
Missense variant
3
Downstream gene variant
1
Upstream gene variant
1
Three-prime UTR variant
1
Total
25
Intronic variants represented the largest category, accounting for 60% of the selected variants.
The predominance of intronic and intergenic consequences suggests that a substantial proportion of the selected genetic associations may involve non-coding genomic regions.
Three missense variants were also identified, indicating potential protein-altering effects that warrant further investigation.

### Candidate Gene Identification
A total of 38 candidate genes were prioritised using the combined GWAS Catalog and VEP annotation strategy.
Evidence category
Number of genes
Direct overlap
16
Mapped nearby
18
Hypothesis only
4
Total
38
Several genes were particularly relevant to established AD-associated biological mechanisms.
APOE, ABCA1 and ABCA7 were associated with lipid metabolism and cholesterol transport. TREM2, CR1 and SPI1 were relevant to immune and microglial processes, while BIN1, CLU and CD2AP represented additional candidates involved in cellular trafficking and amyloid-related biology.
The candidate gene list included both well-established AD-associated genes and less characterised genomic candidates. Their evidence categories should therefore be considered when interpreting their potential biological relevance.

### Functional Enrichment Analysis
Functional enrichment analysis identified 1,341 significant terms in the broad candidate-gene analysis and 1,247 significant terms in the direct-overlap analysis.
The strongest enriched biological processes were associated with lipid metabolism, immune-related responses and amyloid-beta regulation.

#### Lipid Metabolism and Cholesterol Transport
The most significant enrichment was observed for protein-lipid complex assembly (FDR = 1.90 × 10⁻⁷).
Other significantly enriched processes included phospholipid efflux (FDR = 3.76 × 10⁻⁷), cholesterol transport (FDR = 3.76 × 10⁻⁷) and sterol transport (FDR = 4.19 × 10⁻⁷).
These processes involved overlapping genes, particularly ABCA1, ABCA7, APOE, CLU and APOC1.
The enrichment of lipid-related processes is consistent with the established importance of lipid transport and cholesterol homeostasis in AD biology.

#### Immune and Inflammatory Processes
Several immune-related biological processes were significantly enriched.
The response to other organism term showed an adjusted P-value of 3.76 × 10⁻⁷. Related terms included response to external biotic stimulus and response to biotic stimulus.
The overlapping genes included APOE, CD2AP, CLU, CR1, GRN, IL6R, SPI1, TREM2, HLA-C and HLA-DRB1.
These findings suggest that immune-associated genetic mechanisms may contribute to the biological processes represented by the prioritised gene set.
The results are consistent with recent genetic studies highlighting microglial and immune-related mechanisms in AD [1].

#### Amyloid-Related Biological Processes
Amyloid-related biological processes also showed significant enrichment.
The negative regulation of amyloid precursor protein catabolic process term had an adjusted P-value of 4.53 × 10⁻⁷.
Similarly, negative regulation of amyloid-beta formation and regulation of amyloid-beta clearance showed adjusted P-values of 4.53 × 10⁻⁷.
The overlapping genes included ABCA7, APOE, CLU, BIN1 and TREM2.
These findings indicate an enrichment of genes annotated to processes associated with amyloid metabolism and clearance.
Importantly, enrichment does not establish the direction or magnitude of functional activity in AD patients.

### Summary of Principal Findings
The overall results identify three major biological themes:
Lipid transport and cholesterol homeostasis.
Immune-related and microglial processes.
Amyloid precursor protein processing and amyloid-beta regulation.
Together, these findings suggest that AD susceptibility is associated with multiple interconnected biological processes rather than a single molecular pathway.

## Discussion
## Genetic Architecture of Alzheimer's Disease
The present analysis identified multiple AD-associated variants, with APOE representing the strongest association among the selected variants.
The rs429358 variant in APOE was annotated as a missense variant, consistent with the established contribution of APOE variation to AD susceptibility.
Recent large-scale genetic studies have reinforced the importance of APOE while identifying additional susceptibility loci. Uffelmann et al. (2026) reported 118 loci in a multi-ancestry GWAS and identified evidence of genetic enrichment in microglial and neuronal cell types [1].
The present analysis also identified variants associated with ABCA7, BIN1, CLU, CR1 and TREM2, supporting the relevance of multiple biological pathways beyond APOE.
However, because the current pipeline includes association records from different phenotype definitions and study designs, the findings should be reassessed after phenotype filtering is corrected.

## Lipid Metabolism and Cholesterol Homeostasis
One of the strongest findings was the enrichment of lipid-related biological processes.
APOE, ABCA1 and ABCA7 were among the genes contributing to several significantly enriched terms.
APOE plays an important role in lipid transport and cholesterol distribution. ABCA1 and ABCA7 are involved in lipid transport and cellular lipid handling.
The enrichment of protein-lipid complex assembly, phospholipid efflux and cholesterol transport suggests that lipid-associated mechanisms represent an important biological theme in the prioritised gene set.
These findings are also relevant to recent genetic investigations of cerebrospinal-fluid AD biomarkers. A 2026 GWAS meta-analysis identified loci associated with amyloid-beta and tau biomarkers and highlighted genes including APOE, CR1 and BIN1 [5].
The overlap between these biological themes supports further investigation of lipid homeostasis and its relationship with AD-associated pathology.
Nevertheless, the present enrichment results cannot independently establish the precise molecular mechanisms through which these genes influence disease development.

### Immune Regulation and Microglial Biology
Immune-related biological processes represented another major enrichment category.
Genes including TREM2, CR1, SPI1, CD2AP and IL6R were associated with several immune-related terms.
Microglia are resident immune cells of the central nervous system and play important roles in maintaining brain homeostasis, responding to tissue damage and participating in the clearance of cellular debris.
Genetic evidence increasingly supports the involvement of microglial regulation in AD susceptibility.
The large multi-ancestry GWAS conducted by Uffelmann et al. (2026) highlighted the contribution of microglial and neuronal dysregulation to AD genetic risk [1].
The presence of TREM2, CR1 and SPI1 among the prioritised genes is therefore biologically relevant and provides a basis for investigating immune-associated genetic mechanisms in greater detail.
However, the enrichment of broad immune-related GO terms should not be interpreted as direct evidence of infection or a specific inflammatory response in the studied individuals.

### Amyloid Processing and Clearance
Amyloid-related processes were also significantly enriched in the candidate gene set.
APOE, CLU, BIN1, ABCA7 and TREM2 contributed to terms associated with amyloid-beta formation, metabolism and clearance.
These findings are relevant to the established pathological features of AD.
However, the functional interpretation of these enrichment terms requires caution. The presence of genes within an ontology category does not establish whether their biological activity increases or decreases amyloid accumulation.
Further functional investigation would be necessary to determine the specific roles of these genes.

### Importance of Genetic Ancestry
An important consideration in AD genetic research is the underrepresentation of several ancestry groups in large-scale GWAS datasets.
Rajabli et al. (2025) conducted a multi-ancestry meta-analysis involving European, African American, Hispanic and East Asian populations, identifying shared and ancestry-specific genetic associations [3].
Willett et al. (2025) also demonstrated the value of multi-ancestry whole-genome sequencing approaches in identifying additional AD susceptibility loci [4].
The 2026 multi-ancestry study by Uffelmann et al. further included South Asian participants, although the effective sample size for this ancestry group remained considerably smaller than that for European participants [1].
Consequently, the ancestry composition and sample sizes of the studies contributing to the present analysis must be considered before generalising its findings across populations.

### Biological Significance and Future Research
The combined findings suggest that AD susceptibility involves interconnected genetic mechanisms related to lipid metabolism, immune regulation and amyloid processing.
An important next step would be to investigate whether the selected variants influence gene expression or molecular activity in relevant brain cell types.
Fine-mapping, linkage disequilibrium analysis, expression quantitative trait locus analysis and tissue-specific functional enrichment could help distinguish causal variants from correlated genetic markers.
These approaches would also strengthen the prioritisation of candidate genes and provide a more detailed understanding of their potential biological roles.

## Limitations
Several limitations should be considered when interpreting the findings.
First, the phenotype-filtering implementation does not consistently exclude association-level proxy, biomarker and other qualified phenotypes. The analysis should be repeated after correcting this issue.
Second, the selected variants were obtained using a physical-distance window of 500 kb rather than formal linkage disequilibrium clumping. Consequently, nearby variants may not represent statistically independent genetic signals.
Third, the predominance of intronic and intergenic variants complicates the assignment of causal genes. GWAS Catalog mapped genes and VEP transcript overlaps provide prioritisation evidence but do not establish causal relationships.
Fourth, the candidate gene list was relatively small and included genes from different evidence categories. Enrichment results are therefore sensitive to gene selection and annotation databases.
Fifth, multiple significant enrichment terms may represent overlapping biological annotations rather than independent mechanisms.
Sixth, differences in ancestry, sample size, phenotype definitions and study design may influence the associations represented in the GWAS Catalog.
Finally, no experimental validation was performed. The findings represent computational and statistical associations and should not be interpreted as diagnostic, predictive or clinical evidence.

## Conclusion
This study presents a computational investigation of Alzheimer's disease-associated genetic variants using GWAS Catalog data, Ensembl VEP annotation and g:Profiler functional enrichment.
The analysis prioritised 25 variants and identified 38 candidate genes across three evidence categories. Functional enrichment highlighted lipid metabolism, cholesterol transport, immune-related processes and amyloid-beta regulation as prominent biological themes.
The findings are broadly consistent with recent large-scale genetic studies emphasising the contributions of lipid-associated genes, microglial biology and neuronal mechanisms to Alzheimer's disease susceptibility.
However, phenotype-filtering limitations and the absence of formal fine-mapping and experimental validation restrict the strength of causal interpretations.
A valuable follow-up investigation would involve correcting phenotype filtering, followed by linkage disequilibrium-aware fine-mapping and brain-tissue eQTL integration to identify more credible causal variants and effector genes.
Overall, this analysis provides a reproducible starting point for investigating the genetic and functional architecture of Alzheimer's disease.

## References

1. Uffelmann E, et al. Alzheimer's disease genetics converges on microglial and neuronal dysregulation. Nature. 2026. doi:10.1038/s41586-026-11206-y.

2. Consensus meta-analysis of genome-wide association studies for Alzheimer's disease and related dementias. Nature Genetics. 2026;58:1214–1225. doi:10.1038/s41588-026-02583-1.

3. Rajabli F, et al. Multi-ancestry genome-wide meta-analysis of 56,241 individuals identifies known and novel cross-population and ancestry-specific associations as novel risk loci for Alzheimer's disease. Genome Biology. 2025;26:210. doi:10.1186/s13059-025-03564-z.

4. Willett JDS, et al. Identification of 16 novel Alzheimer's disease loci using multi-ancestry meta-analyses. Alzheimer's & Dementia. 2025;21:e14592. doi:10.1002/alz.14592.

5. GWAS meta-analysis of cerebrospinal fluid Alzheimer's biomarkers reveals loci regulating lipids, brain volume and autophagy. Nature Communications. 2026. doi:10.1038/s41467-026-71682-8.

6. Cerezo M, et al. The NHGRI-EBI GWAS Catalog: standards for reusability, sustainability and diversity. Nucleic Acids Research. 2025;53(D1):D998–D1005. doi:10.1093/nar/gkae1070.

7. Kolberg L, Raudvere U, Kuzmin I, Adler P, Vilo J, Peterson H. g:Profiler—interoperable web service for functional enrichment analysis and gene identifier mapping (2023 update). Nucleic Acids Research. 2023;51(W1):W207–W212. doi:10.1093/nar/gkad347.

8. McLaren W, et al. The Ensembl Variant Effect Predictor. Genome Biology. 2016;17:122. doi:10.1186/s13059-016-0974-4.
