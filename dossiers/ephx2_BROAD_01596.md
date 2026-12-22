# Primary Scientific Audit: EMD-1214063 (Tepotinib) vs. EPHX2 (sEH)

**Task ID:** `ephx2_BROAD_01596` | **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, UniProt `P34913`)
**Candidate:** `EMD-1214063` / `MSC2156119J` / **Tepotinib** (`CHEMBL3402762`, free base; `CHEMBL4594292`, HCl salt; PubChem `CID:25171648`)
**Verdict:** `REJECTED_CLINICAL_SAFETY`
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)

---

## 1. Chemical Identity, CAS & Commercial Status
- **Verified CAS Numbers:** `1100598-32-0` (free base) and `1100598-30-8` (PubChem `CID:25171648`).
- **Physicochemical Properties:** MW `492.6 g/mol`, `XLogP = 3.4`, `RotatableBondCount = 7`, `QED = 0.3845`.
- **Commercial / Regulatory Status:** Approved prescription-only (**Rx**) antineoplastic agent (**Tepmetko**, ChEMBL `max_phase = 4.0`) indicated for metastatic non-small cell lung cancer (NSCLC) harboring *MET* exon 14 skipping alterations (`NCT01014936`, `NCT06031688`, `NCT04647838`). **Not an OTC drug, supplement, or nutraceutical.**

---

## 2. Target Novelty & In Silico Binding vs. Experimental Evidence
- **PubMed & ChEMBL Novelty:** Pre-fetched PubMed novelty query returned `0` hits linking tepotinib to `EPHX2`/`sEH` or aging via sEH. Literature and kinase selectivity profiling (`PMID:23553846`) identify no known inhibition of epoxide hydrolases, and `CHEMBL3402762` has **no experimental bioactivity** recorded against `CHEMBL2409` (UniProt `P34913`).
- **Computational Docking / MD Metrics:**
  - Consensus docking score: `-11.438 kcal/mol` (`conf1 = -11.751 kcal/mol`, `conf2 = -11.126 kcal/mol`), `max_tanimoto = 0.1856` (structurally distinct from known sEH inhibitors).
  - MD simulation: `STABLE_BINDER` (`md_rmsd_mean_A = 1.165 A`, `md_interaction_kcal = -45.35 kcal/mol`), forming 13 contacts (3 polar) with active-site residues (`ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET419_A`, `PHE497_A`, `TRP336_A`, `TRP525_A`).
- **Interpretation:** Although computationally novel as a putative sEH scaffold, its predicted binding is entirely unvalidated in vitro and is completely overshadowed by nanomolar on-target c-MET kinase pharmacology.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary On-Target Potency:** Tepotinib (`CHEMBL3402762`) is an ultra-potent, ATP-competitive inhibitor of **c-MET / Hepatocyte growth factor receptor (`CHEMBL3717`)** with biochemical `IC50 = 12.0 nM` in ChEMBL (`1.5-4 nM` in `PMID:23553846`).
- **Kinase/Proteome Selectivity:** Across ChEMBL off-target assays (`CHEMBL3830` AAK1, `CHEMBL1862` ABL1, `CHEMBL4014` ABL2, `CHEMBL4105816` ACAD10, `CHEMBL4105707` ACAD11, `CHEMBL4105892` ACADVL), `Kd = 30000.0 nM` (30 uM).
- **Translational Problem:** Any systemic concentration capable of engaging an unverified off-target like `EPHX2` (`CHEMBL2409`) will fully suppress physiological HGF/c-MET signaling, which is required for normal epithelial repair, liver regeneration, and tissue homeostasis.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Clinical Dose & Oral Bioavailability:** Standard clinical dose is **450 mg** orally once daily (equivalent to 500 mg tepotinib HCl) administered with food. Absolute oral bioavailability is **~71.6% (~72%)** in the fed state (`PMID:32221754`), with food increasing AUC ~1.6-fold and Cmax ~2-fold (`PMID:35385993`, FDA label).
- **Steady-State Exposure & Unbound Cmax:** At 450 mg QD, geometric mean total `Cmax` is **~1,291 ng/mL** (`~2.62 uM` at MW 492.6). Tepotinib is **~98% plasma protein bound** per FDA prescribing information (`fu ~ 0.02`; ChEMBL reports `PPB = 96.6%`, `Fu = 0.023-0.028`). This yields an unbound steady-state **`Cmax,u` of ~52 nM** (`~0.052 uM`).
- **Exposure vs. Affinity:** While a docking energy of `-11.438 kcal/mol` theoretically corresponds to single-digit nanomolar affinity, docking energies frequently overestimate potency by 10-1000x. Achieving `>52 nM` unbound exposure is clinically constrained by oncology dose-limiting toxicities, and `52 nM` free drug already exceeds the c-MET `IC50` (`1.5-12 nM`) by 4- to 35-fold.

---

## 5. Clinical Safety & Regimen Classification
FDA prescribing information for **Tepmetko (tepotinib)** documents severe toxicities incompatible with geroprotective repurposing:
1. **Interstitial Lung Disease (ILD) / Pneumonitis:** Severe, life-threatening, or fatal ILD/pneumonitis requiring immediate drug withholding and permanent discontinuation if confirmed.
2. **Hepatotoxicity / DILI:** Clinically significant transaminase (ALT/AST) and bilirubin elevations requiring LFT monitoring every 2 weeks for the first 3 months, dose reduction (to 225 mg QD), or permanent discontinuation.
3. **Embryo-Fetal Toxicity:** Contraindicated in pregnancy due to severe fetal harm risk.
4. **On-Target c-MET Toxicity:** Peripheral edema, hypoalbuminemia, and impaired tissue repair preclude chronic or pulsed preventive use in healthy aging adults.

**Final Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** — Fails both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` criteria due to potent nanomolar c-MET kinase blockade (`IC50 1.5-12 nM`), fatal ILD/pneumonitis risk, DILI liability, Rx oncology status, and lack of experimental `EPHX2` (`CHEMBL2409`) validation.