<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122747 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL122747` (`CHEMBL122747`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `OFHSFXQHQJBJKO-UHFFFAOYSA-N` | **PubChem CID**: `15617838` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `235.29` Da | **ALogP**: `3.53` | **TPSA**: `33.12` A2 | **HBD/HBA**: `1/2` | **RotB**: `2`
- **Ro5 Violations**: `0` | **QED**: `0.7367` | **Fsp3**: `0.062` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Polyunsaturated fatty acid 5-lipoxygenase` (Rattus norvegicus): `IC50 = 230.0 nM` (CHEMBL1124955, PMID:2104936) — Ability to inhibit 5-lipoxygenase by using a crude preparation of the cytosolic enzyme from the rat basophilic leukemia (RBL-1) cell line
  - `Mus musculus` (Mus musculus): `Inhibition = 46.0 %` (CHEMBL1124955, PMID:2104936) — Percentage inhibition of the mouse arachidonic acid induced ear edema assay (AA) at a dose of 100 ug/ear
  - `Polyunsaturated fatty acid 5-lipoxygenase` (Rattus norvegicus): `IC50 = 230.0 nM` (CHEMBL3044746, no PMID) — Inhibition of 5-lipoxygenase in Rattus norvegicus Rat basophil leukemia cells (RBL) cells

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1124955, PMID:2104936; CHEMBL3044746) documents potent sub-micromolar inhibition of rat 5-lipoxygenase (IC50 = 230.0 nM in RBL cytosolic/cell assays) and 46.0% inhibition of mouse arachidonic acid-induced ear edema at 100 ug. PMID:2104936 further notes that this 2-substituted-1-naphthol series also inhibits cyclooxygenase (while the distinct phenyl analog DuP 654 entered topical trials, CHEMBL122747 itself has 0 clinical trials or human PK). Potent 230 nM 5-LOX off-target activity on a redox-active 1-naphthol scaffold blocks 15-PGDH use.
