<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_02147 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Hydroxyprogesterone -> 11β-HSD1 (`hsd11b1_BROAD_02147`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Dosing, and Human Exposure
- **Compound Identity & Market Withdrawal**: Input SMILES is free **17α-hydroxyprogesterone** (`CHEMBL1062`, MW `330.47`, `oral=false`), an endogenous steroid precursor (`0.094 µg/100 mL` = `2.8 nM` baseline in men, PMID:4305376); the launched drug is **hydroxyprogesterone caproate** (`17-OHPC`, `CHEMBL1200848`, MW `428.61`, `oral=false`, `parenteral=true`, `Makena`). **`CHEMBL1200848` is flagged `withdrawn_flag=True`** (withdrawn in the **EU in 2024** due to carcinogenicity / offspring cancer risk) and was **withdrawn from the US market in 2023** after the negative confirmatory PROLONG trial (`NCT01004029`, PMID:31652479, PMID:37527737; `Makena` OpenFDA returned `404`).
- **Dosing & Bioavailability (%F)**: Administered solely via **weekly `250 mg` IM** oily injection (OpenFDA); oral `%F` in rats is **`<3%`** (PMID:26153441). Human `%F` and quantitative plasma protein binding `%` are absent from generic OpenFDA labels (`CYP3A4/3A5` metabolism).
- **Human Plasma Cmax**: In pregnant women receiving `250 mg/week` IM (PMID:29765789), serum **`Cmax = 5.0 ± 1.5 ng/mL` (`11.7 nM`)** after dose 1 and **`12.5 ± 3.9 ng/mL` (`29.2 nM` total)** at weeks 24–28 (`t1/2 = 16.3 ± 3.6 days`, `PMID:22967833`, `PMID:29765789`; steady-state trough `8.6 ng/mL` at `250 mg` and `16.2 ng/mL` at `500 mg`, PMID:37100349). Given steroid protein binding (and `CHEMBL1062` CBG `Ki = 18.2 nM`, SHBG `Kd = 100 nM`), **unbound `Cmax` is `<3 nM`**.
- **BBB / Placental Partitioning**: Crosses placenta (`cord:maternal = 0.2`, detectable 44 days post-dose, PMID:22967833); neonatal rodent exposure disrupts cortical dopaminergic innervation/behavior (PMID:38669977). No human CSF PK retrieved.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1200848` / `CHEMBL1062`)**: `withdrawn_flag=true`, `oral=false`, `parenteral=true`, `ALogP 3.84–5.97`, `PSA 54.37–60.44 Å²`. **Progesterone receptor** agonist (`CHEMBL208`; `26–30%` relative affinity vs progesterone, PMID:18060946). Zero experimental `HSD11B1` (`CHEMBL4235`) or `HSD11B2` (`CHEMBL3746`) activity in ChEMBL (`379` free / `2` ester records); docking `-10.718 kcal/mol` (`MARGINAL_BINDER`).
- **OpenFDA & EU Safety Warnings**: Contraindicated in **thrombotic/thromboembolic disorders**, **known/suspected breast or hormone-sensitive cancer** (plus EU 2024 **carcinogenicity** withdrawal), **liver disease/dysfunction**, and impaired glucose tolerance.

## 3. ClinicalTrials.gov & Audit Conclusion
- `179` trials (`10` aging/AD/menopause queries such as `NCT00066157`), zero for `HSD11B1`. US/EU market withdrawal, carcinogenicity/VTE contraindications, `<3%` oral `%F`, and `<3 nM` unbound exposure enforce `PK_SAFETY_BLOCK`.