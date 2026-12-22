# Primary Audit: TAMUZIMOD (CHEMBL5314488) vs. Soluble Epoxide Hydrolase (EPHX2 / CHEMBL2409)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` *(tentative; **chronic daily use as a geroprotector is contraindicated** by on-target S1P1R-mediated peripheral lymphopenia, and even pulsed dosing requires confirming an EPHX2 biochemical `IC50`/`Ki` well below the human immunosuppressive free `Cmax`)*
- **Target:** Bifunctional / soluble epoxide hydrolase 2 (`EPHX2` / sEH; `CHEMBL2409`; UniProt `P34913`; EC `3.3.2.10` / `3.1.3.76`)
- **Candidate:** Tamuzimod (`CHEMBL5314488`; aliases `VTX002`, `VTX-002`, `OPL-002`; PubChem CID `129143185`; CAS `2097854-81-2`; Max Phase 2)

---

## 2. Novelty & Structural Binding Assessment
- **Literature & ChEMBL Novelty:** A PubMed search combining `(tamuzimod OR VTX002 OR VTX-002 OR OPL-002)` with `(EPHX2 OR "epoxide hydrolase" OR sEH)` returned **0 publications**. In ChEMBL (`CHEMBL5314488`), there are **0 nM activity records** and **0 mechanism entries** linking tamuzimod to `CHEMBL2409` or any other target.
- **Structural Novelty:** `max_tanimoto = 0.1739` against known ChEMBL EPHX2 ligands, indicating a structurally novel scaffold relative to canonical urea/amide sEH inhibitors.
- **Docking Pose & Pocket Contacts:** Strong predicted consensus affinity (`-11.758 kcal/mol`; `conf1: -11.337 kcal/mol`, `conf2: -12.179 kcal/mol`) with **13 total contacts** (**6 polar**) engaging core sEH hydrolase pocket residues: `ASP335_A`, `ASP496_A`, `GLN384_A`, `LEU408_A`, `MET339_A`, `PHE267_A`, `PHE497_A`, `THR360_A`, `TRP336_A`, and `TRP525_A`.
- **Simulation Gap:** Molecular dynamics validation has not yet been performed (`md_verdict = null`).

---

## 3. Pharmacology, Pharmacokinetics & Exposure vs. Affinity
- **Known Primary Pharmacology:** Tamuzimod is an orally bioavailable, selective **sphingosine-1-phosphate receptor 1 (S1P1R)** modulator developed for moderate-to-severe ulcerative colitis (`PMID:39793589`, `PMID:39252206`, `NCT05156125`) and under Phase 1/2 evaluation in ALS (`NCT07287397`).
- **Physicochemical Profile:** Formula `C21H13Cl3F3N5O3`, MW `546.72 Da`, `XLogP = 5.5` (ChEMBL `ALogP = 5.69`), `PSA = 94.55 Å²`, `HBD = 1`, `HBA = 7`, rotatable bonds `4`, `QED = 0.3535`, **2 Lipinski Rule-of-5 violations** (MW > 500, LogP > 5).
- **Human PK & Unbound `Cmax` Gap:**
  - Healthy volunteer dose-proportionality (`NCT04451811`) and clinical studies (`PMID:39252206`) show oral tablet absorption, dose-proportional exposure, a half-life ($t_{1/2}$) of ~20 hours, and steady state in 4–7 days on once-daily (QD) dosing (`30 mg` or `60 mg` QD).
  - **Missing Quantitative Data:** Absolute human oral bioavailability (`%F`), exact plasma `Cmax` (`nM` / `ng/mL`), and plasma protein binding (`fu`) are **not publicly disclosed** in PubMed, ChEMBL, or ClinicalTrials.gov. Given `XLogP = 5.5`, high plasma protein binding is likely, which could markedly restrict unbound plasma `Cmax` relative to an unverified biochemical `IC50` or `Ki` at `EPHX2`.

---

## 4. Clinical Safety & Off-Target Liability
- **On-Target Immunosuppression (Primary Repurposing Barrier):** At `30–60 mg` QD, S1P1R agonism drives dose-dependent lymphocyte sequestration (~62–68% absolute lymphocyte count [ALC] reduction at `60 mg`). In `NCT05156125` (Open-Label Extension, `60 mg` QD, `n=190`), lymphopenia was reported in **55/190 (28.9%)**, nasopharyngitis in **14/190**, and upper respiratory tract infection (URTI) in **12/190**. In the 13-week induction cohort (`PMID:39793589`), URTI occurred in **9% (6/70)** on `60 mg` vs. **1% (1/70)** on placebo.
- **Hepatic & Cardiovascular Signals:**
  - In `PMID:39793589` (13-week induction), **0 cases** of AV block, bradycardia, macular edema, opportunistic infection, malignancy, or death occurred (`TEAEs`: 47% in `60 mg` and `30 mg` vs. 34% placebo).
  - However, in `NCT05156125` posted results, transaminase/GGT elevations occurred in active arms (`ALT increased` 6/190 OLE, 2/33 `60 mg` LTE, 2/37 `30 mg` LTE; `AST increased` 5/190 OLE, 2/33 `60 mg` LTE; `GGT increased` 7/190 OLE, 2/33 `60 mg` LTE, 4/37 `30 mg` LTE), alongside isolated SAEs in the `60 mg` groups (induction: `pulmonary oedema` 1/70; OLE: `myocardial infarction` 1/190, `angina unstable` 1/190, `ischaemic stroke` 1/190; **0 deaths** overall). The OLE portion of `NCT05156125` was terminated by the sponsor for non-safety reasons.
  - S1P1R class reviews (`PMID:42965874`, `PMID:39252206`) highlight class risks of liver enzyme elevation, transient bradycardia, macular edema, and drug-drug interactions.

---

## 5. CAS Verification, Availability & Next Experimental Gates
- **CAS & Availability:** CAS **`2097854-81-2`** (`CID 129143185`) is verified; tamuzimod is an **investigational clinical drug** (not FDA/EMA approved, **not commercially available OTC**).
- **Required Next Steps to Resolve Verdict:**
  1. Run biochemical `EPHX2` (`P34913`) enzymatic inhibition assay (`IC50` / `Ki` in `nM`–`uM`) and counter-screen against `S1PR1` (`EC50`) to assess whether a sub-immunosuppressive selectivity window exists.
  2. Perform MD simulation on the docked `CHEMBL2409` complex to verify pose stability (`Asp335`/`Asp496` catalytic triad engagement).
  3. Obtain human `Cmax` and unbound fraction (`fu`) to benchmark free exposure against measured `EPHX2` `IC50`.