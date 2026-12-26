<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00388 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Apafant (WEB 2086) for NLRP3 (`nlrp3_BROAD_00388`)

## 1. Compound & Target Context
- **Candidate**: Apafant (`WEB 2086` / `WEB-2086`), CAS `105219-56-5`, PubChem CID `65889`, ChEMBL `CHEMBL280164` (`MW = 456.0 g/mol`, `XLogP = 1.1`, `4` rotatable bonds).
- **Canonical Pharmacology**: Potent, selective competitive platelet-activating factor receptor (PAFR) antagonist (`CHEMBL280164`: human platelet `[3H]PAF` displacement `IC50 = 50–94 nM`; PAF-induced human platelet aggregation `IC50 = 40–91 nM`; rabbit washed platelet `Ki = 7.08 nM`).
- **Computational Candidate Status**: `NLRP3` consensus docking score `-10.011 kcal/mol`, MD verdict `STABLE_BINDER`.
- **Regulatory / Clinical Phase**: Historically evaluated by Boehringer Ingelheim in Phase I–II/III exploratory trials for asthma, allergic/inflammatory disorders, and shock (ChEMBL `max_phase: 2.0`; Task JSON lists `Phase 3`), with no FDA/EMA market approval and **no active or historical registrations on ClinicalTrials.gov (`0` studies for `"apafant"`, `"WEB 2086"`, or `"WEB-2086"`)**.

---

## 2. Human Dosing Regimen & Verified Pharmacokinetic Parameters

| Parameter | Verified Human / Preclinical Value | Source / Evidence |
| :--- | :--- | :--- |
| **Clinical Oral Doses** | Single oral: `1.25–400 mg` (`≥20 mg` achieves near-complete ex vivo PAF platelet inhibition); Multiple oral: **`40 mg` TID** (`120 mg/day`) and **`100 mg` TID** (`300 mg/day`) × 7 days | PMID `1646613`, PMID `2920502`, PMID `3181277`, PMID `2328553` |
| **Tmax & Linearity** | `Tmax = 1–2 h` (oral capsules); linear plasma concentration (RIA) and AUC across `1.25–400 mg` | PMID `1646613` |
| **Oral Bioavailability (`%F`)** | Exact human `%F` not published in accessible abstract; **`~44%` of oral dose excreted unchanged in urine** establishes human lower bound **`%F ≥ 44%`** (preclinical rat `%F ≈ 37%`) | PMID `1646613`; opnMe (`WEB 2086`) |
| **Plasma Protein Binding (`fu`)** | `~60%` bound to human plasma proteins → **`fu = 0.40`** | PMID `1646613` |
| **Volume of Distribution (`Vd`)** | Mean `Vd = 28 L` | PMID `1646613` |
| **Clearance & Elimination** | Mean renal clearance **`CL_R = 192 mL/min`** (`~11.5 L/h`); `~44%` oral dose excreted unchanged in urine; **no drug accumulation** on `100 mg` TID × 7 days in normal renal function (`t1/2 ~ 1 h` in preclinical PK; human `Vd/CL` implies `t1/2 ~ 1–1.5 h`) | PMID `1646613` |
| **BBB Penetration & Efflux** | **Strong P-gp (`MDR1/Mdr1a`) substrate** (not BCRP): brain-to-plasma ratio increased **8.0-fold** in `Mdr1a` KO rats, **9.5-fold** in `Mdr1a/Bcrp` KO rats, and **7.3-fold** with zosuquidar in WT rats; confirmed in human Caco-2 & PBMCs | PMID `25053619`, PMID `36724603` |
| **Human Safety / Tolerability** | No clinically relevant drug-related AEs, ECG, vital sign, or routine lab changes up to `400 mg` single or `100 mg` TID × 7 days (`n = 101` healthy volunteers + multiple-dose cohorts) | PMID `1646613`, PMID `2920502` |

---

## 3. Peak Plasma `Cmax` (Total & Unbound) & Exposure Analysis

*Note: Exact numeric `Cmax` values from Brecht et al. 1991 (`Arzneimittelforschung` 41(1):51–59, PMID `1646613`) are not printed in the truncated PubMed abstract; therefore, total and unbound `Cmax` are mechanistically bounded from the verified human PK parameters (`Dose`, `F ≥ 0.44` to `0.80`, `Vd = 28 L`, `Tmax = 1–2 h`, `CL_R = 192 mL/min`, `fu = 0.40`, `MW = 456.0 g/mol`) and cross-validated against the verified human ex vivo PD threshold.*

1. **40 mg Oral (Clinical TID Dose — PMID `2920502`, `2328553`)**:
   - Assuming `F = 0.44–0.80` and `Vd = 28 L` with ~30–50% elimination over `Tmax = 1–2 h`:
   - **Total `Cmax`**: `~0.31–0.91 mg/L` (**`0.69–2.0 µM`**).
   - **Unbound `Cmax,u` (`fu = 0.40`)**: **`~0.28–0.80 µM` (`280–800 nM`)**.
2. **100 mg Oral (High Clinical TID Dose — PMID `1646613`, `2920502`)**:
   - Linear PK (`2.5×` scaling):
   - **Total `Cmax`**: `~0.79–2.29 mg/L` (**`1.7–5.0 µM`**; mid-range ~`1.7–3.1 µM` accounting for absorption-phase clearance).
   - **Unbound `Cmax,u` (`fu = 0.40`)**: **`~0.70–1.25 µM` (`700–1,250 nM`)**, up to `~2.0 µM` upper bound.
3. **20 mg Oral PD Benchmark Cross-Check**:
   - Scales to **`Cmax,u ≈ 140–400 nM`**, which is ~2–8× above human PAFR `IC50` (`40–94 nM`), quantitatively explaining why `≥20 mg` single oral doses achieve near-complete (`98–100%` at `30–90 mg`) inhibition of ex vivo PAF-induced platelet aggregation (`PMID 1646613`, `3181277`).
4. **CNS / Brain Unbound Exposure (`Cmax,brain,u`)**:
   - Due to `~8-fold` active P-gp efflux at the BBB (`PMID 25053619`), unbound brain ECF `Cmax` at `40–100 mg` oral is estimated at **`~35–160 nM`**.

---

## 4. Potency Comparison, ClinicalTrials.gov Check & Verdict

- **Target Potency vs. Unbound `Cmax`**:
  - While computational docking (`-10.011 kcal/mol`, `STABLE_BINDER`) suggests potential direct NLRP3 binding, **no experimental NLRP3 `IC50` is established for apafant**.
  - Crucially, published functional studies directly tested apafant (WEB 2086) against PAF-driven NLRP3 inflammasome activation in macrophages (`PMID 31558613`, Deng et al. 2019) and human nasal epithelial cells (`PMID 40204506`, 2025): unlike the NLRP3 inhibitor MCC950, **apafant failed to inhibit NLRP3-NEK7 / caspase-1 / IL-1β / IL-18 activation**. Thus, any direct off-target NLRP3 modulation would require concentrations higher than standard PAFR-saturating doses (likely `≥1 µM` or absent).
  - Even if true biochemical NLRP3 potency were `~100–500 nM`, apafant's short half-life (`CL_R = 192 mL/min`, `Vd = 28 L`, no accumulation on TID dosing) yields **transient peak exposure (`Tmax 1–2 h`) with rapid trough decay**, and P-gp efflux restricts brain exposure (`~35–160 nM`).
- **ClinicalTrials.gov Aging Trials**:
  - `0` trials found on ClinicalTrials.gov for `apafant`, `WEB 2086`, or `WEB-2086` (`clinical_trials_count = 0`; no aging or age-related trials).

### Final Verdict: **`PK_PULSE_ONLY`**
Apafant is well tolerated orally (`40–100 mg` TID, `%F ≥ 44%`, `fu = 0.40`) and achieves **high transient peripheral unbound peaks (`~0.28–1.25 µM`)**, but **rapid renal clearance (`192 mL/min`, no TID accumulation)** limits sustained 24 h trough coverage, **strong P-gp BBB efflux (8-fold)** restricts CNS penetration, and cellular literature (`PMID 31558613`, `PMID 40204506`) shows no NLRP3 inhibition at PAFR-blocking concentrations.