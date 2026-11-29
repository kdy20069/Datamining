# Evidence-Bounded Integrated Audit of a Candidate Insecticide–Benzodiazepine Combination

**Run date:** 2026-11-29

Among the six insecticide–benzodiazepine pairs, Permethrin × Diazepam and Prallethrin × Diazepam share the top rank with two observed shared nodes, supported respectively by PMID and bioassay evidence, and mixed-exposure effects cannot be classified.

## 1. Study Scope and Databases

Five pyrethroid or synergistic compounds were retained for a focused metabolic-interaction audit against two benzodiazepines: Permethrin, Prallethrin, piperonyl butoxide (PBO), Alprazolam, and Diazepam. Selection was bounded by cytochrome P450 and POR interaction availability in PubChem bioassays, the Comparative Toxicogenomics Database (CTD), ChEMBL, KEGG Drug, Open Targets, UniProt, Ensembl/1000 Genomes, and AOP-Wiki, rather than by a full structure-activity screen. Diazepam and Alprazolam were retained as the benzodiazepine comparator set; Permethrin and Prallethrin as Type I pyrethroids with CYP metabolism relevance; PBO as a synergist with CYP3A4 archived activity in ChEMBL.

**Table 1. Retained databases and sources**

| Database / Source | Evidence Scope | Retained Records | Date |
|---|---|---|---|
| PubChem BioAssay (AIDs) | Seven AIDs for Prallethrin against CYP2C19 and CYP3A4; four antagonist-type AIDs with Potency/AC50 values in the 4.9922–8.8776 µM range; three CLD gene-expression AIDs with AC50 values in the 2.84101–14.0582 µM range, recording expression change with direction unrecorded | 7 AIDs; 4 antagonist; 3 CLD | 2026-11-28 |
| CTD (local extract) | Two Permethrin interaction rows: CYP2C19 and CYP3A4 each annotated as enzyme increasing permethrin metabolism (substrate/metabolic clearance, not induction or inhibition); PMID 24548679 | 2 rows | 2026-11-28 |
| ChEMBL (local extract) | Undated local extract; live lookup timed out 2026-11-27. PBO retained archived activities against CYP3A4: two 501.2 nM Potency records (one Active, one Not Active) and two 3000 nM IC50 records | Local extract; 4 PBO archived activities | 2026-11-27 |
| UniProt | Nine reviewed human accessions for CYP3A4, CYP2C19, POR, GABRA1, GABRA2, GABRA3, GABRA5, GABRB2, GABRG2 | 9 accessions | 2026-11-29 |
| KEGG Drug | Diazepam D00293 METABOLISM lists CYP2C19 [HSA:1557] and CYP3A4 [HSA:1576]; TARGET lists GABR set; Alprazolam D00225 METABOLISM lists CYP3A [HSA:1576 1577 1551] | 3 compound records | 2026-11-27 |
| Open Targets | 18 GABA-A association scores across GABRA1, GABRA2, GABRA3, GABRA5, GABRB2, GABRG2 for MONDO_0002009 (MDD), MONDO_0005090 (Schizophrenia), MONDO_0005618 (Anxiety disorder); 46 CYP/POR returned rows | 18 GABA-A + 46 CYP/POR | 2026-11-27 |
| Ensembl / 1000 Genomes | CYP2C19 *2, *3, *17 and CYP3A4 *22 population frequencies | 8 allele-population records | 2026-11-27 |
| AOP-Wiki AOP 10 | KE 64, KE 616, KE 669, KE 682, AO 613; KER 630, KER 667, KER 684 | 8 identifiers; 3 KERs | checked 2026-11-22/2026-11-23 |

PMID 24548679 was retrieved through E-utilities and verified on 2026-11-28; the CTD query date is unrecorded locally, with only the PMID direction verification date preserved. Coincubation with the CYP inhibitor ketoconazole and time course experiments with liver microsomes and recombinant CYP2C19 and CYP3A4 indicated CYP-catalyzed stereoselective cleavage of the ester followed by 4-hydroxylation to 3,4' PBOH (Reference 2).

## 2. Evidence Integration and Ranked Pair Matrix

`Observed` denotes a directly recorded compound–target association within the retained data: CTD interaction rows, PubChem AID activity endpoints, KEGG Drug metabolism/target fields, or archived ChEMBL PBO activities. `Inferred` denotes an indirect cross-dataset or network-neighbor association, including STRING CYP3A4–POR functional association and analyst-proposed shared-node hypotheses, none of which establishes a direct compound–target observation.

**Hypothesis (a):** CYP2C19/CYP3A4 substrate competition for Permethrin × Diazepam. CTD reports that CYP3A4 and CYP2C19 increase permethrin metabolism (PMID 24548679), and KEGG Drug D00293 lists both CYP2C19 and CYP3A4 in diazepam metabolism; the two enzymes therefore participate in both the insecticide clearance and the benzodiazepine metabolic pathway. This hypothesis is supported by PMID 24548679 and by KEGG Drug's diazepam metabolism listing.

**Hypothesis (b):** Possible diazepam metabolism inhibition by Prallethrin, supported by the four antagonist-type AIDs within the scope of the retained PubChem data and activity in the 4.9922–8.8776 µM range, plus KEGG Drug's diazepam metabolism listing of CYP2C19 and CYP3A4. Three CLD gene-expression AIDs (AIDs 2283680, 2283689, 2283698) record direction-unannotated expression change in CYP3A4 across 6 h, 24 h, and 48 h; if that change reflects induction, diazepam exposure could fall and reverse the proposed inhibition direction.

Assay species is `Unknown`, and human exposure concentrations for these pairs are unestablished; the absence of insecticide-side GABA-A pharmacodynamic evidence is retained. PBO records are mixed, including one Active and one Not Active Potency call and two IC50 records, so they are not collapsed into a single active claim. PBO × benzodiazepine is a mechanistic alternative for follow-up. PMID-before-bioassay ordering is a display tie-break only.

**Table 2. Ranked insecticide–benzodiazepine pair matrix**

| Rank | Insecticide | Benzodiazepine | Observed (n) | Inferred (n) | PMID-supported | Bioassay-supported |
|---|---|---|---|---|---|---|
| 1 (tie) | Permethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | CYP2C19; CYP3A4 | — |
| 1 (tie) | Prallethrin | Diazepam | CYP2C19; CYP3A4 (2) | POR (1) | — | CYP2C19; CYP3A4 |
| 3 (tie) | Permethrin | Alprazolam | CYP3A4 (1) | POR (1) | CYP3A4 | — |
| 3 (tie) | PBO | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |
| 3 (tie) | PBO | Diazepam | CYP3A4 (1) | CYP2C19; POR (2) | — | CYP3A4 |
| 3 (tie) | Prallethrin | Alprazolam | CYP3A4 (1) | POR (1) | — | CYP3A4 |

![Evidence network](../experiment/fig1_integrated_network.png)

**Figure 1.** Evidence network for the six insecticide–benzodiazepine pairs, generated by `experiment/build_evidence_figures.py`. Solid edges denote observed records and observed AOP-Wiki KERs; dashed edges denote inferences, including the KEGG GABR target-set → KE 64 pathway hypothesis. The supplied KER continuity KE 669 → KE 682 is absent from the recorded evidence; the retained KER chain is KE 64 → KE 669 (KER 667), KE 682 → KE 616 (KER 684), and KE 616 → AO 613 (KER 630).

## 3. Integrated Mechanism and AOP Context

Figure 1 connects the shared CYP2C19/CYP3A4 nodes to the AOP 10 GABAergic seizure chain through the retained KERs and the single dashed KEGG GABR target-set → KE 64 pathway hypothesis. KE 64 (Reduction, ionotropic GABA receptor chloride channel conductance) is linked to KE 669 (Reduction, neuronal synaptic inhibition) by KER 667 (Evidence: High). KE 682 (Generation, amplified excitatory postsynaptic potential) is linked to KE 616 (Occurrence, a paroxysmal depolarizing shift) by KER 684 (Evidence: Moderate), and KE 616 leads to AO 613 (Occurrence, epileptic seizure) by KER 630 (Evidence: High). The absence of insecticide-side GABA-A pharmacodynamic evidence means the dashed KEGG GABR → KE 64 link remains a hypothesis rather than an observed record.

## 4. Bonus 1: Psychiatric Disease Association

![Neuro-psychiatric overlap](../experiment/fig2_neuro_psych_overlap.png)

**Figure 2.** Direct CYP3A4/CYP2C19/POR association heatmap (top) and single bottom summary row of GABA-A six-gene means across MDD, Schizophrenia, and Anxiety disorder, generated by `experiment/build_evidence_figures.py`. `N/R = not returned`. GABA-A six-gene means and disease ontology IDs are included in the figure.

Shared-node CYP2C19 has the strongest MDD association among CYP/POR, while its absolute score is low. GABA-A six-gene means from Open Targets are MDD 0.61919, Schizophrenia 0.28827, and Anxiety disorder 0.61208. High GABA-A scores reflect near-saturated `clinical_precedence`. Readers seeking detailed CYP/POR scores should consult the source CSV.

GSE208338 DEG recomputation is unavailable: the DEG CSV has no data rows and cannot be recomputed because the expression matrix, sample metadata, and DEG script are absent.

## 5. Bonus 2: Pharmacogenomic Population Frequencies

![PGx population difference](../experiment/fig3_pgx_population_diff.png)

**Figure 3.** Population frequency comparison for CYP2C19 and CYP3A4 star alleles across 1000 Genomes ALL and EAS populations.

CYP2C19 is shared by both `1 (tie)` pairs. `CYP2C19*2` (rs4244285) is 22.14% in ALL and 31.25% in EAS; `CYP2C19*3` (rs4986893) is 1.42% in ALL and 5.56% in EAS. Both are loss-of-function/reduced-function alleles more frequent in EAS than ALL. `CYP2C19*17` (rs12248560) is 15.32% in ALL and 1.49% in EAS. `CYP3A4*22` (rs35599367) is 1.50% in ALL and `N/R (1000G)` in EAS.

## 6. Limitations and Process Audit

Mixed-exposure data are absent, so Bliss independence cannot be calculated. Assay species is unknown and human exposure is unverified. PBO records are mixed (one Active, one Not Active Potency call, two IC50 records). GSE208338 DEG recomputation is unavailable. Open Targets associated-disease list counts are returned-result counts (CYP3A4 802, CYP2C19 536, POR 540); list absence is not evidence of no association. This is not a clinical prediction, individual risk estimate, or causal finding. Population frequency is not individual risk, and Open Targets scores are not causal evidence.

## Reproducibility Metadata

| Field | Value |
|---|---|
| Coding environment / agent | OpenCode |
| Model | Solar Pro4 |
| Run-time report date | 2026-11-29 |
| Ranking script | experiment/build_ranked_matrix.py |
| Figure script | experiment/build_evidence_figures.py |
| Report prompt | Follow skill/evidence-report/SKILL.md to audit the retained files in data/ and experiment/ and generate the final English report at report/Final_Report.md |

## References

1. CTD (Comparative Toxicogenomics Database). Permethrin (D026023) interaction detail and gene detail for CYP2C19 (1557) and CYP3A4 (1576). Query date unrecorded locally; PMID direction verified 2026-11-28. https://ctdbase.org/detail.go?type=chem&acc=D026023 ; https://ctdbase.org/detail.go?type=gene&acc=1557 ; https://ctdbase.org/detail.go?type=gene&acc=1576 (source: data/ctd_direction_audit.csv, experiment/evidence_table.csv).
2. PubMed E-utilities abstract retrieval for PMID 24548679. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24548679&retmode=xml (source: data/ctd_direction_audit.csv; verified 2026-11-28).
3. PubChem BioAssay AIDs 1671197, 1671201, 2283680, 2283689, 2283698, 2284096, 2284395. AID summary and CID-specific concise outcome verified 2026-11-28. https://pubchem.ncbi.nlm.nih.gov/bioassay/1671197 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/1671201 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283680 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283689 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2283698 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2284096 ; https://pubchem.ncbi.nlm.nih.gov/bioassay/2284395 (source: data/pubchem_aids.csv).
4. ChEMBL local extract (undated); live lookup timed out 2026-11-27. PBO archived activities against CYP3A4 retained from local activity artifact. https://www.ebi.ac.uk/chembl/api/data/activity.json?molecule_chembl_id=CHEMBL1201131&target_chembl_id=CHEMBL340 (source: data/expanded_db_evidence.csv).
5. UniProt REST batch check, accessions P08684, P33261, P10510, P14867, P47869, P34903, P31644, P47869, P18507. https://rest.uniprot.org/uniprotkb/accessions?accessions=P08684,P33261,P10510,P14867,P47869,P34903,P31644,P47870,P18507 (source: experiment/report_facts.json; checked 2026-11-29).
6. Ensembl Variation / 1000 Genomes phase 3. rs4244285 (CYP2C19 *2): https://rest.ensembl.org/variation/human/rs4244285?pops=1 ; rs4986893 (CYP2C19 *3): https://rest.ensembl.org/variation/human/rs4986893?pops=1 ; rs12248560 (CYP2C19 *17): https://rest.ensembl.org/variation/human/rs12248560?pops=1 ; rs35599367 (CYP3A4 *22): https://rest.ensembl.org/variation/human/rs35599367?pops=1 (source: data/pgx_cyp2c19_cyp3a4.csv; retrieved 2026-11-27).
7. Open Targets Platform GraphQL API v4. Disease-associated target scores for MONDO_0002009 (MDD), MONDO_0005090 (Schizophrenia), MONDO_0005618 (Anxiety disorder); CYP/POR associated disease counts. https://api.platform.opentargets.org/api/v4/graphql (source: data/psychiatric_disease_evidence.csv, data/psychiatric_cyp_check.csv; retrieved 2026-11-27).
8. KEGG Drug. Diazepam D00293 (https://rest.kegg.jp/get/dr:D00293) and Alprazolam D00225 (https://rest.kegg.jp/get/dr:D00225); METABOLISM and TARGET fields. Retrieved 2026-11-27 (source: data/expanded_db_evidence.csv).
9. INCB Green List, 36th edition (2025), Schedule IV. Alprazolam PA 004 and Diazepam PD 006. https://www.incb.org/incb/uploads/documents/Psychotropics/forms/greenlist/2026/2510307E.pdf (checked 2026-11-23; source: experiment/evidence_table.csv).
10. ClinicalTrials.gov. NCT02288637, PBO intervention. https://clinicaltrials.gov/study/NCT02288637 (checked 2026-11-06; source: experiment/evidence_table.csv).
11. GEO (Gene Expression Omnibus). GSE208338. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE208338 (retrieved 2026-11-27; source: data/GSE208338_MDD_vs_Control_DEGs_log2FC_gt1_FDR_lt0.05.csv; DEG recomputation not possible, inputs absent).
12. STRING v12.5. CYP3A4 (9606.ENSP00000498939) – POR (9606.ENSP00000419970) functional association. https://string-db.org (checked 2026-11-06; source: experiment/evidence_table.csv).
13. AOP-Wiki AOP 10. KE 64 (https://aopwiki.org/events/64), KE 616 (https://aopwiki.org/events/616), KE 669 (https://aopwiki.org/events/669), KE 682 (https://aopwiki.org/events/682), AO 613 (https://aopwiki.org/events/613); KER 630, KER 667, KER 684. Checked 2026-11-22/2026-11-23 (source: experiment/evidence_table.csv, experiment/report_facts.json).
