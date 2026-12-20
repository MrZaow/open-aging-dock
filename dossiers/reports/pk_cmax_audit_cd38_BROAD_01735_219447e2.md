<!-- task_key=pk_cmax_audit:cd38_BROAD_01735 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: EW-7197 (Vactosertib) -> CD38 (`cd38_BROAD_01735`)

## Verdict: `PK_PULSE_ONLY`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally in oncology across `20` ClinicalTrials.gov studies (`NCT02160106` FIH `30–60+ mg`, `NCT03143985` RP2D/MTD **`200 mg PO BID`**, `NCT03704675` `200 mg` food-effect PK, `NCT03724851` `200 mg QD/BID` or `300 mg BID`). Crucially, Phase 1b/2 regimens enforce an **intermittent `5 days on / 2 days off` (`5D/W`) schedule** (`NCT03724851`, `NCT04656002`, `NCT06219733`, `PMID:38363333`, `PMID:42481476`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Clearance, Cmax)**:
  - Population PK in `29` advanced solid tumor patients (`559` plasma concentrations from FIH `NCT02160106`; `PMID:31673825`) fits a two-compartment linear model with **`CL/F = 31.9 L/h`** (`IIV 0.481`) and **`Vc/F = 82.9 L`** (`IIV 0.534`), reflecting rapid systemic clearance (`t1/2 ~ 1.8–2.6 h` central turnover). `PMID:32036008` confirms conventional oral immediate-release tablets exhibit a *"rapid rise and fast decline in plasma concentrations."*
  - Quantitative human `%F`, absolute `Cmax` (`ng/mL`), and human `fu` were not explicitly reported in retrieved abstracts (`PMID:39191755` noted favorable PK at `200 mg BID`).
- **BBB Penetration**: `MW 399.43`, `ALogP 4.24`, `PSA 83.79 A^2`, `HBD 2`; no human CNS or CSF PK data were identified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3260567`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.46`.
- **Targets vs. CD38**: Ultra-potent **TGF-beta receptor type-1 (`ALK5`, `CHEMBL4439`) inhibitor** (`IC50 = 3.7 nM`, `Ki = 6.30 nM`), also inhibiting **`ACVR1B` (`10 nM`)**, **`RIPK2` (`54 nM`)**, **`VEGFR2` (`97 nM`)**, and **`p38-alpha` (`1,720 nM`)**, with weak **`hERG` (`IC50 = 31,040 nM`)**. Zero `CD38` bioactivity (`33` potent ChEMBL records); docking `-11.194 kcal/mol` (`STABLE_BINDER`, `1.173 A`).
- **Safety**: In Phase Ib/IIa (`NCT03724851`, `n=120`, `5D/W` + pembrolizumab; `PMID:42481476`), TRAEs occurred in `70.8%` (pruritus, rash); with imatinib (`PMID:38363333`), myalgia (`37%`), anemia (`37%`), nausea (`33%`), and Grade 3–4 neutropenia (`22.2%`) / anemia (`18.5%`) were common. In a murine MASH model (`PMID:41238600`), EW-7197 exacerbated hepatocyte lipid accumulation.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `20` oncology/PK trials (`NCT03724851`, `NCT03143985`, `NCT03704675`, `NCT02160106`; `NCT03844750` terminated by sponsor; `NCT06219733` withdrawn).
- **Conclusion**: Fast oral clearance (`CL/F = 31.9 L/h`, rapid peak/decline) and mandatory intermittent `5-days-on / 2-days-off` oncology scheduling to manage `3.7 nM` ALK5 / `97 nM` VEGFR2 pathway toxicities restrict exposure to `PK_PULSE_ONLY`.