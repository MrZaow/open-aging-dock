<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17533 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Clinical Exposure Audit: `15pgdh_CHEMBL17533` (`CHEMBL17533`)

## 1. Compound Identity & Regulatory Status
- **Candidate ID:** `15pgdh_CHEMBL17533`
- **ChEMBL ID / PubChem CID:** `CHEMBL17533` / `CID 14548135` (no CAS number or clinical synonym in PubChem/ChEMBL)
- **IUPAC Name:** 1,1,1-trifluoro-*N*-[3-[(quinolin-2-ylmethyl)sulfanyl]phenyl]methanesulfonamide
- **Canonical SMILES:** `O=S(=O)(Nc1cccc(SCc2ccc3ccccc3n2)c1)C(F)(F)F`
- **Physicochemical Profile:** MW `398.43` Da (`C17H13F3N2O2S2`), XLogP `4.4` (ALogP `4.79`), PSA `59.06` Å², HBD `1`, HBA `4`, rotatable bonds `5`, QED `0.63`.
- **Development Phase:** `Catalog` (`max_phase: null`, `pref_name: null`). No FDA, EMA, or other regulatory label exists.
- **Literature Provenance:** `CHEMBL17533` is a sulfur-linker (`-CH2-S-`) trifluoromethanesulfonamide derivative reported in a single 1989 Wyeth-Ayerst medicinal chemistry study (Musser et al., *J. Med. Chem.* 1989;32(6):1176–1183; PMID `2498516`; ChEMBL document `CHEMBL1124479`). In that series, the oxygen-linker analog **Wy-48,252** (*ritolukast*) was the primary lead leukotriene D4 (LTD4) receptor antagonist, while `CHEMBL17533` did not advance into clinical development.

---

## 2. Human Pharmacokinetics & Exposure Parameters
| Parameter | Verified Finding | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | **None** (not tested in humans; only 25 mg/kg PO/ID single-dose guinea pig assays) | ChEMBL `CHEMBL1124479`, PubChem `AID 76252`/`76254`/`76447`, PMID `2498516` |
| **Oral Bioavailability (`%F`)** | **Unknown / Unmeasured in humans** (qualitative oral pharmacodynamic activity at 25 mg/kg in guinea pigs) | PubChem `AID 76254`, `AID 76447` |
| **Plasma Protein Binding (`fu`)** | **Unknown / Unmeasured** (high lipophilicity `XLogP 4.4` + acidic sulfonamide suggests likely high PPB, unverified) | ChEMBL / PubChem |
| **Peak Plasma `Cmax` (Total & Unbound)** | **N/A (No human PK data)** — 0 clinical PK records (even the series lead Wy-48,252 lacks public human `Cmax` data) | PubMed / ClinicalTrials.gov |
| **Elimination Half-Life (`t1/2`)** | **Unknown / Unmeasured** in humans or animals | PubMed / ChEMBL |
| **BBB Penetration (`Kp,uu`)** | **Unknown / Unmeasured** (PSA `59.06` Å² and MW `398.4` are nominally Ro3/CNS-like, but unmeasured and potentially limited by high PPB / acidic group / thioether metabolism) | PubChem / ChEMBL |

---

## 3. Target Potency Comparison (`15-PGDH`) & ClinicalTrials.gov Check
- **In Silico Docking / MD (OpenAgingLab):** `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)` (`15pgdh`), `consensus_kcal = -10.133`, `md_verdict = STABLE_BINDER`.
- **Experimental Target Bioactivity:** **0 nM IC50/Ki/Kd records** in ChEMBL (`chembl_total_nM_records = 0`) and **0 records** against `15-PGDH` in PubChem/PubMed. Its only recorded biological data are 3 guinea pig *in vivo* % inhibition assays (`CHEMBL685980` 85% at 25 mg/kg ID; `CHEMBL680881` 97% at 25 mg/kg PO against LTD4 bronchoconstriction; `CHEMBL879035` 59% at 25 mg/kg PO against ovalbumin bronchoconstriction).
- **PK vs. Potency Gap:** With **zero human PK characterization** (unbound human `Cmax` unestablished) and **zero experimental `15-PGDH` potency measurements**, systemic or tissue target engagement in humans cannot be demonstrated. Furthermore, off-target LTD4 receptor antagonism / eicosanoid pathway modulation (and 5-LOX/COX activity seen in the parent Wy-48,252 series) would require selectivity profiling.
- **ClinicalTrials.gov Audit:**
  - `CHEMBL17533` / `CID 14548135`: **0 registered trials** (`clinical_trials_count = 0`).
  - `15-PGDH` broad query: **10 studies** found on ClinicalTrials.gov, none involving `CHEMBL17533` and none testing a small-molecule 15-PGDH inhibitor for aging (e.g., `NCT01465113` Vitamin D in Barrett's esophagus; `NCT01403103` Cholecalciferol in colorectal cancer, Withdrawn; `NCT07751263` observational/biomarker study of 15-PGDH in osteoarthritis and ankylosing spondylitis, Not yet recruiting; `NCT01425476` & `NCT01769625` breast cancer biomarker studies).

---

## 4. Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL17533` (`CID 14548135`) is a preclinical 1989 catalog/literature sulfonamide with **no FDA/EMA approval, no human clinical trials, no measured human oral bioavailability (`%F`), no plasma protein binding (`fu`), no BBB data, and no human `Cmax`**. Because human systemic exposure is completely unestablished and no experimental `15-PGDH` potency exists, chronic target coverage in humans is unachievable without full preclinical ADME/PK, toxicology, and biochemical `15-PGDH` IC50 validation.