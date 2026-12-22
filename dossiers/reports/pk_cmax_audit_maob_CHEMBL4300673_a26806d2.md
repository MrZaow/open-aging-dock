<!-- task_key=pk_cmax_audit:maob_CHEMBL4300673 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL4300673 (`maob_CHEMBL4300673`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `14280720` (synonym `CHEMBL4285906`, HCl salt with `parent_chembl_id = CHEMBL4300673`).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 343.47 g/mol |
| ALogP (MolLogP) | 4.98 |
| TPSA | 20.31 A^2 |
| HBD / HBA / RotB | 0 / 2 / 5 |
| Ro5 Violations | 0 |
| QED | 0.6092 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `PHWJALMIXUGHCL-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 1 alert (`MLSMR:Ketone`). Very low `TPSA = 20.31 A^2` with `ALogP = 4.98` on a basic benzylpiperidine.

### 3. ChEMBL Bioactivities
- `CHEMBL4300673` (`doc=CHEMBL6127041`, `PMID:39243456`): `Homo sapiens` `Acetylcholinesterase` `IC50 = 9130.0 nM` (pChEMBL 5.04).
- Salt `CHEMBL4285906` (`doc=CHEMBL4265931`, `PMID:30223122`): `Cavia porcellus` `Sigma non-opioid intracellular receptor 1` `Ki = 27.0 nM`; `GluN1a/GluN2B` `[3H]-ifenprodil` `Ki = 139.0 nM`; `Rattus norvegicus` `Sigma-2` `Ki = 802.0 nM`; electric eel `AChE` `IC50 = 9130.0 nM`; human `SH-SY5Y` cytotoxicity `IC50 = 52000.0 nM` (24 h) and `57000.0 nM` (48 h).

### 4. Verdict Rationale
Potent sub-100 nM off-target pharmacology (`Sigma-1 Ki = 27.0 nM`, `GluN1a/GluN2B Ki = 139.0 nM`) plus `9130.0 nM` human AChE inhibition and extreme lipophilic basic amine profile (`TPSA = 20.31`, `ALogP = 4.98`) require `PK_SAFETY_BLOCK`.