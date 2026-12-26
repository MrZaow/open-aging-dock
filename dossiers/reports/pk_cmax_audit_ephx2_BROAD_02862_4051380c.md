<!-- task_key=pk_cmax_audit:ephx2_BROAD_02862 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Moclobemide (`ephx2_BROAD_02862`)

**Verdict:** `PK_PULSE_ONLY`  
**Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`)  
**Compound:** Moclobemide (`BROAD_02862`, PubChem CID `4235`, CAS `71320-77-9` / `108375-13-9`, MW `268.74 g/mol`, XLogP `1.5`)  
**Consensus Docking Score:** `-7.47 kcal/mol` (predicted thermodynamic $K_d \approx 3.35\ \mu\text{M}$ at 298 K; $5.45\ \mu\text{M}$ at 310 K)

---

## 1. Human Clinical Dosing & Oral Bioavailability (`%F`)

Moclobemide is a launched, reversible inhibitor of monoamine oxidase A (RIMA) approved in Europe, Canada, and other jurisdictions (e.g., *Manerix* / EMA SmPCs) for major depressive disorder and social anxiety:
- **Standard Oral Regimen:** Initiated at **300 mg/day** in divided doses after meals (e.g., 150 mg BID or 100 mg TID). After at least 1 week, dosage may be increased up to **600 mg/day** (e.g., 300 mg BID) or reduced to **150 mg/day** for maintenance.
- **Oral Bioavailability (`%F`):**
  - **Single dose:** **~44–69%** (commonly cited as **50–69%**) due to saturable hepatic first-pass metabolism.
  - **Multiple dosing (steady state, $\ge$1 week):** Increases to **>80%** (near-complete absorption/bioavailability) owing to time-dependent auto-inhibition/saturation of first-pass clearance. Food delays $T_{\max}$ without reducing overall AUC.

---

## 2. Human Plasma $C_{\max}$ (Total & Unbound), $t_{1/2}$, and BBB Penetration

Using $\text{MW} = 268.74\text{ g/mol}$ ($1\text{ ng/mL} = 3.721\text{ nM}$; $1{,}000\text{ ng/mL} = 3.721\ \mu\text{M}$) and plasma protein binding of **~50%** (primarily albumin, **$f_u \approx 0.50$**):

| Regimen / State | Total $C_{\max}$ | Unbound $C_{\max,u}$ ($f_u = 0.50$) | Notes |
| :--- | :--- | :--- | :--- |
| **Single dose (100–150 mg)** | Mean **~790–849 ng/mL** (**2.94–3.16 µM**); range 488–1,450 ng/mL (1.82–5.40 µM) | Mean **~1.47–1.58 µM** (`1,470–1,580 nM`); range 0.91–2.70 µM | $T_{\max}$ **0.5–2 h** (mean 45–60 min) |
| **Steady state (e.g., 150 mg TID)** | **~1,480–1,570 ng/mL** (**~5.5–5.8 µM**; >1,000 ng/mL / >3.72 µM across repeated regimens) | **~2.75–2.92 µM** (`2,750–2,920 nM`) | Non-linear PK; mean $C_{\max}$ accumulation factor **1.85×** over week 1 |
| **High-dose / Special Populations** | ~1.5× higher $C_{\max}$/AUC in CYP2C19 poor metabolizers; higher at 600 mg/day max | Approaching **~4+ µM** at 600 mg/day or in CYP2C19 PMs | Hepatic cirrhosis markedly reduces clearance |

- **Elimination Half-Life ($t_{1/2}$):** Short in healthy adults (**1–2 hours**), prolonged in elderly patients (**~4 hours**).
- **Blood–Brain Barrier (BBB) Penetration:** High and rapid. Moclobemide is lipophilic (`XLogP = 1.5`) and readily crosses the BBB, reaching peak CNS concentrations within **1–2 hours** post-oral administration to engage central MAO-A.

---

## 3. Target Potency Comparison (`EPHX2` / sEH) & Safety Context

- **Exposure vs. Predicted Potency:** No experimental sEH/`EPHX2` inhibition by moclobemide was found in published literature. Against the consensus docking score of `-7.47 kcal/mol` ($K_d \approx 3.35\text{–}5.45\ \mu\text{M}$), single-dose unbound $C_{\max,u}$ (**~1.5–1.6 µM**) falls ~2–3.5× below $K_d$, while steady-state peak $C_{\max,u}$ at 150 mg TID (**~2.8 µM**) reaches **~0.5–0.85× $K_d$** (approaching $K_d$ briefly at peak, especially at 600 mg/day or in elderly/CYP2C19 PMs).
- **Why `PK_PULSE_ONLY` (not `PK_REACHABLE_CHRONIC`):** Because $t_{1/2}$ is only **1–2 hours** in healthy adults (~4 h in elderly), unbound plasma and CNS concentrations drop rapidly after each $T_{\max}$ (0.5–2 h). Even under TID/BID dosing, moclobemide cannot sustain trough unbound concentrations near ~3.4–5.5 µM across the dosing interval—yielding at best brief, pulsatile peak occupancy near the predicted $K_d$.
- **Primary Pharmacology & Safety Caveats:** Moclobemide potently inhibits **MAO-A** (literature $K_i$ down to ~5 nM in isolated enzyme; $IC_{50} \approx 6\text{–}10\ \mu\text{M}$ in homogenates). Although reversible MAO-A inhibition avoids the classic dietary tyramine "cheese effect" at 300–600 mg/day, it carries a major risk of **serotonin syndrome** if co-administered with SSRIs, SNRIs, TCAs, or other serotonergic agents—a substantial drug–drug interaction barrier in elderly geroprotective populations.

---

## 4. ClinicalTrials.gov Review (Aging / CNS Context)

Five trials (`clinical_trials_count = 5`) were identified, none evaluating `EPHX2`/sEH or longevity endpoints directly, though two focus on geriatric CNS cohorts:
- `NCT01962753` (*COMPLETED*, Phase NA): *Depression in the Elderly and Cerebral Amyloid Plaques: Characterization by [18F] AV-45 Affectives Symptoms and Amyloïd Plaques (ASAP)* — aging/neurodegeneration relevance.
- `NCT02374567` (*TERMINATED*, Phase 3): *Pharmacovigilance in Gerontopsychiatric Patients* — elderly safety/pharmacovigilance context.
- `NCT00704860` (*COMPLETED*, Phase 4): *Treatment-Resistant Depression, Hippocampus Atrophy and Serotonin Genetic Polymorphism*.
- `NCT02269540` (*COMPLETED*, Early Phase 1): *A New Treatment Approach for Major Depressive Disorder Based Upon Targeting Monoamine Oxidase A (MAO-A)*.
- `NCT00904878` (*RECRUITING*): *Pregnancy and Neonatal Outcomes in Women With Inflammatory Bowel Disease*.

---

## 5. Conclusion

Moclobemide achieves low-micromolar unbound plasma and brain peak concentrations (**~1.5–2.9 µM** at standard 100–150 mg single/TID doses) that border its predicted `EPHX2` affinity ($K_d \approx 3.35\text{–}5.45\ \mu\text{M}$), but its **1–2 h half-life** restricts any putative engagement to transient peaks (**`PK_PULSE_ONLY`**), compounded by potent on-target **MAO-A** inhibition and serotonergic DDI liabilities.