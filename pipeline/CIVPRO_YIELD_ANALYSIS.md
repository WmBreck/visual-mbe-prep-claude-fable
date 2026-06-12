# P1 — CivPro 40-Rule Deck vs. NCBE Subject-Matter Outline (Yield Analysis)

_Pass 3, P1 prerequisite per MVP-30-DAY.md Rev 2. Classification: A — Mechanical Implementation. Sonnet 4.6._

## Source mapped
The "40 rules" = CP-001–CP-040 as listed in `content/civpro/civpro_index.md`, matching the first 40 "Core Rule" entries in `data/ncbe_rules_master_rule_list.tsv` and PROJECT_CONTROL.md's "40 rules live in Supabase." Mapped against the **NCBE MBE Subject Matter Outline — Civil Procedure** (7 categories, I/III/V ≈ two-thirds of questions; II/IV/VI/VII ≈ one-third).

## Coverage matrix

| NCBE Category | Weight | Deck rules mapped | Count | Coverage |
|---|---|---|---|---|
| **I. Jurisdiction & venue** | high (in 2/3) | | | |
| I.A SMJ (FQ, diversity, supplemental, removal) | | CP-001–008 | 8 | **Strong** |
| I.B Personal jurisdiction | | CP-009, CP-010 | 2 | Adequate (minimum contacts + general jurisdiction; specific-jurisdiction nuance thin) |
| I.C Service of process & notice | | — | 0 | **GAP** |
| I.D Venue, forum non conveniens, transfer | | CP-011, CP-012 | 2 | Partial — FNC as a distinct doctrine not covered |
| **II. Law applied by federal courts** | low (1/3) | | | |
| II.A State law in federal court (Erie) | | CP-013 | 1 | Adequate for weight |
| II.B Federal common law | | — | 0 | Gap, low-stakes |
| **III. Pretrial procedures** | high (in 2/3) | | | |
| III.A Preliminary injunctions / TROs | | — | 0 | **GAP** |
| III.B Pleadings, amendment, relation back | | CP-034, 035, 038, 039 | 4 | **Strong** |
| III.C Rule 11 | | — | 0 | **GAP** |
| III.D Joinder of parties & claims (incl. class actions) | | CP-014–023 | 10 | **Very strong** (possibly over-weighted relative to others) |
| III.E Discovery, disclosure, sanctions | | CP-040 | 1 | Thin — scope only; no privilege/work product, no Rule 37 sanctions |
| III.F Adjudication without trial | | CP-024 | 1 | Summary judgment only; default/voluntary/involuntary dismissal not in the 40 |
| III.G Pretrial conference & order | | — | 0 | Gap, low-stakes |
| **IV. Jury trials** | low (1/3) | | | |
| IV.A Right to jury trial | | — | 0 | **GAP — entire category** |
| IV.B Jury selection/composition | | — | 0 | Gap, low-stakes |
| IV.C Jury instructions | | — | 0 | Gap, low-stakes |
| **V. Motions** | high (in 2/3) | | | |
| V.A Pretrial motions (12(b), MTD, SJ) | | CP-024, 036, 037 | 3 | **Strong** |
| V.B JMOL (directed verdict / JNOV) | | CP-025, 026 | 2 | **Strong** |
| V.C Posttrial motions (new trial, relief from judgment) | | CP-027 | 1 | Partial — Rule 60 relief from judgment not covered |
| **VI. Verdicts & judgments** | low (1/3) | | | |
| VI.A Defaults & dismissals | | — | 0 | **GAP** |
| VI.B Jury verdicts — types/challenges | | — | 0 | Gap (tied to IV) |
| VI.C Judicial findings/conclusions | | — | 0 | Gap, low-stakes |
| VI.D Claim & issue preclusion | | CP-028, 029 | 2 | **Strong** |
| **VII. Appealability & review** | low (1/3) | | | |
| VII.A Interlocutory review | | CP-031, 032 | 2 | **Strong** |
| VII.B Final judgment rule | | CP-030 | 1 | Adequate |
| VII.C Scope of review | | CP-033 | 1 | Adequate |

**Totals:** 40 rules mapped, 0 left unmapped. 11 of 26 sub-categories have zero coverage; 5 of those 11 sit inside the heavily-weighted categories I, III, or V.

## Coverage strengths
- **Federal subject-matter jurisdiction (I.A)** is the deck's best-built section — 8 rules covering diversity, federal question, supplemental jurisdiction, and removal in real depth. This is also the most conceptually rich, trap-dense corner of CivPro, and the existing visuals/samples (CP-001, CP-097-style freeze-frame imagery) are calibrated to it.
- **Joinder (III.D)** is exceptionally thorough — 10 rules covering nearly every joinder device (Rules 13, 14, 18–24). This is good, but disproportionate: III.D alone is a quarter of the entire deck while three other III sub-categories (A, C, G) and most of IV/VI are empty.
- **Pleadings (III.B)**, **JMOL (V.B)**, **preclusion (VI.D)**, and **appellate review (VII)** are all solidly built — these read as a deliberate "build out the back half of the case" effort that succeeded.

## Gaps, ranked by pilot risk

The ranking below weighs (a) NCBE category weight, (b) how *foundational/likely* the topic is to appear in a CivPro fact pattern early in study, and (c) availability of a near-term fix (existing draft material in the broader 566-row master list or `content/civpro/` stub directory).

| Rank | Gap | NCBE category | Why it's high-risk for the pilot | Fix availability |
|---|---|---|---|---|
| 1 | **Service of process & notice** | I.C (top-tier) | Zero coverage in the single highest-weight category. Service is foundational — almost every PJ fact pattern eventually touches "was service proper?" A student drilling jurisdiction who can't find a service rule will notice the gap immediately. | Master list has CP-013/019/020/021 "Personal Jurisdiction: Traditional Bases," "Notice & Opportunity to Be Heard," "Service of Process: Methods," "Service on Corporations" — direct pull-forward candidates |
| 2 | **Preliminary injunctions / TROs** | III.A (top-tier) | Zero coverage in the single largest-weight category outside jurisdiction. PI/TRO fact patterns are common, visually rich (irreparable harm, balancing, bond), and a natural fit for the coded-image method. | Master list has CP-051–054 (TROs, preliminary injunctions, mandatory vs. prohibitory, bond requirement) in `content/civpro/` index already as titled entries — drafts can start immediately |
| 3 | **Rule 11 sanctions** | III.C (top-tier) | Zero coverage; Rule 11 is a recurring "spot the violation" fact-pattern type and a frequent MBE distractor-generator (frivolous filings, certification). | `content/civpro/cp_035_heightened_pleading_rule_9.md` directory entry vs master list "Rule 11 Sanctions" exists as a titled rule — pull-forward candidate |
| 4 | **Forum non conveniens** | I.D (top-tier) | Venue is "covered" (CP-011/012) but FNC is a distinct doctrine the outline calls out by name; a venue-cluster quiz that never raises FNC undersells a top-tier category. | Likely a focused addition to the existing venue/transfer rules rather than a wholly new rule — smallest lift of the five |
| 5 | **Right to jury trial (Seventh Amendment)** | IV.A (the only foothold in an otherwise totally empty category) | Jury trials (IV) and jury-verdict effects (VI.A/B) are **entirely absent** — the only fully-blank top-level category in the outline. One card on the right-to-jury-trial / waiver issue (the most commonly tested IV sub-issue) closes the most visible "the deck has nothing here" embarrassment without trying to build out all of IV and VI in week 1. | New draft via pipeline; no existing stub identified — accept as the one genuinely new rule in this batch |

**Lower-priority gaps, explicitly NOT recommended for week 1** (per the 30-day plan's 5-rule cap): II.B federal common law, III.E discovery sanctions/privilege depth, III.F default/dismissal, III.G pretrial conference, IV.B/C jury selection & instructions, V.C Rule 60 relief from judgment, VI.B/C jury-verdict types and judicial findings. All are real outline items, all are lower-weight (categories II/IV/VI/VII combined ≈ one-third of CivPro questions), and several (especially the IV/VI cluster) are better addressed together in a deliberate "trial mechanics" sub-deck for subject #2-adjacent work — not bolted onto CivPro under pilot deadline pressure.

## Recommendation: is the 40-rule deck sufficient for the pilot?

**Yes, conditional on filling the top 5 gaps above — and even then, only with the relabeling discipline the 30-day plan already requires.**

Reasoning:
- The deck's existing strengths (jurisdiction, joinder, pleadings, JMOL, preclusion, appellate review) cover the *conceptual core* of CivPro well — a student drilling these 40+5 rules is drilling real, high-yield material, not filler.
- The five gaps identified are not random: four sit in the two highest-weight categories (I and III), and the fifth closes the only entirely-empty top-level category (IV). Filling them is the difference between "a strong jurisdiction-and-joinder deck" and "a CivPro deck."
- All five have either a direct pull-forward source (master list / existing titled entries) or are a single focused new rule — consistent with the 30-day plan's week-1 capacity and the pipeline's per-rule throughput (pipeline/PIPELINE.md).
- **If the top-5 fill doesn't complete in week 1**, the fallback is not to cancel — it's to **relabel honestly**: ship the 40 (or 40+whatever completed) as "Civil Procedure: Jurisdiction, Joinder & Motions Practice" rather than an unqualified "Civil Procedure," and add a visible note on the subject page listing what's not yet covered (service of process, injunctions, jury trial, Rule 11). A final-review supplement that is candid about its scope is more credible to a stressed applicant than one that silently has holes — and the supplement framing (MVP-30-DAY Rev 2) makes a scoped, honest subset entirely acceptable.
- **Do not expand III.D (joinder) further** — at 10 of 40 rules it is already the deck's largest single block; additional joinder depth would worsen the imbalance this analysis surfaces rather than improve pilot readiness.

**Net: proceed with the pilot. Run the top-5 fill in week 1 under the existing pipeline and 5-rule cap. If all 5 land, ship as "Civil Procedure" with confidence. If fewer land, ship the honest subset label with a visible scope note — both outcomes are pilot-ready by the 30-day plan's own terms.**
