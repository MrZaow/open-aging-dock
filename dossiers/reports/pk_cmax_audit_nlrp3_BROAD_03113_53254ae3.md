<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03113 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-BHG712 (`BROAD_03113`) -> NLRP3 (`nlrp3_BROAD_03113`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status, Physicochemical Liabilities, and Human PK Gaps
- **Regulatory & Clinical Status**: Preclinical RTK inhibitor (`CHEMBL3752910`, PubChem `CID 16747388`, `max_phase=null`, `oral=false`; **OpenFDA = `0`**, **ClinicalTrials.gov = `0`**).
- **Human PK & Drug-Likeness Gaps**: Across `34` PubMed `[tiab]` papers (`PMID:20803239`, `PMID:25402202`, `PMID:29928781`), **zero human dosing, plasma `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF/BBB PK** exist (preclinical mouse dosing `25 mg/kg PO q3d` also inhibited `ABCC10`/`MRP7` efflux at `0.5 µM`, `PMID:25402202`, and commercial batches frequently contain regioisomer `NVPiso`, `PMID:29928781`). Poor physicochemical properties: **`MW 503.49`**, **`ALogP = 5.75`**, `PSA 97.62 Å²`, `HBD 2`, **`2` Ro5 violations**, **`QED = 0.32`**.

## 2. ChEMBL Potencies and Direct Cytotoxicity Blockers
- **ChEMBL (`CHEMBL3752910`)**: **Zero `NLRP3` bioactivity** (docking `-10.80 kcal/mol`, `md_verdict: null`). Picomolar/low-nanomolar multi-kinase inhibitor: **`EphA3` (`IC50 = 0.3 nM`, `pChEMBL = 9.52`)**, **`EphA8` (`1.2 nM`)**, **`DDR1` (`IC50 = 2.1 nM`, `PMID:39826875`)**, **`EphB2` (`2.5 nM`)**, **`EphA5` (`2.8 nM`)**, **`EphA2` (`3.0 nM`)**, **`EphB4` (`3.0 nM`)**, `ACOX3` (`Kd 3.5 nM`), `AARS` (`Kd 3.7 nM`), `EphB3` (`6.0 nM`), `EphA4` (`7.6 nM`), and Cathepsin K (`PMID:39278311`).
- **Direct Cytotoxicity Blocker**: ChEMBL records **potent mammalian cell cytotoxicity against `Vero-E6` (`CC50 = 70.0 nM`, `48 h` imaging)**, and EphB4 inhibition triggers apoptosis in MYC-activated cells (`PMID:42362505`).

## 3. Audit Conclusion
- **`70 nM` Vero-E6 cytotoxicity**, `0.3–3.0 nM` promiscuous Eph/DDR1 kinase inhibition, `2` Ro5 violations (`QED 0.32`), and zero human PK or `NLRP3` potency enforce `PK_SAFETY_BLOCK`.