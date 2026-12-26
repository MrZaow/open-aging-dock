<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL18864 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: CHEMBL18864 (15-PGDH)

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** `CHEMBL18864` / PubChem CID `9948371` (`2-[[3-(2H-tetrazol-5-yl)phenoxy]methyl]quinoline`; InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**In Silico Context:** Consensus docking `-10.027 kcal/mol`, MD verdict `STABLE_BINDER`, Development Phase `Catalog` (`max_phase: null`, `dosed_ingredient: false`).

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
* **Human Clinical/OTC Dosing:** **None established.** `CHEMBL18864` has no FDA or EMA approval, no CAS registry number listed in PubChem, and no clinical development history (`max_phase: null`).
* **Oral Bioavailability (`%F`):** **Not determined in humans.**
* **Preclinical Context (PMID `2157009` / `CHEMBL1124743`):** Reported by Youssefyeh et al. (*J. Med. Chem.* 1990, 33(4):1186–1194) in an early SAR series of `(2-quinolinylmethoxy)phenyl` leukotriene receptor antagonists (prior to selection of RG 7152). In guinea pig *in vivo* models:
  * Intragastric dosing inhibited LTD4-induced bronchoconstriction by **89.0%** at `25 mg/kg` vs. **13.0%** at `3 mg/kg` (intraduodenal: **90.0%** at `25 mg/kg`).
  * Oral leukotriene-mediated anaphylaxis assay yielded a relatively high **ED50 = 145.0 mg/kg**.

## 2. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration
* **Total & Unbound `Cmax`:** **No human PK data available** (`0` PubMed PK/safety hits; `0` human studies).
* **Plasma Protein Binding (`fu`) & Half-Life (`t1/2`):** **Not determined** in humans or reported in ChEMBL/PubChem.
* **BBB Penetration:** **No experimental `Kp,uu` or brain/plasma data available.** Physicochemical properties (MW `303.32 g/mol`, `XLogP` `2.9`, `ALogP` `2.99`, `PSA` `76.58 Å²`, `HBD` `1`, `HBA` `5`, `4` rotatable bonds, `0` Lipinski violations) fall within general small-molecule oral space, but the acidic tetrazole moiety is predominantly anionic at physiological pH, which typically restricts passive blood-brain barrier permeation and favors plasma protein binding.

## 3. Potency Comparison & ClinicalTrials.gov Check
* **Known Bioactivity (ChEMBL):** Only **2** target-level nM potency records exist, both for off-target guinea pig cysteinyl leukotriene receptors:
  * `CHEMBL5645` (Cysteinyl leukotriene receptor 1, guinea pig lung): `Ki = 115.0 nM` (`pChEMBL = 6.94`)
  * `CHEMBL2094254` (Cysteinyl leukotriene receptor, guinea pig parenchymal strips): `IC50 = 200.0 nM` (`pChEMBL = 6.70`)
* **15-PGDH Potency:** **No experimental `IC50`/`Ki` against human 15-PGDH exists.** Even if 15-PGDH potency were comparable to its ~115–200 nM CysLT1 activity, there is **no verified human unbound `Cmax`** to support target coverage, and potent CysLT1 antagonism represents a primary off-target pharmacology liability.
* **ClinicalTrials.gov:** **0 studies** found for `CHEMBL18864`, its InChIKey, or chemical name (no aging or age-related trials).

## 4. Conclusion
Because `CHEMBL18864` is an unapproved preclinical catalog SAR compound (`PMID 2157009`) with **no human dosing regimen, no `%F`, no `fu`, no measured human `Cmax` (total or unbound), no BBB data, and 0 clinical trials**, chronic systemic exposure at a pharmacologically active unbound concentration in humans is unverified and unsupported (`PK_LOW_EXPOSURE`).