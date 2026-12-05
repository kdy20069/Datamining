# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination

**Run date:** 2026-12-05

**Executive summary.** Among the six insecticide–benzodiazepine pairs, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes, supported respectively by PMID and bioassay evidence. Mixed-exposure effects cannot be classified.

## 1. Study Scope and Databases

The five compounds are three insecticide/synergist compounds (Permethrin, Prallethrin, and piperonyl butoxide [PBO]) and two benzodiazepines (Alprazolam and Diazepam).

**Table 1. Databases and retained evidence.**

| Database / Source | Evidence Scope | Retained Records | Date |
|---|---|---|---|
| CTD | Permethrin CYP2C19 and CYP3A4 interactions; PMID 24548679 row retained | 2 interaction rows | query date unrecorded; PMID direction verified 2026-11-28 |
| PubMed | PMID 24548679 abstract/efetch retrieval | 1 PMID | efetch retrieved 2026-11-28 |
| PubChem | 7 AIDs for Prallethrin CYP3A4/CYP2C19; 4 antagonist AIDs and 3 CLD AIDs | 7 AIDs | verified 2026-11-28 |
| ChEMBL | Local activity lookups for all five compounds vs CYP3A4/CYP2C19; mixed PBO archived calls preserved | undated local extract; live lookup timed out 2026-11-27 | 2026-11-27 |
| UniProt | 9 reviewed human accessions across CYP3A4, CYP2C19, POR, and six GABA-A subunits | 9 accessions | batch checked 2026-11-29 |
| Ensembl / 1000 Genomes | CYP2C19 *2, *3, *17 and CYP3A4 *22 population frequencies | 8 variant/population rows | 2026-11-27 |
| Open Targets | 18 GABA-A pair scores plus 46 CYP/POR returned rows | 18 GABA-A + 46 CYP/POR rows | 2026-11-27 |
| KEGG Drug | Diazepam (D00293) and Alprazolam (D00225) TARGET/METABOLISM rows | 5 observed rows | 2026-11-27 |
| INCB | Alprazolam and Diazepam Schedule IV listing | 1 controlled-psychotropic record | Green List 36th edition (2025); checked 2026-11-23 |
| ClinicalTrials.gov | PBO trial endpoint record | 1 trial record | checked 2026-11-06 |
| GEO | GSE208338 MDD DEG check | 1 inventory check, 0 DEG rows | 2026-11-27 |
| STRING | CYP3A4–POR functional association | 1 association record | checked 2026-11-06 |
| AOP-Wiki | AOP 10 KE/AO/KER records retained | 4 KERs + 5 nodes | KER 667/684/630 checked 2026-11-22/2026-11-23; KER 683 checked 2026-12-05 |

PubChem supplied seven assay IDs (AIDs 1671197, 1671201, 2283680, 2283689, 2283698, 2284096, 2284395). Four are antagonist-type reporter assays: AID 1671197 (CYP2C19 potency, 4.9922 µM), AID 2284395 (CYP2C19 AC50, 5.28977 µM), AID 1671201 (CYP3A4 potency, 8.8776 µM), and AID 2284096 (CYP3A4 AC50, 7.59824 µM). Three are CellzDirect (CLD) gene-expression assays for CYP3A4: AID 2283680 at 6 h (AC50 2.84101 µM), AID 2283689 at 24 h (AC50 4.63614 µM), and AID 2283698 at 48 h (AC50 14.0582 µM). The CLD assays record expression change with direction unrecorded, not inhibition. Antagonist activity ranged from 4.9922 µM to 8.8776 µM; CLD AC50 values ranged from 2.84101 µM to 14.0582 µM. Assay species is recorded as Unknown and the source verification date is 2026-11-28.

PMID 24548679 reported that experiments with recombinant CYP2C19 and CYP3A4 implicated CYP-catalyzed stereoselective permethrin cleavage followed by "4-hydroxylation to 3,4' PBOH" (Reference 2). CTD lists CYP2C19 and CYP3A4 as increasing permethrin metabolism, an enzyme/substrate metabolic clearance relationship rather than induction or inhibition.

KEGG Drug retained two compounds — Diazepam (D00293) and Alprazolam (D00225) — with five observed rows total. Retained observed rows are gene-target/metabolism associations, so multiple rows can belong to one compound rather than representing five distinct compounds. Diazepam METABOLISM lists CYP2C19 [HSA:1557] and CYP3A4 [HSA:1576]; its TARGET field lists GABR [HSA:2554 2555 2556 2557 2558 2559 2560 2561 2562 2563 2564 2565 2566 2567 2568 55879]. Alprazolam METABOLISM lists CYP3A [HSA:1576 1577 1551] and its TARGET field lists the same GABR set.

ChEMBL is an undated local extract; live lookup timed out 2026-11-27. Open Targets supplied 18 GABA-A pair scores plus 46 CYP/POR returned rows. Retained AOP-Wiki event and relationship identifiers are KE 64, KE 616, KE 669, KE 682, AO 613, KER 630, KER 667, KER 683, and KER 684.

## 2. Evidence Integration and Ranked Pair Matrix

Linking method: compound name / PubChem CID / KEGG Drug ID → enzyme or gene symbol / UniProt / HSA ID → Open Targets MONDO/EFO/HP and AOP-Wiki Event/KER ID. `Observed` denotes direct retained records (CTD interactions, PubChem AIDs, KEGG Drug rows, AOP-Wiki KERs, STRING/ClinicalTrials.gov/INCB retained rows). `Inferred` denotes indirect network-neighbor or analyst-hypothesis links, such as the STRING CYP3A4–POR association and the analyst-proposed metabolic bottleneck links.

**Hypothesis (a):** CYP2C19/CYP3A4 substrate competition for Permethrin × Diazepam. Permethrin is a substrate for CYP2C19 and CYP3A4 metabolism (CTD, PMID 24548679), and KEGG Drug lists both enzymes in diazepam metabolism (D00293). Shared observed nodes are CYP2C19 and CYP3A4; POR is an inferred STRING network neighbor, not a direct compound–POR observation.

**Hypothesis (b):** possible diazepam metabolism inhibition by Prallethrin, supported by the four antagonist-type AIDs (AIDs 1671197, 2284395, 1671201, 2284096) and their activity range of 4.9922 µM to 8.8776 µM, plus KEGG Drug's diazepam metabolism listing of CYP2C19 and CYP3A4. The three CLD gene-expression AIDs (AIDs 2283680, 2283689, 2283698) record expression change with direction unannotated, not inhibition; if induction occurs, diazepam exposure could fall and the proposed inhibition direction could reverse. Assay species is Unknown and human exposure concentrations are unestablished. Insecticide-side GABA-A pharmacodynamic evidence is absent from the retained records. PBO × benzodiazepine pairs retain mixed ChEMBL archived calls (one Active and one Not Active potency record at 501.2 nM, plus two 3000 nM IC50 records) and are a mechanistic alternative for follow-up. PMID-before-bioassay ordering is used only as a display tie-break.

**Table 2. Ranked insecticide–benzodiazepine pair matrix.**

| Rank | Insecticide | Benzodiazepine | Observed (n) | Inferred (n) | PMID-supported | Bioassay-supported |
|---|---|---|---|---|---|---|
| 1 (tie) | Permethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | CYP2C19; CYP3A4 | — |
| 1 (tie) | Prallethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | — | CYP2C19; CYP3A4 |
| 3 (tie) | Permethrin | Alprazolam | CYP3A4 (1) | POR (1) | CYP3A4 | — |
| 3 (tie) | PBO | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |
| 3 (tie) | PBO | Diazepam | CYP3A4 (1) | CYP2C19; POR (2) | — | CYP3A4 |
| 3 (tie) | Prallethrin | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |

## 3. Integrated Mechanism and AOP Context

![Integrated evidence network](../experiment/fig1_integrated_network.png)

**Figure 1.** Evidence network built by `experiment/build_evidence_figures.py`, showing solid observed records and KERs alongside dashed inferred links.

Benzodiazepines appear at the bottom of the leftmost `Compounds` column. The verified solid chain is `KE 64 → KE 669 (KER 667) → KE 682 (KER 683) → KE 616 (KER 684) → AO 613 (KER 630)`, confirmed on 2026-12-05. The only dashed pathway hypothesis retained is the KEGG GABR target-set → KE 64 link; insecticide and benzodiazepine compounds are not directly linked to the AOP 10 chain in the retained observed records.

## 4. Bonus 1: Psychiatric Disease Association

![Neuropsychiatric and CYP/POR overlap](./experiment/fig2_neuro_psych_overlap.png)

**Figure 2.** Direct CYP3A4/CYP2C19/POR association heatmap with a single bottom summary row of GABA-A six-gene means; `N/R = not returned`.

Shared-node CYP2C19 has the strongest MDD association among CYP/POR, while its absolute score is low. MDD, Schizophrenia, and Anxiety disorder GABA-A six-gene means are 0.61919, 0.28827, and 0.61208, respectively, each across six genes. The high GABA-A six-gene means reflect near-saturated `clinical_precedence` (~0.995-0.997) from established drug-target precedence rather than independent genetic or causal evidence. CYP3A4, CYP2C19, and POR associated-disease list counts are 802, 536, and 540, and list absence is not evidence of no association. Detailed CYP/POR scores are in the source CSV.

One GSE208338 limitation applies: the DEG CSV has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG script are absent.

## 5. Bonus 2: Pharmacogenomic Population Frequencies

![Population allele-frequency differences](./experiment/fig3_pgx_population_diff.png)

**Figure 3.** Population frequency comparison for CYP2C19 and CYP3A4 star alleles across 1000 Genomes ALL and EAS.

CYP2C19 is shared by both `1 (tie)` pairs. `CYP2C19*2` (rs4244285) is 22.14% in ALL and 31.25% in EAS; `CYP2C19*3` (rs4986893) is 1.42% in ALL and 5.56% in EAS; `CYP2C19*17` (rs12248560) is 15.32% in ALL and 1.49% in EAS; `CYP3A4*22` (rs35599367) is 1.50% in ALL and `N/R (1000G)` in EAS. `CYP2C19*2` and `CYP2C19*3` are loss-of-function/reduced-function alleles more frequent in EAS than ALL.

## 6. Limitations and Process Audit

**Table 3. Attempts, mistakes and improvements.**

| Attempt | Result | What we learned | Improvement (status) |
|---|---|---|---|
| Direction-check CTD Permethrin interaction against PMID 24548679 and separate substrate-competition hypothesis (a) | Substrate/metabolic clearance relationship, not induction or inhibition | Permethrin × Diazepam mechanism is shared-metabolism substrate competition, supported by PMID 24548679 and KEGG Drug diazepam metabolism listing | Separated hypothesis (a) from inhibition hypotheses (done) |
| Separate four inhibitory Prallethrin AIDs from three direction-unrecorded CLD AIDs and note possible direction reversal | Four antagonist AIDs vs three CLD expression AIDs | CLD assays record expression change with direction unannotated; induction could lower diazepam exposure and reverse the proposed inhibition direction | Preserved AID-type separation and direction-reversal caveat (done) |
| Preserve the ChEMBL live timeout (2026-11-27) and mixed PBO records without collapsing to one activity | Undated local extract; mixed archived PBO calls (Active, Not Active, IC50) | PBO × benzodiazepine activity cannot be stated as a single active claim | Preserved timeout status and mixed PBO records (done) |
| Verify AOP-Wiki KER 683 as a solid link on 2026-12-05 and note GSE208338 has zero rows and cannot be recomputed | KER 683 observed, Evidence: High; GSE208338 DEG CSV header-only | Solid AOP chain extends through KER 683; MDD DEG evidence is unavailable from repository inputs | Verified KER 683 directly and recorded GSE208338 recompute gap (done) |
| Mixed-exposure dose-response (e.g. Bliss) and human exposure-concentration assessment | Not performed | Interaction direction and magnitude under combined exposure are unquantified | Mixture dose-response/Bliss validation and human exposure-concentration assessment (planned; not done here) |

Mixed-exposure data are absent and Bliss cannot be calculated. Assay species is Unknown and human exposure is unverified. PBO records are mixed. GSE208338 DEG recomputation is unavailable. Open Targets associated-disease list counts are returned-result counts (CYP3A4 802, CYP2C19 536, POR 540), and list absence is not evidence of no association. This is not a clinical prediction, individual risk estimate, or causal finding. Population frequency is not individual risk, and Open Targets scores are not causal evidence.

**Next steps.** Run mixture dose-response or Bliss validation for the top-ranked pairs; establish Prallethrin CLD expression direction to test whether induction or inhibition predominates; and locate or estimate human exposure concentrations to evaluate the relevance of the µM-range assay values.

## Reproducibility Metadata

| Field | Value |
|---|---|
| Coding environment / agent | OpenCode |
| Model | Solar Pro4 (Upstage AI) |
| Run-time report date | 2026-12-05 |
| Ranking script | experiment/build_ranked_matrix.py |
| Figure script | experiment/build_evidence_figures.py |
| Verbatim report prompt | Follow skill/evidence-report/SKILL.md to audit the retained files in data/ and experiment/ and generate the final English report at report/Final_Report.md. Include the required figures, tables, reproducibility metadata, and references. |

## References

1. Comparative Toxicogenomics Database (CTD). Permethrin CYP2C19 and CYP3A4 interaction rows; original query date unrecorded, PMID 24548679 direction verified 2026-11-28. `data/ctd_direction_audit.csv`; https://ctdbase.org/detail.go?type=chem&acc=D026023
2. PubMed PMID 24548679 (efetch abstract retrieval). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24548679&retmode=xml ; https://pubmed.ncbi.nlm.nih.gov/24548679/ (verified 2026-11-28)
3. PubChem bioassay AIDs 1671197, 1671201, 2283680, 2283689, 2283698, 2284096, 2284395 (antagonist and CLD assay summaries; verification date 2026-11-28). https://pubchem.ncbi.nlm.nih.gov/bioassay/1671197 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/1671201 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283680 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283689 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283698 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2284096 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2284395 ; `data/pubchem_aids.csv`
4. ChEMBL activity lookups for Permethrin, Prallethrin, PBO, Alprazolam, Diazepam vs CYP3A4/CYP2C19; undated local extract, live lookup timed out 2026-11-27. https://www.ebi.ac.uk/chembl/api/data/activity.json ; `data/expanded_db_evidence.csv`
5. UniProt reviewed human accessions batch check (P08684, P33261, P10510, P14867, P47869, P34903, P31644, P47870, P18507); batch URL checked 2026-11-29. https://rest.uniprot.org/uniprotkb/accessions?accessions=P08684,P33261,P10510,P14867,P47869,P34903,P31644,P47870,P18507 ; `data/expanded_db_evidence.csv`
6. Ensembl variation / 1000 Genomes phase 3 population frequencies for rs4244285 (`CYP2C19*2`), rs4986893 (`CYP2C19*3`), rs12248560 (`CYP2C19*17`), rs35599367 (`CYP3A4*22`); retrieved 2026-11-27. https://rest.ensembl.org/variation/human/rs4244285?pops=1 ; https://rest.ensembl.org/variation/human/rs4986893?pops=1 ; https://rest.ensembl.org/variation/human/rs12248560?pops=1 ; https://rest.ensembl.org/variation/human/rs35599367?pops=1 ; `data/pgx_cyp2c19_cyp3a4.csv`
7. Open Targets GraphQL target–disease and disease–target scores; 18 GABA-A pair scores and 46 CYP/POR returned rows; retrieved 2026-11-27. https://api.platform.opentargets.org/api/v4/graphql ; `data/psychiatric_cyp_check.csv` ; `data/psychiatric_disease_evidence.csv`
8. KEGG Drug entries dr:D00293 (Diazepam) and dr:D00225 (Alprazolam); TARGET/METABOLISM observed rows; retrieved 2026-11-27. https://rest.kegg.jp/get/dr:D00293 ; https://rest.kegg.jp/get/dr:D00225 ; `data/expanded_db_evidence.csv`
9. INCB Green List, 36th edition (2025), Schedule IV, pp. 9-10; checked 2026-11-23. https://www.incb.org/incb/uploads/documents/Psychotropics/forms/greenlist/2026/2510307E.pdf
10. ClinicalTrials.gov NCT02288637 (PBO trial endpoint); checked 2026-11-06. https://clinicaltrials.gov/study/NCT02288637 ; `experiment/evidence_table.csv`
11. GEO GSE208338 (MDD expression dataset) inventory check; no expression matrix, sample metadata, or DEG script found; checked 2026-11-27. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208338 ; `data/psychiatric_disease_evidence.csv`
12. STRING v12.5 CYP3A4–POR functional association; checked 2026-11-06. https://string-db.org ; `experiment/evidence_table.csv`
13. AOP-Wiki AOP 10 KE/AO/KER records: KE 64, KE 669, KE 682, KE 616, AO 613, KER 667, KER 684, KER 630 (checked 2026-11-22/2026-11-23), KER 683 (checked 2026-12-05). https://aopwiki.org/events/64 ; https://aopwiki.org/events/669 ; https://aopwiki.org/events/682 ; https://aopwiki.org/events/616 ; https://aopwiki.org/events/613 ; https://aopwiki.org/relationships/683 ; `experiment/evidence_table.csv`
