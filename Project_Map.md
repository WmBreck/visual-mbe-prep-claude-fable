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