## 1. Candidate Summary & Structural Novelty
* **Compound:** TP-3654 (INN: **Nuvisertib**; ChEMBL: `CHEMBL3975308`; PubChem CID: `66598080`; CAS: `1361951-15-6`)
* **Target:** NACHT, LRR and PYD domains-containing protein 3 (**NLRP3**, `CHEMBL1741208`)
* **Physicochemical Profile:** MW `418.46` g/mol (`C22H25F3N4O`), `QED = 0.6147`, `XLogP = 4.6` (`ALogP = 5.16`, 1 Lipinski Ro5 violation), `TPSA = 62.45 Å²`, `HBD = 2`, `HBA = 5`, `RotatableBonds = 4`.
* **In Silico NLRP3 Engagement:** Consensus docking score `-9.773 kcal/mol` (`conf1 = -10.04 kcal/mol`, `conf2 = -9.505 kcal/mol`), forming `11` total contacts (`3` polar) across canonical NACHT pocket residues (`ALA227_A`, `ALA228_A`, `PRO352_A`, `PHE410_A`, `ILE411_A`, `PHE575_A`, `ARG578_A`, `GLN624_A`, `LEU628_A`, `GLU629_A`). MD simulation classifies it as `STABLE_BINDER` (`RMSD = 1.35 Å`, interaction energy `-41.76 kcal/mol`).
* **Literature & Structural Novelty:** `max_tanimoto = 0.25` vs. known NLRP3 ligands. PubMed queries (`pubmed_novelty = []` and targeted `(TP-3654 OR Nuvisertib) AND (NLRP3 OR inflammasome)`) yielded **zero** studies linking TP-3654 to direct NLRP3 binding or inflammasome inhibition. (Note: old VIP-analog imaging hits `PMID:15299065`, `11395318`, `10647612` are false-positive search matches unrelated to small-molecule TP-3654.)

---

## 2. Known Pharmacology & Off-Target Profile
* **Primary Clinical Target (PIM Kinases):** TP-3654 is an investigational, oral, ATP-competitive second-generation **PIM-1** kinase inhibitor (`CHEMBL2147`, ChEMBL Kinase-Glo `IC50 = 1.0 nM`; published biochemical `Ki = 5 nM` for PIM-1, `42 nM` for PIM-3, `239 nM` for PIM-2) with cellular inhibition of BAD Ser112 phosphorylation at `EC50 = 67 nM` (`PMID:24953177`).
* **Downstream Inflammatory Modulation:** Clinically evaluated in myelofibrosis (`PMID:42692917`, `NCT04176198`), where PIM1 blockade suppresses pro-inflammatory cytokines (e.g., IL-6) and fibrotic signaling independently of JAK inhibition. Whether any anti-inflammatory benefit involves direct NLRP3 NACHT binding remains experimentally untested.
* **Selectivity Risk:** High potency on PIM-1 (`1.0–5.0 nM`) creates a narrow or inverted selectivity window unless TP-3654 demonstrates sub-nanomolar/low-nanomolar direct NLRP3 `IC50`.

---

## 3. Oral Bioavailability, PK & Unbound Plasma $C_{\max}$ vs. Affinity
* **Preclinical Oral PK:** In Sprague-Dawley rats (10% polysorbate 20 vehicle), TP-3654 exhibits oral bioavailability `%F ≈ 39%`, `Tmax = 1 h`, and `t1/2 ≈ 4.1 h`.
* **Human Clinical PK & Dosing:** Evaluated orally in 4 clinical trials (`NCT03715504` solid tumors; `NCT04176198` myelofibrosis Phase 1/2; `NCT06389955` capsule vs. tablet relative bioavailability/food effect; `NCT07492355` food effect) at **480–720 mg QD** and **360–720 mg BID**.
* **PK Gap (Unbound $C_{\max}$ vs. Predicted Affinity):** While `-9.773 kcal/mol` qualitatively aligns with nanomolar docking affinity, **exact human plasma $C_{\max}$, AUC, human `%F`, and plasma protein binding ($f_u$) are not publicly disclosed** in peer-reviewed literature. Given its high lipophilicity (`XLogP = 4.6` / `ALogP = 5.16`), high plasma protein binding is expected, leaving unbound human $C_{\max}$ relative to putative NLRP3 `IC50` unverified.

---

## 4. Clinical Safety & Toxicology Assessment
* **Cardiac / hERG Safety:** Clean in vitro hERG profile (`IC50 > 30 µM` in CHO cells; `CHEMBL3888917` Fast Patch assay), specifically improved over first-generation PIM inhibitor SGI-1776.
* **Human Clinical Tolerability (`NCT04176198`):** No dose-limiting toxicities (DLTs) were reported up to `720 mg BID`, and some myelofibrosis responders remained on therapy `>12 months`.
* **Observed Adverse Events:** Predominantly gastrointestinal toxicity at therapeutic doses—**diarrhea (`53.2%` all grades; `5.2%` Grade 3)**, **nausea (`40.3%`; `1.3%` Grade 3/4)**, **vomiting (`29.9%`)**, fatigue/asthenia (`10.4%` Grade 2 fatigue; `2.6%` Grade 3 asthenia), transient **Grade 3 hyperbilirubinemia (`3.9%`)**, and Grade 3 thrombocytopenia (`16.9%`) / anemia (`13.0%`) in myelofibrosis patients.
* **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (conditional on wet-lab validation). Despite clean hERG (`>30 µM`) and absence of DLTs, >50% GI AE incidence at clinical doses, transient Grade 3 bilirubin elevations, and potent `1–5 nM` systemic PIM1/anti-apoptotic kinase inhibition preclude `CHRONIC_DAILY_CANDIDATE` status for healthy aging.

---

## 5. Commercial & Regulatory Status
* **CAS Verification:** `1361951-15-6` verified across PubChem (`CID: 66598080`) and reagent catalogs.
* **Availability:** Investigational Phase 1/2 drug (FDA Orphan Drug & Fast Track for myelofibrosis; EMA/MHLW Orphan Drug). **Not FDA-approved** and **not available OTC**; sold strictly for research use (e.g., MedChemExpress `HY-101126`, Selleckchem `S6774`).

---

## 6. Recommended Next Experimental Gate
1. Run direct human NLRP3 (`CHEMBL1741208`) ATPase / IL-1β cellular inflammasome `IC50` assay (macrophages/PBMCs) alongside a PIM-1 counter-screen (`CHEMBL2147`).
2. Obtain human unbound plasma $C_{\max}$ and $f_u$ at low/intermittent doses to establish whether an NLRP3-active therapeutic window exists below GI-toxic and PIM1-saturating exposures.