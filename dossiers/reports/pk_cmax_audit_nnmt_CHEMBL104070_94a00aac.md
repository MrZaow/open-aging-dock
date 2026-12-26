<!-- task_key=pk_cmax_audit:nnmt_CHEMBL104070 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL104070` (Target: NNMT)

### 1. Compound & Target Profile
* **Candidate ID:** `nnmt_CHEMBL104070` (`CHEMBL104070`)
* **Chemical Name:** `3-(trifluoromethyl)benzylphosphonic acid` / `{[3-(trifluoromethyl)phenyl]methyl}phosphonic acid`
* **Verified Identifiers:** PubChem CID `9881235` | CAS `146780-09-8` | UNII `OLT4M28U3Z`
* **SMILES:** `O=P(O)(O)Cc1cccc(C(F)(F)F)c1` (Canonical: `C1=CC(=CC(=C1)C(F)(F)F)CP(=O)(O)O`)
* **Physicochemical Properties:** MW `240.12` g/mol | XLogP `1.1` (ChEMBL ALogP `2.38`) | TPSA `57.53` Å² | HBD `2` | HBA `1` | Rotatable Bonds `2` | QED `0.78` | Ro5 Violations `0`
* **Development Phase:** `Catalog` (`max_phase: null`, `oral: false`, `parenteral: false`, `topical: false`, `withdrawn_flag: false`, `black_box_warning: 0`)
* **Intended Target:** Nicotinamide N-methyltransferase (NNMT) — in silico consensus docking score `-9.094 kcal/mol` (`md_verdict: null`)

---

### 2. Human Dosing, Oral Bioavailability (%F), Cmax & BBB Audit
A combined check of FDA/EMA regulatory status, ChEMBL drug metadata, PubMed (`pubmed_pk_safety: []`, `pubmed_novelty: []`), and EuropePMC (`0` hits for exact compound identifiers) confirms that **no human pharmacokinetic, clinical pharmacology, or regulatory label data exist** for `CHEMBL104070`.

| PK Parameter | Verified Evidence / Status |
| :--- | :--- |
| **Human Oral / Clinical Dose** | **None / Not established** (`max_phase: null`; catalog screening/building-block reagent) |
| **Oral Bioavailability (`%F`)** | **Not determined in humans**; unprotected free benzylphosphonic acid (`-CH2P(=O)(OH)2`) is ionized at physiological pH, which strongly limits passive intestinal permeability without a prodrug ester |
| **Fraction Unbound (`fu`)** | **Not determined / unreported** |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Not determined / unreported** (no human or clinical PK studies) |
| **Half-Life (`t1/2`)** | **Not determined / unreported** |
| **BBB Penetration** | **Not determined / expected negligible** passively due to anionic phosphonate group at pH 7.4 |

---

### 3. Potency vs. Unbound Cmax & ClinicalTrials.gov Check
* **Measured ChEMBL Bioactivity:** Only `1` nM-scale record is indexed in ChEMBL (document `CHEMBL1128966`): inhibition of human **Prostatic acid phosphatase** (`CHEMBL2633`) with `IC50 = 88,000.0 nM` (`88 µM`, `pChEMBL = 4.06`).
* **NNMT Experimental Potency:** **None reported.** No experimental NNMT IC50, EC50, or Ki is documented in ChEMBL or peer-reviewed literature; target candidacy rests solely on virtual screening (`-9.094 kcal/mol`).
* **Exposure vs. Potency Assessment:** With zero human dosing/PK data and structurally unfavorable passive permeability for an unmasked phosphonic acid, an unbound human plasma `Cmax` capable of meaningful systemic or tissue NNMT engagement cannot be demonstrated.
* **ClinicalTrials.gov:** **`0` studies** (`clinical_trials_count: 0`, confirmed via ClinicalTrials.gov API v2 across `146780-09-8`, `CHEMBL104070`, and chemical name queries). No aging or age-related clinical trials exist.

---

### 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL104070` is an unapproved catalog phosphonic acid with no human dosing regimen, no measured `%F`, `fu`, `Cmax` (total or unbound), or BBB data, `0` ClinicalTrials.gov records, and only weak (`88,000 nM`) off-target enzymatic inhibition on record. It cannot support chronic or pulsed clinical target exposure without medicinal chemistry optimization (e.g., phosphonate prodrug) and full preclinical/clinical PK characterization.