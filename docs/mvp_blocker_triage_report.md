# MVP Blocker Triage Report

This report triages critical MVP blockers and high-priority authority gaps from the existing validation outputs. It does not resolve doctrine, regenerate imports, write to Supabase, merge, deploy, or modify frontend/UI content.

## Executive Summary

- Total blocker rows triaged: 266
- True legal/doctrinal risk rows: 118
- Authority-gap-only rows: 147
- Metadata/schema cleanup rows: 1
- AI-resolvable with canonical authority lookup: 148
- Require human legal review: 265
- Block Supabase staging dry run: 0
- Block MVP launch: 266

## Group Counts

- true doctrinal conflict: 112
- missing canonical authority: 147
- weak/noncanonical authority only: 0
- duplicate or near-duplicate rule: 0
- parent/child hierarchy issue: 6
- quiz-answer conflict: 0
- metadata/schema cleanup: 1
- safe to defer: 0

## Subject Concentration

- Civil Procedure: 260
- Contracts: 2
- Constitutional Law: 2
- Real Property: 2

## Likely Authority Source Categories

- 28 U.S.C. / FRCP: 256
- FRCP / 28 U.S.C.: 4
- UCC Article 2 / Restatement-common law: 2
- constitutional doctrine: 2
- NCBE scope only: 2

## Priority Topics

- Diversity jurisdiction related blocker rows: 36
- Removal related blocker rows: 26
- Erie related blocker rows: 6
- Hearsay exception related blocker rows: 0
- Character evidence related blocker rows: 0
- Constitutional rights related blocker rows: 11
- Negligence related blocker rows: 12
- Real property future-interest related blocker rows: 0
- Quiz-answer related blocker rows: 0

Diversity and removal are the main topic-specific MVP risks in the current blocker set. Hearsay exceptions, character evidence, constitutional rights, negligence, and future interests are not prominent among these 266 launch blockers, but still require normal authority validation before approval if selected for MVP.

## Recommended Fix Order

1. Resolve Civil Procedure source conflicts for early MVP/image-backed rules, especially diversity and removal.
2. Add canonical authority for MVP `umbrella_concept` and `core_doctrinal_rule` Civil Procedure rows using FRCP and 28 U.S.C. as applicable.
3. Resolve `K-001` by comparing offer/objective-intent text against UCC/common-law authority.
4. Resolve `RP-GAP-001` as a generated scope gap; do not approve until text and authority are human-reviewed.
5. Treat duplicate/provenance cleanup as staging-safe unless it masks real conflicting text.

## Dry Run And Launch Decision

Staging Supabase import can proceed before cleanup if the import preserves review statuses, pending authority, and blocker flags. MVP launch is blocked for affected rules until all launch-blocking rows are resolved or excluded from MVP.
