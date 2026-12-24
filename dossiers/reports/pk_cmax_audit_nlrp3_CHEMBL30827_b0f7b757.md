<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL30827 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL30827 -> NLRP3 (`nlrp3_CHEMBL30827`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical dihydropyrroloquinoline (`CHEMBL30827`, PubChem `CID 5074425`, `CBDivE_006186`, `AKOS016033851`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL30827`/`CBDivE_006186`/`AKOS016033851`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 415.54`, `ALogP 2.98`, `TPSA 51.71 A^2`, `HBD 1`, `HBA 5`, `RotB 5`, `0` Ro5 violations, `QED 0.6944`, **`PAINS 0`**, **`Brenk 0`**.

## 2. ChEMBL Bioactivities and Transporter Interaction
- **Selective P-gp (`ABCB1`) Antagonism (`CHEMBL1149323`, `PMID:14998330`)**: Modulates **`ABCB1` (`CHEMBL4302`)** in vinblastine-resistant `NCI/ADR` cells with **`Ratio = 7.5`** (`assay CHEMBL843922`), selective over `MRP1` (`CHEMBL3004`, `MCF-7/VP`, `Ratio = 1.1`; `Pgp/MRP1 = 6.8`). Cytotoxicity in drug-sensitive **`MCF7` cells was low (`Toxicity = 21.0%` at `10 ug/mL`**, `~24 uM`, `assay CHEMBL814542`).
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.347 kcal/mol`), though `ABCB1` inhibition creates transporter DDI/BBB-efflux alteration risks.

## 3. Audit Conclusion
- **Conclusion**: Preclinical status with zero human PK (`Cmax`/`%F`/`fu`), `ABCB1` efflux modulation, low `MCF7` toxicity (`21%` at `10 ug/mL`), and unvalidated `NLRP3` potency yields `PK_LOW_EXPOSURE`.