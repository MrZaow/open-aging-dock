<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095060 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Eciruciclib -> ROCK2 (`rock2_CHEMBL5095060`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory, Dosing, and Human Pharmacokinetics
- **Database & Trial Coverage**: Annotated as `max_phase=2.0` (`oral=False`) in ChEMBL (`CHEMBL5095060`; PubChem `CID:118687700`), but returns **0 OpenFDA labels (`404`)** and **0 registered trials on ClinicalTrials.gov** under `eciruciclib` or PubChem codes.
- **Human Dose, %F, Cmax & BBB**: EuropePMC contains only `1` review mentioning `eciruciclib` (`PMID:41943159`, 2026 review on selective CDK4 inhibitors) and **zero primary clinical or pharmacokinetic papers**. Consequently, human dosing regimens, `%F`, plasma `Cmax`, `fu`, `t1/2`, and BBB/CSF penetration are completely uncharacterized.

## 2. ChEMBL Properties, Potency, and Safety Context
- **ChEMBL (`CHEMBL5095060`)**: `MW 488.62`, `ALogP 4.57`, `PSA 75.00 Å²`, `HBA 8`, `HBD 1`, `0` Ro5 violations, `QED 0.41`.
- **Primary Off-Target vs. ROCK2**: Sub-nanomolar **CDK4/cyclin D1** (`CHEMBL1907601`, `IC50 = 0.84 nM`, pChEMBL `9.08`) and **CDK6/cyclin D1** (`CHEMBL2111455`, `IC50 = 1.82 nM`, pChEMBL `8.74`) inhibitor, with cellular `MCF7 IC50 = 210 nM`. Zero experimental `ROCK2` bioactivity in ChEMBL (`5` total records); docking `-10.105 kcal/mol`.
- **Safety Considerations**: Dual CDK4/6 inhibition carries well-established class hematologic toxicities (neutropenia/cytopenias; `PMID:41943159`), though compound-specific clinical AEs are unpublished.

## 3. Audit Rationale
- **Conclusion**: Complete absence of human clinical dosing, `%F`, `Cmax`, `fu`, and trial data—paired with sub-nM CDK4/6 primary potency and unvalidated ROCK2 docking—places eciruciclib in `PK_LOW_EXPOSURE`.