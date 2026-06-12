```mermaid
flowchart TD

A["Idea: Visual-first MBE Prep"]
B["Collect Rules for 7 Subjects"]

A --> B

B --> B1["Civil Procedure"]
B --> B2["Constitutional Law"]
B --> B3["Contracts"]
B --> B4["Criminal Law"]
B --> B5["Criminal Procedure"]
B --> B6["Evidence"]
B --> B7["Real Property"]
B --> B8["Torts"]

C["Structure Rules"]
B --> C

C --> C1["Core Rules"]
C --> C2["Granular Sub-Rules"]
C --> C3["Assign Family_ID"]

D["Master TSV = Source of Truth"]
C3 --> D

E["Enrichment Layer"]
D --> E

E --> E1["Authority Type"]
E --> E2["Primary Citation Source"]
E --> E3["Primary Citation"]
E --> E4["Additional Citations"]
E --> E5["Tags"]

F["Subjects Enriched?"]
E --> F

F -->|Yes| G["Schema Freeze: Additive-only from here"]
F -->|No| H["Enrich Remaining Subject"]

H --> H1["Criminal Law (current focus)"]
H1 --> E

I["Visual Layer (Differentiator)"]
G --> I

I --> I1["Visual Cue"]
I --> I2["Visual Description"]
I --> I3["Illustration Idea"]
I --> I4["Flowchart"]
I --> I5["Short Video Script"]
I --> I6["MD Generation"]

J["One Rule → One MD page"]
I6 --> J

K["Website + App"]
J --> K

K --> K1["Visual-first review"]
K --> K2["Click visual to expand rule"]
K --> K3["Spaced repetition via imagery"]

L["Supabase Backend (later)"]
K --> L

L --> L1["Import master TSV"]
L --> L2["Query by topic/tag"]
L --> L3["Serve rule + media assets"]