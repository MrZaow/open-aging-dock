## Executive Summary & Regimen Classification
**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen fit:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either chronic daily or intermittent/pulsed human use)*

MK-0767 (`CHEMBL4297404`; PubChem `CID:56842109`) is a discontinued dual PPARalpha/gamma agonist originally co-developed for type 2 diabetes and dyslipidemia. Although computational docking and molecular dynamics suggest a favorable binding pose at human **15-PGDH** (`CHEMBL1293255`, `UniProt:P15428`; consensus `-10.114 kcal/mol`, MD `STABLE_BINDER` with `RMSD = 1.545 A`, interaction energy `-35.47 kcal/mol`), the candidate is **rejected on clinical safety and chemical/pharmacological grounds**: all five registered Phase 2/3 clinical trials (`NCT00543517`, `NCT00543491`, `NCT00543556`, `NCT00703690`, `NCT00543751`) were `TERMINATED` after preclinical rodent carcinogenicity studies revealed **urothelial (bladder) tumors and hemangiosarcomas**. Furthermore, `CHEMBL4297404` carries a structural annotation discrepancy (2,4-oxazolidinedione vs. the clinical 2,4-thiazolidinedione scaffold of KRP-297) and has zero experimental `15-PGDH` inhibition data.

---

## 1. Target Novelty & Chemical Identity Verification
- **Target Novelty (`15-PGDH` / `HPGD`, `CHEMBL1293255`, `UniProt:P15428`):** `0` PubMed articles link MK-0767 or KRP-297 to 15-PGDH inhibition, and ChEMBL contains `0` bioactivity records for `CHEMBL4297404` (`0` nM records on `15-PGDH`). While computationally novel (`max_tanimoto = 0.2143`, `QED = 0.7469`, `19` total / `10` polar contacts including `NAD302_A`, `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `LEU139_A`, `ILE190_A`, `ILE194_A`, `LEU191_A`, `MET213_A`), experimental enzymatic potency (`IC50`/`Ki`) against `15-PGDH` is completely unverified.
- **Database Structure Discrepancy:** `CHEMBL4297404` (PubChem `CID:56842109`, CAS `934017-32-0`, `MW 422.4 Da`, `XLogP 3.1`, `6` rotatable bonds) specifies a **2,4-oxazolidinedione** headgroup (`COc1ccc(CC2OC(=O)NC2=O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`). In contrast, clinical MK-0767 / KRP-297 (`CHEMBL24458`, `COc1ccc(CC2SC(=O)NC2=O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`; `PMID:16772365`, `PMID:15799073`) is a **2,4-thiazolidinedione (TZD)**. Thus, the docked structure represents an oxazolidinedione structural variant/misannotation rather than the clinical TZD tested in humans.

---

## 2. ChEMBL Pharmacology & Off-Target Liability
- **`CHEMBL4297404`:** `0` ChEMBL bioactivity records (`max_phase = 3.0`, `withdrawn_flag = false` in ChEMBL metadata despite clinical termination).
- **Clinical Parent KRP-297 (`CHEMBL24458`):**
  - **PPARgamma (`CHEMBL235`):** `EC50 = 800 nM` in ChEMBL (literature reporter assays report potent dual activation with a `PPARgamma:PPARalpha` potency ratio of ~`2:1`, `PMID:15120604`).
  - **PPARalpha (`CHEMBL239`):** `EC50 = 1000 nM` in ChEMBL; direct binding to human PPARalpha LBD confirmed with `[3H]KRP-297` (`PMID:10403814`).
  - **PPARdelta (`CHEMBL3979`):** Inactive (`IA`).
- **Off-Target Risk:** Repurposing a potent dual nuclear-receptor agonist (`PPARalpha/gamma`) for `15-PGDH` modulation introduces unavoidable systemic metabolic, adipogenic, and cardiovascular/fluid-retention liabilities at pharmacologically active exposures.

---

## 3. Human Oral Bioavailability, PK & Cmax vs. Predicted Affinity
- **Clinical Dosing & PK (`PMID:16542056`, `PMID:16772365`, `PMID:17322144`):**
  - Tested orally in healthy male subjects at single ascending doses (`1–80 mg`) and 14-day once-daily multiple doses (`0.3–25 mg/day`), with steady state reached at ~`8 days` and an apparent terminal `t1/2` of ~`36 hours` (`PMID:16542056`).
  - In a `[14C]MK-0767` `5 mg` oral mass-balance study (`PMID:16772365`), radioactivity recovery was ~`50%` in urine and ~`40%` in feces (`<0.5%` unchanged parent in urine, ~`14%` in feces), with intact MK-0767 accounting for `91%` of total plasma radioactivity AUC (`>96%` through `48 h`), demonstrating substantial oral absorption and low first-pass loss of parent in circulation.
  - **Metabolism & Chiral Inversion:** Cleared hepatically via CYP3A4-mediated TZD ring opening (`M22` -> `M25` -> `M16`/`M20`) and CYP2C9/CYP2C19 O-demethylation (`M28`) (`PMID:15358302`, `PMID:15229170`), alongside rapid in vivo chiral inversion at C-5 yielding a plasma `(+)-(R)/(-)-(S)` ratio of `2.0–2.5` within `8 h` (`PMID:17322144`).
- **Cmax vs. Affinity Gap:** Exact absolute oral bioavailability (`%F`) and unbound human plasma `Cmax` (`nM`/`uM`) are not reported in the indexed PubMed abstracts (`PMID:16542056`, `PMID:16772365`, `PMID:17322144`), and no `15-PGDH` `IC50`/`Ki` exists. Even if micromolar plasma concentrations were reached at `5–25 mg/day`, systemic dual `PPARalpha/gamma` engagement (`EC50 = 800–1000 nM` in ChEMBL) would occur at or below any plausible off-target `15-PGDH` exposure.

---

## 4. Clinical Safety, Carcinogenicity & Commercial Status
- **Discontinuation & Carcinogenicity:** All five Phase 2/3 studies (`NCT00543517`, `NCT00543491`, `NCT00543556`, `NCT00703690`, `NCT00543751`) are `TERMINATED`. Clinical development of MK-0767/KRP-297 was halted due to 2-year rodent carcinogenicity findings—specifically **urothelial (bladder) carcinoma** and **hemangiosarcomas** in mice and rats—consistent with early glitazar-class carcinogenicity signals.
- **Reactive Metabolite Signal:** In rats (and rat/dog/monkey liver microsomes, though not detected in human liver microsomes), MK-0767 forms an arene-oxide–derived dihydrohydroxy-S-glutathionyl conjugate excreted in bile (`PMID:15229171`).
- **CAS & Commercial Availability:** CAS `934017-32-0` (for `CID:56842109` / `CHEMBL4297404`). **Not approved, not commercially marketed, and not available OTC**; strictly abandoned post–Phase 3 termination. Because of its long `t1/2` (~`36 h`), dual PPARalpha/gamma agonism, and fatal preclinical carcinogenicity signal, MK-0767 is **ineligible for chronic or intermittent human aging repurposing**.