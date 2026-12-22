<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03472 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Pirenperone (`BROAD_03472` / `R-47465`) -> 15-PGDH (`15pgdh_BROAD_03472`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Development Status and Human PK Gaps
- **Identity & Regulatory**: Discontinued Phase 2 butyrophenone-like 5-HT2 antagonist (`CHEMBL18331`, `PREF_NAME: PIRENPERONE`, `max_phase=2.0`, `oral=false`, PubChem `CID 4847`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **PK & BBB Profile**: **Zero quantitative human `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK** were retrieved in EuropePMC. Preclinical CNS pharmacology (`PMID:3251248`, `4048012`) confirms ready BBB penetration (`0.08–0.24 mg/kg` SC attenuated central morphine analgesia; `MW 393.46`, `ALogP 3.28`, `PSA 54.68 Å²`, `0` Ro5 violations, `QED 0.62`).

## 2. ChEMBL 15-PGDH Potency vs. Severe Off-Target & hERG Blockers
- **Direct `15-PGDH` Potency (`CHEMBL1293255`)**: ChEMBL qHTS (`CHEMBL1201862`) records only weak micromolar inhibition: **`17,782.8 nM` (`pChEMBL = 4.75`)** and **`19,952.6 nM` (`pChEMBL = 4.70`)** (`~18–20 µM`; docking `-10.427 kcal/mol`).
- **60,000-Fold Off-Target & hERG Selectivity Failure**: At concentrations far below `18 µM`, pirenperone potently blocks **5-HT2** (`Ki = 0.3–0.47 nM`, `pChEMBL = 9.52–9.33`, `PMID:3543362`, `3746815`), **PKM** (`6.3 nM`), **SMN** (`17.8 nM`), **5-HT2C** (`Ki = 60 nM`), and **hERG (`CHEMBL240`: `4,466.8 nM` = `4.47 µM`)**—hitting hERG `4×` more potently than `15-PGDH`.
- **Neuroleptic Toxicity (`PMID:4048012`)**: Doses `0.1–1.6 mg/kg` caused sedation and `0.4–6.4 mg/kg` caused **catalepsy** in rats via mixed antidopaminergic/antiadrenergic/antiserotonergic neuroleptic blockade.

## 3. Audit Conclusion
- `18–20 µM` 15-PGDH potency is overwhelmed by `0.3 nM` 5-HT2 blockade, `4.47 µM` hERG inhibition, and cataleptic CNS neuroleptic toxicity (`PK_SAFETY_BLOCK`).