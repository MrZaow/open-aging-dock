<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4301095 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL4301095` (`CHEMBL4301095`)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `RDKKSQWSEUAZEH-UHFFFAOYSA-N` | **PubChem CID**: `145947022` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `439.56` Da | **ALogP**: `5.11` | **TPSA**: `52.65` A2 | **HBD/HBA**: `1/3` | **RotB**: `5`
- **Ro5 Violations**: `1` | **QED**: `0.601` | **Fsp3**: `0.286` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - [Salt/Parent `CHEMBL4127696`] `Transient receptor potential cation channel subfamily V member 1` (Homo sapiens): `IC50 = 1300.0 nM` (CHEMBL4118266, PMID:29887511) — Displacement of [3H]RTX from human TRPV1 expressed in HEK293 cell membranes after 60 mins by scintillation counting method
  - [Salt/Parent `CHEMBL4127696`] `No relevant target` (N/A): `solubility Not Determined` (CHEMBL4118266, PMID:29887511) — Aqueous solubility of the compound at pH 6.8 after 20 hrs by HPLC analysis
  - [Salt/Parent `CHEMBL4127696`] `Transient receptor potential cation channel subfamily V member 1` (Homo sapiens): `Activity = 2.0 %` (CHEMBL4118266, PMID:29887511) — Agonist activity at human TRPV1 expressed in CHO cells assessed as increase in capsaicin-induced intracellular calcium flux up to 1 uM by Fluo-3 AM dye based fluorescence assay relative to 1 uM capsaicin
  - [Salt/Parent `CHEMBL4127696`] `Cytochrome P450 3A4` (Homo sapiens): `Activity Not Determined` (CHEMBL4118266, PMID:29887511) — Time-dependent inhibition of CYP3A4 in human liver microsomes assessed as residual activity at 5 uM using midazolam as substrate by LC-MS/MS analysis relative to control
  - [Salt/Parent `CHEMBL4127696`] `ADMET` (N/A): `CLH Not Determined` (CHEMBL4118266, PMID:29887511) — Intrinsic clearance in human liver microsomes at 0.2 uM measured up to 45 mins by LC-MS/MS analysis

#### 4. PK/Exposure & Safety Assessment
CHEMBL4301095 itself has 0 direct ChEMBL activities, while its hydrochloride salt CHEMBL4127696 (active_chembl_id=CHEMBL4301095, CHEMBL4118266, PMID:29887511) records human TRPV1 binding IC50 = 1300.0 nM (>1 uM), 2.0% agonist calcium flux up to 1 uM, and `Not Determined` for pH 6.8 aqueous solubility, CYP3A4 time-dependent inhibition (5 uM), and HLM intrinsic clearance (0.2 uM). With Ro5=1 (ALogP 5.11), 0 PAINS/Brenk alerts, and 0 human PK parameters, exposure and ADME remain unestablished.
