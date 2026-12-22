# OpenAgingLab Tier 1 Primary Audit: CM-4620 (`BROAD_01194`) vs. ROCK2 (`CHEMBL2973`)

## 1. Candidate & Target Identity
- **Candidate:** CM-4620 (INN: **Zegocractin**; clinical formulation: **Auxora** / `CM4620-IE`)
- **Identifiers:** `CHEMBL4753998` | PubChem `CID 122507647` | CAS `1713240-67-5`
- **Canonical SMILES:** `Cc1cccc(F)c1C(=O)Nc1cnc(-c2cc3c(cc2Cl)OC(F)(F)O3)cn1`
- **Physicochemical Profile:** MW `421.8 g/mol`, `XLogP = 4.3`, rotatable bonds `3`, `QED = 0.6561`
- **Target:** Rho-associated protein kinase 2 (**ROCK2**; `CHEMBL2973`; human UniProt `O75116`)
- **Commercial / OTC Status:** Investigational **Phase 2** small molecule (`max_phase = 2.0`, `black_box_warning = 0` in ChEMBL); **not FDA-approved and not available OTC**. Commercially supplied solely as a research-grade reagent (e.g., Cayman Chemical, MedChemExpress) alongside clinical IV emulsion development by CalciMedica.

---

## 2. Novelty & Structural Docking Assessment
- **PubMed Novelty:** **Novel for ROCK2 and aging.** PubMed queries found **0** publications linking CM-4620/zegocractin/Auxora to `ROCK2` (`O75116`) and **0** direct studies linking CM-4620 to aging or cellular senescence (the sole `aging` query hit, `PMID:40394799`, evaluates edaravone via ROS/STIM1 rather than CM-4620).
- **In-Silico Docking (`BroadHub · windows-arm64`):**
  - Consensus affinity: **`-10.567 kcal/mol`** (`conf1: -10.582 kcal/mol`, `conf2: -10.552 kcal/mol`), with high structural novelty (`max_tanimoto = 0.2088`).
  - Binding interface: `14` total contacts (`2` polar) engaging canonical ROCK2 ATP-binding pocket/hinge/P-loop/DFG-adjacent residues (`ILE98_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `MET169_A`, `GLU170_A`, `LEU221_A`, `ASP232_A`).
- **Evidence Gap:** No experimental enzymatic `IC50`, `Ki`, or kinome-panel binding data exist for CM-4620 against `ROCK2` (`CHEMBL2973`) in ChEMBL or peer-reviewed literature.

---

## 3. Known Pharmacology & Off-Target Profile (`CHEMBL4753998`)
- **Primary Verified Mechanism:** Selective inhibitor of store-operated calcium entry (SOCE) via calcium release-activated calcium (**CRAC**) channels (`PMID:31050811`).
- **ChEMBL Bioactivity Benchmarks:**
  - **ORAI1/STIM1 (`CHEMBL3832644`):** `IC50 = 119.0 nM` (`pChEMBL = 6.92`)
  - **ORAI2/STIM1 (`CHEMBL4888450`):** `IC50 = 895.0 nM` (`pChEMBL = 6.05`, ~7.5-fold selectivity for Orai1 over Orai2)
- **Implications for Repurposing:** Any clinical exposure targeting ROCK2 will simultaneously engage Orai1/STIM1 at low-nanomolar concentrations (`IC50 = 119 nM`), suppressing immune and parenchymal Ca²⁺ influx (`PMID:31050811`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax Gap
- **Route & Formulation:** Due to poor aqueous solubility (`XLogP = 4.3`), CM-4620 is flagged `oral: False` in ChEMBL and is formulated clinically as an **intravenous lipid emulsion (`CM4620-IE` / Auxora, `1.6 mg/mL`)** infused over ~4 hours (`NCT03709342`, `NCT04681066`).
- **Clinical Dosing Regimens (Acute Pancreatitis):** Short inpatient courses of ~3–4 days (low-dose ~`1.0 mg/kg` Day 1 then `1.4 mg/kg` Days 2–4; high-dose up to `2.0–2.08 mg/kg` loading followed by `~1.6 mg/kg` maintenance IV).
- **PK / Exposure Gaps:** Quantitative **human oral bioavailability (`%F`)**, first-pass gut/liver extraction, and **unbound human plasma `Cmax`** values are not published/established in public clinical records (disease-driven volume-of-distribution shifts in SIRS further complicate exposure scaling in `NCT03709342`). Consequently, unbound `Cmax` cannot yet be benchmarked against a measured ROCK2 `IC50`/`Ki`.

---

## 5. Clinical Safety & Regimen Classification
- **Clinical Trial Footprint (5 Phase 1/2–2 trials):**
  - `NCT04681066` (CARPO, Phase 2b, acute pancreatitis + SIRS, completed; `PMID:41938843`): Well tolerated overall; **0 drug-related TESAEs or deaths** in medium- and high-dose Auxora arms (`1` drug-related TESAE in low-dose; `0` in placebo), with total TESAEs trending lower at high dose (`14` vs. `20` in placebo).
  - `NCT03709342` (Phase 2 PK/PD in acute pancreatitis, completed), `NCT04195347` (Phase 1/2 asparaginase-induced pancreatitis, recruiting), `NCT04661540` (COVID-19 pneumonia, terminated), `NCT05171920` (COVID-19 pneumonia, withdrawn).
- **Safety Risks:** Acute IV courses show acceptable short-term tolerability without FDA black-box warnings (`bbw = 0`), but **chronic systemic Orai1 blockade (`IC50 = 119 nM`)** poses theoretical immunosuppressive/infection and Ca²⁺-homeostasis liabilities that have not been cleared in long-term chronic dosing studies.
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(unsuitable as a `CHRONIC_DAILY_CANDIDATE` due to lack of an oral formulation/`%F` data, IV-only `CM4620-IE` administration, and uncharacterized chronic Orai1 immunosuppression risk; not `REJECTED_CLINICAL_SAFETY` given clean acute Phase 2b tolerability in `PMID:41938843`).*

---

## 6. Audit Verdict & Required Next Steps
- **Verdict:** **`UNCERTAIN_NEEDS_DATA`**
- **Key Gating Experiments:** (1) Biochemical `ROCK2` (`O75116`) kinase `IC50`/`Ki` assay and kinome selectivity panel to confirm `-10.567 kcal/mol` docking is not a false positive; (2) evaluation of oral `%F` and unbound plasma `Cmax` vs. Orai1 (`119 nM`) and ROCK2 potency windows.