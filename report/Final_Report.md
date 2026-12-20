# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination

**Run date:** 2026-12-21

Among the six insecticide–benzodiazepine pairs evaluated, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes, supported respectively by PMID and bioassay evidence. Mixed-exposure effects cannot be classified.

## 1. Study Scope and Databases

This audit examines five compounds: three insecticide or synergist compounds—Permethrin, Prallethrin, and piperonyl butoxide (PBO)—and two benzodiazepines—Diazepam and Alprazolam. Table 1 summarizes the 13 databases and sources consulted.

**Table 1. Databases / sources consulted.**

| Database / Source | Evidence Scope | Retained Records | Date |
|---|---|---|---|
| CTD | Permethrin CYP2C19/CYP3A4 metabolism direction | 2 rows (PMID 24548679) | Local extract (original query date unrecorded); verified 2026-11-28 |
| PubMed | PMID 24548679 abstract retrieval | 1 PMID | 2026-11-28 |
| PubChem | Prallethrin bioassay AIDs for CYP2C19/CYP3A4 | 7 AIDs (4 antagonist, 3 CLD) | Verified 2026-11-28 |
| ChEMBL | Archived PBO CYP3A4 activities; live query timeouts for all 5 compounds | 4 archived PBO rows; 10 timeout/skipped rows | Local extract; live lookup timeout 2026-11-27 |
| UniProt | Human reviewed entries for CYP3A4, CYP2C19, POR, and 6 GABA-A subunits | 9 accessions (no duplicates) | Verified 2026-11-29 |
| Ensembl/1000 Genomes | CYP2C19 and CYP3A4 variant allele frequencies | 8 variant-pop records | 2026-11-27 |
| Open Targets | Psychiatric disease association scores for CYP3A4, CYP2C19, POR, and 6 GABA-A subunits | 46 CYP/POR rows; 18 GABA-A pair rows | 2026-11-27 |
| KEGG Drug | Diazepam (D00293) and Alprazolam (D00225) metabolism and target fields | 5 observed rows | 2026-11-27 |
| INCB | Schedule IV psychotropic control list | 2 compounds (Alprazolam, Diazepam) | 2026-11-23 |
| ClinicalTrials.gov | PBO trial registry (malaria, not neurotoxicity) | 1 trial (NCT02288637) | Checked 2026-11-06 |
| GEO | GSE208338 MDD vs control DEG panel | 0 data rows (header-only) | 2026-11-27 |
| STRING | CYP3A4–POR functional association | 1 edge (combined score 0.979) | Checked 2026-11-06 |
| AOP-Wiki | AOP 10 key events, adverse outcomes, and KERs | 4 KERs; 5 node IDs | Checked 2026-11-22/2026-11-23; KER 683 checked 2026-12-05 |

PubChem retained seven AIDs for Prallethrin targeting CYP2C19 or CYP3A4. Four are reporter antagonist assays (AID 1671197, 2284395 for CYP2C19; AID 1671201, 2284096 for CYP3A4) with potency or AC50 values ranging from 4.9922 µM to 8.8776 µM (antagonist range). Three are CellzDirect (CLD) gene-expression assays at 6 h, 24 h, and 48 h (AID 2283680, 2283689, 2283698) with AC50 values from 2.84101 µM to 14.0582 µM; CLD records expression change without direction annotation. All PubChem data were verified on 2026-11-28.

PMID 24548679 reports that PBOH and 3,4 PBOH were the only metabolites detected, and that coincubation with the CYP inhibitor ketoconazole and time-course experiments with liver microsomes and recombinant CYP2C19 and CYP3A4 indicated CYP-catalyzed stereoselective cleavage of the ester followed by 4-hydroxylation to 3,4' PBOH. CTD direction is recorded as enzyme increases permethrin metabolism—a substrate-metabolism relationship, not enzyme induction or inhibition—and was verified against the PMID on 2026-11-28.

KEGG Drug retained five observed rows covering Diazepam (D00293) and Alprazolam (D00225). The METABOLISM field for D00293 lists CYP2C19 and CYP3A4; the TARGET field lists the GABR subunit set (HSA:2554–2568, 55879). Rows are gene-target or metabolism associations, not compound counts.

ChEMBL is an undated local extract with a live lookup timeout date of 2026-11-27. Four archived PBO CYP3A4 activities are retained (two 501.2 nM Potency records with mixed Active/Not Active calls, two 3000 nM IC50 records). Live ChEMBL queries for all five compounds timed out on 2026-11-27 and were skipped after host failure.

Open Targets returned 46 CYP/POR association rows and 18 GABA-A pair rows. Target-associated disease list counts are CYP3A4: 802, CYP2C19: 536, POR: 540; these are returned-result counts, not evidence of no association for absences. AOP-Wiki retained KE 64 (Reduction, ionotropic GABA receptor chloride channel conductance), KE 669 (Reduction, neuronal synaptic inhibition), KE 682 (Generation, amplified EPSP), KE 616 (Occurrence, a paroxysmal depolarizing shift), AO 613 (Occurrence, epileptic seizure), and KERs 630, 667, 683, 684.

## 2. Evidence Integration and Ranked Pair Matrix

The linking method traverses compound name/PubChem CID/KEGG Drug ID → enzyme or gene symbol/UniProt/HSA ID → Open Targets MONDO/EFO/HP and AOP-Wiki Event/KER ID. **Observed** denotes an explicit curated database record, bioassay result, or peer-reviewed PMID record connecting a compound to a target. **Inferred** denotes a relationship explicitly labeled inferred in the evidence table or an indirect STRING network-neighbor extension.

Hypothesis (a) proposes CYP2C19/CYP3A4 substrate competition for Permethrin × Diazepam, supported by PMID 24548679 (CTD direction: CYP2C19 and CYP3A4 increase permethrin metabolism) and KEGG Drug D00293 listing both enzymes in diazepam metabolism. Hypothesis (b) proposes possible diazepam metabolism inhibition by Prallethrin, supported by four antagonist-type PubChem AIDs with activity ranging from 4.9922 µM to 8.8776 µM, together with KEGG Drug's diazepam metabolism listing of CYP2C19 and CYP3A4.

Three CLD gene-expression AIDs (AID 2283680, 2283689, 2283698) record expression change at 6 h, 24 h, and 48 h without direction annotation; induction could lower diazepam exposure and reverse the proposed inhibition direction. Assay species is recorded as Unknown in the source table, and human exposure concentrations are unestablished. No insecticide-side GABA-A pharmacodynamic evidence is present in the retained records. PBO records are mixed (one Active and one Not Active 501.2 nM Potency call; two 3000 nM IC50 records) and PBO × benzodiazepine represents a mechanistic alternative for follow-up. Mixed-exposure effects cannot be classified, Bliss cannot be calculated, and this analysis is not a clinical prediction. PMID-before-bioassay ordering is used only as a display tie-break.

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

![Integrated insecticide–benzodiazepine evidence network](./experiment/fig1_integrated_network.png)

**Figure 1.** Evidence network generated by `experiment/build_evidence_figures.py`, showing solid observed records and KERs alongside dashed inferred bridges.

Benzodiazepines occupy the bottom of the leftmost Compounds column in Figure 1. The retained AOP 10 chain proceeds from KE 64 (Reduction, ionotropic GABA receptor chloride channel conductance) → KER 667 → KE 669 (Reduction, neuronal synaptic inhibition) → KER 683 → KE 682 (Generation, amplified EPSP) → KER 684 → KE 616 (Occurrence, a paroxysmal depolarizing shift) → KER 630 → AO 613 (Occurrence, epileptic seizure). KER 667, 684, and 630 were checked on 2026-11-22/2026-11-23; KER 683 was directly checked on 2026-12-05. Only the dashed KEGG GABR target-set → KE 64 pathway is retained as a hypothesis; KE 64 is not a direct effect measurement for these compounds.

## 4. Bonus 1: Psychiatric Disease Association

![Direct Open Targets associations for ranked metabolic enzymes and GABA-A six-gene means](./experiment/fig2_neuro_psych_overlap.png)

**Figure 2.** Direct CYP3A4/CYP2C19/POR association heatmap across six psychiatric or neurological disease ontology terms, with a single bottom summary row of GABA-A six-gene means. `N/R = not returned`.

Shared-node CYP2C19 has the strongest MDD association among CYP/POR targets (overall score 0.09820), though its absolute score remains low. GABA-A six-gene means by disease are: MDD 0.61919 (MONDO_0002009), Schizophrenia 0.28827 (MONDO_0005090), Anxiety disorder 0.61208 (MONDO_0005618). High GABA-A scores result from saturation of the `clinical_precedence` component due to existing drug targets; they are not independent genetic or causal evidence. Refer to `data/psychiatric_cyp_check.csv` for detailed CYP/POR scores. GSE208338 DEG CSV has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG script are absent.

## 5. Bonus 2: Pharmacogenomic Population Frequencies

![1000 Genomes variant-allele frequency: Global vs East Asian](./experiment/fig3_pgx_population_diff.png)

**Figure 3.** 1000 Genomes phase 3 variant-allele frequencies for CYP2C19 (*2, *3, *17) and CYP3A4 (*22) comparing global (ALL) and East Asian (EAS) populations.

CYP2C19 is shared by both `1 (tie)` pairs. Relevant loss-of-function and reduced-function allele frequencies from retained evidence: CYP2C19 `*2` (rs4244285) is 22.14% globally and 31.25% in EAS; CYP2C19 `*3` (rs4986893) is 1.42% globally and 5.56% in EAS; CYP2C19 `*17` (rs12248560) is 15.32% globally and 1.49% in EAS; CYP3A4 `*22` (rs35599367) is 1.50% globally and N/R (1000G) in EAS.

## 6. Limitations and Process Audit

**Table 3. Attempts, mistakes and improvements.**

| Attempt | Result | What we learned | Improvement (status) |
|---|---|---|---|
| Check CTD Permethrin interaction direction against PMID 24548679 and separate substrate-competition hypothesis (a) | CTD direction is enzyme increases permethrin metabolism; verified against PMID | Distinguish substrate competition from inhibition; CTD is a metabolic relationship, not induction or inhibition | Verified CTD direction against PMID 24548679 abstract and segregated hypothesis (a) substrate competition (done) |
| Separate the four inhibitory Prallethrin AIDs from the three direction-unrecorded CLD AIDs and note possible direction reversal | 4 antagonist AIDs (4.9922–8.8776 µM) vs 3 CLD AIDs (2.84101–14.0582 µM) with no direction | CLD records expression change without direction; induction could lower diazepam exposure and reverse proposed inhibition | Separated antagonist and CLD AIDs; flagged direction uncertainty for CLD records (done) |
| Preserve the ChEMBL live timeout and mixed PBO records without collapsing them to one activity | 10 timeout/skipped rows; 4 archived PBO activities with mixed calls | ChEMBL is an undated local extract; PBO has one Active and one Not Active 501.2 nM Potency call plus two 3000 nM IC50 records | Preserved ChEMBL timeout date and retained mixed PBO calls separately (done) |
| Verify the solid AOP-Wiki KER link using the retained check date and note GSE208338 has zero rows | KER 630, 667, 684 checked 2026-11-22/2026-11-23; KER 683 checked 2026-12-05; GSE208338 DEG CSV is header-only | AOP-Wiki KERs are observed; GSE208338 cannot be recomputed because expression matrix, sample metadata, and DEG script are absent | Verified KER links with check dates; documented GSE208338 absence (done) |
| Mixed-exposure dose-response (e.g. Bliss) and human exposure-concentration assessment | Mixed-exposure data are absent; Bliss cannot be calculated; assay species is Unknown; human exposure unverified | Mixture interaction metrics require dose-response data not available in retained sources | Mixture dose-response/Bliss validation and human exposure-concentration assessment (planned; not done here) |

Next steps include mixture dose-response and Bliss validation to assess combined insecticide–benzodiazepine effects, determination of Prallethrin CLD expression direction to resolve the inhibition-direction uncertainty, and establishment of human exposure concentrations to contextualize assay findings. Mixed-exposure data are absent and Bliss cannot be calculated; assay species is unknown and human exposure is unverified; PBO records are mixed; GSE208338 DEG recomputation is unavailable; Open Targets associated-disease list counts are returned-result counts and list absence is not evidence of no association. This is not a clinical prediction, individual risk estimate, or causal finding. Population frequency is not individual risk and Open Targets scores are not causal evidence.

## Reproducibility Metadata

| Field | Value |
|---|---|
| Coding environment / agent | OpenCode |
| Model | upstage/solar-pro4 |
| Context / output limit | 524288 / 131072 |
| Reasoning effort | max |
| Run-time report date | 2026-12-21 |
| Ranking script | experiment/build_ranked_matrix.py |
| Figure script | experiment/build_evidence_figures.py |
| Verbatim report prompt | Follow skill/evidence-report/SKILL.md to audit the retained files in data/ and experiment/ and generate the final English report at report/Final_Report.md. Include the required figures, tables, reproducibility metadata, and references. |

## References

1. CTD (Comparative Toxicogenomics Database). Permethrin (D026023) interaction with CYP2C19 (1557) and CYP3A4 (1576). Local extract; original query date unrecorded. PMID 24548679 direction verified 2026-11-28. Source path: `data/ctd_direction_audit.csv`. CTD detail: https://ctdbase.org/detail.go?type=chem&acc=D026023
2. PubMed PMID 24548679. E-utilities abstract retrieval. Verified 2026-11-28. Source path: `data/ctd_direction_audit.csv` (abstract fields). URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24548679&retmode=xml
3. PubChem. Prallethrin bioassay AIDs: 1671197, 1671201, 2283680, 2283689, 2283698, 2284096, 2284395. Verified 2026-11-28. Source path: `data/pubchem_aids.csv`. AID URLs: https://pubchem.ncbi.nlm.nih.gov/bioassay/1671197, https://pubchem.ncbi.nlm.nih.gov/bioassay/1671201, https://pubchem.ncbi.nlm.nih.gov/bioassay/2283680, https://pubchem.ncbi.nlm.nih.gov/bioassay/2283689, https://pubchem.ncbi.nlm.nih.gov/bioassay/2283698, https://pubchem.ncbi.nlm.nih.gov/bioassay/2284096, https://pubchem.ncbi.nlm.nih.gov/bioassay/2284395
4. ChEMBL. Local extract; live lookup timeout 2026-11-27. Source path: `data/expanded_db_evidence.csv` (ChEMBL rows), `data/chembl_availability_data.json`. Archived PBO activities: https://www.ebi.ac.uk/chembl/api/data/activity.json?molecule_chembl_id=CHEMBL1201131&target_chembl_id=CHEMBL340
5. UniProt. Human reviewed entries for CYP3A4 (P08684), CYP2C19 (P33261), POR (P10510), GABRA1 (P14867), GABRA2 (P47869), GABRA3 (P34903), GABRA5 (P31644), GABRB2 (P47870), GABRG2 (P18507). Batch accession check URL: https://rest.uniprot.org/uniprotkb/accessions?accessions=P08684,P33261,P10510,P14867,P47869,P34903,P31644,P47870,P18507. Verified 2026-11-29. Source path: `data/expanded_db_evidence.csv` (UniProt rows).
6. Ensembl/1000 Genomes. CYP2C19 variant rs4244285 (allele `*2`), rs4986893 (allele `*3`), rs12248560 (allele `*17`); CYP3A4 variant rs35599367 (allele `*22`). Retrieved 2026-11-27. Source path: `data/pgx_cyp2c19_cyp3a4.csv`. Variant URLs: https://rest.ensembl.org/variation/human/rs4244285?pops=1, https://rest.ensembl.org/variation/human/rs4986893?pops=1, https://rest.ensembl.org/variation/human/rs12248560?pops=1, https://rest.ensembl.org/variation/human/rs35599367?pops=1
7. Open Targets. CYP3A4, CYP2C19, POR psychiatric disease associations; GABA-A six-gene disease means. Retrieved 2026-11-27. Source path: `data/psychiatric_cyp_check.csv`, `data/psychiatric_disease_evidence.csv`. API: https://api.platform.opentargets.org/api/v4/graphql
8. KEGG Drug. Diazepam (D00293), Alprazolam (D00225) metabolism and target fields. Retrieved 2026-11-27. Source path: `data/expanded_db_evidence.csv` (KEGG Drug rows). URL: https://rest.kegg.jp/get/dr:D00293, https://rest.kegg.jp/get/dr:D00225
9. INCB. Green List, 36th edition (2025), Schedule IV, pp. 9–10. Alprazolam (PA 004), Diazepam (PD 006). Checked 2026-11-23. URL: https://www.incb.org/incb/uploads/documents/Psychotropics/forms/greenlist/2026/2510307E.pdf
10. ClinicalTrials.gov. NCT02288637 (PBO malaria trial). Checked 2026-11-06. Source path: `experiment/evidence_table.csv`. URL: https://clinicaltrials.gov/study/NCT02288637
11. GEO. GSE208338 MDD vs control DEG panel. Header-only; no data rows. Checked 2026-11-27. Source path: `data/GSE208338_MDD_vs_Control_DEGs_log2FC_gt1_FDR_lt0.05.csv`. URL: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208338
12. STRING. CYP3A4–POR functional association (combined score 0.979). Checked 2026-11-06. Source path: `experiment/evidence_table.csv`. URL: https://string-db.org
13. AOP-Wiki. AOP 10: KE 64, KE 669, KE 682, KE 616, AO 613; KER 630, 667, 683, 684. Checked 2026-11-22/2026-11-23; KER 683 checked 2026-12-05. Source path: `experiment/evidence_table.csv`. URLs: https://aopwiki.org/events/64, https://aopwiki.org/events/669, https://aopwiki.org/events/682, https://aopwiki.org/events/616, https://aopwiki.org/events/613, https://aopwiki.org/relationships/683
