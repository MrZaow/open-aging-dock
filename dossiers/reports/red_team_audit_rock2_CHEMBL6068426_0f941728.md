<!-- task_key=red_team_audit:rock2_CHEMBL6068426 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Delocamten (`CHEMBL6068426`) vs. ROCK2 (`rock2`)

**Verdict:** `DOWNGRADE_RISK`  
**Recommendation:** Halt additional GPU MD compute. Do not advance `rock2_CHEMBL6068426` as a "clean cardioprotective" ROCK2 lead unless a low-cost biochemical ROCK2 `IC50` + cardiac myosin selectivity counter-screen demonstrates potency well below clinical LVEF-suppressing exposures.

---

### 1. Audit of `prior_verdict` & Computational Discrepancy
- **MD Stability Contradiction:** The prior annotation (`PROMISING_NOVEL`) cites `STABLE_BINDER 1.53 A`, whereas the current Tier 4 task record reports **`md_verdict: MARGINAL_BINDER`** with **`md_rmsd_mean_A: 3.179`** Å despite a strong docking score (`consensus_kcal: -9.955` kcal/mol). An RMSD drift >3.1 Å argues against a well-anchored ROCK2 binding mode and against spending further GPU MD hours.
- **Structural / Mechanistic Plausibility:** Delocamten (`CHEMBL6068426`, PubChem CID `146586175`, CAS `2417411-02-8`, MW `377.4`, XLogP `2.3`, 2 rotatable bonds) is an allosteric **cardiac myosin inhibitor** (`MYK-224` / `BMS-986435`), not a canonical ATP-competitive kinase scaffold.

---

### 2. Literature & Target Novelty Verification
- **ROCK2 / Kinome Evidence:** Pre-fetched API checks show **`chembl_total_nM_records: 0`**, **`pubmed_novelty: []`**, and **`pubmed_pk_safety: []`**. Targeted web searches likewise found **no published ROCK2 or kinase inhibition data** for Delocamten / MYK-224 / BMS-986435. While this indicates nominal novelty (no prior ROCK2 overlap), it also means ROCK2 engagement is **100% unverified computationally derived speculation**.
- **Clinical Trial Registry Gap in Pre-fetch:** Pre-fetched `clinical_trials_count: 0` missed trials indexed under aliases `MYK-224` and `BMS-986435`:
  - **`NCT05556343`** (MERCUTIO, Protocol CV029-009): Phase 2a open-label PK/PD and safety study of MYK-224 in symptomatic obstructive hypertrophic cardiomyopathy (oHCM) — **terminated** (reportedly for business reasons rather than primary safety failures).
  - **`NCT06122779`** (AURORA-HFpEF): Phase 2 trial of BMS-986435 / MYK-224 in heart failure with preserved ejection fraction (HFpEF).

---

### 3. PK Realism & Chronic Repurposing Safety Assessment
- **Human PK / Exposure Gap:** No public peer-reviewed human oral bioavailability (`%F`), unbound plasma `Cmax`, or dose-exposure values are available (`pubmed_pk_safety: []`), and no ROCK2 `IC50` exists to benchmark an unbound `Cmax / IC50` margin.
- **Primary On-Target Safety Liability (Severe for Aging / Chronic Use):** Labeling Delocamten a *"clean non-oncology cardioprotective lead"* overlooks its primary pharmacology. Direct cardiac myosin inhibitors reduce myocardial contractility and carry an inherent, dose-limiting class risk of **excessive Left Ventricular Ejection Fraction (LVEF) reduction / systolic dysfunction** (e.g., LVEF drops below `<45%`–`50%`/`55%` thresholds monitored in `NCT05556343` and across the CMI class), alongside ECG/QTc and arrhythmia surveillance. For chronic systemic ROCK2 repurposing in an aging population, on-target negative inotropy creates an unacceptable therapeutic-index risk unless ROCK2 inhibition occurred at exposures far below cardiac myosin engagement—an improbable scenario given the `3.179` Å `MARGINAL_BINDER` MD behavior.
- **DILI / hERG / BBB:** Public human DILI and hERG datasets are absent (`pubmed_pk_safety: []`); moderate lipophilicity (`XLogP 2.3`, `MW 377.4`) favors oral absorption, but cardiac myosin suppression remains the dominant limiting liability.

---

### 4. Sourcing & Next Gate (If Re-evaluated)
- **CAS & Vendor Access:** CAS **`2417411-02-8`** (CID `146586175`) is listed by commercial research chemical suppliers (e.g., MedChemExpress).
- **Mandatory Gate Before Any Further Compute:** Run an experimental **ROCK2 biochemical IC50** assay paired with a **cardiac myosin ATPase counter-screen** (`MYH7`). Without sub-nanomolar/high-selectivity ROCK2 potency separated from myosin inhibition, further GPU MD compute is not justified.