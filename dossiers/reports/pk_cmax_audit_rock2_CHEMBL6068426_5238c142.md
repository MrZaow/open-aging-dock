<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068426 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK Audit: Delocamten (`CHEMBL6068426`) for ROCK2

### 1. Candidate Identity & Clinical Status
* **Compound:** Delocamten (WHO INN; development codes **MYK-224**, **BMS-986435**; PubChem CID `146586175`; CAS `2417411-02-8`; UNII `IE5886BN8T`)
* **Physicochemical Profile:** MW `377.39 g/mol` (`C19H21F2N3O3`), XLogP `2.3` (`alogp 2.38`), TPSA `76.12 Å²`, HBD `2`, HBA `5`, rotatable bonds `2`, Lipinski Ro5 violations `0` (PubChem / ChEMBL).
* **Primary Pharmacology & Regulatory Status:** Investigational oral selective **cardiac myosin inhibitor (CMI)** (MyoKardia / Bristol Myers Squibb; structurally cyclized next-generation analog of mavacamten; `IC50 ≈ 1.11 µM` on cardiac myosin ATPase). **No FDA or EMA label exists** (highest clinical phase: **Phase 2**).

---

### 2. Human Dosing Regimen, Bioavailability (`%F`), and Plasma PK
* **Clinical Oral Regimen (`NCT05556343`):** Oral tablets administered **once daily (QD)**, initiated at **5 mg QD** and titrated between **2.5 mg and 50 mg QD** via transthoracic echocardiography (TTE) at 3–4 week intervals (Part B open-label extension median duration `51.9 weeks`, max `64.1 weeks`).
* **Oral Bioavailability (`%F`):** **Not publicly disclosed.** Dedicated Phase 1 relative bioavailability/food-effect (`NCT06577259`, `NCT07226817`) and `[14C]` ADME (`NCT05686096`) studies have not yet posted numerical results. Steady-state plasma levels on 2.5–50 mg QD tablets and favorable Ro5 properties support robust oral absorption (class benchmark mavacamten `%F > 85–95%`).
* **Measured Human Plasma Exposure (`NCT05556343`, Part A, `ng/mL` geometric mean):**
  * **Monotherapy (`n=8–9`):** Pre-dose trough **189.1 ng/mL** (`501.1 nM`, geoCV `65.6%`); 1 h post-dose **280.6 ng/mL** (`743.6 nM`, geoCV `49.9%`).
  * **+ Beta-Blockers (`n=8–9`):** Pre-dose trough **136.9 ng/mL** (`362.8 nM`, geoCV `111.2%`); 1 h post-dose **199.7 ng/mL** (`529.1 nM`, geoCV `92.7%`).
* **Protein Binding (`fu`) & Estimated Unbound `Cmax`:** Human `fu` for delocamten is **not publicly disclosed**. Using FDA-labeled CMI class benchmarks — mavacamten (`fu = 0.02–0.03`, 97–98% bound) and aficamten (`fu ≈ 0.10`, ~90% bound) — the measured 1 h post-dose total concentration (`529–744 nM`) yields an **inferred unbound exposure of ~15–74 nM** (`0.015–0.074 µM`; `~15–22 nM` if mavacamten-like, `~74 nM` if aficamten-like).
* **Half-life (`t1/2`) & BBB Penetration:** Exact human `t1/2` is undisclosed (designed for shorter `t1/2` than mavacamten's 6–9 days; the `~1.48×` 1h post-dose/pre-dose ratio in `NCT05556343` indicates a ≥24 h effective steady-state half-life). **No CSF or brain `Kp,uu` data exist**; while MW/TPSA (`377.4`, `76.12 Å²`) allow passive membrane permeability, CNS penetration is uncharacterized.

---

### 3. Potency Comparison (`ROCK2`) & Age-Related Clinical Trials
* **Unbound `Cmax` vs. Predicted ROCK2 Potency:** ChEMBL records **0** ROCK2 bioactivity measurements (`chembl_total_nM_records = 0`). Consensus docking (`-9.955 kcal/mol`) with `MARGINAL_BINDER` MD status corresponds thermodynamically to a nominal `Kd ~50–96 nM`, but docking typically overestimates affinity by 10–100×, placing realistic biochemical ROCK2 `IC50` in the **~0.5–5 µM (500–5,000 nM)** range. Estimated human unbound `Cmax` (**~15–74 nM**) sits **~7×–330× below** realistic ROCK2 potency (and barely reaches `0.15×–1.5×` even an unpenalized nominal `50–100 nM` Kd).
* **On-Target Cardiac Myosin Ceiling:** At `529–744 nM` total plasma exposure, delocamten already induces potent negative inotropy (`-49.1 mmHg` resting and `-51.1 mmHg` Valsalva LVOT gradient reductions in `NCT05556343`), and the CMI class carries dose-limiting risk of **systolic dysfunction (LVEF <50%) / heart failure** (in `NCT05556343`, 1/16 Part B OLE patients had cardiac failure and 1/18 Part A had ventricular tachycardia/ICD therapy). Formulation changes cannot overcome this on-target PD ceiling.
* **ClinicalTrials.gov Aging / Age-Related Trials:** Of 9 registered MYK-224/BMS-986435 trials, **1 active Phase 2a trial targets an age-related cardiovascular syndrome**: **`NCT06122779`** (*AURORA-HFpEF*, `ACTIVE_NOT_RECRUITING`, `n=227`, ages **40–85 years**, est. completion Dec 2026) in heart failure with preserved ejection fraction. `NCT05556343` (Phase 2 oHCM) was **terminated** ("Business objectives have changed"). Phase 1 PK/DDI/ADME/hepatic trials (`NCT07226817`, `NCT07248839`, `NCT06476821`, `NCT06577259`, `NCT05304533`, `NCT05405543`, `NCT05686096`) have no posted numerical PK results; literature review PMID `40867543` summarizes class PK/PD.

---

### 4. Verdict: `PK_LOW_EXPOSURE`
At clinically titrated oral dosing (**2.5–50 mg QD**), delocamten achieves `529–744 nM` total 1 h post-dose plasma concentrations (**~15–74 nM estimated unbound**, inferred from CMI class `fu = 0.02–0.10`), with undisclosed `%F` and `fu`. This unbound exposure is substantially below plausible ROCK2 `MARGINAL_BINDER` potency (~0.5–5 µM), and dose escalation is pharmacologically capped by on-target cardiac myosin inhibition (LVEF drop / heart failure liability), making non-cardiac ROCK2 repurposing unviable.