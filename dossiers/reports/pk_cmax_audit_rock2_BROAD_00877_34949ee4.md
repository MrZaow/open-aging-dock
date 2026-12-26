<!-- task_key=pk_cmax_audit:rock2_BROAD_00877 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Cabotegravir (`rock2_BROAD_00877`)

**Target:** Rho-associated protein kinase 2 (ROCK2) | **Consensus Docking:** `-10.032 kcal/mol` (`STABLE_BINDER`)
**Compound:** Cabotegravir (GSK1265744; PubChem CID `54713659`; CAS `1051375-10-0` / `1264720-72-0`; MW `405.4 g/mol`; XLogP `2.1`)
**Verdict:** `PK_LOW_EXPOSURE`

---

### 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
Per FDA prescribing information (**Vocabria**, **Cabenuva**, **Apretude**):
- **Oral Regimen (Vocabria):** **30 mg once daily** (labeled for ~1-month oral lead-in or up to 2 months to bridge missed IM injections; taken with or without food for PrEP lead-in, or with a meal alongside rilpivirine 25 mg). A supratherapeutic QT study also tested **150 mg orally q12h × 3 doses** without clinically relevant QTc prolongation.
- **Long-Acting IM Regimen (Cabenuva / Apretude):** **600 mg IM** initial injection, followed by **400 mg IM monthly** or **600 mg IM every 2 months** (chronic maintenance).
- **Oral Bioavailability (`%F`):** Absolute oral `%F` in humans **has not been established**. Relative bioavailability of the 30 mg oral tablet compared with the IM extended-release suspension is **~76%**. A high-fat meal (870 kcal, 53% fat) slightly increases oral exposure (fed/fasted geometric mean ratio `1.14` for `Cmax` and `AUC0-inf`, 90% CI `1.02–1.28`).
- **Absorption & Elimination:** Median oral `Tmax` is **3 h**; mean oral elimination `t1/2` is **41 h** (IM absorption-limited `t1/2` is **5.6–11.5 weeks**). Eliminated primarily via **UGT1A1** glucuronidation (minor **UGT1A9**), with 59% fecal excretion (47% unchanged) and 27% urinary excretion (0% unchanged).

---

### 2. Human Plasma `Cmax` (Total & Unbound), Protein Binding, & BBB Penetration
| Parameter | Oral 30 mg QD (Steady-State) | IM 600 mg q2m (Steady-State) | Source |
| :--- | :--- | :--- | :--- |
| **Total `Cmax` (GM, 5th–95th)** | **8.0 µg/mL** (`5.3–11.9`) = **19.7 µM** (`13.1–29.4 µM`) | **4.0 µg/mL** (`2.3–6.8`) = **9.9 µM** (`5.7–16.8 µM`) | FDA Label |
| **Total `Ctau` (Trough)** | **4.6 µg/mL** (`2.8–7.5`) = **11.3 µM** | **1.6 µg/mL** (`0.8–3.0`) = **3.9 µM** | FDA Label |
| **Plasma Protein Binding (`fu`)** | **>99.8%** bound (`fu < 0.002`, ~`0.1%–0.2%`) | **>99.8%** bound (`fu < 0.002`) | FDA Label |
| **Unbound `Cmax` (`fu < 0.002`)** | **<39.5 nM** (`~19.7–39.5 nM` for `fu` 0.1–0.2%) | **<19.7 nM** (`~9.9–19.7 nM`) | Calculated |
| **Unbound `Ctau` (`fu < 0.002`)** | **<22.7 nM** | **<7.9 nM** | Calculated |
| **CSF:Plasma Ratio (Total)** | **0.003** (range `0.002–0.004`, `0.2%–0.4%`) | **0.003** (`0.30%–0.34%` in LATTE-2) | FDA Label; PMID `31873746` |

- **BBB Penetration:** Restricted by extensive plasma protein binding and efflux/barrier permeability; total steady-state CSF concentrations are **~0.3% of total plasma** (`~59 nM` at oral `Cmax`, or ~27–44 nM during IM maintenance per PMID `31873746`), roughly mirroring plasma unbound concentrations.

---

### 3. Target Potency Comparison, Clinical Trials & Geriatric/Safety Profile
- **PK vs. ROCK2 Potency:** Although `consensus_kcal = -10.032 kcal/mol` (`STABLE_BINDER`) corresponds theoretically to ~40–50 nM under ideal `ΔG = RT ln(Kd)` scaling, cabotegravir is a metal-chelating HIV-1 integrase strand transfer inhibitor (INSTI) with **no experimentally verified ROCK2 inhibition**. Repurposing docking hits at ~`-10 kcal/mol` typically exhibit biochemical/cellular kinase `IC50` values in the **100 nM – 10 µM** range. Because **>99.8% protein binding** limits human unbound `Cmax` to **`<39.5 nM`** (oral 30 mg QD) and **`<19.7 nM`** (chronic 600 mg IM q2m), free systemic and CNS exposure falls below expected off-target ROCK2 cellular efficacy thresholds.
- **ClinicalTrials.gov & Aging Evidence:** ClinicalTrials.gov includes repeat-dose PK/safety trials (**NCT01593046**, **NCT00920296**) and an ongoing 24-month trial specifically in adults **aged ≥60 years** (**NCT06646562**, `ACTIVE_NOT_RECRUITING`, LA cabotegravir + rilpivirine), alongside real-world outcomes in older people with HIV (PMID `43173512`) and hepatic/metabolic follow-up (PMID `43128278`). No aging/longevity or ROCK2 trials exist.
- **Safety & Regulatory Notes:** No FDA boxed warning; FDA labels state **no dose adjustment is required in elderly patients** and age has no clinically significant PK impact. However, labeling warns of **serious hypersensitivity reactions (including SJS/TEN)**, **hepatotoxicity** (requiring liver chemistry monitoring), **depressive disorders**, strong UGT1A1-inducer contraindications (e.g., rifampin, carbamazepine), and HIV-1 resistance risk if used in undiagnosed HIV-1 infection. Furthermore, oral Vocabria is only approved for short-term lead-in/bridging (1–2 months), not chronic daily monotherapy.

---

### 4. Conclusion (`PK_LOW_EXPOSURE`)
Despite a long oral half-life (`41 h`) and chronic IM tolerability in older adults, cabotegravir's extreme plasma protein binding (`>99.8%`, `fu < 0.002`) caps human unbound `Cmax` at **`<39.5 nM`** (oral 30 mg QD) and **`<19.7 nM`** (chronic IM q2m), with low total CSF penetration (`0.3%`). Without confirmed sub-20 nM biochemical/cellular ROCK2 potency, achievable unbound exposure is too low to expect meaningful ROCK2 target engagement (`PK_LOW_EXPOSURE`).