<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19136 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit — `15pgdh_CHEMBL19136` (`CHEMBL19136`)

## 1. Compound Identity & Regulatory Status
- **Candidate / Target**: `15pgdh_CHEMBL19136` targeting **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)** (`15pgdh`)
- **Molecule**: `CHEMBL19136` | PubChem CID: `9948863` | InChIKey: `XFZHNLAPVOHWLM-UHFFFAOYSA-N`
- **Chemical Name**: `5-[4-(2-quinolylmethyloxy)benzyl]tetrazole` (`2-[4-(1H-tetrazol-5-ylmethyl)-phenoxymethyl]-quinoline`)
- **SMILES**: `c1ccc2nc(COc3ccc(Cc4nnn[nH]4)cc3)ccc2c1`
- **Physicochemical Properties (ChEMBL)**: Formula `C18H15N5O`, MW `317.35` g/mol, ALogP `2.92`, PSA `76.58` Å², HBD `1`, HBA `5`, 0 Lipinski Ro5 violations, QED `0.61`.
- **Clinical Phase / Regulatory Status**: `Catalog` (`max_phase: null` in ChEMBL). No INN/USAN, no FDA/EMA drug label, and no documented clinical development. Structurally distinct from clinical `(2-quinolinylmethoxy)phenyl` analogs such as **RG 7152** (selected in PMID `2157009`), **RG 12525** (PubChem CID `129044`, `C25H21N5O2`), and **WY-50295** (PubChem CID `129863`, `C23H19NO3`).

---

## 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration

| PK Parameter | Verified Human Data | Preclinical / Structural Context |
| :--- | :--- | :--- |
| **Oral / Clinical Regimen** | **None** (unapproved catalog tool compound) | Tested *in vivo* only in guinea pigs (`Cavia porcellus`) at `3–25 mg/kg` intragastric (IG) and intraduodenal (ID) (ChEMBL `CHEMBL1124940`, PMID `2104935`). |
| **Oral Bioavailability (`%F`)** | **Unknown / Not reported** | Qualitative oral pharmacodynamic activity in guinea pig LTD4-induced (`90%` inhibition at `25 mg/kg` IG; `4%` at `3 mg/kg` IG) and ovalbumin-induced (`76%` at `25 mg/kg` IG; `6%` at `10 mg/kg` IG) bronchoconstriction models (PMID `2104935`); quantitative `%F` not determined. |
| **Plasma Protein Binding (`fu`)** | **Unknown / Not reported** | Acidic tetrazole scaffold; high albumin binding is common for acidic CysLT1 antagonists, but exact `fu` for `CHEMBL19136` is unmeasured. |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Unknown / Not reported** | Zero human PK studies in PubMed/FDA/EMA databases (`N/A` total and unbound nM/µM). |
| **Half-Life (`t1/2`)** | **Unknown / Not reported** | No human or published preclinical `t1/2` reported for CID `9948863`. |
| **BBB Penetration** | **Unknown / Unmeasured** | Physicochemical metrics (`MW 317.35`, `ALogP 2.92`, `PSA 76.58 Å²`, `HBD 1`) are within Ro5 space, but ionization of the acidic tetrazole at pH 7.4 typically limits passive CNS permeation; no empirical Kp/Kp,uu data exist. |

---

## 3. Target Potency vs. Unbound Human `Cmax` & ClinicalTrials.gov Check

- **Computational Docking / MD Status**: Consensus docking score `-10.362 kcal/mol`, MD verdict `STABLE_BINDER` against 15-PGDH (`15pgdh`).
- **Experimental 15-PGDH Potency**: **None reported** in ChEMBL or PubMed.
- **Known Experimental Pharmacology (ChEMBL)**:
  - **Cysteinyl leukotriene receptor 1 (`CHEMBL5645`)**: `Ki = 275.0 nM` (`pChEMBL = 6.56`, guinea pig lung `[3H]LTD4` binding; `CHEMBL1124743`, PMID `2157009`).
  - **Cysteinyl leukotriene receptor (`CHEMBL2094254`)**: `IC50 = 1000.0 nM` (`pChEMBL = 6.00`, guinea pig parenchymal strip spasmogenic inhibition; PMID `2157009`).
- **Exposure–Potency Comparison**: Because `CHEMBL19136` lacks human dosing, `%F`, `fu`, and plasma `Cmax` measurements, unbound human `Cmax` is **unverified (effectively 0 nM clinically)** and cannot be confirmed to reach even sub-micromolar (`100–1000 nM`) target concentrations—especially given the `25 mg/kg` IG threshold required for acute bronchodilation in guinea pigs (vs. minimal `4–6%` activity at `3–10 mg/kg` IG). Moreover, any systemic exposure sufficient for micromolar 15-PGDH engagement would overlap with CysLT1 receptor antagonism (`Ki = 275 nM`).
- **ClinicalTrials.gov Audit**: **0 trials** (`clinical_trials_count: 0` for `CHEMBL19136` and CID `9948863`; no aging, age-related, or clinical PK/safety studies).

---

## 4. Conclusion & Verdict
- **Verdict**: **`PK_LOW_EXPOSURE`**
- **Rationale**: `CHEMBL19136` is a 1990 preclinical medicinal-chemistry SAR analog (`max_phase: null`, CID `9948863`) with zero FDA/EMA labeling, zero ClinicalTrials.gov records, and no human `%F`, `fu`, `t1/2`, BBB, or total/unbound `Cmax` data. With no established human PK exposure to compare against predicted 15-PGDH potency (and preclinical oral activity only at `25 mg/kg` IG in guinea pigs), clinical target coverage is unsubstantiated.