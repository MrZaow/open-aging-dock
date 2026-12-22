# Tier 1 Primary Audit: CH-5183284 (Debio 1347 / Zoligratinib) vs. ROCK2

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (ineligible for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroprotective regimens).
- **Rationale:** Despite a favorable consensus docking score (`-9.938 kcal/mol`) against Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`), **CH-5183284** (`CHEMBL3907479`, also known as **Debio 1347** or **zoligratinib**) is a potent, selective **FGFR1–3 oncology kinase inhibitor** (`IC50 = 5.0–23.0 nM`) whose experimental kinome profiling directly confirms **no ROCK2 binding (`Kd > 30,000 nM` / `> 30 µM`, `PMID: 29191878`)**. Clinical exposure causes severe on-target FGFR class toxicities (hyperphosphatemia, stomatitis, hypercalcemia, dermatologic DLTs; `PMID: 30745300`, `PMID: 38771739`), and its Phase I/II oncology monotherapy trials (`NCT01948297`, `NCT03834220`) were terminated.

---

## 2. Compound Identity & Physicochemical Profile
- **Compound Name:** CH-5183284 / Debio 1347 / Zoligratinib (`BROAD_01043`)
- **Identifiers:** ChEMBL `CHEMBL3907479` | PubChem CID `66555680` | CAS `1265229-25-1`
- **Canonical SMILES:** `Cc1nc2ccc(-n3ncc(C(=O)c4cc5ccccc5[nH]4)c3N)cc2[nH]1`
- **Physicochemical Properties (PubChem / Task Metadata):** MW `356.4 Da`, `XLogP = 3.9`, `RotatableBondCount = 3`, `QED = 0.4311`, `max_tanimoto = 0.2195`.
- **Commercial / OTC Status:** **Not an approved drug and not OTC-available.** CAS `1265229-25-1` is supplied strictly as a preclinical/clinical oncology research chemical (investigational `Phase 2` max clinical phase).

---

## 3. Target Novelty & Experimental Pharmacology (ROCK2 vs. Primary Targets)
- **Docking Prediction (In Silico):** Consensus affinity `-9.938 kcal/mol` (`conf1 = -9.97 kcal/mol`, `conf2 = -9.906 kcal/mol`), `11` contacts (`3` polar) across `ALA119_A, ARG100_A, ASP218_A, ASP232_A, GLY101_A, ILE98_A, LEU221_A, LYS121_A, PHE136_A, PHE384_A`.
- **PubMed / Literature Novelty:** `0` PubMed/EuropePMC publications link CH-5183284/Debio 1347 to ROCK2 modulation or aging/longevity (`pubmed_novelty: []`).
- **Experimental Kinome Profiling (`CHEMBL3907479`, `PMID: 29191878`):**
  - **ROCK2 (`CHEMBL2973`, UniProt `O75116`):** **`Kd > 30,000 nM` (`> 30 µM`)** — experimentally inactive.
  - **Related Rho kinases:** **ROCK1 (`CHEMBL3231`)** `Kd > 30,000 nM`; **CRIK (`CHEMBL5579`)** `Kd > 30,000 nM`.
- **Primary On-Target & Off-Target Pharmacology (`CHEMBL3907479`, `PMID: 25169980`, `PMID: 27933954`):**
  - **FGFR1 (`CHEMBL3650`):** `IC50 = 5.0–9.3 nM`, `Kd = 3.0 nM`
  - **FGFR2 (`CHEMBL4142`):** `IC50 = 7.6–23.0 nM`
  - **FGFR3 (`CHEMBL2742`):** `IC50 = 18.0–22.0 nM`
  - **FGFR4 (`CHEMBL3973`):** `IC50 = 290.0 nM`
  - **Additional ChEMBL Off-Targets (`< 10 µM`):** **EphB6 (`CHEMBL5836`)** `Kd = 7.0 nM`; **MAPKAPK2/MK2 (`CHEMBL2208`)** `Kd = 18.0 nM`; **HDAC6 (`CHEMBL1865`)** `IC50 = 83.75 nM`; **RET (`CHEMBL2041`)** `Kd = 783.0 nM`; **VEGFR2/KDR (`CHEMBL279`)** `IC50 = 2,100 nM`; **Src (`CHEMBL267`)** `IC50 = 5,900 nM`; **hERG/KCNH2 (`CHEMBL240`)** `IC50 = 6,900 nM`.

---

## 4. Human Pharmacokinetics, Exposure Margin & Target Engagement
- **Oral Dosing & PK (`PMID: 30745300`, `PMID: 38771739`):** Orally bioavailable small molecule administered once daily in oncology trials (`10–150 mg/day` in Phase I; RP2D `80 mg QD` continuous 28-day cycles in Phase II FUZE), with a plasma half-life (`t1/2`) of **~11.5 hours** and high plasma protein binding (**~99.1% bound**, `fu ≈ 0.009`).
- **Unbound Exposure vs. Target Affinity:** Clinical dosing (`≥ 60–80 mg/day`) achieves systemic unbound exposures sufficient to inhibit FGFR1–3 (`IC50 = 5–22 nM`), evidenced pharmacodynamically by dose-dependent serum phosphate elevation (`PMID: 30745300`). Conversely, achieving unbound plasma concentrations near the experimental ROCK2 `Kd > 30,000 nM` (`> 30 µM`) is clinically impossible without catastrophic systemic toxicity and >1,000-fold suprapharmacological FGFR1–3/EphB6/MK2/HDAC6 blockade.

---

## 5. Clinical Trials & Safety Liabilities
- **Clinical Trial Outcomes:**
  - `NCT01948297` (Phase I, `TERMINATED`, `PMID: 30745300`): Evaluated `10–150 mg/day` QD in 58 solid-tumor patients. Five patients experienced 6 DLTs (dry mouth/eyes, hyperamylasemia, hypercalcemia, hyperbilirubinemia, stomatitis, hyperphosphatemia). Dermatologic toxicities became dose-limiting beyond the DLT window at `≥ 80 mg/day`. **52% of patients required dose modifications/interruptions**, and **22% developed hyperphosphatemia**.
  - `NCT03834220` (Phase II FUZE basket trial, `TERMINATED`, `PMID: 38771739`): 63 patients treated at `80 mg QD`; terminated early after unplanned interim review showed low efficacy (ORR 5%, 3/58 PR). **Grade ≥ 3 treatment-related AEs occurred in 35% of patients**, led by hyperphosphatemia (13%) and stomatitis (5%).
  - `NCT03344536` (Phase I/II + fulvestrant in ER+ metastatic breast cancer, `COMPLETED`).
- **Disqualifying Safety Profile:** Potent on-target FGFR1–3 inhibition disrupts FGF-23 renal phosphate handling and epithelial homeostasis, causing dose-limiting hyperphosphatemia, hypercalcemia, mucositis/stomatitis, dry eye/mouth, hepatobiliary enzyme perturbations, and cutaneous toxicity, alongside measurable hERG channel inhibition (`IC50 = 6,900 nM`, `CHEMBL240`). Combined with experimentally confirmed absence of ROCK2 binding (`Kd > 30 µM`), CH-5183284 has zero viable therapeutic window for geroprotection or ROCK2 repurposing.