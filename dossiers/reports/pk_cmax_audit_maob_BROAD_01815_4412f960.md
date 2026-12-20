<!-- task_key=pk_cmax_audit:maob_BROAD_01815 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Flibanserin (`CHEMBL231068`, Addyi, `BIMT 17`; MW `390.41 g/mol`, `max_phase = 4.0`, `oral = True`, **`black_box_warning = 1`**, `withdrawn_flag = False`, FDA approved `2015`) is a centrally acting multifunctional 5-HT1A agonist / 5-HT2A antagonist approved solely for acquired, generalized HSDD in women `<65` years of age (openFDA). Recommended dosing is **100 mg orally once daily at bedtime** (never during waking hours due to syncope/CNS depression). Per the FDA label (openFDA), absolute oral bioavailability is **`%F = 33%`** (`Tmax = 0.75 h` fasted; delayed to `0.9–1.8 h` with food, which increases AUC 1.18–1.56x).

### Plasma Cmax & Unbound Fraction vs Target Exposure
In healthy premenopausal women receiving a single 100 mg oral dose (`n = 8`, openFDA), mean **`Cmax` was `419 +/- 206 ng/mL`** (`AUC0-inf = 1,543 +/- 511 ng*h/mL`), with `t1/2 ~ 11 h` and **1.4-fold AUC accumulation** at steady state (Day 3). At `MW = 390.41 g/mol`, total `Cmax` is **1.07 uM (`1,073 nM`)** single-dose (~`1.5 uM` steady state). Because flibanserin is **~98% bound to human serum albumin (`fu = 0.02`; openFDA, `PMID:41730070`)**, **unbound `Cmax` is only ~21.5 nM** (~`30 nM` steady state). ChEMBL confirms potent off-target CNS monoamine activity—**`5-HT1A` `AC50 = 3.0 nM` / `Ki = 11.75–11.8 nM`** and **vesicular amine transporter `VMAT2` (`CHEMBL4828`, `AC50 = 72 nM`)**—with **zero experimental MAO-B activity** in ChEMBL or PubMed (`-11.492 kcal/mol` docking, `STABLE_BINDER`, `0.902 A` RMSD).

### BBB Penetration & Tissue Distribution
With `MW = 390.41 Da`, `ALogP = 3.17`, and `PSA = 44.27 A^2`, flibanserin readily crosses the BBB to engage central `5-HT1A` and `5-HT2A` receptors (`PMID:12177684`, `PMID:20840530`), though quantitative human CSF concentrations are not reported.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **20 trials** (**0 aging trials**; e.g., `NCT01188603`, `NCT00360529`, `NCT02770768` terminated). **FDA Boxed Warning (`black_box_warning = 1`)**:
1. **Severe Hypotension & Syncope**: Triggered by alcohol co-ingestion (`>=2 h` spacing required), **contraindicated with moderate/strong CYP3A4 inhibitors** (fluconazole increased AUC **7-fold** and Cmax **2.2-fold**, causing 20% hypotension/syncope and early study termination; ketoconazole increased AUC **4.5-fold**; openFDA), and **contraindicated in hepatic impairment** (mild Child-Pugh A increased AUC **4.5-fold** and `t1/2` to `26 h`; openFDA).
2. **CNS Depression & Real-World Signals**: Somnolence (`11.2%`), dizziness (`11.4%`), fatigue (`9.2%`), and accidental injury (`PMID:26692273`, openFDA); FAERS (`2016–2025`, `n = 1,702` reports; `PMID:42402429`) confirms disproportionality signals for somnolence, hypotension, orthostatic hypotension, and insomnia (`PMID:41995510`).
3. **P-gp Inhibition**: Increases digoxin AUC `2.0-fold` (`Cmax` `1.5-fold`; openFDA).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: FDA Boxed Warning for severe hypotension/syncope, CYP3A4/hepatic contraindications, CNS depression, and `~21–30 nM` unbound `Cmax` (saturating `3–12 nM` 5-HT1A without verified MAO-B potency) disqualify geroprotective repurposing.