<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL19929 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: CHEMBL19929 -> NLRP3 (`nlrp3_CHEMBL19929`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Physicochemistry, and Human PK Gaps
- **Clinical & Regulatory Status**: Strictly preclinical alkynyl-benzimidazolone (`CHEMBL19929`, PubChem `CID 44272910`, `BDBM50140338`, `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`). Live queries returned `0` ClinicalTrials.gov trials, `0` EuropePMC hits for `CHEMBL19929`/`BDBM50140338`, and OpenFDA `404 Not Found`.
- **Human PK Parameters (`Cmax`, `%F`, `fu`, `BBB`)**: **Zero human dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or BBB/CSF PK data** exist.
- **RDKit Physicochemical & Alert Profile**: `MW 391.49`, `ALogP 4.49`, `TPSA 52.15 A^2`, `HBD 2`, `HBA 3`, `RotB 3`, `0` Ro5 violations, `QED 0.6469`, `PAINS 0`, `Brenk ['triple_bond']` (acetylenic linker).

## 2. ChEMBL Bioactivities and In Vivo Oral Failure
- **NMDA & In Vivo Oral Screening (`CHEMBL1147596`, `PMID:14980668`)**: Weak binding to rat brain **Glutamate NMDA receptor `Grin1/Grin2b` (`CHEMBL2096666`, `[3H]ifenprodil` displacement `IC50 > 1,000.0 nM`, `assay CHEMBL750405`)**. Critically, it was **`Not active`** upon oral (`p.o.`) administration in both the rat `6-OHDA` anti-Parkinsonian model (`assay CHEMBL789306`) and rat formalin neuropathic pain test (`assay CHEMBL789308`).
- **NLRP3 & Safety**: Zero experimental `NLRP3` bioactivity (`docking -9.407 kcal/mol`), zero cytotoxicity or hERG records.

## 3. Audit Conclusion
- **Conclusion**: Preclinical tool with zero human PK (`Cmax`/`%F`/`fu`), oral inactivity in two rat CNS models, `Brenk: triple_bond`, and zero `NLRP3` potency confirms `PK_LOW_EXPOSURE`.