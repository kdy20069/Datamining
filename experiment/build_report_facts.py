#!/usr/bin/env python3
"""Aggregate report facts from retained project CSVs and one UniProt check."""
import csv
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).resolve().parents[1]

def rows(rel):
    with (ROOT / rel).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

pair = rows("experiment/pair_matrix_2x3.csv")
aids = rows("data/pubchem_aids.csv")
ctd = rows("data/ctd_direction_audit.csv")
expanded = rows("data/expanded_db_evidence.csv")
cyp = rows("data/psychiatric_cyp_check.csv")
disease = rows("data/psychiatric_disease_evidence.csv")
pgx = rows("data/pgx_cyp2c19_cyp3a4.csv")
evid = rows("experiment/evidence_table.csv")

aid_ids = sorted({r["AID"] for r in aids if r.get("AID")}, key=lambda x: int(x))
antagonist = [r for r in aids if "antagonist" in (r.get("AssayRole", "") + " " + r.get("Note", "")).lower()]
cld = [r for r in aids if "cld" in (r.get("AssayRole", "") + " " + r.get("Endpoint", "") + " " + r.get("Note", "") + " " + r.get("verified_assay_name", "")).lower()]
ant_values = [num(r.get("Value_uM")) for r in antagonist]; ant_values = [x for x in ant_values if x is not None]
cld_values = [num(r.get("Value_uM")) for r in cld]; cld_values = [x for x in cld_values if x is not None]
pmid = next((r for r in ctd if r.get("PMID") == "24548679"), {})
ot_gaba = [r for r in disease if r.get("source_db") == "Open Targets GraphQL" and r.get("gene_symbol", "").startswith("GAB")]
gaba_means = {}
for disease_id in sorted({m.group(1) for r in ot_gaba for m in [re.search(r"disease ID=([^;, ]+)", r.get("evidence_summary", ""))] if m}):
    vals=[]
    for r in ot_gaba:
        if disease_id not in r.get("evidence_summary", ""): continue
        m=re.search(r"overall association score=([0-9.eE+-]+)", r.get("evidence_summary", ""))
        if m: vals.append(float(m.group(1)))
    if vals: gaba_means[disease_id] = {"mean": sum(vals)/len(vals), "n": len(vals)}
clinical = [r for r in evid if "ClinicalTrials.gov" in r.get("source_db", "")]
events = [r for r in evid if r.get("source_db") == "AOP-Wiki AOP 10"]
variants = [r for r in pgx if "Ensembl" in r.get("source_db", "") or "1000 Genomes" in r.get("source_db", "")]
accessions = sorted({r.get("uniprot_id", "") for r in expanded if r.get("uniprot_id") and r.get("uniprot_id") != "N/R"})

url = "https://rest.uniprot.org/uniprotkb/accessions?accessions=P08684,P33261,P10510,P14867,P47869,P34903,P31644,P47870,P18507"
old_facts_path = ROOT / "experiment" / "report_facts.json"
try:
    with urlopen(url, timeout=15) as response:
        uniprot = {"url": url, "timeout_seconds": 15, "http_status": response.status, "ok": response.status == 200, "checked_on": date.today().isoformat(), "response_bytes": len(response.read())}
except HTTPError as e:
    uniprot = {"url": url, "timeout_seconds": 15, "http_status": e.code, "ok": False, "checked_on": date.today().isoformat(), "error": str(e)}
except (URLError, TimeoutError, OSError) as e:
    prior = json.loads(old_facts_path.read_text(encoding="utf-8")) if old_facts_path.exists() else {}
    prior_check = prior.get("uniprot_batch_check", {})
    if prior_check.get("url") == url and prior_check.get("http_status") == 200:
        uniprot = prior_check
        uniprot["rerun_note"] = "Network unavailable on this run; preserved prior successful HTTP check."
    else:
        uniprot = {"url": url, "timeout_seconds": 15, "http_status": None, "ok": False, "checked_on": date.today().isoformat(), "error": str(e)}

facts = {
    "source_files": ["experiment/pair_matrix_2x3.csv", "data/pubchem_aids.csv", "data/ctd_direction_audit.csv", "data/expanded_db_evidence.csv", "data/psychiatric_cyp_check.csv", "data/psychiatric_disease_evidence.csv", "data/pgx_cyp2c19_cyp3a4.csv", "experiment/evidence_table.csv"],
    "generated_on": date.today().isoformat(),
    "ranked_pairs": [{"rank": r.get("observed_rank"), "official_rank": r.get("observed_rank"), "display_order": r.get("tie_break_order"), "pesticide": r.get("pesticide"), "benzodiazepine": r.get("benzodiazepine"), "observed_count": r.get("observed_shared_count"), "observed_nodes": r.get("observed_shared_nodes"), "inferred_count": r.get("inferred_shared_count"), "inferred_nodes": r.get("inferred_shared_nodes"), "pmid_supported_nodes": r.get("pmid_supported_shared_nodes"), "bioassay_supported_nodes": r.get("bioassay_supported_shared_nodes")} for r in pair],
    "pubchem": {"aid_ids": aid_ids, "aid_count": len(aid_ids), "antagonist_aid_count": len(antagonist), "antagonist_value_uM_range": [min(ant_values), max(ant_values)] if ant_values else None, "cld_aid_count": len(cld), "cld_value_uM_range": [min(cld_values), max(cld_values)] if cld_values else None, "verification_date": next((r.get("verification_retrieval_date") for r in aids if r.get("verification_retrieval_date")), None)},
    "chembl_local_archive": [{"compound": r.get("candidate_compound"), "status": r.get("status_or_failure_reason"), "retrieval_date": r.get("retrieval_date")} for r in expanded if "ChEMBL" in r.get("source_db", "")],
    "pmid_24548679": {"summary": pmid.get("pubmed_verified_summary"), "short_quote": pmid.get("pubmed_verified_quote"), "result_sentence": pmid.get("abstract_result_sentence"), "verified_date": pmid.get("pubmed_verified_date")},
    "open_targets": {"gaba_a_pair_count": len(ot_gaba), "gaba_a_means_by_disease_id": gaba_means, "gaba_a_six_gene_means": {"MDD": {"mean": round(gaba_means["MONDO_0002009"]["mean"], 5), "n": gaba_means["MONDO_0002009"]["n"]}, "Schizophrenia": {"mean": round(gaba_means["MONDO_0005090"]["mean"], 5), "n": gaba_means["MONDO_0005090"]["n"]}, "Anxiety disorder": {"mean": round(gaba_means["MONDO_0005618"]["mean"], 5), "n": gaba_means["MONDO_0005618"]["n"]}}, "clinical_precedence_range": sorted({float(score) for r in ot_gaba for score in re.findall(r'"id":"clinical_precedence","score":([0-9.]+)', r.get("evidence_summary", ""))}), "cyp_por_returned_row_count": len(cyp), "target_associated_disease_list_sizes": {r.get("gene_symbol"): r.get("target_associated_disease_count") for r in cyp if r.get("target_associated_disease_count")}},
    "ensembl_1000genomes": [{"gene": r.get("gene"), "allele": r.get("allele"), "variant": r.get("variant"), "population": r.get("population"), "frequency_pct": r.get("allele_frequency_pct")} for r in variants],
    "aop_wiki": {"record_ids": sorted({r.get("record_id") for r in events}), "node_ids": sorted({x for r in events for x in (r.get("source_node", ""), r.get("target_node", "")) if x}), "rows": events},
    "kegg_drug": {"retained_row_count": sum(1 for r in expanded if r.get("source_db") == "KEGG Drug observed" and r.get("status_or_failure_reason") == "observed"), "compounds": sorted({r.get("candidate_compound") for r in expanded if r.get("source_db") == "KEGG Drug observed" and r.get("status_or_failure_reason") == "observed"}), "drug_ids": sorted({m.group(1) for r in expanded if r.get("source_db") == "KEGG Drug observed" and r.get("status_or_failure_reason") == "observed" for m in [re.search(r"KEGG Drug (D\d+)", r.get("interaction_direction_note", ""))] if m}), "meaning": "Retained observed rows are gene-target/metabolism associations; multiple rows can belong to one compound."},
    "clinicaltrials_gov": clinical,
    "uniprot_batch_check": uniprot,
    "uniprot_accessions_in_expanded_evidence": accessions,
}
out = ROOT / "experiment" / "report_facts.json"
out.write_text(json.dumps(facts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {out.relative_to(ROOT)}; UniProt HTTP {uniprot['http_status']}")
