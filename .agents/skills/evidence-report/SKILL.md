---
name: evidence-report
description: Audit retained evidence and write a concise, reproducible English final report.
---

# Evidence Report Skill

## Recommended Execution Settings

The following settings were validated with OpenCode 1.18.31:

- Model: `upstage/solar-pro4`
- Context limit: `524288`
- Output limit: `131072`
- Reasoning effort: `max`

Write or revise `report/Final_Report.md` only when explicitly requested. Never scan `experiment/lihc_tcga_pan_can_atlas_2018/`. Read `experiment/report_facts.json` and retained CSVs under `data/` and `experiment/` for every count, score, identifier, range, and source date; never hardcode report facts in this skill. Generate the report date at run time, preserving each database's retrieval or verification date from its source record. Missing results are `N/R`; do not infer values. Do not create PDF/DOCX unless requested. Never copy instructional wording, parenthetical directions, or meta language from this skill into the report.

## Report structure

Use this order: title `# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination`, run date, a two-sentence executive summary, Sections 1–6, Reproducibility Metadata, and References. Use each numbered section heading (`## 1.` through `## 6.`) exactly once. Write an evidence-bounded English report, near four pages when rendered. The executive summary states that among the six insecticide–benzodiazepine pairs, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes, supported respectively by PMID and bioassay evidence. Its second sentence states that mixed-exposure effects cannot be classified.

### 1. Study Scope and Databases

In the opening sentence, distinguish the five audited compounds as three insecticide/synergist compounds and two benzodiazepines, naming each compound. The compound total is always five(5); never write six compounds. Table 1 has exactly four columns (`Database / Source`, `Evidence Scope`, `Retained Records`, `Date`) and includes all 13 databases used in the report and References: CTD, PubMed, PubChem, ChEMBL, UniProt, Ensembl/1000 Genomes, Open Targets, KEGG Drug, INCB, ClinicalTrials.gov, GEO, STRING, and AOP-Wiki. Derive all counts from retained data. Keep the prose after Table 1 concise: summarize PubChem AIDs and assay results, PMID 24548679/CTD direction, KEGG Drug, and only the key ChEMBL, Open Targets, and AOP-Wiki supplements. Fit the whole report in 4–5 pages. For PubChem, include the retained AIDs and concise assay summaries with antagonist and CLD counts/ranges and source verification date; describe CLD as expression change with direction unrecorded. Paraphrase PMID 24548679 concisely, without copying its abstract or adding claims absent from `data/ctd_direction_audit.csv` and retained facts. Describe CTD direction as CYP enzymes increasing Permethrin metabolism, a substrate-metabolism relationship; never reverse the direction. Retain the supported wording about CYP-catalyzed stereoselective cleavage followed by 4-hydroxylation to 3,4' PBOH, and cite Reference 2. For KEGG Drug, report the two benzodiazepine compounds and IDs from retained facts and the exact observed-row count; explain that rows are associations, not compounds. Describe ChEMBL exactly as an `undated local extract` and preserve its live lookup timeout date; never write `undervalued`. Briefly note the key retained Open Targets and AOP-Wiki evidence, enumerating AOP-Wiki KE, AO, and KER identifiers. Use source dates from retained facts, not the current report date.

### 2. Evidence Integration and Ranked Pair Matrix

Begin with one `Linking method` sentence: compound name/PubChem CID/KEGG Drug ID → enzyme or gene symbol/UniProt/HSA ID → Open Targets MONDO/EFO/HP and AOP-Wiki Event/KER ID. Define `Observed` and `Inferred`. Start each hypothesis with its proposed mechanism:

- (a) CYP2C19/CYP3A4 substrate competition for Permethrin × Diazepam, supported by PMID 24548679 and KEGG Drug's listing of both enzymes in diazepam metabolism.
- (b) Possible diazepam metabolism inhibition by Prallethrin, supported by the four antagonist-type AIDs and their activity range in retained facts, together with KEGG Drug's diazepam metabolism listing.

Weave these six caveats concisely into flowing prose (do not use a numbered checklist heading): distinguish hypothesis (a) substrate competition from hypothesis (b) possible inhibition; state that three CLD gene-expression AIDs record expression change without direction annotation, and that induction could lower diazepam exposure and reverse the proposed direction; state that assay species is `Unknown` and human exposure concentrations are unestablished; retain the absence of insecticide-side GABA-A pharmacodynamic evidence; preserve mixed PBO records and identify PBO × benzodiazepine as a mechanistic alternative for follow-up; and state that mixed-exposure effects cannot be classified, Bliss cannot be calculated, and the analysis is not a clinical prediction. Explain PMID-before-bioassay ordering only as a display tie-break.

Table 2 contains all six rows from `experiment/pair_matrix_2x3.csv`, with columns `Rank`, `Insecticide`, `Benzodiazepine`, `Observed (n)`, `Inferred (n)`, `PMID-supported`, and `Bioassay-supported`. Use exactly two `1 (tie)` ranks and four `3 (tie)` ranks; do not use ranks 2 or 4. Format node cells as names followed by count, for example `CYP2C19; CYP3A4 (2)`. Support cells contain only supported node names or an em dash.

### 3. Integrated Mechanism and AOP Context

Use the required figure placement sequence: image Markdown line, blank line, a `**Figure N.**` caption paragraph directly below it, blank line, then a separate interpretation paragraph. Figure 1's concise one- or two-sentence caption calls it an evidence network, names `experiment/build_evidence_figures.py`, and distinguishes solid observed records/KERs from dashed inferences. In the interpretation, locate benzodiazepines at the bottom of the leftmost `Compounds` column; do not call it the second column. Read the retained AOP chain and its confirmation date from the source records and describe them in natural academic English. Retain only the dashed KEGG GABR target-set → KE 64 pathway hypothesis.

### 4. Bonus 1: Psychiatric Disease Association

Use the required figure placement sequence. Figure 2's concise one- or two-sentence caption describes both the direct CYP3A4/CYP2C19/POR association heatmap and the single bottom summary row of GABA-A six-gene means, and defines `N/R = not returned`. Include the GABA-A six-gene mean row and disease ontology IDs in the figure. In a separate interpretation paragraph, state that shared-node CYP2C19 has the strongest MDD association among CYP/POR while its absolute score is low. Read and report the MDD, Schizophrenia, and Anxiety disorder GABA-A means from retained facts, aligned with the source. Explain that high GABA-A scores result from saturation of the `clinical_precedence` component due to existing drug targets; they are not independent genetic or causal evidence. Refer readers to the source CSV for detailed CYP/POR scores. Include one GSE208338 limitation sentence: the DEG CSV has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG script are absent.

### 5. Bonus 2: Pharmacogenomic Population Frequencies

Use the required figure placement sequence. Figure 3's caption is one sentence. In the interpretation, state that CYP2C19 is shared by both `1 (tie)` pairs and describe the frequency comparison for the relevant loss-of-function/reduced-function alleles using retained evidence. Preserve missing coverage as `N/R (1000G)`. Round every 1000 Genomes allele frequency in the body to two decimal places so values match Figure 3 labels; never print raw float precision. Use inline code for every star-allele name, including in Reference 6, so the asterisk cannot disappear or become italic formatting.

### 6. Limitations and Process Audit

Include `Table 3. Attempts, mistakes and improvements.` with exactly four columns (`Attempt` | `Result` | `What we learned` | `Improvement (status)`) and five audit rows: (1) check CTD Permethrin interaction direction against PMID 24548679 and separate substrate-competition hypothesis (a); (2) separate the four inhibitory Prallethrin AIDs from the three direction-unrecorded CLD AIDs and note possible direction reversal; (3) preserve the ChEMBL live timeout and mixed PBO records without collapsing them to one activity; (4) verify the solid AOP-Wiki KER link using the retained check date and note GSE208338 has zero rows and cannot be recomputed; (5) mixed-exposure dose-response (e.g. Bliss) and human exposure-concentration assessment — rows 1–4 must end with (done), and row 5 must end with (planned; not done here) (never mark row 5 as done). Every Improvement cell gives a concrete action followed by exactly `(done)` or `(planned; not done here)`; never write `Done (done)`.

After the limitations summary, add a `Next steps` paragraph of 2–3 sentences covering mixture dose-response/Bliss validation, Prallethrin CLD expression direction, and human exposure concentrations. Cover these limitations: mixed-exposure data are absent and Bliss cannot be calculated; assay species is unknown and human exposure is unverified; PBO records are mixed; GSE208338 DEG recomputation is unavailable; Open Targets associated-disease list counts are returned-result counts, and list absence is not evidence of no association; this is not a clinical prediction, individual risk estimate, or causal finding. State that population frequency is not individual risk and Open Targets scores are not causal evidence. Avoid repeating Section 4's N/R details.

## Figures, metadata, and references

Use `../experiment/fig1_integrated_network.png`, `../experiment/fig2_neuro_psych_overlap.png`, and `../experiment/fig3_pgx_population_diff.png`, each near its first interpretation. For every figure, place the image Markdown line first, then a blank line, then its `**Figure N.**` caption paragraph immediately below, then a blank line, then a separate interpretation paragraph. Never place a caption above its image. Figure 2's caption defines `N/R = not returned`; Figure 3's caption is one sentence. Never repeat filenames in captions. Use readable full-width figures. Table 3 is required in Section 6.

Reproducibility Metadata is a two-column `Field` / `Value` table with exactly eight rows: coding environment/agent, model, context / output limit, reasoning effort, run-time report date, ranking script, figure script, and verbatim report prompt. Do not invent unavailable metadata. Never put personal absolute paths or usernames anywhere in the report. Set `Coding environment / agent` to exactly `OpenCode`; set `Ranking script` to exactly `experiment/build_ranked_matrix.py`, never the pair-matrix CSV path.

The internal aggregation file is for internal agent reference only. Never expose the filename `report_facts.json` anywhere in the report, including the References `Source path` field; describe the evidence without naming that file. Give every repository file path completely, including its `.csv` or `.json` extension.

Provide References 1–13 with complete direct URLs, scope/identifiers, source dates, and repository-relative source paths. Reference 1 distinguishes unrecorded CTD query date from PMID direction verification; Reference 2 is the E-utilities abstract retrieval URL. Reference 3 lists all retained PubChem AIDs and verification date. Table 1 gives ChEMBL date/status as an undated local extract with the retained live lookup timeout date. Reference 5 lists only the verified single UniProt batch URL recorded in facts, not individual URLs. Validate that its accession list has no duplicate accession. Reference 6 lists the retained Ensembl rsIDs with real variant URLs; omit `;content-type=application/json`. Format every star allele in Reference 6 as inline code. Remove duplicate URLs. Reference 13 lists all retained AOP-Wiki KE/AO/KER IDs and check dates. Include applicable CTD, PubMed, PubChem, ChEMBL, UniProt, Ensembl/1000 Genomes, Open Targets, KEGG Drug, INCB, ClinicalTrials.gov, GEO, STRING, and AOP-Wiki sources.

Read all numerical values, scores, list counts, accessions, rsIDs, verification dates, ranges, and identifiers directly from `experiment/report_facts.json` and CSVs in `data/` and `experiment/`. Keep Section 5 1000 Genomes frequencies rounded to two decimals to match Figure 3 labels, with no raw floats. Check for duplicate accession values in the UniProt batch list. Omit `;content-type=application/json` from Ensembl URLs. Match the UniProt date in Table 1 to Reference 5. Use `µM`, en dashes for ranges and compound pairs, and `→`. Preserve `GABA-A`. Do not include drafting/meta commentary, duplicate caveats, placeholder URLs, unsupported values, or ASCII approximations.

Before delivery, check English and opening order; all three image/caption/interpretation sequences; six Table 2 rows and exact tie counts; Table 3's four columns and five rows with valid status suffixes; inline-code star alleles in the body and Reference 6; exactly References 1–13 and one References heading; cited figures and CSVs exist; no duplicate words (including repeated adjacent acronyms); and no leaked instructions or meta language. Never scan the prohibited TCGA directory or modify the report unless explicitly requested.
