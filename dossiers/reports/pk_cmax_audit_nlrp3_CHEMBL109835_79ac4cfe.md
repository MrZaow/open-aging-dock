<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL109835 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL109835` (`CHEMBL109835` -> target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL109835`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `484083`; InChIKey: `VXILSZMOXKJFRU-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `403.46` Da | ALogP `3.47` | TPSA `81.48` A^2 | HBD `0` | HBA `4` | RotB `4`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.668` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.732` kcal/mol, Max Tanimoto `0.1899`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL687226` [F] | Target: Human betaherpesvirus 5 (`CHEMBL371`, Human betaherpesvirus 5) | IC50 = 8000.0 nM (pChEMBL 5.10) | PMID:10966740 — Concentration required to reduce viral plaque formation by Human Cytomegalovirus (HCMV) (strain AD-169) in MRC-5 cells
- `CHEMBL715601` [F] | Target: MRC5 (`CHEMBL614181`, Homo sapiens) | CC50 = 62000.0 nM | PMID:10966740 — Concentration required to reduce MRC-5 cell growth by 50%
- **PubChem BioAssay Summary (CID `484083`):** `4` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:10966740` (2000): Benzothiadiazine dioxide dibenzyl derivatives as potent human cytomegalovirus inhibitors: synthesis and comparative molecular field analysis.

### 4. PK / Safety Conclusion
CHEMBL109835 has 0 human trials, FDA entries, or Cmax/fu/%F data. ChEMBL reports weak anti-HCMV activity (IC50 8000.0 nM) and weak MRC-5 host cell cytotoxicity (CC50 62000.0 nM, PMID:10966740). RDKit shows 0 Ro5 violations and 0 PAINS/BRENK alerts, with uncharacterized systemic PK.