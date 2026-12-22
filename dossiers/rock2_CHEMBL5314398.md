# Tier 1 Primary Audit: GRC-6211 (`CHEMBL5314398`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or unmonitored intermittent pulse repurposing until unpublished Phase 2 human safety/PK data and experimental ROCK2 potency are established)*
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`, EC `2.7.11.39`)
- **Candidate:** **GRC-6211** (`CHEMBL5314398`, PubChem CID `138393987`, CAS `1166398-35-1`, `C22H20FN3O2`, MW `377.42`)

GRC-6211 is a discontinued Phase 2 oral **TRPV1** (`CHEMBL4794`) antagonist originally co-developed by Glenmark Pharmaceuticals and Eli Lilly for pain and bladder overactivity. While docking yields a strong predicted affinity for `ROCK2` (`-10.344 kcal/mol`) on a structurally novel scaffold (`max_tanimoto = 0.25`), **zero experimental ROCK2 bioactivity (`IC50`/`Ki`), zero MD validation (`md_verdict: null`), and zero human PK/safety datasets** exist in public repositories, and systemic TRPV1 antagonists carry well-known on-target hyperthermia and thermo-hypoalgesia risks.

---

## 2. Target Novelty & Structural Docking Assessment
- **PubMed & ChEMBL Novelty:** Completely novel against `ROCK2` (`O75116`). Pre-fetched and live queries returned **0 PubMed records** linking GRC-6211 or CAS `1166398-35-1` to `ROCK2`, **0 ChEMBL activity records** (`chembl_total_nM_records = 0`, no reported `nM` or `uM` `IC50`/`Ki` values), and a low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.25`).
- **Docking & Binding Pocket Contacts:** Consensus docking score is **`-10.344 kcal/mol`** (`conf1: -10.003 kcal/mol`; `conf2: -10.685 kcal/mol`) with **9 pocket contacts** (`ALA119_A, ASP232_A, ILE98_A, LEU221_A, MET169_A, MET172_A, PHE384_A, TYR171_A, VAL106_A`) and **2 polar interactions**, engaging canonical ROCK2 ATP-binding hinge/DFG-region residues (`MET172_A`, `TYR171_A`, `ASP232_A`, `VAL106_A`).
- **Simulation Gap:** Molecular dynamics validation has not yet been performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 3. Known Pharmacology & Off-Target Profile
- **Primary Clinical Mechanism:** Potent, selective small-molecule antagonist of **Transient Receptor Potential Vanilloid 1 (TRPV1)** (`CHEMBL4794`, ChEMBL `max_phase: 2`, mechanism refs `PMID:19010489`, `PMID:21804597`).
- **Preclinical Literature:** Demonstrated oral efficacy in animal models of cystitis, bladder overactivity, and detrusor overactivity (`PMID:19010489`, `PMID:22037502`) and was reviewed among clinical TRPV1 analgesic candidates (`PMID:19481638`).
- **Off-Target Liability:** No kinome-wide selectivity or experimental `ROCK2` inhibition (`IC50`/`Ki`) data are deposited in ChEMBL. Even if GRC-6211 binds `ROCK2`, potent systemic **TRPV1 antagonism** will act as a dominant primary/off-target pharmacological liability at clinically active exposures.

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Physicochemical Profile:** Drug-like (`MW 377.42`, `XLogP 3.6`, `ALogP 4.94`, `PSA 63.25 Å²`, `HBA 3`, `HBD 2`, `RotatableBondCount 2`, `0` Lipinski Ro5 violations, `QED 0.6647`).
- **Human Oral %F, Dose & Unbound Cmax:** **Missing / unpublished.** Although GRC-6211 is orally active in rodents (`PMID:19010489`), human oral bioavailability (`%F`), gut-liver first-pass clearance, Phase 2 clinical doses, plasma protein binding, and unbound human plasma `Cmax` were never disclosed publicly prior to program suspension (`clinical_trials_count = 0` on ClinicalTrials.gov).
- **Cmax vs. Predicted Affinity:** Because both human unbound `Cmax` (`nM`/`uM`) and experimental `ROCK2` `IC50`/`Ki` are unknown, target engagement margin cannot be calculated.

---

## 5. Clinical Safety, Discontinuation & Commercial Status
- **Development Discontinuation:** Eli Lilly and Glenmark suspended Phase 2 clinical development of GRC-6211 (reported October 2008) for osteoarthritis pain.
- **Safety Risks:** First-generation systemic TRPV1 antagonists are constrained by mechanism-based **hyperthermia** (core body temperature elevation) and **thermo-hypoalgesia** (impaired noxious heat perception / burn risk), creating a narrow therapeutic index (`PMID:19481638`). Specific human Phase 1/2 safety data (hERG, DILI, QT, exact temperature shift) for GRC-6211 remain proprietary and unverified. No FDA black-box warning exists (never approved); not an industrial chemical.
- **CAS & Availability:** CAS **`1166398-35-1`** verified via PubChem (`CID 138393987`). **Not approved and NOT available OTC**; restricted to preclinical research-grade supply.

---

## 6. Recommended Next Steps (If Retained for Screening)
1. **Experimental Biochemical Assay:** Run a biochemical `ROCK2` (`O75116`) kinase inhibition assay (`IC50`/`Ki`) alongside `ROCK1` selectivity and `TRPV1` counter-screening.
2. **Molecular Dynamics:** Execute MD simulation to verify pose stability (`MET172_A`/`ASP232_A` H-bonding) prior to any wet-lab investment.
3. **Safety Gate:** Because TRPV1 antagonism drives dose-limiting hyperthermia, any repurposing would require `ROCK2` potency (`IC50`) substantially below `TRPV1` functional `IC50`, or scaffold modification to abolish TRPV1 activity.