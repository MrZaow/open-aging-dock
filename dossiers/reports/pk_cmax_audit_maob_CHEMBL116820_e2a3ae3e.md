<!-- task_key=pk_cmax_audit:maob_CHEMBL116820 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: `CHEMBL116820` (Target: MAO-B)

## 1. Executive Verdict: `PK_LOW_EXPOSURE`
`CHEMBL116820` (PubChem CID `10595449`; BindingDB `BDBM50052923`; *N*-[4-(2,3-dihydro-1,4-benzoxazine-4-carbonyl)phenyl]-2-methylbenzamide) is a **preclinical catalog/SAR compound** (`max_phase = null`, `dosed_ingredient = false`, no FDA/EMA approval, no CAS entry in PubChem). No human dosing regimen, oral bioavailability (`%F`), plasma protein binding (`fu`), peak plasma concentration (`Cmax`), half-life (`t1/2`), or experimental blood–brain barrier (BBB) penetration data exist in public regulatory labels, PubMed, or ClinicalTrials.gov. Consequently, human unbound exposure at Monoamine Oxidase B (MAO-B) is unestablished (`N/A`), yielding a verdict of **`PK_LOW_EXPOSURE`**.

---

## 2. Compound & Physicochemical Profile
| Parameter | Value | Source |
| :--- | :--- | :--- |
| **ChEMBL / PubChem / BindingDB** | `CHEMBL116820` / CID `10595449` / `BDBM50052923` | ChEMBL, PubChem |
| **Molecular Formula / MW** | `C23H20N2O3` / `372.42` g/mol (`372.4`) | ChEMBL, PubChem |
| **Canonical SMILES** | `Cc1ccccc1C(=O)Nc1ccc(C(=O)N2CCOc3ccccc32)cc1` | ChEMBL |
| **Lipophilicity** | `XLogP = 3.9` (PubChem); `ALogP = 4.29` (ChEMBL) | PubChem, ChEMBL |
| **TPSA / HBD / HBA / RotB** | `58.64` Å² / `1` / `3` / `3` | ChEMBL |
| **Rule of 5 / QED** | `0` violations / `0.75` | ChEMBL |
| **Development Phase** | `Catalog` (`max_phase: null`, `first_approval: null`) | ChEMBL |

---

## 3. Human PK, Dosing & BBB Assessment
* **Typical Human Oral / Clinical Dosing Regimen:** **None (`N/A`)** — never dosed in humans; no FDA/EMA label or OTC monograph exists.
* **Oral Bioavailability (`%F`):** **Unknown (`N/A`)** — not determined in humans or published preclinical PK. The compound originates from a 1996 medicinal chemistry SAR paper by Ogawa et al. (*J. Med. Chem.* 1996, 39(18):3547–3555; `PMID 8784453`; ChEMBL document `CHEMBL1129629`) investigating nonpeptide vasopressin V2/V1a antagonists. In that series, oral activity and clinical advancement were reported for a distinct benzazepine derivative bearing an alkylamino solubilizing substituent (compound `31b`), whereas the neutral 2,3-dihydro-1,4-benzoxazine analog `CHEMBL116820` did not advance.
* **Peak Plasma `Cmax` (Total & Unbound) & `fu`:** **Unknown (`N/A`)**. High lipophilicity (`ALogP 4.29`) paired with a neutral bis-amide scaffold and zero basic/acidic ionizable groups suggests poor aqueous solubility and high plasma protein binding (low `fu`), further limiting plausible unbound exposure if formulated without extensive enabling excipients.
* **Half-Life (`t1/2`) & BBB Penetration:** **Unknown (`N/A`)**. Although bulk physicochemical descriptors (`MW 372.42`, `TPSA 58.64` Å², `HBD 1`, `XLogP 3.9`) sit within passive CNS-permeant guidelines, there are no experimental brain-to-plasma (`Kp` / `Kp,uu`) measurements or efflux (P-gp/BCRP) data for `CHEMBL116820`.

---

## 4. Target Potency vs. Exposure & ClinicalTrials.gov
* **Target (`maob`, Monoamine oxidase B):** Consensus docking score is `-12.178 kcal/mol` (`md_verdict: null`), but **zero experimental MAO-B bioactivity records** exist in ChEMBL or PubMed (`pubmed_novelty: []`, `pubmed_pk_safety: []`).
* **Verified ChEMBL Bioactivities (Off-Targets in *Rattus norvegicus*):**
  * `CHEMBL3766` (Vasopressin V2 receptor, rat kidney, assay `CHEMBL818806`): `IC50 = 4,100 nM` (`4.1 µM`, `pChEMBL = 5.39`).
  * `CHEMBL2868` (Vasopressin V1a receptor, rat liver, assay `CHEMBL820170`): `IC50 = 7,700 nM` (`7.7 µM`, `pChEMBL = 5.11`).
* **Exposure-to-Potency Comparison:** Because human oral dose, `%F`, `fu`, and `Cmax` are completely absent (`0` / `N/A`), unbound human plasma and brain `Cmax` cannot be shown to exceed any plausible target potency for MAO-B, nor is there a known human therapeutic window separating putative MAO-B activity from weak micromolar vasopressin V1a/V2 antagonism.
* **ClinicalTrials.gov:** `0` registered trials (`clinical_trials_count: 0`, `clinical_trials_sample: []`) in aging or any other indication.

---

## 5. Audit Conclusion
`CHEMBL116820` is an uncharacterized preclinical SAR entry from a 1996 vasopressin antagonist screen (`PMID 8784453`) with **no human PK, no clinical trials, no experimental MAO-B data, and unestablished unbound `Cmax`**. Without preclinical ADME/PK (microsomal stability, kinetic solubility, Caco-2/PAMPA, `fu`, rodent PK & `Kp,uu`) and *in vitro* human MAO-B `IC50` validation, human exposure is unachievable/unverified (**`PK_LOW_EXPOSURE`**).