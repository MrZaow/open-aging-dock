<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL264055 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `nlrp3_CHEMBL264055` (`CHEMBL264055` -> target `nlrp3`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL264055`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `44289446`; InChIKey: `RFTUWUSCHKVPJN-UHFFFAOYSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `422.55` Da | ALogP `4.41` | TPSA `73.8` A^2 | HBD `2` | HBA `5` | RotB `3`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `0` | QED `0.7686` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.695` kcal/mol, Max Tanimoto `0.1948`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL753482` [F] | Target: Heligmosomoides polygyrus (`CHEMBL612662`, Heligmosomoides polygyrus) | Reduction = 0.0 % | PMID:2033588 — Anthelmintic activity ( in Vivo ) in mouse, as percentage reduction of Nematospiroides dubius at 250 PPM
- **PubChem BioAssay Summary (CID `44289446`):** `1` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:2033588` (1991): Synthesis and anthelmintic activity of 3'-benzoylurea derivatives of 6-phenyl-2,3,5,6-tetrahydroimidazo[2,1-b]thiazole.

### 4. PK / Safety Conclusion
CHEMBL264055 has 0 human clinical trials, FDA records, or Cmax/fu/%F data. ChEMBL reports only an inactive mouse anthelmintic assay (0.0% H. polygyrus reduction at 250 PPM, PMID:2033588). RDKit shows 0 Ro5 violations, QED 0.7686, and 0 PAINS/BRENK alerts, with unverified mammalian exposure.