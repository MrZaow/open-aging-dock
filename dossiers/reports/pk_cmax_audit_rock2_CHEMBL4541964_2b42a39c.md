<!-- task_key=pk_cmax_audit:rock2_CHEMBL4541964 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Zatolmilast -> ROCK2 (`rock2_CHEMBL4541964`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, PK Evidence, and Quantitative Gaps
- **Clinical Dosing & Trials**: Investigational allosteric PDE4D inhibitor (`BPN14770`; `14` CT.gov trials, `12` PK/Phase 1/safety-filtered; OpenFDA `not_found_or_404`). Administered orally at **`10 mg` or `25 mg` twice daily** (`15 mg` in adolescents `<43 kg`) in Phase 2/3 trials for **Fragile X syndrome** (`NCT03569631` N=30, `NCT05358886` N=171 completed, `NCT05367960` N=314 OLE) and **Alzheimer's disease** (`NCT03817684` N=255 completed). Renal PK trial `NCT07012005` (`N=14`) is completed without posted results.
- **Human & Preclinical PK**:
  - In Phase 2a FXS (`NCT03569631`, `PMID:39488698`), end-of-period serum `BPN14770` concentration significantly correlated with auditory N1 ERP amplitude, confirming systemic-to-CNS PD linkage, though **numerical human `Cmax`, `AUC`, `%F`, `fu`, and `t1/2` were not reported** in retrieved abstracts or CT.gov results.
  - Preclinically (`PMID:37525115`), zatolmilast showed moderate MDR1-MDCK permeability (`3.72–7.18 × 10⁻⁶ cm/s`), efflux ratio `<1.92` (non-P-gp substrate), slow oral absorption (`Tmax 2–2.3 h`, `t1/2 7–20 h` in mice), and **unbound brain-to-plasma `Kp,uu = 0.18`**. Brain PET occupancy study `NCT04044781` was withdrawn (`NCT03861000` N=3 completed).
- **Physicochemical Liability**: High lipophilicity (`MW 405.80`, **`ALogP 5.64`**, `1` Ro5 violation, `PSA 50.19 Å²`) predicts high plasma protein binding (low `fu`), limiting unbound concentrations at modest `25 mg BID` doses.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4541964`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.60`.
- **Targets vs. ROCK2**: Potent selective **PDE4D (`CHEMBL288`) inhibitor (`IC50 = 7.4 nM`, `pChEMBL = 8.13`)**, `>270×` selective over `PDE4B` (`2,013 nM`), with weak/inactive CYP (`3A4 15 µM`, `2C19 43 µM`, `2D6 >100 µM`) and **`KCNH2` (`hERG`) `IC50 > 10,000 nM`**. Zero experimental `ROCK2` bioactivity across `104` ChEMBL records (docking `-9.916 kcal/mol`).
- **Clinical Tolerability**: Chronic `12–13 week` dosing was well tolerated: in `NCT03817684`, SAEs were `2/80` (`10 mg BID`) and `2/85` (`25 mg BID`) vs `2/86` placebo (`0` deaths; other AEs `9/80` and `11/85` vs `3/86`); in `NCT03569631`, SAEs were `1/30` vs `0/30` placebo (`0` deaths).

## 3. Audit Conclusion
- Although chronic `25 mg BID` oral dosing is clinically tolerated with `Kp,uu 0.18` in mice, the complete absence of published human `Cmax`, `%F`, and `fu` values—paired with `ALogP 5.64`, `7.4 nM` PDE4D primary engagement, and zero ROCK2 data—prevents verifying sufficient unbound ROCK2 exposure (`PK_LOW_EXPOSURE`).