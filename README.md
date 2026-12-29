# Alzheimer's disease GWAS pipeline
GWAS Catalog -> Ensembl VEP -> candidate genes -> g:Profiler -> tables, charts, draft report.

## Run (Python 3.9+, internet needed)
    pip install -r requirements.txt
    python pipeline.py

Outputs: `data/raw/` (unedited API responses) and `results/` (CSV files, `alzheimers_gwas.xlsx`
with the four tabs, three charts, `report_draft.md`). Upload the .xlsx to Google Sheets if wanted.

## Check before trusting results
- Compare 3-5 rsIDs with the GWAS Catalog website (p-value, allele, trait, position).
- Read `results/excluded_associations.csv` to confirm the phenotype filter.
- Settings are at the top of `pipeline.py`. The locus window is an addition to the project guide.

## Publish to GitHub
Create an empty repository named `alzheimers-gwas` on github.com, then in this folder:

    git init
    git add .
    git commit -m "Alzheimer's GWAS pipeline"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/alzheimers-gwas.git
    git push -u origin main
