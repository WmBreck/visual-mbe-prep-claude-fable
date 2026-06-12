from pathlib import Path
import pandas as pd

def load_master():
    repo_root = Path(__file__).resolve().parents[1]
    master_path = repo_root / "data" / "ncbe_rules_master_rule_list.tsv"
    df = pd.read_csv(master_path, sep="\t", dtype=str)
    df = df.fillna("")
    return df, master_path

EVIDENCE_CITATIONS = {
    "EV-001": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 401",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_401",
        "tags": "relevance, materiality"
    },
    "EV-002": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 403",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_403",
        "tags": "403 balancing, unfair prejudice"
    },
    "EV-003": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(a)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "character evidence, propensity"
    },
    "EV-004": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(a)(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "criminal character, mercy rule"
    },
    "EV-005": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(a)(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "victim character, self-defense"
    },
    "EV-006": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(b)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "other acts, non-propensity"
    },
    "EV-007": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(b)(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "MIMIC, motive, intent, identity"
    },
    "EV-008": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 404(a)(1)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_404",
        "tags": "character in civil cases"
    },
    "EV-009": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 412",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_412",
        "tags": "rape shield, sexual behavior"
    },
    "EV-010": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 406",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_406",
        "tags": "habit, routine practice"
    },
    "EV-011": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 407",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_407",
        "tags": "subsequent remedial measures"
    },
    "EV-012": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 408",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_408",
        "tags": "settlements, compromise offers"
    },
    "EV-013": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 409",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_409",
        "tags": "offers to pay medical expenses"
    },
    "EV-014": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 411",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_411",
        "tags": "liability insurance, negligence"
    },
    "EV-015": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 410",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_410",
        "tags": "plea discussions, withdrawn plea"
    },
    "EV-016": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 901",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_901",
        "tags": "authentication, sufficient evidence"
    },
    "EV-017": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 1002",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_1002",
        "tags": "best evidence, original writing"
    },
    "EV-018": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 702",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_702",
        "tags": "expert testimony, reliability"
    },
    "EV-019": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 701",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_701",
        "tags": "lay opinion, personal perception"
    },
    "EV-020": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 607",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_607",
        "tags": "impeachment, any party"
    },
    "EV-021": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 608",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_608",
        "tags": "character for truthfulness, bias"
    },
    "EV-022": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 613",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_613",
        "tags": "prior inconsistent statements"
    },
    "EV-023": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 608",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_608",
        "tags": "untruthfulness, reputation, opinion"
    },
    "EV-024": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 608(b)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_608",
        "tags": "specific acts, cross-examination"
    },
    "EV-025": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 609",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_609",
        "tags": "prior convictions, impeachment"
    },
    "EV-026": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(1)(B)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "rehabilitation, prior consistent"
    },
    "EV-027": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(c)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "hearsay definition"
    },
    "EV-028": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(c), 801(d)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "non-hearsay uses, verbal acts"
    },
    "EV-029": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "opposing party statements, admissions"
    },
    "EV-030": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(2)(B)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "adoptive admissions, silence"
    },
    "EV-031": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(2)(E)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "co-conspirator statements"
    },
    "EV-032": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(1)(A)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "prior inconsistent, substantive"
    },
    "EV-033": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(1)(B)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "prior consistent, rehabilitation"
    },
    "EV-034": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 801(d)(1)(C)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_801",
        "tags": "prior identifications"
    },
    "EV-035": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(1)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "present sense impression"
    },
    "EV-036": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "excited utterance"
    },
    "EV-037": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(3)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "state of mind, intent"
    },
    "EV-038": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(4)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "medical diagnosis or treatment"
    },
    "EV-039": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(5)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "recorded recollection"
    },
    "EV-040": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(6), 803(7)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "business records, absence of record"
    },
    "EV-041": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(8), 803(10)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "public records, absence of public record"
    },
    "EV-042": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(7), 803(10)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "absence of records"
    },
    "EV-043": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 803(18)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_803",
        "tags": "learned treatises"
    },
    "EV-044": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 804(b)(1)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_804",
        "tags": "former testimony, unavailability"
    },
    "EV-045": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 804(b)(2)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_804",
        "tags": "dying declarations"
    },
    "EV-046": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 804(b)(3)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_804",
        "tags": "statements against interest"
    },
    "EV-047": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 804(b)(6)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_804",
        "tags": "forfeiture by wrongdoing"
    },
    "EV-048": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 807",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_807",
        "tags": "residual exception"
    },
    "EV-049": {
        "authority_type": "U.S. Constitution",
        "primary_citation": "Sixth Amendment (Confrontation Clause)",
        "additional_citations": "https://www.law.cornell.edu/constitution-conan/amendment-6",
        "tags": "confrontation clause, testimonial"
    },
    "EV-050": {
        "authority_type": "U.S. Constitution",
        "primary_citation": "Sixth Amendment (Confrontation Clause)",
        "additional_citations": "https://www.law.cornell.edu/constitution-conan/amendment-6",
        "tags": "testimonial vs non-testimonial"
    },
    "EV-051": {
        "authority_type": "U.S. Constitution",
        "primary_citation": "Sixth Amendment (Confrontation Clause)",
        "additional_citations": "https://www.law.cornell.edu/constitution-conan/amendment-6",
        "tags": "non-testimonial, ongoing emergency"
    },
    "EV-052": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 901",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_901",
        "tags": "authentication of writings"
    },
    "EV-053": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 901(b)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_901",
        "tags": "voice identification"
    },
    "EV-054": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 901(a)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_901",
        "tags": "chain of custody"
    },
    "EV-055": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 1002–1004",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_1002",
        "tags": "original writing rule, duplicates"
    },
    "EV-056": {
        "authority_type": "Federal Rules of Evidence / Common Law",
        "primary_citation": "FRE 501 (attorney–client privilege)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_501",
        "tags": "attorney–client privilege, waiver"
    },
    "EV-057": {
        "authority_type": "Federal Rules of Evidence / Common Law",
        "primary_citation": "Spousal privileges (testimonial and communications)",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_501",
        "tags": "spousal testimonial, marital communications"
    },
    "EV-058": {
        "authority_type": "Federal Rules of Evidence / Common Law",
        "primary_citation": "Psychotherapist–patient privilege (Jaffee v. Redmond)",
        "additional_citations": "https://supreme.justia.com/cases/federal/us/518/1/",
        "tags": "psychotherapist–patient privilege"
    },
    "EV-059": {
        "authority_type": "Federal Rules of Evidence / Common Law",
        "primary_citation": "Clergy–penitent privilege",
        "additional_citations": "https://www.law.cornell.edu/wex/clergy-penitent_privilege",
        "tags": "clergy privilege, confidential communications"
    },
    "EV-060": {
        "authority_type": "Federal Rules of Evidence / Common Law",
        "primary_citation": "Governmental / executive privilege",
        "additional_citations": "https://www.law.cornell.edu/wex/executive_privilege",
        "tags": "government privilege, state secrets"
    },
    "EV-061": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 201",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_201",
        "tags": "judicial notice, adjudicative facts"
    },
    "EV-062": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 407",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_407",
        "tags": "remedial measures, relevance"
    },
    "EV-063": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 301",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_301",
        "tags": "burdens of proof, presumptions"
    },
    "EV-064": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 301–302",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_302",
        "tags": "presumptions in civil cases"
    },
    "EV-065": {
        "authority_type": "State Evidence Law / Common Law",
        "primary_citation": "Dead man statutes",
        "additional_citations": "https://www.law.cornell.edu/wex/dead_man%27s_statute",
        "tags": "dead man statutes, interested witnesses"
    },
    "EV-066": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 703–705",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_703",
        "tags": "expert basis of opinion"
    },
    "EV-067": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 105",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_105",
        "tags": "limiting instructions"
    },
    "EV-068": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 106",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_106",
        "tags": "rule of completeness"
    },
    "EV-069": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 611",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_611",
        "tags": "judicial control of witnesses"
    },
    "EV-070": {
        "authority_type": "Federal Rules of Evidence",
        "primary_citation": "FRE 612",
        "additional_citations": "https://www.law.cornell.edu/rules/fre/rule_612",
        "tags": "refreshing recollection"
    }
}

def enrich_evidence(df):
    ev_df = df[df.get("Subject", "") == "Evidence"].copy()
    for idx, row in ev_df.iterrows():
        uid = row.get("Umbrella ID", "")
        if not isinstance(uid, str):
            continue
        if not uid.startswith("EV-"):
            continue
        base = uid[:6] if len(uid) >= 6 else uid
        meta = EVIDENCE_CITATIONS.get(base)
        if not meta:
            continue
        ev_df.at[idx, "Authority Type"] = meta["authority_type"]
        ev_df.at[idx, "Primary Citation"] = meta["primary_citation"]
        ev_df.at[idx, "Additional Citations"] = meta["additional_citations"]
        ev_df.at[idx, "Tags"] = meta["tags"]
    return ev_df

def main():
    df, master_path = load_master()
    ev_df = enrich_evidence(df)
    out_path = master_path.parent / "evidence_enriched.tsv"
    ev_df.to_csv(out_path, sep="\t", index=False)
    print("Wrote enriched Evidence TSV to", out_path)

if __name__ == "__main__":
    main()