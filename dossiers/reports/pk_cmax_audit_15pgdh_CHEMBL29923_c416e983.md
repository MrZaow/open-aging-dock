<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL29923 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit — 15pgdh_CHEMBL29923 (`CHEMBL29923`)

**Verdict:** `PK_SAFETY_BLOCK` | **Target:** `15pgdh` | **Phase:** `Catalog` (ChEMBL `max_phase`: `None`)

### 1. Clinical & Human PK Coverage (Live API Verification)
- **ClinicalTrials.gov v2:** 0 studies (`query.term` for `CHEMBL29923` / synonyms).
- **OpenFDA Drug Labels:** 0 records (HTTP 404 for `CHEMBL29923`).
- **EuropePMC (PK/Clinical):** 0 hits (`hitCount: 0`); **ChEMBL Mechanisms/Indications:** 0 / 0.
- **Human PK Parameters:** Cmax = N/A (0 human data), fu = N/A, %F = N/A.

### 2. Physicochemical & RDKit Structural Alert Profile
- **PubChem CID:** `10199832` | **InChIKey:** `MPVPOTMPKLOUHZ-UHFFFAOYSA-N`
- **RDKit Descriptors:** MW = 381.38 Da, ALogP = 3.51, TPSA = 77.98 A^2, HBD = 1, HBA = 3, RotB = 3, Ro5 violations = 0, QED = 0.7541
- **Structural Alerts:** PAINS = []; Brenk = []; Extended = None in RDKit PAINS/Brenk/BMS/Dundee/Glaxo/MLSMR/SureChEMBL/NIH

### 3. Safety Block Basis & ChEMBL Bioactivities
CHEMBL29923 (PubChem CID 10199832; CAS 170570-01-1, 4-Desmethyl-3-methyl Celecoxib / Celecoxib EP Impurity A) is a potent selective human COX-2 inhibitor (IC50 = 109.65 nM, pChEMBL 6.96 in CHEMBL763870, PMID:11563921; IC50 = 110.0 nM in CHEMBL763093, PMID:9135032) vs human COX-1 (IC50 = 18100.0 nM in CHEMBL772766). Potent COX-2 blockade suppresses prostaglandin biosynthesis, directly opposing 15-PGDH inhibition while carrying coxib cardiovascular/renal toxicity.

**Verified ChEMBL Records (9 total; PMID:11563921, PMID:11814774, PMID:12383007, PMID:9135032):**
- `CHEMBL763870` (`CHEMBL1134614`): Prostaglandin G/H synthase 2 (Homo sapiens) — IC50 = 109.65 nM
- `CHEMBL769648` (`CHEMBL1135018`): Prostaglandin G/H synthase 2 (Homo sapiens) — IC50 = 110.0 nM
- `CHEMBL772766` (`CHEMBL1130002`): Prostaglandin G/H synthase 1 (Homo sapiens) — IC50 = 18100.0 nM
- `CHEMBL763093` (`CHEMBL1130002`): Prostaglandin G/H synthase 2 (Homo sapiens) — IC50 = 110.0 nM
- `CHEMBL873459` (`CHEMBL1135634`): Prostaglandin G/H synthase 1 (Ovis aries) — IC50 = 18197.01 nM
- `CHEMBL879226` (`CHEMBL1135634`): Prostaglandin G/H synthase 2 (Mus musculus) — IC50 = 109.65 nM
- *(+3 additional ChEMBL activity records verified)*