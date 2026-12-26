<!-- task_key=pk_cmax_audit:nnmt_CHEMBL58164 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical PK & Exposure Audit: `CHEMBL58164` (Target: NNMT)

## 1. Identity & Development Status
- **Candidate ID / ChEMBL ID:** `nnmt_CHEMBL58164` / `CHEMBL58164` (`max_phase`: `null`; `first_approval`: `null`; `dosed_ingredient`: `false`)
- **PubChem CID:** `15168452` (no CAS registry number listed in PubChem)
- **IUPAC Name:** 5-chloro-4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid
- **InChIKey:** `LJWQVSYHJDFKQC-UHFFFAOYSA-N`
- **SMILES:** `O=C1CC(C(=O)O)Nc2cccc(Cl)c21`
- **Physicochemical Profile (ChEMBL / PubChem):** Formula `C10H8ClNO3`, MW `225.63` g/mol, XLogP `1.6` (ChEMBL aLogP `1.79`), TPSA `66.4` Å², HBD `2`, HBA `4` (ChEMBL `3`), rotatable bonds `1`, Lipinski Ro5 violations `0`, QED `0.76`.
- **Regulatory & Clinical Status:** Preclinical catalog compound only. No FDA or EMA drug label, no ATC classification, and **0 studies** registered on ClinicalTrials.gov (`clinical_trials_count: 0`).

---

## 2. Human Dosing & Pharmacokinetic Parameters
| PK Parameter | Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None established (never dosed clinically) | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | Not determined / no human or animal PK data | PubMed / PubChem CID `15168452` (no PK records) |
| **Plasma Protein Binding (`fu`)** | Not determined | PubMed / ChEMBL |
| **Peak Plasma `Cmax` (Total & Unbound)** | Not determined (no verified human systemic exposure) | PubMed / ClinicalTrials.gov |
| **Elimination Half-Life (`t1/2`)** | Not determined | PubMed / ChEMBL |
| **BBB Penetration (`Kp,uu` / Brain:Plasma)** | Unmeasured experimentally; carboxylic acid moiety (ionized at physiological pH 7.4) typically limits passive BBB permeation despite low MW (`225.63`) and moderate TPSA (`66.4` Å²) | PubChem physicochemical properties & kynurenic acid scaffold class (`CHEMBL1126052`) |

---

## 3. Target Potency, Exposure Margin & Clinical Trials
- **Predicted NNMT Binding:** Nominated purely via virtual screening/docking (`consensus_kcal = -8.671`, `phase = Catalog`, `md_verdict = null`). **No experimental NNMT (`nnmt`) IC50, Ki, or cellular assay data** exist for `CHEMBL58164` in ChEMBL or PubChem.
- **Verified Experimental Pharmacology (Off-Target):** ChEMBL contains 1 bioactivity record (`activity_id: 622234`, assay `CHEMBL746728`, document `CHEMBL1126052`, Carling et al., *J Med Chem* 1992, PMID `1534583`): inhibition of `[3H]glycine` binding to rat cerebral cortex/hippocampus **Glutamate NMDA receptor** (`CHEMBL1907608`) with **IC50 = 6,960 nM (6.96 µM; pChEMBL = 5.16)**.
- **Unbound `Cmax` vs. Target Potency:** Cannot achieve a verified unbound therapeutic margin (`Cmax,u / IC50` is undefined/zero in humans) because no human dosing, oral bioavailability, or plasma PK parameters exist. Even in preclinical literature (PMID `1534583`), the compound was only an in vitro SAR intermediate derived from kynurenic acid with weak micromolar NMDA glycine-site affinity (`6.96 µM`), and kynurenate-like carboxylates generally suffer from poor oral/CNS exposure without ester prodrug strategies.
- **ClinicalTrials.gov Aging / Age-Related Trials:** `0` trials found (`clinical_trials_count: 0`; no NCT IDs exist for `CHEMBL58164` or `5-chloro-4-oxo-2,3-dihydro-1H-quinoline-2-carboxylic acid`).

---

## 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL58164` is a 1992 preclinical medicinal chemistry intermediate (PMID `1534583`) with **no human clinical dosing, no FDA/EMA label, no experimental `%F`, `fu`, `Cmax`, or `t1/2`, no NCT trials, and no experimental NNMT potency data**. In addition, its ionizable carboxylic acid increases liability for low passive permeability/exposure and it carries verified micromolar NMDA receptor glycine-site binding (`IC50 = 6,960 nM`). Without validated human PK or experimental NNMT activity, chronic or even pulse systemic target engagement in humans is unsupported.