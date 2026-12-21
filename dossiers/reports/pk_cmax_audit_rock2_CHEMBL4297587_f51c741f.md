<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297587 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Vorolanib -> ROCK2 (`rock2_CHEMBL4297587`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally at `25–100 mg` QD (wAMD, `PMID:37041349`, `NCT02348359`), `25–50 mg` BID 2w-on/2w-off (`NCT03710863`), and `100–200 mg` QD (`RP2D 300 mg` in `NCT01784861`; `200 mg` QD + everolimus in RCC, `PMID:32335374`, `NCT03095040`).
- **Verified Human Cmax & PK**:
  - **wAMD Phase 1 (`PMID:37041349` / `PMC10564794` Table 3)**: Single dose (`25, 50, 75 mg` QD): `Cmax = 140.4, 201.4, 236.7 ng/mL` (`319, 458, 539 nM` at MW `439.49`), `Tmax = 3–6 h`, `t1/2 = 5.9–10.7 h`. Multiple-dose steady state (`50, 75 mg` QD): **`Cmax,ss = 245.7 and 268.7 ng/mL` (`559 and 611 nM` total)**, `Rac = 1.20–1.30`, `CLss/F = 26.2–42.4 L/h`, `t1/2 = 4.9–7.3 h`.
  - **RCC Phase 1 (`200 mg` QD + everolimus, `PMID:32335374` / `PMC7184160`)**: Single-dose `Cmax` `417.4–883.5 ng/mL` (`0.95–2.01 µM`); multiple-dose **`Cmax = 591.5 ng/mL` (`1.35 µM` total)**, `t1/2z = 4.74–12.89 h`.
  - **Clearance & DDI**: Predominantly metabolized by **CYP3A4 (`85.6%`)** and **CYP2C8 (`10.6%`)** (`PMID:42870606`), with CYP3A4 DDI sensitivity (`PMID:42244875`). `%F`, `fu`, and human BBB/CSF PK are unpublished (`PSA 97.54 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297587`)**: `max_phase=2.0`, `MW 439.49`, `ALogP 2.75`, `PSA 97.54`, `0` Ro5 violations, `QED 0.64`; OpenFDA `404`.
- **Targets vs. ROCK2**: Multi-target antiangiogenic **VEGFR/PDGFR** TKI (`HEK293 IC50 = 15.5–58.0 nM`, `HUVEC IC50 = 31.5 nM`). Zero `ROCK2` bioactivity in ChEMBL (`3` records; docking `-9.838 kcal/mol`).
- **Clinical Safety Blockers**:
  1. **Non-Oncology wAMD Toxicity (`25–100 mg` QD, `n=41`, `PMID:37041349`)**: TRAEs in **`80.5%`** (`33/41`), **grade ≥3 TRAEs in `29.3%`** (`12/41`), and `2` DLTs at `75–100 mg`.
  2. **Systemic Multi-Organ Toxicity (`100–200 mg` QD + everolimus, `n=22`, `PMID:32335374`)**: **Proteinuria (`100%`), leukopenia (`77%`), hypercholesterolemia (`77%`), hypertriglyceridemia (`64%`), hyperglycemia (`59%`), fatigue (`55%`), and grade 4 thrombocytopenia DLT** (`200 mg`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `36` trials (`wAMD`, `RCC`, `NSCLC`, `SCLC`, `BE` `NCT04328506`); `2` aging-associated (`wAMD` `NCT03710863`, `NCT02348359`), `0` ROCK2/geroprotection trials.
- **Conclusion**: Severe VEGFR/PDGFR systemic toxicities (`29.3%` grade ≥3 TRAEs even at `25–100 mg` wAMD doses; `100%` proteinuria/`77%` leukopenia at oncology doses) enforce `PK_SAFETY_BLOCK`.