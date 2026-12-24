<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318509 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL3318509` (CHEMBL3318509)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `OVACUAFASUXHKW-UHFFFAOYSA-N` | **PubChem CID**: `118708958`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 1 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `310.42` Da | **ALogP**: `4.84` | **TPSA**: `37.3` A2
- **HBD / HBA / RotB**: `1 / 3 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.878`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `MLSMR:Ketone`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `L-lactate dehydrogenase A chain` (`CHEMBL4835`, Homo sapiens): `IC50 > 100000.0 nM` — Inhibition of human recombinant carboxy-terminal His-tagged LDHA by UV endpoint assay (PMID:25037916)

#### 4. Exposure Assessment & Next Steps
Preclinical 3-hydroxy-2-(benzylthio)-5-phenylcyclohex-2-en-1-one (`CHEMBL3318509`, `CID:118708958`) from `PMID:25037916` (2014; also indexed in EuropePMC under `PMID:36646658`, 2023) with 0 human PK/trials. RDKit descriptors show MW 310.42, ALogP 4.84, TPSA 37.30 A2, HBD 1, HBA 3, RotB 4, Ro5=0, QED 0.8780, 0 PAINS, and 0 Brenk alerts; ChEMBL lists 1 `MLSMR:Ketone` flag. In `PMID:25037916`, it was inactive against human recombinant LDHA (`CHEMBL4835`, `IC50 > 100000.0 nM`), while rat `F=45%` in that abstract was reported for a different optimized LDHA analog rather than `CHEMBL3318509`. The 2-(benzylthio)cyclohexane-1,3-dione enol core warrants prospective evaluation for metal chelation and thiol-exchange stability.

**Recommendation**: Test human 15-PGDH IC50, GSH/DTT reactivity (LC-MS), divalent metal-chelation interference, plasma fu, and mouse PK.