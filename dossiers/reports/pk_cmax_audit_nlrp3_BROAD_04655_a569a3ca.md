<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04655 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: VU0364739 -> NLRP3 (`nlrp3_BROAD_04655`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Exposure Profile
- **Clinical Status**: Strictly preclinical first-generation allosteric PLD2 chemical probe (`max_phase=null`; `0` CT.gov trials; OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu, BBB)**: **Zero human clinical dosing, oral `%F`, plasma `Cmax`, `t1/2`, human `fu`, or quantitative brain/plasma PK data** are published in EuropePMC, ChEMBL, or CT.gov. Notably, `PMID:23762931` explicitly replaced `VU0364739` with second-generation probe `ML298` because at standard in vivo exposure levels `VU0364739` inhibits both `PLD1` and `PLD2`. Physicochemical properties (`MW 446.53`, `ALogP 3.14`, `PSA 64.68 A^2`, `HBD 2`, `0` Ro5 violations, `QED 0.63`) are drug-like, yet human-translatable DMPK metrics remain absent.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1254577`)**: `max_phase=null`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` Ro5 violations, `QED 0.63`, `0` hERG records.
- **Targets vs. NLRP3**: Potent **allosteric `PLD2` inhibitor (`CHEMBL2734`, cellular `IC50 = 20.0 nM`)** with `75-fold` lower potency against **`PLD1` (`CHEMBL2536`, cellular `IC50 = 1,500 nM`; `PMID:23762931`)**, and weak SARS-CoV-2 cytopathic inhibition (`IC50 = 11,640 nM`, Vero-E6 `CC50 > 33,000 nM`, `SI = 2.84`). Zero experimental `NLRP3` bioactivity (`6` potent ChEMBL records); docking `-10.095 kcal/mol` (`STABLE_BINDER`, `1.167 A` RMSD).
- **Safety / Biology**: Beyond low Vero-E6 selectivity (`SI = 2.84`), `VU0364739` blocks Parkin-mediated mitochondrial DAG formation/mitophagy (`PMID:36256516`), disrupts `PLD2`-`GSK3beta`-`Tau` microtubule acetylation dynamics causing metaphase-I meiotic arrest and chromosome misalignment in oocytes (`PMID:40838360`), and impairs `PLD`-dependent macrophage/neutrophil signaling.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials on ClinicalTrials.gov.
- **Conclusion**: Complete absence of human and quantitative animal PK (`Cmax`/`%F`/`fu`), `20 nM` `PLD2` / `1.5 uM` `PLD1` in vivo cross-reactivity, and mitophagy/spindle liabilities confirm `PK_LOW_EXPOSURE`.