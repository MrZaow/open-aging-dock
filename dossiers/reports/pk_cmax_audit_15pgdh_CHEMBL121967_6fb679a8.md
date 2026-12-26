<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL121967 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `15pgdh_CHEMBL121967` (`CHEMBL121967`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL121967`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Molecule:** `CHEMBL121967` | **PubChem CID:** `10568740` | **BindingDB:** `BDBM50080807`
- **Name / Synonym:** `7-(4-Benzyl-piperazin-1-ylmethyl)-chromen-2-one` (`C21H22N2O2`)
- **Canonical SMILES:** `O=c1ccc2ccc(CN3CCN(Cc4ccccc4)CC3)cc2o1`
- **Development Phase:** `Catalog` (ChEMBL `max_phase: null`, `first_approval: null`, `dosed_ingredient: false`; no FDA/EMA label, no ATC code, no CAS number in PubChem).
- **Computational Profile:** Consensus docking `-10.765 kcal/mol`; MD verdict `MARGINAL_BINDER`.

## 2. Human Dosing & Clinical PK Parameters
No FDA/EMA prescribing information, OTC monograph, or human pharmacokinetic studies exist for `CHEMBL121967` in PubMed, EuropePMC, ChEMBL, or PubChem.

| PK Parameter | Observed Human Value | Source / Evidence |
| :--- | :--- | :--- |
| **Oral / Clinical Dosing Regimen** | None (preclinical catalog compound) | ChEMBL `max_phase: null`; 0 clinical studies |
| **Oral Bioavailability (`%F`)** | Not determined in humans (`N/A`) | No PK records in ChEMBL/PubMed/EuropePMC |
| **Plasma Protein Binding (`fu`)** | Not determined in humans (`N/A`) | No ADME/PPB data reported |
| **Total Human `Cmax`** | Not established (`N/A`) | No human SAD/MAD or PK studies |
| **Unbound Human `Cmax`** | Not established (`N/A`) | Cannot be calculated without human `Cmax` & `fu` |
| **Elimination Half-Life (`t1/2`)** | Not determined in humans (`N/A`) | No PK data |
| **BBB Penetration** | Unmeasured in humans | Physicochemical profile compatible with passive BBB diffusion (`MW 334.42`, `PSA 36.69 A^2`, `ALogP 3.11`, `HBD 0`) |

### Literature Context
The sole primary bioactivity record for `CHEMBL121967` (`activity_id: 708380`, `assay_chembl_id: CHEMBL671240`) is from Kesten et al., *J Med Chem* 1999;42(18):3718-3725 (DOI: `10.1021/jm990266k`, PMID `10479303`, `CHEMBL1132384`), where it was screened as a dopamine D4.2 antagonist (`Ki = 2700.0 nM`, `pChEMBL = 5.57` in CHO-K1 `[3H]spiperone` displacement). Oral rat CNS pharmacodynamic testing (`20 mg/kg PO` DOPA accumulation) in that paper was reported for a different series analog (Compound 22, `7-[(2-phenylaminoethylamino)methyl]chromen-2-one`), not for `CHEMBL121967`.

## 3. Target Potency vs. Human Exposure & ClinicalTrials.gov Check
- **Potency vs. Unbound `Cmax`:** `CHEMBL121967` has **no experimental 15-PGDH IC50/Ki** in ChEMBL or PubChem and only `MARGINAL_BINDER` MD support (`-10.765 kcal/mol`). With zero human PK data (`%F` and unbound `Cmax` unknown/absent), no clinical exposure margin over target potency can be demonstrated.
- **Off-Target Liability:** Weak dopamine D4.2 binding (`Ki = 2.7 uM`) combined with low PSA (`36.69 A^2`) indicates potential CNS off-target activity if micromolar free brain concentrations were achieved.
- **ClinicalTrials.gov:** `0` trials found for `CHEMBL121967` / `7-(4-benzylpiperazin-1-ylmethyl)chromen-2-one`. A broader ClinicalTrials.gov query for `15-PGDH` returns only indirect biomarker/expression studies (e.g., `NCT01403103`, `NCT01465113`, `NCT00923949`, `NCT01647776`, `NCT04062331`), with no trials evaluating this compound or an aging/geroprotective intervention with it.

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL121967` is an unapproved, non-clinical catalog scaffold (`max_phase: null`) with **zero human dosing, zero `%F`, and zero established total/unbound human `Cmax`**, alongside `MARGINAL_BINDER` MD performance and no experimental 15-PGDH bioactivity. Because human systemic exposure is absent/unestablished and no clinical PK exists to support chronic or pulsed target engagement, the audit concludes **`PK_LOW_EXPOSURE`**.