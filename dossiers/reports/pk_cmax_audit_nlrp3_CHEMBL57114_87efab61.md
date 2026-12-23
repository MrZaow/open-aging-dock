<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL57114 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: nlrp3_CHEMBL57114 (Target: nlrp3)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Clinical & Regulatory Status (Live HTTP Verification)
- **ChEMBL Molecule (`CHEMBL57114`):** `max_phase = None`, `pref_name = None`, PubChem CID `44301134` (Synonyms: CHEMBL57114, BDBM50128487, [(2R,4S)-6-Fluoro-4-(4-fluoro-phenylamino)-2-methyl-3,4-dihydro-2H-quinolin-1-yl]-p-tolyl-methanone).
- **ClinicalTrials.gov v2:** 0 studies found.
- **OpenFDA Drug Labels:** 0 labels found.
- **EuropePMC:** 0 direct hits for `CHEMBL57114`.
- **Human PK Parameters:** 0 reported human PK studies, `Cmax = N/A`, `fu = N/A`, `%F = N/A`.

### 2. RDKit Physicochemical & Structural Alert Profile
- **InChIKey:** `RAUUISLVMFNBHF-ZHRRBRCNSA-N`
- **Descriptors:** MW = `392.45` Da, ALogP = `5.865`, TPSA = `32.34` A^2, HBD = `1`, HBA = `2`, RotB = `3`, Ro5 violations = `1`, QED = `0.605`.
- **Structural Alerts:** PAINS = `0`; BRENK = `0`.

### 3. ChEMBL Bioactivities (3 records)
- Ecdysone receptor (Aedes aegypti): Fold induction = 91.0 unitless [CHEMBL1136529 / PMID:12749904] — Fold induction of ecdysone-dependent transactivation in mammalian cell line expressing Aedes aegypti ecdysone receptor at 33 uM
- Ecdysone receptor (Aedes aegypti): EC50 = 870.0 nM, pChEMBL 6.06 [CHEMBL1136529 / PMID:12749904] — Effective concentration for ecdysone-dependent transactivation in mammalian cell line expressing Aedes aegypti ecdysone receptor
- Ecdysone receptor (Aedes aegypti): Rel Max FI = 0.67 unitless [CHEMBL1136529 / PMID:12749904] — Ratio of maximal ecdysone-dependent transactivation in cell line expressing Aedes aegypti ecdysone receptor compared to cpd2

### 4. Exposure & Safety Assessment
Preclinical/catalog compound with 0 human PK, Cmax, fu, or %F data and high lipophilicity (ALogP = 5.865, 1 Ro5 violation; TPSA = 32.34 A^2). ChEMBL records only Aedes aegypti ecdysone receptor transactivation (EC50 = 870.0 nM, pChEMBL 6.06, PMID:12749904) with 0 human target assays.