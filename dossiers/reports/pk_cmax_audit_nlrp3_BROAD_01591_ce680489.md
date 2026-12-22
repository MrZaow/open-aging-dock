<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01591 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ELN-441958 -> NLRP3 (`nlrp3_BROAD_01591`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Preclinical PK, and Human Exposure Gaps
- **Identity & Status**: Preclinical isoindolinone-azaspiro `B1` bradykinin receptor (`B1R`) antagonist (`BROAD_01591`, PubChem `CID 11848206`, `ARYQHSWJGHCGJS-UHFFFAOYSA-N`, CAS `913064-47-8`, `CHEMBL1254945`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical PK & PPB (`PMID:20369879`, `CHEMBL3301361`)**:
  - **Rat**: `10 mg/kg PO %F = 57.0%`; `2.5 mg/kg IV CL = 16.0 mL/min/kg`, `t1/2 = 1.7 h`.
  - **Rhesus Monkey**: `5 mg/kg PO %F = 100.0%`; `1 mg/kg IV CL = 8.2 mL/min/kg`, `t1/2 = 3.9 h`; thermal hyperalgesia `ED50 = 3.0 mg/kg`.
  - **Plasma Protein Binding (`CHEMBL3301361`)**: Mouse `95.72%`, rat `95.82%`, and **extensive human PPB `99.05%` (`fu = 0.0095`)**.
- **Human PK Gaps**: Zero human clinical `Cmax`, `%F`, `t1/2`, or CSF/BBB PK data exist.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1254945`)**: `MW 501.03`, `ALogP 5.42` (`2` Ro5 violations), `PSA 56.75 Å²`, `HBD 0`, `QED 0.48`, `18` bioactivities (`1` with `pChEMBL`).
- **Primary Target vs. NLRP3**: Zero experimental `NLRP3` activity (`-10.155 kcal/mol`, `STABLE_BINDER`, `1.119 Å` RMSD). Picomolar **`B1` bradykinin receptor antagonist (`Ki = 0.26 nM`, `pChEMBL = 9.59`, `PMID:20369879`; cryo-EM `PMID:42185275`)**.
- **Safety Profile**: Clean in ChEMBL cellular screens (`Vero-E6 30.22%`, `Caco-2 11.15%` at `10 µM`; `HDAC6 -7.2%` to `16.95%`), `0` `hERG` hits, `0` drug warnings.

## 3. Conclusion
- Unpublished human PK, `99.05%` human PPB (`fu = 0.0095`), `2` Ro5 violations, `0.26 nM B1R` off-target saturation, and zero `NLRP3` evidence establish `PK_LOW_EXPOSURE`.