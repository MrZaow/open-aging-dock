<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03240 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Palbociclib (`CHEMBL189963`, Ibrance, `PD-0332991`; MW `447.54 g/mol`, `max_phase = 4.0`, `oral = True`, `black_box_warning = 0`, `withdrawn_flag = False`, FDA approved `2015`) is an oral selective `CDK4` (`IC50 = 11 nM`) and `CDK6` (`IC50 = 16 nM`) inhibitor (ChEMBL) indicated for HR+/HER2- breast cancer (openFDA). Clinical dosing is **125 mg orally once daily for 21 consecutive days followed by 7 days off** (`28-day` cycle), with or without food. Per the FDA label (openFDA), mean absolute oral bioavailability is **`%F = 46%`** (`Tmax = 4–12 h`; high-fat meal raises AUC 22% / `Cmax` 26%).

### Plasma Cmax & Unbound Fraction vs Target Exposure
Palbociclib reaches steady state within 8 days (`2.4-fold` accumulation, `t1/2 = 29 +/- 5 h`, `CL/F = 63.1 L/h`, `Vz/F = 2,583 L`; openFDA). In oncology steady-state PK trials at `125 mg QD`, mean **`Cmax` was `80.5 ng/mL`** (`CV 48.5%`, `Ctrough = 48.4 ng/mL`; `PMID:34674222`) to **`124.7 ng/mL`** (`Ctrough = 90.1 ng/mL`; `PMID:29345736`; `PALOMA-3` `Ctrough = 74.8–86.3 ng/mL` in `PMID:30392115` and `88.58 ng/mL` in `PMID:32623316`). At `MW = 447.54 g/mol`, total steady-state `Cmax` is **180–279 nM**. Human plasma protein binding is **~85%** (`fu = 0.15`; openFDA, `PMID:33037918`), yielding an **unbound steady-state `Cmax` of only 27–42 nM**. While `27–42 nM` free drug saturates `11–16 nM` CDK4/6, it is far below micromolar off-target ranges, and ChEMBL lists **zero direct NLRP3 bioactivity** (`-9.499 kcal/mol` docking, `STABLE_BINDER`; `PMID:39302147` only showed indirect suppression of platelet cGAS-STING/NLRP3 signaling in mice).

### BBB Penetration & Tissue Distribution
With `PSA = 105.04 A^2` and **active P-gp (`ABCB1`) / BCRP (`ABCG2`) efflux at the BBB**, palbociclib exhibits **poor brain/CSF penetration** (`PMID:33029704`, `PMID:31307887`, `PMID:39657117`), resulting in isolated CNS tumor progression despite extracranial control (`PMID:42645359`).

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **446 trials** (**2** under broad inflammation/thromboembolism oncology queries: `NCT06307249`, `NCT06065592`, plus `NCT01942135`, `NCT04025541`), with **0 non-oncology aging trials**. Severe human toxicities block chronic geroprotective repurposing:
1. **Severe Myelosuppression**: Neutropenia occurred in **80–83% of patients** (`Grade >=3` in **66%** across PALOMA-2/3; openFDA, `PMID:42712445`), requiring CBC monitoring and 7-day drug holidays.
2. **Interstitial Lung Disease (ILD) / Pneumonitis**: **Severe and fatal ILD/pneumonitis** warnings in the FDA label (openFDA).
3. **Embryo-Fetal Toxicity & CYP3A DDIs**: `AUC` increases `87%` with itraconazole, `43%` with erythromycin (`PMID:34674222`), and drops `85%` with rifampin (openFDA).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Cyclic 21/7d oncology dosing is mandated by **66% Grade >=3 neutropenia** and **fatal ILD/pneumonitis risk**, while `27–42 nM` unbound `Cmax` and P-gp/BCRP-restricted BBB penetration (`PSA 105 A^2`) fail to support direct CNS/systemic NLRP3 engagement.