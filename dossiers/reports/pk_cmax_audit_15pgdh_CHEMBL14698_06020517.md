<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14698 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL14698` (`15pgdh_CHEMBL14698`)

## 1. Candidate Summary & Regulatory Status
- **Candidate ID**: `15pgdh_CHEMBL14698`
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Molecule**: `CHEMBL14698` / PubChem `CID 54681279` (InChIKey: `VENKRQMGDZPEIV-UHFFFAOYSA-N`, CAS: none registered in PubChem)
- **Chemical Name**: 3-(benzylsulfanyl)-4-hydroxy-6-(2-methylphenyl)-2H-pyran-2-one
- **SMILES**: `Cc1ccccc1-c1cc(O)c(SCc2ccccc2)c(=O)o1`
- **Development Phase**: `Catalog` (ChEMBL `max_phase`: `null`, `dosed_ingredient`: `false`, `first_approval`: `null`, `black_box_warning`: `0`)
- **In Silico Screen**: Consensus docking `-10.171 kcal/mol`, MD verdict `STABLE_BINDER`

---

## 2. Human Dosing, Bioavailability & Clinical PK Parameters
No FDA/EMA drug label, OTC monograph, or PubMed clinical/preclinical pharmacokinetic studies exist for `CHEMBL14698` (`pubmed_novelty = []`, `pubmed_pk_safety = []`; PubMed exact compound search returned `0` hits).

| Parameter | Verified Human Value | Evidence / Source |
| :--- | :--- | :--- |
| **Oral / Clinical Dose** | **N/A** (never dosed in humans) | ChEMBL `max_phase: null`; no FDA/EMA approval |
| **Oral Bioavailability (`%F`)** | **N/A** (unmeasured) | No human or animal PK records in PubMed/ChEMBL |
| **Plasma Protein Binding (`fu`)** | **N/A** (unmeasured) | Lipophilic 4-hydroxy-2-pyrone (`ALogP 4.61`) |
| **Total Peak Plasma `Cmax`** | **N/A** (`0` clinical exposure) | No human PK studies |
| **Unbound Peak Plasma `Cmax,u`** | **N/A** (`0` clinical exposure) | Cannot be derived without human `Cmax` and `fu` |
| **Half-Life (`t1/2`)** | **N/A** (unmeasured) | No PK data |
| **BBB Penetration** | **N/A** (unmeasured) | Physicochemical: MW `324.40`, PSA `50.44 Å²`, XLogP `4.4`, HBD `1`, HBA `4`, RTB `4`, Ro5 violations `0`, QED `0.71` |

*Physicochemical note*: Although `CHEMBL14698` obeys Lipinski's Rule of 5 with moderate polarity (`PSA 50.44 Å²`), it contains a lipophilic `3-benzylsulfanyl` enolic 4-hydroxy-2-pyrone core (`ALogP 4.61`, `XLogP 4.4`), which has not been characterized for metabolic stability (e.g., sulfoxidation, glucuronidation), solubility, or human ADME/toxicity.

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **Experimental Target Potency (`15-PGDH`)**: **Unmeasured.** No biochemical or cellular `IC50`/`Ki` data against `15-PGDH` exist in ChEMBL or PubMed.
- **Known ChEMBL Bioactivity**: Only **1** activity record (`CHEMBL763239`, document `CHEMBL1149949`, Vara Prasad et al., *Bioorg. Med. Chem. Lett.* 1996, 6(10):1133–1138, DOI `10.1016/0960-894X(96)00185-0`), reporting weak *in vitro* inhibition of HIV-1 protease (`CHEMBL243`) with `IC50 = 14,160.0 nM` (`14.16 µM`, `pChEMBL = 4.85`).
- **Unbound `Cmax` vs. Potency Ratio**: **Indeterminate / Zero clinically achievable margin.** Because `CHEMBL14698` has no human PK data (`Cmax,u` unavailable) and no experimental `15-PGDH` `IC50`, target engagement in humans cannot be demonstrated.
- **ClinicalTrials.gov**:
  - **Compound (`CHEMBL14698`)**: `0` registered trials (`clinical_trials_count = 0`).
  - **Target (`15-PGDH`)**: Target queries on ClinicalTrials.gov identify only Vitamin D3 / cholecalciferol expression-biomarker trials (e.g., `NCT01403103` [withdrawn, colorectal cancer] and `NCT01465113` [completed, Barrett's esophagus]), with no clinical trials of `CHEMBL14698` or small-molecule `15-PGDH` inhibitors in aging/sarcopenia found in the queried records.

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL14698` is an unapproved, preclinical catalog compound originally explored in 1996 as a weak (`14.16 µM`) HIV-1 protease scaffold (`CHEMBL1149949`). It lacks any human dosing regimen, `%F`, `fu`, `Cmax`, `t1/2`, BBB measurements, clinical trials, or experimental `15-PGDH` potency data. Consequently, clinically reachable unbound systemic exposure is **absent / unestablished** (`PK_LOW_EXPOSURE`), requiring *in vitro* `15-PGDH` enzymatic validation, microsome/hepatocyte ADME profiling, and preclinical PK before any translational progression.