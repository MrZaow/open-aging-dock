<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4300759 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL4300759` (`CHEMBL4300759`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `HXZOTJJJRFUOQI-NSCUHMNNSA-N` | **PubChem CID**: `145946557` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `381.37` Da | **ALogP**: `4.76` | **TPSA**: `21.7` A2 | **HBD/HBA**: `0/3` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.6973` | **Fsp3**: `0.3` | **Aromatic Rings**: `2`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - [Salt/Parent `CHEMBL4289047`] `4,4'-diapophytoene desaturase (4,4'-diaponeurosporene-forming)` (Staphylococcus aureus (strain Newman)): `IC50 = 8.8 nM` (CHEMBL4251700, PMID:29541366) — Inhibition of CrtN in Staphylococcus aureus Newman assessed as reduction in staphyloxanthin levels after 48 hrs by spectrophotometric method-based pigment inhibition assay

#### 4. PK/Exposure & Safety Assessment
CHEMBL4300759 itself has 0 direct ChEMBL activities, while its hydrochloride salt CHEMBL4289047 (active_chembl_id=CHEMBL4300759) shows IC50 = 8.8 nM against Staphylococcus aureus 4,4'-diapophytoene desaturase (CrtN, CHEMBL4251700, PMID:29541366), a bacterial virulence pigment enzyme rather than a human off-target. While PMID:29541366 notes that the 1,4-benzodioxan series required hERG and water solubility optimization, no compound-specific hERG, cytotoxicity, or human PK data exist for CHEMBL4300759 (Cmax/fu/%F N/A; low TPSA 21.70 A2, ALogP 4.76, 0 PAINS/Brenk).
