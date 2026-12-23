<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL58776 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL58776` -> `15pgdh` (`15pgdh_CHEMBL58776`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL58776` (`PubChem CID 20142720`, `5-[(6-benzyl-5-oxo-7,8-dihydro-6H-naphthalen-2-yl)methyl]-1,3-thiazolidine-2,4-dione`, `InChIKey GQSUDXNKQFXKOH-UHFFFAOYSA-N`) is a preclinical englitazone-series thiazolidine-2,4-dione (TZD) (`max_phase=None`, `oral=false`, `parenteral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:1588563`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 365.45`, `ALogP 3.57`, `TPSA 63.24 Å²`, `HBD 1`, `HBA 4`, `RotB 4`, `0` Ro5 violations, `QED 0.8997`, `Fsp3 0.286`.
- **Structural Alerts**: `PAINS = 0`, but carries **4 structural alerts**: `BRENK: ["thioester"]`, `CHEMBL_Dundee: ["thioester"]`, `CHEMBL_MLSMR: ["Ketone"]`, and `CHEMBL_SureChEMBL: ["Thiazolidinone"]` on the TZD ring.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL58776`)**: `3` in vivo mouse (`CHEMBL375`, C57/6J-ob/ob) oral gavage records (`doc=CHEMBL1126043`, `PMID:1588563`) demonstrating **euglycemic blood-glucose normalization of `39.0%` (`5 mg/kg`), `54.0%` (`10 mg/kg`), and `47.0%` (`25 mg/kg`)**. Zero nM potency, zero `15-PGDH`, and zero `hERG` data exist (docking `-10.835 kcal/mol`).
- **Audit Conclusion**: Active in vivo TZD/glitazone metabolic pharmacology (`5–25 mg/kg` PO) paired with `BRENK`/`Dundee` `thioester` and `Thiazolidinone` reactive/hepatotoxicity-class structural alerts and `0` human PK triggers `PK_SAFETY_BLOCK`.