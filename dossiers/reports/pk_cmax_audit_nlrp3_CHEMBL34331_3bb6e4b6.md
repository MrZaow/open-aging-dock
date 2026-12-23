<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL34331 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: nlrp3_CHEMBL34331 (Target: nlrp3)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL34331`):** `max_phase = None`, `pref_name = None`, PubChem CID `10340350` (Synonyms: CHEMBL34331, NEIURIYDQMKXIG-UHFFFAOYSA-N, 2-[4-Hydroxy-3-(3-methylbut-2-enyl)phenyl]-8,8-dimethyl-2,3-dihydropyrano[2,3-f]chromen-4-one, (S)-2-(4-Hydroxy-3-(3-methylbut-2-en-1-yl)phenyl)-8,8-dimethyl-2,3-dihydropyrano[2,3-f]chromen-4(8H)-one).
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Labels:** 0 labels found.
- **EuropePMC:** 0 direct hits for `CHEMBL34331`. (Supplementary query for synonym `shinflavanone`: ClinicalTrials.gov = 0, OpenFDA = 404, EuropePMC = 50/22 network-pharmacology hits with 0 human PK/Cmax data.)
- **Human PK Parameters:** 0 reported human PK studies, `Cmax = N/A`, `fu = N/A`, `%F = N/A`.

### 2. RDKit Physicochemical & Structural Alert Profile
- **InChIKey:** `NEIURIYDQMKXIG-UHFFFAOYSA-N`
- **Descriptors:** MW = `390.48` Da, ALogP = `5.792`, TPSA = `55.76` A^2, HBD = `1`, HBA = `4`, RotB = `3`, Ro5 violations = `1`, QED = `0.6739`.
- **Structural Alerts:** PAINS = `0`; BRENK = `1 (isolated_alkene)`.

### 3. ChEMBL Bioactivities (10 records)
- NON-PROTEIN TARGET (unspecified): Inhibition = 48.3 % [CHEMBL1131718 / PMID:10360751] — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 0.37 ug/ml.
- NON-PROTEIN TARGET (unspecified): Inhibition = 54.1 % [CHEMBL1131718 / PMID:10360751] — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 1.11 ug/ml.
- NON-PROTEIN TARGET (unspecified): Inhibition = 62.2 % [CHEMBL1131718 / PMID:10360751] — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 3.33 ug/ml.
- NON-PROTEIN TARGET (unspecified): Inhibition = 78.1 % [CHEMBL1131718 / PMID:10360751] — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at conc. 10.00 ug/ml.
- NON-PROTEIN TARGET (unspecified): IC50 = 0.7 ug.mL-1 [CHEMBL1131718 / PMID:10360751] — Ability to inhibit the resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3.
- NON-PROTEIN TARGET (unspecified): CC50 = 16.8 ug.mL-1 [CHEMBL1131718 / PMID:10360751] — Cytotoxicity of compound was measured on osteoclastic cells.
- Unchecked (unspecified): No. of pits = 74.0 unitless [CHEMBL1131718 / PMID:10360751] — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 0.37 ug/ml concentration
- Unchecked (unspecified): No. of pits = 68.0 unitless [CHEMBL1131718 / PMID:10360751] — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 1.11 ug/ml concentration
- Unchecked (unspecified): No. of pits = 54.0 unitless [CHEMBL1131718 / PMID:10360751] — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 3.33 ug/ml concentration
- Unchecked (unspecified): No. of pits = 32.0 unitless [CHEMBL1131718 / PMID:10360751] — Bone resorption pits formation by osteoclast-like cell(OCL) induced by 1-alpha,25-dihydroxy vitamin D3 at 10 ug/ml concentration

### 4. Exposure & Safety Assessment
Direct cellular cytotoxicity on osteoclastic cells (CC50 = 16.8 ug/mL vs bone resorption IC50 = 0.7 ug/mL; selectivity index 24, PMID:10360751), combined with an RDKit BRENK alert (isolated_alkene) and high lipophilicity (ALogP = 5.792, Ro5 1), constitutes a safety and developability block.