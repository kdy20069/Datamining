# Data Mining Final Project

Evidence-bounded assessment of three insecticides (Permethrin, Prallethrin, and piperonyl butoxide [PBO]) and two benzodiazepines (Diazepam and Alprazolam). The retained evidence covers shared metabolism, GABA-A target records, AOP 10 / AO 613 context, psychiatric associations, and pharmacogenomic population frequencies.

## Repository Structure

- `data/`: Retained database extracts, source audits, and provenance boundary (`SOURCE_PROVENANCE.md`).
- `experiment/`: Evidence table and derived pair matrix, gene-overlap summary, report facts, analysis scripts, and figure files.
- `skill/evidence-report/SKILL.md`: Instructions for auditing retained evidence and preparing the English report.
- `report/`: Final English report source (`Final_Report.md`), report builder, and its PDF/DOCX renderings.

## Reproducing the Evidence Summaries and Figures

Install the Python dependencies listed in `requirements.txt`, then run the scripts from the repository root:

```bash
pip install -r requirements.txt
python3 experiment/build_ranked_matrix.py
python3 experiment/build_report_facts.py
python3 experiment/build_evidence_figures.py
```

`build_ranked_matrix.py` reads retained evidence from `data/` and `experiment/evidence_table.csv`. It writes `experiment/pair_matrix_2x3.csv` and `experiment/gene_overlap_summary.csv`. Observed evidence is ranked separately from inferred links; PMID and bioassay support are retained as separate fields.

`build_report_facts.py` aggregates the ranked matrix and retained CSVs into `experiment/report_facts.json`. It also checks the recorded UniProt accession batch; if the request cannot reach UniProt, a previously successful check is preserved when available.

`build_evidence_figures.py` writes `experiment/fig1_integrated_network.png`, `experiment/fig2_neuro_psych_overlap.png`, and `experiment/fig3_pgx_population_diff.png` using the retained CSVs. Figure 1 shows observed compound, target, and AOP records with solid edges and inferred links with dashed edges. The KEGG GABR target-set → KE 64 path is a hypothesis; verified AOP-Wiki KER 683 supplies the observed KE 669 → KE 682 connection (High weight of evidence). Figure 2 combines a direct Open Targets association heatmap for CYP3A4, CYP2C19, and POR with one bottom summary row of six-gene GABA-A mean scores for MDD, Schizophrenia, and Anxiety disorder; `N/R` means not returned. Figure 3 compares 1000 Genomes ALL and EAS frequencies for the retained CYP2C19 and CYP3A4 star alleles, showing `N/R (1000G)` where frequency was not returned.

## Building the Report Renderings

For report reproduction, use OpenCode 1.18.31 with model `upstage/solar-pro4`, context limit `524288`, output limit `131072`, and reasoning effort `max`.

`report/build_report.py` reads `report/Final_Report.md` and writes `report/Final_Report.pdf` and `report/Final_Report.docx`:

```bash
python3 report/build_report.py
```
