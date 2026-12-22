<!-- task_key=pk_cmax_audit:cd38_CHEMBL117674 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### 1. Verdict & Executive Summary: `PK_SAFETY_BLOCK`
- **Candidate**: `cd38_CHEMBL117674` (`CHEMBL117674`, PubChem `CID:9998472`, InChIKey `SPILXCGVDVWRIC-UHFFFAOYSA-N`)
- **Target**: `cd38` | **ChEMBL Phase**: `max_phase=None` | **ClinicalTrials.gov**: 0 studies | **OpenFDA**: label=0, event=0
- **Human PK Parameters**: `0` human PK studies, `0` reported Cmax, `0` unbound fraction (`fu`), `0` oral bioavailability (`%F`).

### 2. RDKit Physicochemical & Structural Alert Profile
| Property | Value |
| :--- | :--- |
| Formula / MW | `C19H13ClFNO3` / `357.77 Da` |
| ALogP / TPSA | `3.944` / `59.3 A^2` |
| HBD / HBA / RotB | `1` / `3` / `1` |
| Lipinski Ro5 Violations / QED | `0` / `0.6709` |
| RDKit PAINS / Brenk | `None` / `N-hydroxyl_pyridine` |
| RDKit Dundee / ChEMBL Alerts | `N-hydroxyl pyridine` / `Dundee:N-hydroxyl pyridine, MLSMR:Ketone` |

### 3. Live API Evidence (ChEMBL, PubChem, EuropePMC)
| Target ChEMBL ID | Target | Type | Value | Document |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL612653` | Plasmodium berghei | No. of cured mice | = 5.0 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | No. of cured mice | = 5.0 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | No. of cured mice | = 4.0 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | Delta mean survival time | = 8.8 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | No. of cured mice | = 4.0 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | Delta mean survival time | = 9.8 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | No. of cured mice | = 2.0 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | Delta mean survival time | = 19.4 | `CHEMBL1126276` |
| `CHEMBL612653` | Plasmodium berghei | Delta mean survival time | = 5.0 | `CHEMBL1126276` |

**Documents & Literature**:
- `CHEMBL1126276` (`PMID:1404226`, 1992): Synthesis and antimalarial properties of 1-imino derivatives of 7-chloro-3-substituted-3,4-dihydro-1,9(2H,10H)-acridinediones and related structures.
- **PubChem**: `CID:9998472`, assay_summary_count=`9`, active_assays=`0`
- **EuropePMC**: EuropePMC `query:CHEMBL117674`: 0 hit(s); EuropePMC `inchikey:SPILXCGVDVWRIC-UHFFFAOYSA-N`: 0 hit(s)

### 4. PK Reachability & Safety Assessment
- **Safety / Structural Alert Block**: Flagged by RDKit Brenk (`N-hydroxyl_pyridine`), RDKit/ChEMBL Dundee (`N-hydroxyl pyridine`), and ChEMBL `MLSMR: Ketone` on a 7-chloro-3,4-dihydroacridine-1,9-dione (floxacrine-type) scaffold (`PMID:1404226`). N-hydroxypyridones/N-oxides and planar acridinediones carry redox/metabolite and toxicity liabilities.
- **Bioactivity**: All 9 ChEMBL rows (`CHEMBL1126276`, `PMID:1404226`) measure in vivo mouse *Plasmodium berghei* (`CHEMBL612653`) antimalarial survival/cures after subcutaneous dosing (`20–640 mg/kg`, e.g., 5/5 cured at 320–640 mg/kg).
- **Target & PK Gap**: Zero CD38 activity, zero hERG/CYP/fu/%F, and zero human PK/Cmax.