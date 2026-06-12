# Core Legal System Project Map

This repository now contains both public product interfaces and shared legal-rule
platform assets. Do not treat any single website as the whole system.

## Product Boundaries

| Layer | Purpose | Current public surface |
|---|---|---|
| Core Legal System umbrella | Overall educational/legal-learning ecosystem | Shared naming, footer, governance, and future platform conventions |
| Shared Rules Database / Core Legal Rules Database Layer | Legal-rule content, authority metadata, citations, verification state, rule relationships, future embeddings, and AI retrieval | Supabase tables documented in `PROJECT_CONTROL.md`; repo source content in `content/` and `data/` |
| Visual MBE Prep product | Bar-prep visual learning, issue recognition, and memory reinforcement | `visualmbeprep.com`, `visual-mbe-prep/`, `visual-mbe-prep/civil-procedure/` |
| Core Legal Rules product | Authority-first legal rule browsing and doctrine reference | `corelegalrules.com`, `index.html`, `rules/` |

## Folder Orientation

| Path | Role |
|---|---|
| `index.html` | Core Legal Rules public homepage/root static page. |
| `rules/` | Core Legal Rules static rule-navigation prototype. Do not rename without redirects and link updates. |
| `visual-mbe-prep/` | Visual MBE Prep product pages. |
| `assets/` | Shared public assets used by product pages. |
| `content/` | Rule markdown/source material; treat as shared platform legal-content seed data unless explicitly product-scoped. |
| `data/` | TSV/CSV rule data and enrichment working files; treat as shared platform legal-content seed data. |
| `supabase/migrations/` | Database migrations and project governance ledger migrations. |
| `python_scripts/` | Local content/data utilities. |

## Data Governance

- Legal-content changes are shared platform changes by default.
- Product UI changes should be scoped to Visual MBE Prep or Core Legal Rules.
- The Core Legal Rules website is not the same thing as the shared rules database.
- Unverified content must retain draft/unverified status until human legal review.
- Authority metadata should prefer canonical sources where possible and must mark explanatory sources separately.

## Original Visual MBE Prep Content Pipeline

The diagram below records the original visual-first MBE content pipeline. It is
historical context, not the full current architecture.

```mermaid
flowchart TD
    A[Idea: Visual-first MBE Prep] --> B[Collect Rules for 7 Subjects]

    B --> B1[Civil Procedure]
    B --> B2[Constitutional Law]
    B --> B3[Contracts]
    B --> B4[Criminal Law]
    B --> B5[Criminal Procedure]
    B --> B6[Evidence]
    B --> B7[Real Property]
    B --> B8[Torts]

    B --> C[Structure Rules]
    C --> C1[Core Rules]
    C --> C2[Granular Sub-Rules]
    C --> C3[Assign Family_ID]

    C3 --> D[Master TSV = Source of Truth]

    D --> E[Enrichment Layer]
    E --> E1[Authority Type]
    E --> E2[Primary Citation Source]
    E --> E3[Primary Citation]
    E --> E4[Additional Citations]
    E --> E5[Tags]

    E --> F{Subject Enriched?}
    F -->|Yes| G[Schema Freeze]
    F -->|No| H[Enrich Remaining Subject]

   H --> H1["Criminal Law (current focus)"]

    G --> I[Visual Layer]
    I --> I1[Visual Cue]
    I --> I2[Visual Description]
    I --> I3[Illustration]
    I --> I4[Flowchart]

    I --> J[Video Layer]
    J --> J1[One Rule = One MD page]
    J --> J2[Short Video Script]
    J --> J3[Image Generation]

    J --> K[Website + App]
    K --> K1[Visual-first Review]
    K --> K2[Click visual to expand rule]
    K --> K3[Spaced repetition via imagery]

    K --> L[Supabase Backend (later)]
    L --> L1[Import master TSV]
    L --> L2[Query by rule / subject]
