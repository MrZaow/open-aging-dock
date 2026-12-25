<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109864 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL109864` (`CHEMBL109864`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** Dihydrobenzofuran thiazolidine-2,4-dione hypoglycemic analog (structurally distinct from englitazone CHEMBL17669)

### Executive Rationale
RDKit Brenk structural alert `thioester` on the thiazolidine-2,4-dione ring plus potent in vivo hypoglycemic pharmacodynamics in mice (100.0% glucose normalization at 25 mg/kg, 95.0% at 10 mg/kg, 65.0% at 5 mg/kg; CHEMBL1125908 / PMID:1992133). Note: ChEMBL verification shows CHEMBL109864 (InChIKey DTWCLKZUSOJSOU-UHFFFAOYSA-N, max_phase None) is the 5-membered dihydrobenzofuran analog, NOT phase-2 englitazone (CHEMBL17669, chromane InChIKey MVDXXGIBARMXSA-PYUWXLGESA-N).
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL109864`.

### Structural Identity Check vs. Englitazone
- `CHEMBL109864` InChIKey `DTWCLKZUSOJSOU-UHFFFAOYSA-N` (`max_phase=None`, `pref_name=None`) is a 5-membered dihydrobenzofuran analog (`O=C1NC(=O)C(Cc2ccc3c(c2)CC(Cc2ccccc2)O3)S1`) from `CHEMBL109864` source `CHEMBL1125908` (`PMID:1992133`), whereas clinical Phase 2 `ENGLITAZONE` (`CHEMBL17669`, `max_phase=2.0`, InChIKey `MVDXXGIBARMXSA-PYUWXLGESA-N`) has a 6-membered chromane ring (`O=C1NC(=O)C(Cc2ccc3c(c2)CC[C@H](Cc2ccccc2)O3)S1`).

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL109864`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `DTWCLKZUSOJSOU-UHFFFAOYSA-N`):** CID(s) `13728745`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL109864` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL109864"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `O=C1NC(=O)C(Cc2ccc3c(c2)CC(Cc2ccccc2)O3)S1`
- **MW:** 339.42 Da | **ALogP:** 3.13 | **TPSA:** 55.4 A^2
- **HBD / HBA:** 1 / 4 | **RotB:** 4 | **Rings (Arom):** 4 (2) | **Fsp3:** 0.263
- **Lipinski Ro5 violations:** 0 | **QED:** 0.9298
- **PAINS alerts:** None | **Brenk alerts:** thioester | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (9 records)
- `CHEMBL612545` Unchecked (None): `2-DG uptake stimulation = 0.91` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL612545` Unchecked (None): `2-DG uptake stimulation = 1.11` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL612545` Unchecked (None): `2-DG uptake stimulation = 1.51` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL614510` 3T3-L1 (Mus musculus): `GT fold stimulation = 1.34` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL614510` 3T3-L1 (Mus musculus): `GT fold stimulation = 1.51` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL375` Mus musculus (Mus musculus): `Glucose normalisation = 100.0 %` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL375` Mus musculus (Mus musculus): `Glucose normalisation = 95.0 %` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL375` Mus musculus (Mus musculus): `Glucose normalisation = 65.0 %` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)
- `CHEMBL375` Mus musculus (Mus musculus): `Glucose normalisation = 0.0 %` | pChEMBL=- | `CHEMBL1125908` (PMID:1992133)

### Source ChEMBL Documents
- `CHEMBL1125908` (PMID:1992133, 1991 J Med Chem): Substituted dihydrobenzopyran and dihydrobenzofuran thiazolidine-2,4-diones as hypoglycemic agents.