<!-- task_key=pk_cmax_audit:maob_CHEMBL108888 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL108888 (`maob_CHEMBL108888`)

**Target:** `maob` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies for `CHEMBL108888` / `NSC88634`; 0 FDA labels.
- **PubChem PUG-REST:** CID `259098` (`NSC88634`; inactive across 6 NCI yeast anticancer strains AID 155/157/161/165/167/175).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 308.31 g/mol |
| ALogP (MolLogP) | 3.05 |
| TPSA | 58.2 A^2 |
| HBD / HBA / RotB | 2 / 2 / 2 |
| Ro5 Violations | 0 |
| QED | 0.7149 |
| RDKit PAINS / Brenk | 0 (None) / 1 (Oxygen-nitrogen_single_bond) |
| InChIKey | `BHGKYYRQGUSTGE-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts (5):** `Glaxo:R17 acylhydrazide`, `Dundee:Oxygen-nitrogen single bond`, `MLSMR:Hetero_hetero`, `MLSMR:hydrazine`, `MLSMR:acyl hydrazine`.

### 3. ChEMBL Bioactivities
- `Plasmodium falciparum` `Protein kinase Pfmrk` (CDK7 homolog): `IC50 = 400.0 nM` (pChEMBL 6.40, `doc=CHEMBL1177790`, `PMID:20627564`).
- HIV-1 integrase 3'-processing and strand transfer: `IC50 > 100000.0 nM` (`doc=CHEMBL1131060`, `PMID:9703465`).

### 4. Verdict Rationale
Five ChEMBL reactive/hydrazine structural alerts (`Glaxo:R17 acylhydrazide`, `MLSMR:hydrazine`, `MLSMR:acyl hydrazine`, etc.), RDKit Brenk `Oxygen-nitrogen_single_bond`, and 400.0 nM CDK7-homolog (`Pfmrk`) inhibition establish `PK_SAFETY_BLOCK`.