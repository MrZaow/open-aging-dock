<!-- task_key=pk_cmax_audit:cd38_BROAD_03334 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: PF-02545920 (Mardepodect) -> CD38 (`cd38_BROAD_03334`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Administered orally at **`5 mg` or `15 mg` Q12H** for 21–84 days in Phase 2 schizophrenia trials (`NCT00570063`, `NCT01175135`, `NCT01829048`, `PMID:31688451`, `PMID:31205187`), up to **`20 mg` Q12H** titrated in Huntington's disease (`NCT01806896`), and `10–20 mg` single doses in PET imaging (`NCT01918202`, `PMID:28122201`). No US FDA label (OpenFDA `404`).
- **PK, Exposure & BBB Penetration**:
  - Quantitative steady-state `Cmax`, oral `%F`, and human plasma protein binding `%` (`fu`) were not reported in retrieved abstracts (`PMID:31205187` and `PMID:31688451` state systemic exposures were adequate for PDE10A inhibition).
  - Crucially, a human `[18F]MNI-659` PET study (`PMID:28122201`, `NCT01918202`) established that single oral `10 mg` and `20 mg` doses produced `14–37%` and `45–63%` striatal PDE10A occupancy with a **serum `EC50` of `93.2 ng/mL` (`237.5 nM` total at MW `392.46 g/mol`)**, confirming BBB entry (`ALogP 5.28`, `PSA 52.83 A^2`, `HBD 0`) and placing clinical total exposure in the low-nanomolar-to-submicromolar (`~100–300 nM`) range (with likely high protein binding given `ALogP 5.28`). Note that `[11C]MP-10` PET in primates also flagged a brain-penetrant radiometabolite (`PMID:21315609`, `PMID:25450608`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL562318`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `1` Ro5 violation (`ALogP 5.28`), `QED 0.41`.
- **Targets vs. CD38**: Ultra-potent **PDE10A inhibitor** (`rat Ki = 0.17 nM`, `IC50 = 0.18 nM`, `100-fold` over other PDEs; `PMID:21315609`), plus **Galectin-3 (`Kd = 150 nM`)** and **PDE4D (`IC50 = 1,740 nM`)**. Zero `CD38` bioactivity (`24` potent ChEMBL records); docking `-10.809 kcal/mol` (`STABLE_BINDER`, `2.660 A`).
- **Safety**: Failed primary efficacy endpoints in monotherapy and adjunctive schizophrenia Phase 2 trials (`PMID:31688451`, `PMID:31205187`). At `15 mg Q12H`, **dystonia** occurred in `6/74 (8.1%)` vs `3/74 (4.1%)` placebo (`PMID:31688451`; acute MI and myocardial rupture `1/74` each at `5 mg` in `NCT01175135`); at `20 mg BID` in Huntington's (`NCT01806896`), `18/19 (94.7%)` experienced AEs (`14/17` PBO).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `11` total trials (`NCT00570063` terminated, `NCT01244880` terminated, `NCT01175135`, `NCT01806896`, `NCT01829048`, `NCT00463372`); zero aging or `CD38` trials.
- **Conclusion**: Low clinical dosing (`5–20 mg Q12H`) calibrated to a `93.2 ng/mL` (`237.5 nM` total) PDE10A PET `EC50`—with unquantified `%F`/`fu`, high lipophilicity (`ALogP 5.28`), and `0.18 nM` striatal PDE10A saturation/dystonia—yields `PK_LOW_EXPOSURE` for `CD38`.