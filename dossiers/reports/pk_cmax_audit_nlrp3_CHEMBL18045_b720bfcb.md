<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL18045 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `nlrp3_CHEMBL18045` (`CHEMBL18045`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `nlrp3_CHEMBL18045`
- **ChEMBL ID:** `CHEMBL18045` (Max Phase: `null`; First Approval: `null`; Phase: `Catalog`)
- **PubChem CID:** `14548122`
- **CAS:** None indexed (`pubchem_cas: []`)
- **SMILES:** `O=C1CS(=O)(=O)Nc2cc(OCc3ccc4ccccc4n3)ccc21`
- **Molecular Properties:** MW `354.39` g/mol (`C18H14N2O4S`), `XLogP = 2.2` (ChEMBL `alogp = 2.75`), TPSA `85.36` Å², HBD `1`, HBA `5`, rotatable bonds `3`, Ro5 violations `0`.
- **Regulatory Labels:** No FDA or EMA product label exists. `CHEMBL18045` is a preclinical medicinal chemistry compound from a 1989 leukotriene D4 (LTD4) antagonist series (`CHEMBL1124479`, PMID `2498516`, Musser et al., *J Med Chem* 1989;32(6):1176–1183).

---

## 2. Human Dosing, Oral Bioavailability (`%F`), and PK Parameters
A systematic check of ChEMBL, PubChem, PubMed, and ClinicalTrials.gov confirms **zero human clinical or pharmacokinetic data**:

| PK Parameter | Verified Human Value | Preclinical / In Silico Evidence |
| :--- | :--- | :--- |
| **Typical Oral / Clinical Dose** | **None established** (not dosed in humans) | Tested in guinea pigs at 25–50 mg/kg (`CHEMBL685980`, `CHEMBL684322`, `CHEMBL680882`) |
| **Oral Bioavailability (`%F`)** | **Unmeasured / Unknown** | Poor oral efficacy in guinea pig: **3.0%** inhibition at 50 mg/kg PO (`CHEMBL680882`) vs **78.0%** inhibition at 25 mg/kg intraduodenally (`CHEMBL685980`), suggesting poor oral absorption or gastric/first-pass loss |
| **Plasma Protein Binding (`fu`)** | **Unmeasured / Unknown** | Moderately lipophilic (`XLogP 2.2`, `alogp 2.75`); no experimental `fu` reported |
| **Total Human `Cmax`** | **Unmeasured / Unknown** | No human or animal plasma `Cmax` values published |
| **Unbound Human `Cmax`** | **Unmeasured / Unknown** | Cannot reach validated systemic exposure without clinical formulation/PK characterization |
| **Half-life (`t1/2`)** | **Unmeasured / Unknown** | No PK time-course data in PubMed or ChEMBL |
| **BBB Penetration** | **Unmeasured / Unknown** | TPSA `85.36` Å² and 1 HBD are borderline compatible with passive CNS entry, but no experimental brain/plasma (`Kp,uu`) data exist |

---

## 3. Target Potency Comparison & ClinicalTrials.gov Check
- **NLRP3 Target Activity:** `CHEMBL18045` has **0 nM bioactivity records** (`chembl_total_nM_records: 0`) against human NLRP3 or any protein target in ChEMBL. Its computational docking consensus (`-9.38 kcal/mol`, MD verdict: `STABLE_BINDER`) is unvalidated experimentally; the only recorded ChEMBL activities are organism-level guinea pig bronchoconstriction assays targeting the cysteinyl leukotriene receptor (`CHEMBL2094254`, PMID `2498516`).
- **Unbound `Cmax` vs. Potency:** Even if `CHEMBL18045` were to exhibit sub-micromolar to low-micromolar potency on NLRP3, **no human oral dose or measurable unbound plasma `Cmax` exists** to support systemic target engagement, and preclinical oral administration at 50 mg/kg yielded virtually no pharmacological effect (`3.0%` inhibition, `CHEMBL680882`).
- **ClinicalTrials.gov:** `clinical_trials_count: 0` (`clinical_trials_sample: []`). No registered trials exist for aging, inflammaging, or any other indication.

---

## 4. Audit Verdict: `PK_LOW_EXPOSURE`
`CHEMBL18045` (`CID 14548122`) is an unapproved, 1989 preclinical catalog molecule with **zero human PK data**, **zero clinical trials**, and **poor preclinical oral activity** (`3.0%` inhibition at 50 mg/kg PO vs `78.0%` at 25 mg/kg ID in guinea pig, PMID `2498516`). Because neither a human oral regimen nor systemic unbound `Cmax` is established—and preclinical oral exposure appears severely limited—it is classified as **`PK_LOW_EXPOSURE`**. Any advancement would require experimental NLRP3 biochemical/cellular IC50 validation followed by preclinical ADME/PK profiling (`%F`, `fu`, `Cmax`, `t1/2`, `Kp,uu`).