<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01596 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: EMD-1214063 (Tepotinib) -> NLRP3 (`nlrp3_BROAD_01596`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Approved Oral Regimen (`TEPMETKO` OpenFDA Label)**: **`450 mg` orally once daily with food** (`500 mg` HCl hydrate; `max_phase=4.0`, `CHEMBL3402762`, FDA approved `2021`).
- **Bioavailability (%F) & PK (OpenFDA, `PMID:40679917`)**: Absolute **`%F = 71.6%` (`10.8% CV`)** in the fed state (high-fat meal boosts `AUC` `1.6-fold` and `Cmax` `2.0-fold`). Median `Tmax = 8 h`, `t1/2 = 32 h`, `Vz/F = 1,038 L`, `CL/F = 23.8 L/h`, accumulating `2.5x` (`Cmax`) and `3.3x` (`AUC0-24h`). Minimal CYP3A4/P-gp victim DDI liability (`PMID:40679917`).
- **Total & Unbound Plasma Cmax (OpenFDA)**: Steady-state geometric mean **`Cmax = 1,291 ng/mL` (`48.1% CV`) = `2,621 nM` (`2.62 uM` total at MW `492.58 g/mol`)**, `AUC0-24h = 27,438 ng*h/mL`. Plasma protein binding is **`98%` (`fu = 0.02`)**, yielding **unbound steady-state `Cmax = 52.4 nM`**.
- **BBB Penetration**: Shows clinical intracranial activity (`41%` intracranial ORR in `17` METex14 NSCLC brain-metastasis patients, `PMID:39214048`; responses in MET-altered glioblastoma `PMID:42111027` and leptomeningeal disease `PMID:40710887`), though quantitative human CSF concentrations are unpublished and `PMID:42134160` notes limited BBB penetration relative to newer analogues.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3402762`)**: `max_phase=4.0`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.38`.
- **Targets vs. NLRP3**: Ultra-potent **MET (`HGFR`, `CHEMBL3717`) inhibitor** (`IC50 = 0.9 nM`, `Kd = 1.0 nM`), also inhibiting **melatonin-2 (`MT2`) and imidazoline-1 receptors** at clinical exposure (OpenFDA) and `NQO2` (`Kd = 875 nM`). Zero `NLRP3` bioactivity (`46` potent ChEMBL records); docking `-10.569 kcal/mol` (`STABLE_BINDER`, `2.269 A`).
- **Disqualifying Safety Profile (OpenFDA & FAERS)**:
  1. **ILD / Pneumonitis**: Potentially fatal interstitial lung disease requiring permanent discontinuation (OpenFDA; fatal pneumonitis in `PMID:39214048`).
  2. **Hepatotoxicity & Pancreatitis**: Requires LFT, amylase, and lipase monitoring with dose hold/discontinuation (OpenFDA).
  3. **Embryo-Fetal Toxicity & QTc**: Teratogenic/embryolethal; concentration-dependent QTc increase (OpenFDA).
  4. **Renal Toxicity & Edema**: Peripheral edema (`49–68%`, `PMID:42728536`); FAERS disproportionality (`PMID:41582009`, `PMID:42741742`) shows strong acute kidney injury signal (`ROR = 20.60`) and `21%` mortality in older NSCLC reports (mean `74.7 y`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `30` oncology/PK trials (`NCT06083857`, `NCT03546608`, `NCT03021642`; `NCT04515394`/`NCT04739358` terminated for accrual).
- **Conclusion**: Life-threatening ILD/pneumonitis, DILI/pancreatitis, AKI (`ROR = 20.60`), embryo-fetal lethality, and only `52.4 nM` unbound `Cmax` vs `0.9 nM` MET inhibition impose a hard `PK_SAFETY_BLOCK`.