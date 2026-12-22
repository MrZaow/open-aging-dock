<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL111792 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL111792 (`hsd11b1_CHEMBL111792`)

**Target:** `hsd11b1` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `44338901` (28 bioassay rows tied to `PMID:10966737` GABA-A screening).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 387.49 g/mol |
| ALogP (MolLogP) | 4.53 |
| TPSA | 40.54 A^2 |
| HBD / HBA / RotB | 1 / 2 / 0 |
| Ro5 Violations | 0 |
| QED | 0.6632 |
| RDKit PAINS / Brenk | 0 (None) / 0 (None) |
| InChIKey | `KAIIHWJRRCUXFV-FVUADLNBSA-N` |

- **ChEMBL Structural Alerts:** 1 alert (`MLSMR:Perhalo_ketone` on the trifluoroacetamide).

### 3. ChEMBL Bioactivities (`doc=CHEMBL1133108`, `PMID:10966737`)
- `Rattus norvegicus` `GABA-A receptor; anion channel` (`[3S]-TBPS` displacement): `IC50 = 430.0 nM` (pChEMBL 6.37).
- `Rattus norvegicus` `GABA-A receptor; alpha-1/beta-2/gamma-2` (Xenopus oocytes): Activity `1.11` at 0.1 uM, `1.91` at 1 uM, `10.12` at 10 uM (and `0.5` at 10 uM without GABA).

### 4. Verdict Rationale
Potent off-target neurosteroid GABA-A modulation (`430.0 nM` TBPS displacement; `10.12x` potentiation at 10 uM) plus `MLSMR:Perhalo_ketone` alert and low `TPSA = 40.54 A^2` / `ALogP = 4.53` pose CNS sedation/anesthetic toxicity risk (`PK_SAFETY_BLOCK`).