<!-- task_key=pk_cmax_audit:ephx2_CHEMBL95277 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: CHEMBL95277 (`ephx2_CHEMBL95277`)

**Target:** `ephx2` | **Phase:** Catalog | **Verdict:** `PK_SAFETY_BLOCK`

### 1. Human Clinical PK & Database Coverage
- **Human PK (Cmax, fu, %F, t1/2):** 0 measured human PK values (`max_phase = None`, `oral = False`).
- **ClinicalTrials.gov v2 / OpenFDA:** 0 studies; 0 FDA labels.
- **PubChem PUG-REST:** CID `10716301` (6 bioassays matching ChEMBL document `CHEMBL1133456`).

### 2. RDKit & ChEMBL Physicochemical / Alert Profile
| Property | Value |
|---|---|
| MW | 406.44 g/mol |
| ALogP (MolLogP) | 3.26 |
| TPSA | 108.47 A^2 |
| HBD / HBA / RotB | 2 / 6 / 2 |
| Ro5 Violations | 0 |
| QED | 0.6325 |
| RDKit PAINS / Brenk | 0 (None) / 1 (aniline) |
| InChIKey | `MGWXKEMNQYTJJB-UHFFFAOYSA-N` |

- **ChEMBL Structural Alerts:** 1 alert (`Dundee:aniline`), matching RDKit Brenk `aniline`.

### 3. ChEMBL Bioactivities & Safety (`doc=CHEMBL1133456`, `PMID:10956193`)
- DBA/2 mouse audiogenic seizure IP efficacy: clonic `ED50 = 28.4 umol.kg-1`; tonic `ED50 = 26.2 umol.kg-1`.
- DBA/2 mouse toxic dose: `TD50 = 63.8 uM kg-1`, giving a narrow `Protective index = 2.2`.
- Lipophilicity entries: `Rm = 0.108`, `CLogP = 4.0`. `PMID:10956193` identifies this 6,7-methylenedioxyphthalazin-1(2H)-one series as noncompetitive AMPA receptor antagonists.

### 4. Verdict Rationale
The narrow in vivo protective index (`2.2`, `TD50 = 63.8 uM kg-1`), CNS AMPA-antagonist neurotoxicity liability, and primary `aniline` alert (RDKit Brenk + `Dundee:aniline`) trigger `PK_SAFETY_BLOCK`.