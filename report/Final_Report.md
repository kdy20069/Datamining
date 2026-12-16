# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination

**Run date:** 2026-12-17

Among the six insecticide–benzodiazepine pairs screened, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes each, supported respectively by PMID 24548679 (CTD direction-verified) and PubChem bioassay evidence. Mixed-exposure effects between these compounds cannot be classified from the retained evidence.

## 1. Study Scope and Databases

The five compounds are three insecticide/synergist compounds (Permethrin, Prallethrin, and piperonyl butoxide [PBO]) and two benzodiazepines (Alprazolam and Diazepam). Table 1 lists all 13 databases or sources used in this audit with their evidence scope, retained record counts, and source dates.

**Table 1. Databases / sources and retained records.**

| Database / Source | Evidence Scope | Retained Records | Date |
|---|---|---|---|
| CTD | Chemical–gene interactions (Permethrin CYP2C19, CYP3A4) | 2 rows (direction-audited) | Query unrecorded; PMID verified 2026-11-28 |
| PubMed | PMID 24548679 (permethrin biotransformation) | 1 PMID | 2026-11-28 (efetch retrieval) |
| PubChem | Seven Prallethrin bioassay AIDs (CYP2C19, CYP3A4) | 7 AIDs | Verified 2026-11-28 |
| ChEMBL | Local activity extracts for all five compounds × CYP3A4/CYP2C19 | Undated local extract; live lookup timed out 2026-11-27 | 2026-11-27 |
| UniProt | Nine reviewed human target accessions (CYP3A4 P08684, CYP2C19 P33261, POR P10510, GABRA1 P14867, GABRA2 P47869, GABRA3 P34903, GABRA5 P31644, GABRB2 P47870, GABRG2 P18507) | 9 accessions | 2026-11-29 |
| Ensembl / 1000 Genomes | Variant allele frequencies for CYP2C19 and CYP3A4 star alleles | 8 rows | 2026-11-27 |
| Open Targets | 18 GABA-A gene–disease pairs across MDD, Schizophrenia, Anxiety disorder; 46 CYP/POR direct-target rows | 18 GABA-A pairs + 46 CYP/POR rows | 2026-11-27 |
| KEGG Drug | Diazepam D00293 and Alprazolam D00225 TARGET and METABOLISM fields | 5 retained observed rows (associations, not compounds) | 2026-11-27 |
| INCB | Green List 36th edition (2025), Schedule IV psychotropic control | 2 controlled entries (Alprazolam PA 004, Diazepam PD 006) | Checked 2026-11-23 |
| ClinicalTrials.gov | PBO-registered intervention trials | 1 worked example (NCT02288637) | Checked 2026-11-06 |
| GEO | GSE208338 MDD vs control postmortem DLPFC expression | 0 data rows (header only) | Checked 2026-11-23 |
| STRING | CYP3A4–POR functional association | 1 interaction record | Checked 2026-11-06 |
| AOP-Wiki | AOP 10 key events, AO, and KERs | 5 node IDs + 4 KER IDs | Checked 2026-11-22/2026-11-23/2026-12-05 |

PubChem retained seven AIDs for Prallethrin: 1671197 and 2284395 (CYP2C19, reporter antagonist, potency and AC50 endpoints, 4.99 and 5.29 µM, Active) and 1671201, 2284096 (CYP3A4, reporter antagonist, 8.88 and 7.60 µM, Active) and 2283680, 2283689, 2283698 (CYP3A4, CLD gene-expression AC50 at 6 h, 24 h, and 48 h; 2.84, 4.64, and 14.06 µM, Active). The four antagonist-type AIDs span 4.99–8.88 µM; the three CLD gene-expression AIDs span 2.84–14.06 µM and record an expression change with direction unrecorded. All seven AIDs were verified on 2026-11-28 through PubChem PUG-REST assay summary and concise-result endpoints for CID 9839306; assay species is recorded as Unknown.

The CTD direction audit of PMID 24548679 (Reference 2) confirmed that CYP2C19 and CYP3A4 increase permethrin metabolism, meaning a metabolic enzyme/substrate relationship, not enzyme induction or inhibition. The study reported CYP-catalyzed stereoselective permethrin cleavage followed by 4-hydroxylation to 3,4' PBOH (Reference 2).

## 2. Evidence Integration and Ranked Pair Matrix

**Linking method.** Compound name / PubChem CID / KEGG Drug ID → enzyme or gene symbol / UniProt accession / HSA ID → Open Targets MONDO / EFO / HP disease ID and AOP-Wiki Event / KER ID. `Observed` denotes a direct record in a source database or evidence table; `Inferred` denotes a cross-dataset association (e.g., STRING network neighbor or analyst hypothesis) that does not constitute a direct compound–target observation.

**Hypothesis (a) — CYP2C19/CYP3A4 substrate competition (Permethrin × Diazepam, rank 1 [tie]).** The proposed mechanism is CYP2C19/CYP3A4 substrate competition: Permethrin is a substrate of both CYP2C19 and CYP3A4 (CTD direction audit, PMID 24548679, Reference 2), and both enzymes are listed in the KEGG Drug METABOLISM field for Diazepam D00293. Shared observed nodes are CYP2C19 and CYP3A4, supported by PMID 24548679. The inferred shared node POR arises from the STRING CYP3A4–POR functional association (combined score 0.979) and is not a direct Permethrin or Diazepam–POR observation. This pair is PubMed-supported only; no bioassay-supported node applies.

**Hypothesis (b) — possible diazepam metabolism inhibition by Prallethrin (Prallethrin × Diazepam, rank 1 [tie]).** The proposed mechanism is diazepam metabolism inhibition based on the four antagonist-type PubChem AIDs within the scope of the retained evidence, which record CYP3A4 and CYP2C19 antagonist activity in the 4.99–8.88 µM range, plus KEGG Drug's listing of both CYP2C19 and CYP3A4 in the Diazepam D00293 METABOLISM field. The three CLD gene-expression AIDs (AIDs 2283680, 2283689, 2283698) record CYP3A4 expression change with direction unannotated rather than inhibition; if induction rather than inhibition occurred, diazepam exposure would decrease and the proposed interaction direction would reverse. Assay species is recorded as Unknown and human exposure concentrations are unestablished; no insecticide-side GABA-A pharmacodynamic evidence is present in the retained data. PBO mixed ChEMBL records (501.2 nM Potency, one Active and one Not Active call; two 3000 nM IC50 records) are preserved without collapsing to a single activity, and PBO × benzodiazepine is identified as a mechanistic alternative for follow-up. PMID-before-bioassay ordering is applied only as a display tie-break.

**Table 2. Ranked insecticide–benzodiazepine pair matrix (all six rows).**

| Rank | Insecticide | Benzodiazepine | Observed (n) | Inferred (n) | PMID-supported | Bioassay-supported |
|---|---|---|---|---|---|---|
| 1 (tie) | Permethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | CYP2C19; CYP3A4 | — |
| 1 (tie) | Prallethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | — | CYP2C19; CYP3A4 |
| 3 (tie) | Permethrin | Alprazolam | CYP3A4 (1) | POR (1) | CYP3A4 | — |
| 3 (tie) | PBO | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |
| 3 (tie) | PBO | Diazepam | CYP3A4 (1) | CYP2C19; POR (2) | — | CYP3A4 |
| 3 (tie) | Prallethrin | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |

## 3. Integrated Mechanism and AOP Context

**Figure 1.** Integrated insecticide–benzodiazepine evidence network, generated by `experiment/build_evidence_figures.py`. Solid lines denote observed records or KERs; dashed lines denote inferred or unverified bridges.

![Figure 1: Integrated insecticide–benzodiazepine evidence network](../experiment/fig1_integrated_network.png)

Benzodiazepines appear at the bottom of the leftmost `Compounds` column in Figure 1. The verified solid chain is KE 64 → KE 669 (KER 667) → KE 682 (KER 683) → KE 616 (KER 684) → AO 613 (KER 630), confirmed on 2026-12-05 through direct AOP-Wiki checks. KER 683 (KE 669 → KE 682) was directly verified on 2026-12-05 as an observed High-evidence relationship; this closes the chain between the synaptic-inhibition reduction and the amplified EPSP step. Only the dashed KEGG GABR target-set → KE 64 pathway hypothesis is retained as an unverified bridge; KE 64 (reduced ionotropic GABA receptor chloride channel conductance) is not a direct effect measurement for any of the five compounds in this audit.

## 4. Bonus 1: Psychiatric Disease Association

**Figure 2.** Direct Open Targets association heatmap for CYP3A4, CYP2C19, and POR across six psychiatric/neuropsychiatric disease ontology terms (top), with a single bottom summary row of GABA-A six-gene means. N/R = not returned.

![Figure 2: Neuropsychiatric overlap heatmap and GABA-A summary row](../experiment/fig2_neuro_psych_overlap.png)

Shared-node CYP2C19 has the strongest MDD association among the CYP/POR group (0.09820), but its absolute score is low and is not independent genetic or causal evidence. Disease ontology IDs are included in Figure 2: MDD MONDO_0002009, Schizophrenia MONDO_0005090, Anxiety disorder MONDO_0005618, Epilepsy MONDO_0005027, Neurotoxicity EFO_0011057, and Focal impaired awareness seizure HP_0002384. The high GABA-A six-gene mean scores — MDD 0.61919, Schizophrenia 0.28827, Anxiety disorder 0.61208 — are driven by the near-saturated `clinical_precedence` component (~0.995–0.997) arising from existing drug targets, and are not independent genetic or causal evidence. Refer to `data/psychiatric_cyp_check.csv` for detailed CYP/POR individual scores. One GSE208338 limitation applies: the DEG CSV (`data/GSE208338_MDD_vs_Control_DEGs_log2FC_gt1_FDR_lt0.05.csv`) has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG analysis script are absent from the repository.

## 5. Bonus 2: Pharmacogenomic Population Frequencies

**Figure 3.** 1000 Genomes variant-allele frequency comparison (Global ALL vs East Asian EAS) for CYP2C19 and CYP3A4 star alleles.

![Figure 3: 1000 Genomes population frequency comparison](../experiment/fig3_pgx_population_diff.png)

CYP2C19 is the shared node across both `1 (tie)` pairs, making its pharmacogenomic variability relevant to both top-ranked hypotheses. `CYP2C19*2` and `CYP2C19*3` are loss-of-function/reduced-function alleles more frequent in EAS than in ALL. Population frequencies (rounded to two decimal places): `CYP2C19*2` ALL 22.14%, EAS 31.25%; `CYP2C19*3` ALL 1.42%, EAS 5.56%; `CYP2C19*17` ALL 15.32%, EAS 1.49%; `CYP3A4*22` ALL 1.50%; `CYP3A4*22` EAS is N/R (1000G) because the effect allele was not returned for that population.

## 6. Limitations and Process Audit

**Table 3. Attempts, mistakes and improvements.**

| Attempt | Result | What we learned | Improvement (status) |
|---|---|---|---|
| Direction-check CTD Permethrin interaction against PMID 24548679 and separate substrate-competition hypothesis (a) | CTD direction is CYP2C19 and CYP3A4 increase permethrin metabolism; not enzyme induction or inhibition | Permethrin × Diazepam substrate-competition framing is supported by both CTD direction and KEGG Drug diazepam metabolism listing | Direction audit completed and hypothesis (a) separated (done) |
| Separate four inhibitory Prallethrin AIDs from three direction-unrecorded CLD AIDs and note possible direction reversal | Four antagonist AIDs (4.99–8.88 µM) vs three CLD expression-change AIDs (2.84–14.06 µM, direction unrecorded) | CLD records do not establish inhibition; induction could lower diazepam exposure and reverse the proposed direction | Prallethrin inhibition hypothesis explicitly bounded; CLD direction reversal noted (done) |
| Preserve the ChEMBL live timeout (2026-11-27) and mixed PBO records without collapsing to one activity | All five compounds × two CYP targets timed out; PBO archived ChEMBL rows include one Not Active and two 3000 nM IC50 records | Mixed calls cannot be reduced to a single active claim; PBO × benzodiazepine is a mechanistic alternative | ChEMBL timeout preserved; PBO mixed records retained; PBO alternative flagged (done) |
| Verify AOP-Wiki KER 683 as a solid link on 2026-12-05 and note GSE208338 has zero rows and cannot be recomputed | KER 683 confirmed observed High evidence; GSE208338 DEG CSV header-only with no matrix or script | The AOP 10 solid chain is now complete; the DEG result is not reproducible from repository inputs | KER 683 verified and GSE208338 limitation documented (done) |
| Mixed-exposure dose-response (e.g., Bliss) and human exposure-concentration assessment | Not attempted | Mixed-exposure interaction classification requires dose–response data absent from the retained evidence | Mixture Bliss validation and human exposure-concentration assessment (planned; not done here) |

Mixed-exposure data are absent and Bliss independence cannot be calculated from the retained evidence. Assay species is recorded as Unknown and human exposure concentrations are unverified. PBO ChEMBL records are mixed (Active and Not Active calls, two IC50 records). GSE208338 DEG recomputation is unavailable because the expression matrix, sample metadata, and analysis script are not in the repository. Open Targets associated-disease list counts are returned-result counts (CYP3A4 802, CYP2C19 536, POR 540); list absence is not evidence of no association. This audit is not a clinical prediction, individual risk estimate, or causal finding. Population frequency is not individual risk, and Open Targets association scores are not causal evidence.

**Next steps.** Mixture dose–response validation using Bliss or similar independence models would be required to classify mixed-exposure effects; Prallethrin CLD expression direction (induction vs inhibition) should be resolved before interpreting the three CLD AIDs as supportive of hypothesis (b); and human exposure concentrations for the insecticides and benzodiazepines in the relevant scenarios should be established to contextualize the µM-range bioassay values.

## Reproducibility Metadata

| Field | Value |
|---|---|
| Coding environment / agent | OpenCode |
| Model | Solar Pro 4 (Upstage AI) |
| Context / output limit | 524288 / 131072 |
| Reasoning effort | max |
| Run-time report date | 2026-12-17 |
| Ranking script | experiment/build_ranked_matrix.py |
| Figure script | experiment/build_evidence_figures.py |
| Verbatim report prompt | Follow skill/evidence-report/SKILL.md to audit the retained files in data/ and experiment/ and generate the final English report at report/Final_Report.md. Include the required figures, tables, reproducibility metadata, and references. |

## References

1. Comparative Toxicogenomics Database (CTD). Chemical D026023 (Permethrin) interaction detail and gene pages for CYP2C19 (GeneID 1557) and CYP3A4 (GeneID 1576). https://ctdbase.org/detail.go?type=chem&acc=D026023 (chemical); https://ctdbase.org/detail.go?type=gene&acc=1557 (CYP2C19); https://ctdbase.org/detail.go?type=gene&acc=1576 (CYP3A4). Local extract; original query date unrecorded. PMID direction verified 2026-11-28.

2. PubMed PMID 24548679 — "Evaluation of the stereoselective biotransformation of permethrin in human liver microsomes: contributions of cytochrome P450 monooxygenases to the formation of estrogenic metabolites." E-utilities abstract retrieval: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24548679&retmode=xml. PMID page: https://pubmed.ncbi.nlm.nih.gov/24548679/. Verified 2026-11-28.

3. PubChem BioAssay. Seven Prallethrin AIDs: 1671197 (https://pubchem.ncbi.nlm.nih.gov/bioassay/1671197), 2284395 (https://pubchem.ncbi.nlm.nih.gov/bioassay/2284395), 1671201 (https://pubchem.ncbi.nlm.nih.gov/bioassay/1671201), 2284096 (https://pubchem.ncbi.nlm.nih.gov/bioassay/2284096), 2283680 (https://pubchem.ncbi.nlm.nih.gov/bioassay/2283680), 2283689 (https://pubchem.ncbi.nlm.nih.gov/bioassay/2283689), 2283698 (https://pubchem.ncbi.nlm.nih.gov/bioassay/2283698). PUG-REST assay summary endpoint per AID. All seven verified 2026-11-28; assay species Unknown.

4. ChEMBL. European Bioinformatics Institute. Compound activity API: https://www.ebi.ac.uk/chembl/api/data/activity.json. Local extract for CHEMBL1525 (Permethrin), CHEMBL1876311 (Prallethrin), CHEMBL1201131 (PBO), CHEMBL3095 (Alprazolam), CHEMBL521 (Diazepam) against CHEMBL340 (CYP3A4) and CHEMBL3622 (CYP2C19). Undated local extract; live lookup timed out 2026-11-27.

5. UniProt. REST batch accession check: https://rest.uniprot.org/uniprotkb/accessions?accessions=P08684,P33261,P10510,P14867,P47869,P34903,P31644,P47870,P18507. HTTP 200, 844,211 bytes, checked 2026-11-29. Individual entries: P08684 (CYP3A4), P33261 (CYP2C19), P10510 (POR), P14867 (GABRA1), P47869 (GABRA2), P34903 (GABRA3), P31644 (GABRA5), P47870 (GABRB2), P18507 (GABRG2).

6. Ensembl Variation / 1000 Genomes phase 3. Variant allele frequency API per rsID: rs4244285 (https://rest.ensembl.org/variation/human/rs4244285?pops=1), rs4986893 (https://rest.ensembl.org/variation/human/rs4986893?pops=1), rs12248560 (https://rest.ensembl.org/variation/human/rs12248560?pops=1), rs35599367 (https://rest.ensembl.org/variation/human/rs35599367?pops=1). Retrieves `CYP2C19*2`, `CYP2C19*3`, `CYP2C19*17`, and `CYP3A4*22` frequencies. Checked 2026-11-27.

7. Open Targets Platform. GraphQL API: https://api.platform.opentargets.org/api/v4/graphql. 18 GABA-A gene–disease pairs (GABRA1, GABRA2, GABRA3, GABRA5, GABRB2, GABRG2 × MDD MONDO_0002009, Schizophrenia MONDO_0005090, Anxiety disorder MONDO_0005618) and 46 CYP/POR direct-target rows (CYP3A4 ENSG00000160868, CYP2C19 ENSG00000165841, POR ENSG00000127948). Checked 2026-11-27.

8. KEGG Drug. Diazepam D00293 (https://rest.kegg.jp/get/dr:D00293) and Alprazolam D00225 (https://rest.kegg.jp/get/dr:D00225). TARGET and METABOLISM fields inspected. Checked 2026-11-27.

9. International Narcotics Control Board (INCB). Green List, 36th edition (2025), Schedule IV psychotropic substances. Alprazolam PA 004 (CAS 28981-97-7; CID 2118), Diazepam PD 006 (CAS 439-14-5; CID 3016). https://www.incb.org/incb/uploads/documents/Psychotropics/forms/greenlist/2026/2510307E.pdf. Checked 2026-11-23.

10. ClinicalTrials.gov. NCT02288637 — Randomized 2×2 factorial LLIN/IRS trial of piperonyl butoxide (PBO), n=3,840, Completed. https://clinicaltrials.gov/study/NCT02288637. Checked 2026-11-06.

11. Gene Expression Omnibus (GEO). GSE208338 — MDD vs control postmortem DLPFC expression (GPL5188; PMID 40253403). https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208338. Metadata checked 2026-11-23; DEG CSV has zero data rows and cannot be recomputed.

12. STRING v12.5. CYP3A4–POR functional association (combined score 0.979). https://string-db.org. Checked 2026-11-06.

13. AOP-Wiki. AOP 10 (GABAergic inhibition dysfunction). Key events: KE 64 — Reduction, ionotropic GABA receptor chloride channel conductance (https://aopwiki.org/events/64); KE 669 — Reduction, neuronal synaptic inhibition (https://aopwiki.org/events/669); KE 682 — Generation, amplified excitatory postsynaptic potential (EPSP) (https://aopwiki.org/events/682); KE 616 — Occurrence, a paroxysmal depolarizing shift (https://aopwiki.org/events/616); AO 613 — Occurrence, epileptic seizure (https://aopwiki.org/events/613). Key event relationships: KER 667 (KE 64 → KE 669; checked 2026-11-22/2026-11-23); KER 683 (KE 669 → KE 682; directly checked 2026-12-05, https://aopwiki.org/relationships/683); KER 684 (KE 682 → KE 616; checked 2026-11-22/2026-11-23); KER 630 (KE 616 → AO 613; checked 2026-11-22/2026-11-23). AOP page: https://aopwiki.org/aops/10.
