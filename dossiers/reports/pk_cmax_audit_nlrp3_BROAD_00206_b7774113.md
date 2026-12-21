<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00206 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Adavivint (Lorecivivint) -> NLRP3 (`nlrp3_BROAD_00206`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Systemic Exposure
- **Clinical Dosing Regimen**: Chemically identical to **lorecivivint (`SM04690`, `CHEMBL4297639`)**; administered **exclusively via single intra-articular (IA) knee injection** (`0.03–0.23 mg` in `2 mL`, RP2D **`0.07 mg IA`**) for knee osteoarthritis (`NCT02095548`, `NCT03122860`, `NCT05603754`, `NCT03928184`, `NCT04385303`). OpenFDA label: not found; `oral=false`. *(Note: `NCT02191761`/`NCT03229291` evaluated distinct compound `SM04755`.)*
- **Human Systemic Plasma PK (`PMID:28711582`, `PMID:37902943` / `PMC10654271`)**:
  - Phase 1 IA dose escalation (`0.03, 0.07, 0.23 mg`, `n=61`, `PMID:28711582`): **"Plasma levels of SM04690 were below the limit of detection at all time points."**
  - Healthy volunteer IA DDI study (`0.07 mg` IA ± triamcinolone acetonide, `n=40`, `NCT04598542`, `PMC10654271`): **"Plasma LOR concentrations were below the limit of quantification (`0.100 ng/mL` = `0.20 nM` at MW `505.56`) for all participants in both treatment sequences at all time points."**
  - Human `%F` and `fu` are unavailable because systemic oral dosing does not exist (`ALogP 6.35`, poor aqueous solubility requiring liposomal research per `PMID:41519310`, `2` Ro5 violations).
- **BBB Penetration**: Negligible systemic and CNS exposure from local joint depot.

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL4297639`)**: `max_phase=3.0` (input `Phase 1`), `black_box_warning=0`, `withdrawn_flag=false`, `MW 505.56`, `ALogP 6.35`, `PSA 112.24 Å²`, `HBD 3`, `Ro5=2`, `QED 0.24`.
- **Targets vs. NLRP3**: Potent intranuclear **CLK2 (`EC50 = 6.0 nM`, `IC50 = 7.8–13.6 nM`)**, **DYRK1A (`EC50 = 5.0 nM`, `Kd = 19.95 nM`)**, **CLK1 (`Kd = 5.89 nM`)**, and **CLK4 (`IC50 = 21.0 nM`)** inhibitor modulating Wnt/SR-protein splicing (`PMID:31132406`, `SW480 EC50 = 3.4 nM`). Zero `NLRP3` bioactivity (`33` ChEMBL records); docking `-10.611 kcal/mol` (`STABLE_BINDER`, `RMSD 2.284 Å`).
- **Safety Notes**: IA `0.07 mg` was safe in `6`-RCT meta-analyses (`n=2,179`, `PMID:42402776`, `PMID:39755925`), with 1 paroxysmal tachycardia SAE/DLT in `PMID:28711582`; chondrocyte spheroid toxicity appeared at `300 nM` (`IC80`, `PMID:41519310`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `13` lorecivivint/SM04690 OA/DDD trials (`NCT03122860` n=700, `NCT05603754` n=499, `NCT03928184` n=501); `0` aging/NLRP3 systemic studies.
- **Conclusion**: Non-oral local IA administration with `<0.20 nM` (`BLQ <0.100 ng/mL`) plasma exposure and `2` Ro5 violations mandate `PK_LOW_EXPOSURE`.