<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL60499 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL60499` (`CHEMBL60499` -> target `nlrp3`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL60499`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `14783928`; InChIKey: `HUOWMAKFFMEGQP-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `397.41` Da | ALogP `4.03` | TPSA `62.3` A^2 | HBD `1` | HBA `4` | RotB `2`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.6643` | PAINS: `None (0 alerts)` | BRENK: `beta-keto/anhydride`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.73` kcal/mol, Max Tanimoto `0.1839`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL760771` [B] | Target: Cyclooxygenase (`CHEMBL2095157`, Rattus norvegicus) | IC50 = 3500.0 nM (pChEMBL 5.46) | PMID:2113951 — In vitro inhibition of Prostaglandin G/H synthase pathway in rat basophilic leukemia (RBL-1) cells
- `CHEMBL619928` [B] | Target: Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL312`, Rattus norvegicus) | IC50 = 1400.0 nM (pChEMBL 5.85) | PMID:2113951 — In vitro inhibition of 5-lipoxygenase pathway in rat basophilic leukemia (RBL-1) cells
- `CHEMBL800091` [F] | Target: Rattus norvegicus (`CHEMBL376`, Rattus norvegicus) | Inhibition = 19.0 % | PMID:2113951 — % inhibition of rat foot edema (RFE) measured at the dose of 33 mg/kg po
- **PubChem BioAssay Summary (CID `14783928`):** `4` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:2113951` (1990): 1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity.

### 4. PK / Safety Conclusion
CHEMBL60499 has 0 human clinical trials, FDA records, or Cmax/fu/%F data. RDKit flags a BRENK beta-keto/anhydride reactive/instability alert, and ChEMBL records rat RBL-1 5-lipoxygenase (IC50 1400.0 nM) and cyclooxygenase (IC50 3500.0 nM) inhibition (PMID:2113951), posing pathway and stability hazards.