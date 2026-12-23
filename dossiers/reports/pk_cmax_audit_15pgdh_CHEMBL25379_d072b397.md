<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL25379 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK / Cmax Audit: `15pgdh_CHEMBL25379` (`CHEMBL25379` -> target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live Queries)
- **ChEMBL Molecule (`CHEMBL25379`):** `max_phase=None`, `oral=False`, `parenteral=False`, `topical=False`, `first_approval=None`, `black_box_warning=0`, `withdrawn_flag=False`.
- **ClinicalTrials.gov v2:** `0` studies found.
- **OpenFDA (`drug/label` & `drug/event`):** `0` records found.
- **Human PK Parameters:** 0 reported human PK datasets (`Cmax`: N/A, `fu`: N/A, `%F`: N/A, `t1/2`: N/A). PubChem CID: `12912965`; InChIKey: `LGOJCTYWHXPMQJ-AATRIKPKSA-N`.

### 2. Physicochemical & Structural Alert Profile (RDKit)
- **Descriptors:** MW `305.4` Da | ALogP `5.12` | TPSA `3.24` A^2 | HBD `0` | HBA `1` | RotB `5`
- **Drug-likeness & Alerts:** Lipinski Ro5 violations `1` | QED `0.6318` | PAINS: `None (0 alerts)` | BRENK: `None (0 alerts)`
- **Docking Context (Shard):** Phase `Catalog`, Consensus `-9.751` kcal/mol, Max Tanimoto `0.1831`.

### 3. Verified ChEMBL / PubChem Bioactivity & Literature Evidence
- `CHEMBL816117` [F] | Target: Trichophyton benhamiae (`CHEMBL346`, Trichophyton benhamiae) | MIC = 0.1 ug.mL-1 | PMID:3510297 — Antifungal activity measured against Trichophyton mentagrophytes
- `CHEMBL677707` [F] | Target: Epidermophyton floccosum (`CHEMBL612386`, Epidermophyton floccosum) | MIC = 0.1 ug.mL-1 | PMID:3510297 — Antifungal activity against Epidermophyton floccosum.
- `CHEMBL729321` [F] | Target: Microsporum canis (`CHEMBL612335`, Microsporum canis) | MIC = 0.2 ug.mL-1 | PMID:3510297 — Antifungal activity against Microsporum canis
- `CHEMBL648213` [F] | Target: Aspergillus fumigatus (`CHEMBL363`, Aspergillus fumigatus) | MIC = 25.0 ug.mL-1 | PMID:3510297 — Antifungal activity measured against Aspergillus fumigatus
- `CHEMBL809886` [F] | Target: Sporothrix schenckii (`CHEMBL612245`, Sporothrix schenckii) | MIC = 1.6 ug.mL-1 | PMID:3510297 — Antifungal activity measured against Sporothrix schenck ii.
- `CHEMBL657801` [F] | Target: Candida parapsilosis (`CHEMBL612868`, Candida parapsilosis) | MIC = 3.1 ug.mL-1 | PMID:3510297 — Antifungal activity against Candida parapsilosis.
- `CHEMBL686149` [F] | Target: Cavia porcellus (`CHEMBL369`, Cavia porcellus) | Activity = 21.0 % | PMID:3510297 — In vivo antifungal activity by topical treatment of guinea pig dermatophytosis caused by Trichophyton mentagrophytes at a dose of 0.1%
- `CHEMBL686150` [F] | Target: Cavia porcellus (`CHEMBL369`, Cavia porcellus) | Activity = 82.0 % | PMID:3510297 — In vivo antifungal activity by topical treatment of guinea pig dermatophytosis caused by Trichophyton mentagrophytes at a dose of 0.5%
- `CHEMBL686152` [F] | Target: Cavia porcellus (`CHEMBL369`, Cavia porcellus) | Activity = 100.0 % | PMID:3510297 — In vivo antifungal activity by topical treatment of guinea pig dermatophytosis caused by Trichophyton mentagrophytes at a dose of 2%
- **PubChem BioAssay Summary (CID `12912965`):** `9` recorded assay rows matching ChEMBL curation.
- **EuropePMC:** `PMID:3510297` (1986): Synthesis and structure-activity relationships of naftifine-related allylamine antimycotics.

### 4. PK / Safety Conclusion
CHEMBL25379 has 0 human clinical trials, FDA records, or systemic Cmax/fu/%F data. It is a lipophilic naftifine-like topical antifungal (MIC 0.1 ug.mL-1 against dermatophytes; topical guinea pig activity, PMID:3510297) with 1 Ro5 violation (ALogP 5.12), ultra-low TPSA (3.24 A2), and 0 PAINS/BRENK alerts.