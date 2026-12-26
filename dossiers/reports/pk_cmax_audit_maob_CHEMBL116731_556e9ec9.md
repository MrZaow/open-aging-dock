<!-- task_key=pk_cmax_audit:maob_CHEMBL116731 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL116731` (MAO-B)

## 1. Compound Identity & Regulatory Status
- **ChEMBL ID**: `CHEMBL116731` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`)
- **PubChem CID**: `633102` (InChIKey: `MTAUAWKHMHWPLS-UHFFFAOYSA-N`)
- **Chemical Name**: 7-Fluoro-3,4-dihydro-3-[4-(trifluoromethyl)phenyl]-1,9(2H,10H)-acridinedione
- **SMILES**: `O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21`
- **Physicochemical Properties** (ChEMBL / PubChem): Formula `C20H13F4NO2`, MW `375.32 g/mol`, PSA `50.19 Å²`, HBD `1`, HBA `3`, Rotatable bonds `1`, XLogP `3.3` (ChEMBL `ALogP: 5.01`, `num_ro5_violations: 1`, `QED: 0.61`).
- **Regulatory Labels (FDA/EMA)**: **None**. `CHEMBL116731` is an unapproved, preclinical catalog dihydroacridinedione (floxacrine-series analog) with no CAS registry number listed in PubChem and no ATC classification.

## 2. Human Pharmacokinetics & Oral Exposure Audit
No human pharmacokinetic studies, oral dosing regimens, or regulatory labels exist for `CHEMBL116731` across PubMed/EuropePMC, ChEMBL, or ClinicalTrials.gov:

| PK Parameter | Verified Human Value | Evidence / Notes |
| :--- | :--- | :--- |
| **Oral / Clinical Dose** | **Not established (N/A)** | Never dosed in humans; preclinical mouse studies used subcutaneous (SC) administration at 40, 160, and 640 mg/kg. |
| **Oral Bioavailability (%F)** | **Unknown / Unmeasured** | No human or mammalian oral PK studies reported; `ALogP 5.01` suggests poor aqueous solubility. |
| **Plasma Protein Binding ($f_u$)** | **Unknown / Unmeasured** | No human PPB data; high lipophilicity (`ALogP 5.01`) typically confers high PPB ($f_u \ll 0.05$). |
| **Peak Plasma $C_{max}$ (Total & Unbound)** | **0 nM (No human exposure)** | No human PK curves available (`CHEMBL116731` has 0 human clinical or PK records). |
| **Half-Life ($t_{1/2}$)** | **Unknown / Unmeasured** | No human or animal PK $t_{1/2}$ reported in indexed literature. |
| **BBB Penetration** | **Unmeasured experimentally** | PSA (`50.19 Å²`), MW (`375.32`), and HBD (`1`) fall within passive CNS-permeant boundaries, but CNS unbound exposure ($K_{p,uu}$) is completely uncharacterized. |

## 3. Target Potency vs. Human Exposure & Literature Evidence
- **Preclinical Literature**: Only one primary medicinal chemistry paper is linked to `CHEMBL116731` in ChEMBL/PubChem: Kesten SJ et al., *J Med Chem* 1992, 35(19):3429–3447 (PMID `1404226`, `CHEMBL1126276`).
- **Measured Bioactivity**:
  - **MAO-B**: `0` ChEMBL nM activity records and `0` PubChem bioassay records against human MAO-B. Potency is strictly computational (`consensus_kcal: -12.748`).
  - **Antimalarial *in vivo* assays**: Only 3 *Plasmodium berghei* mouse assays exist (`CHEMBL742795` / AID `135286`: 5 cured mice at `640 mg/kg` SC; `CHEMBL744488` / AID `140695`: +8.9 days delta mean survival time at `160 mg/kg` SC; `CHEMBL746074` / AID `140698`: +7.1 days at `40 mg/kg` SC).
- **Exposure Margin**: Because `CHEMBL116731` has never entered human testing (and even required high 40–640 mg/kg subcutaneous doses in mice), human unbound plasma and brain $C_{max}$ are **0 nM / unverified**, precluding confirmation of chronic MAO-B engagement.

## 4. ClinicalTrials.gov Check
- Queries on ClinicalTrials.gov v2 API for `CHEMBL116731`, `7-Fluoro-3,4-dihydro-3`, `acridinedione`, and `floxacrine` all returned **0 studies** (`clinical_trials_count: 0`). No aging, neurodegenerative, or Parkinson's/Alzheimer's trials exist.

## 5. Verdict
**`PK_LOW_EXPOSURE`** — `CHEMBL116731` (CID `633102`) is an unapproved preclinical antimalarial catalog dihydroacridinedione with **no human dosing, no oral %F, no measured $C_{max}$ or $f_u$, 0 MAO-B bioactivity records, and 0 clinical trials**. With zero established human oral/CNS exposure, it cannot support chronic MAO-B target engagement without full preclinical ADME/PK, solubility, and toxicology profiling.