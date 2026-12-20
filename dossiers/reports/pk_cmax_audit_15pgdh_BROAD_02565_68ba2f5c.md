<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02565 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Losmapimod -> 15-PGDH (`15pgdh_BROAD_02565`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Exposure
- **Development Status & Dosing**: Investigational oral p38α/β MAPK inhibitor (`GW856553`, `CHEMBL1088752`, `OpenFDA 404`) dosed at **`7.5 mg` or `15 mg` orally BID** (`15–30 mg/day`) in Phase 2/3 trials (`LATITUDE-TIMI 60` `NCT02145468` at `7.5 mg` BID; FSHD `ReDUX4` `NCT04003974` and `REACH` `NCT05397470` at `15 mg` BID).
- **Bioavailability (%F) & PK**: Absolute oral **`%F = 62%`** (`90% CI: 56–68%`; `PMID:23215699`); `Tmax = 3.5–4.0 h` (PMID:23215699, PMID:33931884). Human plasma protein binding `%` was not quantitatively reported in retrieved abstracts (`ALogP 3.86`, suggesting ~90% PPB).
- **Total Plasma & Tissue Cmax**:
  - Single `15 mg` PO (healthy adults, PMID:23215699): **`Cmax = 45.9 µg/L` (`45.9 ng/mL` = `119.7 nM` at MW `383.47`)**, `AUC0-inf = 528.0 µg·h/L`, reducing pHSP27 by `55%`.
  - Multiple `15 mg` BID (FSHD Phase 1, PMID:33931884): mean `Cmax ~ 85.0 ± 16.7` (`221.7 nM` total; `AUC0-12 = 410 ± 50.3 ng·h/mL`), achieving skeletal muscle `97.2 ± 22.4 ng/g` (`~253 nM`, muscle:plasma `0.67–1.0`).
- **BBB / CNS Penetration**: `PSA 71.09 Å²`, `HBD 2`; quantitative human CSF PK was not retrieved, and two neuropathic pain RCTs at `7.5 mg` BID failed analgesia with authors citing potential insufficient central/spinal exposure (PMID:23239139, PMID:25751578).

## 2. ChEMBL Properties, Potency, and Clinical/Safety Profile
- **ChEMBL (`CHEMBL1088752`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 383.47`, `ALogP 3.86`, `PSA 71.09`, `0` Ro5 violations, `QED 0.82`.
- **Targets vs. 15-PGDH**: Potent **p38α MAPK (`MAPK14`, `Ki = 7.2–8.1 nM`, `Kd = 9.0 nM`, `pChEMBL = 8.05–8.14`)** and **p38β (`MAPK11`, `Ki = 25.1 nM`)** inhibitor (`STK24 Kd = 11 nM`). **Zero** experimental `15-PGDH` (`CHEMBL1293255`) bioactivity across `369` ChEMBL records; docking `-9.922 kcal/mol` (`STABLE_EXPLICIT`, `2.23 Å`).
- **Tolerability & Discontinuation**: Generally well tolerated for 48–52 weeks at `15 mg` BID (PMID:38959779, PMID:38631764), in `n=3,503` ACS (`NCT02145468`, PMID:27043082), and in elderly (`>65 yr`) cutaneous VZV immunity challenge (`PMID:29155150`). However, both ACS (`PMID:31547243`) and Phase 3 `REACH` (`NCT05397470`, terminated) failed clinical efficacy (PMID:40580827, PMID:41649965).

## 3. ClinicalTrials.gov & Audit Conclusion
- `15` trials (`0` aging-coded on CT.gov; `>65 yr` experimental study PMID:29155150). Modest total plasma `Cmax` (`120–222 nM`), unquantified `fu`, likely insufficient central penetration, complete p38α saturation at `7.2 nM`, and zero `15-PGDH` experimental validation support `PK_LOW_EXPOSURE`.