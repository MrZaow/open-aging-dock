<!-- task_key=pk_cmax_audit:cd38_CHEMBL3309698 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK / Cmax Audit: cd38_CHEMBL3309698 (PK_LOW_EXPOSURE)

## 1. Candidate & Clinical / Regulatory Status
- **Target**: `cd38` | **Molecule**: `CHEMBL3309698` | **Source Phase**: `Catalog`
- **InChIKey**: `YFPQCPOUCQRIEH-JPYJTQIMSA-N` | **PubChem CID**: `118706035`
- **ChEMBL Development**: `max_phase=None`, `pref_name=None`, `oral=False`, `prodrug=-1`, `black_box_warning=0`
- **Human Trials & Labels**: ClinicalTrials.gov v2 = `0` studies; OpenFDA drug labels = `0` (status `404`); EuropePMC direct molecule-ID query hits = `0`.
- **Human PK Parameters**: `Cmax`: not available (0 human studies); `AUC`: not available; `fu` (fraction unbound): not available; `%F` (oral bioavailability): not available; `t1/2`: not available.

## 2. RDKit Physicochemical & Structural Alert Profile
- **Descriptors**: MW = `424.52` Da, ALogP = `3.47`, TPSA = `68.61` A^2, HBD = `0`, HBA = `4`, RotB = `4`, Formal Charge = `0`, Ro5 violations = `0`, QED = `0.6432`.
- **Structural Alerts**: PAINS: 0; BRENK: 0; ChEMBL_Dundee: 0; ChEMBL_MLSMR: 0; ChEMBL_Glaxo: 0.

## 3. Verified ChEMBL & PubChem Bioactivity / Literature Evidence
- **Glutamate NMDA receptor** (Rattus norvegicus): `IC50 > 450000.0 nM` [PMID:24974339] — Antagonist activity at NMDA receptor in Wistar rat cerebellar granule neurons assessed as inhibition of NMDA-induced intracellular calcium by Fura-2 fluorescence assay
  - EuropePMC `PMID:24974339` (2014): *Tryptophanol-derived oxazolopiperidone lactams: identification of a hit compound as NMDA receptor antagonist.*
- **PubChem BioAssay (`CID 118706035`)**: `7` total assay rows, `0` active.

## 4. PK / Safety Audit Verdict Rationale
- **Verdict (`PK_LOW_EXPOSURE`)**: Strictly a preclinical catalog molecule (`max_phase=null`, ClinicalTrials=0, OpenFDA=0) with zero human PK (`Cmax`, `fu`, `%F`) and zero target-validation/ADME measurements on `cd38`. No potent (<1 uM) cytotoxic, hERG, or severe reactive alert is documented in ChEMBL/RDKit, so systemic human exposure cannot be assumed.