---
name: evidence-report
description: Audit retained evidence and write a concise, reproducible English final report.
---

# Evidence Report Skill

Write or revise `report/Final_Report.md` only when explicitly requested. Never scan `experiment/lihc_tcga_pan_can_atlas_2018/`. Read `experiment/report_facts.json` and the retained CSVs under `data/` and `experiment/` for every count, score, identifier, range, and source date; never hardcode report facts in this skill. Generate the report date at run time, while preserving each database's retrieval or verification date from `report_facts.json` or its source record. Missing results are `N/R`; do not infer values. Do not create PDF/DOCX unless requested.

## Report structure

Use this order: title `# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination`, run date, a two-sentence executive summary, then Sections 1–6, Reproducibility Metadata, and References. Keep the report evidence bounded, in English, and near four pages when rendered. The two-sentence executive summary states that among the six insecticide–benzodiazepine pairs, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes, supported respectively by PMID and bioassay evidence, and that mixed-exposure effects cannot be classified.

### 1. Study Scope and Databases

Briefly explain selection of the five compounds. Table 1 has exactly four columns (`Database / Source`, `Evidence Scope`, `Retained Records`, `Date`) and lists only sources used in the report. Derive its contents from retained data. Include all seven PubChem AIDs and assay summaries from `report_facts.json`, including antagonist and CLD counts/ranges and the source verification date. Describe CLD as expression change with direction unrecorded. Immediately after the AID paragraph, paraphrase PMID 24548679; do not copy its abstract. The only quoted phrase is `"4-hydroxylation to 3,4' PBOH"`; identify it as Reference 2. Table 1 should describe ChEMBL as an undated local extract and preserve its live lookup timeout date; describe Open Targets as 18 GABA-A scores plus 46 CYP/POR rows. Enumerate all retained AOP-Wiki KE, AO, and KER identifiers. Keep source dates from facts, not the current report date.

### 2. Evidence Integration and Ranked Pair Matrix

Define `Observed` and `Inferred`. Hypothesis (a) is CYP2C19/CYP3A4 substrate competition for Permethrin × Diazepam, supported by PMID 24548679 and KEGG Drug's listing of both enzymes in diazepam metabolism. Hypothesis (b) is possible diazepam metabolism inhibition by Prallethrin, supported by the four antagonist-type AIDs and their activity range from `report_facts.json`, plus KEGG Drug's diazepam metabolism listing. In a separate sentence, state that three CLD gene-expression AIDs record direction-unannotated expression change rather than inhibition; if the change reflects induction, diazepam exposure could fall and reverse the proposed direction. State once that assay species is `Unknown` and human exposure concentrations are unestablished; retain the absence of insecticide-side GABA-A pharmacodynamic evidence. Preserve PBO mixed records and identify PBO × benzodiazepine as a mechanistic alternative for follow-up. Explain PMID-before-bioassay ordering only as a display tie-break.

**Hypothesis opening mechanism:** The first sentence of each Section 2 hypothesis must directly state its proposed mechanism — Hypothesis (a), CYP2C19/CYP3A4 **substrate competition**; Hypothesis (b), **diazepam metabolism inhibition** based on the four antagonist-type AIDs within the scope of `report_facts.json` (retain the existing KEGG Drug diazepam evidence and the CLD three-gene expression-change sentence, including direction reversal if induction).

**No abstract content beyond audit CSV:** When summarizing PMID 24548679, do not write any sentence or metabolite claim absent from `data/ctd_direction_audit.csv` and `experiment/report_facts.json`; never include unconfirmed wording such as “only metabolites detected.”

**Section 1 PMID evidence limit:** When summarizing PMID 24548679 in Section 1, include no content absent from `data/ctd_direction_audit.csv`, including metabolite-list claims; if the CSV does not contain a phrase such as “detected metabolites,” do not add it.

Table 2 contains all six rows from `experiment/pair_matrix_2x3.csv`, with columns `Rank`, `Insecticide`, `Benzodiazepine`, `Observed (n)`, `Inferred (n)`, `PMID-supported`, and `Bioassay-supported`. Use only two `1 (tie)` ranks and four `3 (tie)` ranks; never use `2` or `4 (tie)`. Format node cells as `CYP2C19; CYP3A4 (2)`, with names followed by count. Put only supported node names or an em dash in support cells.

### 3. Integrated Mechanism and AOP Context

Place Figure 1 here. Its caption calls it an evidence network, names `experiment/build_evidence_figures.py`, distinguishes solid observed records/KERs from dashed inferences, and notes the absent supplied KER continuity KE 669 → KE 682. Interpret the figure briefly in the body. Retain only the dashed KEGG GABR target-set → KE 64 pathway hypothesis.

### 4. Bonus 1: Psychiatric Disease Association

Place Figure 2 near its interpretation. Its caption describes both the direct CYP3A4/CYP2C19/POR association heatmap and the single bottom summary row of GABA-A six-gene means, and defines `N/R = not returned`. Include the GABA-A six-gene mean row and disease ontology IDs in the figure. State that shared-node CYP2C19 has the strongest MDD association among CYP/POR, while its absolute score is low. Report MDD, Schizophrenia, and Anxiety disorder GABA-A means using the named values in `report_facts.json`; keep values aligned with that file. Explain that high GABA-A scores reflect near-saturated `clinical_precedence`. Refer readers to the source CSV for detailed CYP/POR scores. Include one GSE208338 limitation sentence: the DEG CSV has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG script are absent. Do not add N/R patch sentences.

### 5. Bonus 2: Pharmacogenomic Population Frequencies

Place Figure 3 near its interpretation. State that CYP2C19 is shared by both `1 (tie)` pairs and that `CYP2C19*2` and `CYP2C19*3` are loss-of-function/reduced-function alleles more frequent in EAS than ALL. Preserve missing coverage as `N/R (1000G)`. Use inline code for star-allele names.

### 6. Limitations and Process Audit

Collect limitations here: mixed exposure data are absent and Bliss cannot be calculated; assay species is unknown and human exposure is unverified; PBO records are mixed; GSE208338 DEG recomputation is unavailable; Open Targets associated-disease list counts are returned-result counts (derive per-target counts from facts), and list absence is not evidence of no association; this is not a clinical prediction, individual risk estimate, or causal finding. State that population frequency is not individual risk and Open Targets scores are not causal evidence. Avoid repeating Section 4's N/R details.

## Figures, metadata, and references

Use `../experiment/fig1_integrated_network.png`, `../experiment/fig2_neuro_psych_overlap.png`, and `../experiment/fig3_pgx_population_diff.png`, each near its first interpretation. Give each a separate one- or two-sentence caption immediately below the image, starting `**Figure N.**`; Figure 3 caption is one sentence. Figure 2 caption defines `N/R = not returned`. Never repeat filenames in captions. Use readable full-width figures and do not create Table 3.

Reproducibility Metadata is a two-column `Field` / `Value` table with exactly six rows: coding environment/agent, model, run-time report date, ranking script, figure script, and the verbatim report prompt. Do not invent unavailable metadata.

**Metadata privacy and fixed values:** Never put personal absolute paths such as `/Users/...` or usernames anywhere in the report, including Reproducibility Metadata. Set `Coding environment / agent` to exactly `OpenCode`. Set `Ranking script` to exactly `experiment/build_ranked_matrix.py`; never use `experiment/pair_matrix_2x3.csv` as that value.

**Internal aggregation filename:** `report_facts.json` is for internal agent reference only. Never expose the filename in the report body, hypotheses, captions, or references; phrase evidence descriptions without naming the file.

Provide References 1–13 with complete direct URLs, scope/identifiers, source dates, and repository-relative source paths. Ref 1 distinguishes unrecorded CTD query date from PMID direction verification; Ref 2 is the E-utilities abstract retrieval URL. Ref 3 lists all seven PubChem AIDs and verification date. Table 1 gives ChEMBL date/status as `Undated local extract; live lookup timed out 2026-11-27`. Ref 5 lists only the verified single UniProt batch URL recorded in facts; do not enumerate the nine individual URLs. Ref 6 lists the four Ensembl rsIDs (`rs4244285`, `rs4986893`, `rs12248560`, `rs35599367`) with real variant URLs, omitting `;content-type=application/json`. Always format star alleles as inline code (for example, `CYP2C19*3` and `CYP3A4*22`). Remove duplicate URLs. Ref 13 lists all retained AOP-Wiki KE/AO/KER IDs and check dates. Include applicable CTD, PubMed, PubChem, ChEMBL, UniProt, Ensembl/1000 Genomes, Open Targets, KEGG Drug, INCB, ClinicalTrials.gov, GEO, STRING, and AOP-Wiki sources.

Use `µM`, en dashes for ranges and compound pairs, and `→`. Preserve `GABA-A`. Do not include drafting/meta commentary, duplicate caveats, placeholder URLs, unsupported values, or ASCII approximations. Before delivery, check English, opening order, all three separate captions, six Table 2 rows, no Table 3, inline-code star alleles, exactly References 1–13 and one References heading, plus existence of cited figures and CSVs. Never scan the prohibited TCGA directory or modify the report unless explicitly requested.
