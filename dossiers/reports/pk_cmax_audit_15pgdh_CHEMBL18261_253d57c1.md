<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL18261 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL18261` (`CHEMBL18261`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `ANIGOOQXMDHYSN-UHFFFAOYSA-N` | **PubChem CID**: `135352` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `267.31` Da | **ALogP**: `3.84` | **TPSA**: `41.57` A2 | **HBD/HBA**: `1/2` | **RotB**: `3`
- **Ro5 Violations**: `0` | **QED**: `0.783` | **Fsp3**: `0.125` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Cricetinae gen. sp.` (Cricetinae gen. sp.): `ED50 = 0.4 mg.kg-1` (CHEMBL1122496, PMID:6876087) — Pregnancy-terminating activity in hamster when administered sc
  - `Cricetinae gen. sp.` (Cricetinae gen. sp.): `ED50 > 5.0 mg.kg-1` (CHEMBL1122496, PMID:6876087) — Pregnancy-terminating activity in hamster when administered perorally

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1122496, PMID:6876087) documents potent in vivo contragestational / pregnancy-terminating toxicity in Cricetinae (hamster) with subcutaneous ED50 = 0.4 mg.kg-1 (oral ED50 > 5.0 mg.kg-1) via an uncharacterized nonhormonal mammalian mechanism. Despite 0 RDKit PAINS/Brenk alerts and Ro5=0, sub-mg/kg in vivo reproductive toxicity is an explicit safety block.
