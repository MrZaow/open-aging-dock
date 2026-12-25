<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118168 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL118168` (`CHEMBL118168`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `ZNKFKTUCCIQJGQ-UHFFFAOYSA-N` | **PubChem CID**: `10540764` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `281.28` Da | **ALogP**: `4.05` | **TPSA**: `40.71` A2 | **HBD/HBA**: `2/2` | **RotB**: `2`
- **Ro5 Violations**: `0` | **QED**: `0.8714` | **Fsp3**: `0.357` | **Aromatic Rings**: `2`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Mus musculus` (Mus musculus): `IC50 = 13800.0 nM` (CHEMBL1131088, PMID:9719606) — In vitro inhibitory activity against murine antibody response to T-cell independent B-cell antigen TNP-LPS (type I)
  - `Mus musculus` (Mus musculus): `IC50 = 3400.0 nM` (CHEMBL1131088, PMID:9719606) — In vitro inhibitory activity against mouse mixed lymphocyte reaction (MLR)
  - `Jurkat` (Homo sapiens): `IC50 = 31200.0 nM` (CHEMBL1131088, PMID:9719606) — In vitro inhibitory activity against Jurkat cell proliferation
  - `Dihydroorotate dehydrogenase (quinone), mitochondrial` (Homo sapiens): `IC50 = 6200.0 nM` (CHEMBL1131088, PMID:9719606) — In vitro inhibitory activity against human dihydroorotate dehydrogenase (DHODH)

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1131088, PMID:9719606) documents micromolar activity on human DHODH (IC50 = 6200.0 nM), mouse MLR (IC50 = 3400.0 nM), mouse B-cell antigen response (IC50 = 13800.0 nM), and human Jurkat proliferation (IC50 = 31200.0 nM). Crucially, the PMID:9719606 abstract explicitly reports that this pyrazole leflunomide bioisostere series was inactive in vivo due to short half-life and drug concentrations remaining below in vitro IC50 values, directly confirming a severe exposure deficit with 0 human PK data and 0 PAINS/Brenk alerts.
