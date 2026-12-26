<!-- task_key=red_team_audit:rock2_BROAD_00479 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Aticaprant (`BROAD_00479` / `CHEMBL1921847`) for ROCK2

### Verdict Rationale: `NEEDS_COUNTER_SCREEN`
Do **not** allocate additional GPU MD compute to `rock2_BROAD_00479` until experimental wet-lab potency and selectivity are established. While aticaprant is genuinely novel with respect to ROCK2 and exhibits acceptable human safety at `10 mg` QD, the `PROMISING_NOVEL` / `CHRONIC_DAILY_CANDIDATE` framing overlooks critical structural, pharmacokinetic, and primary-pharmacology hurdles that MD simulations cannot resolve.

---

### 1. Novelty & Structural Plausibility (`0` Experimental Kinase Hits)
- **PubMed & ChEMBL Verification:** Both the pre-fetched query and a targeted PubMed ESearch confirmed **0 hits** linking aticaprant (`JNJ-67953964`, `LY2456302`, `CERC-501`) to `ROCK2`, `ROCK1`, or Rho-kinase. ChEMBL (`CHEMBL1921847`) lists **62 activity records**—all on opioid receptors, rat ADMET, and a single weak `20,000 nM` SARS-CoV-2 assay—with **zero kinase data**.
- **Missing Kinase Hinge-Binder Motif:** The canonical SMILES (`Cc1cc(C)cc([C@@H]2CCCN2Cc2ccc(Oc3ccc(C(N)=O)cc3F)cc2)c1`, MW `418.51 Da`, `PSA = 55.56 Å²`) is a lipophilic (`alogp = 5.67`, 1 Lipinski violation) chiral pyrrolidine diphenyl-ether benzamide. It lacks a classical ATP-site hinge-binding heterocycle (such as the isoquinoline/indazole/aminopyridine scaffolds of known ROCK inhibitors). Consequently, the `-10.569 kcal/mol` consensus score and `1.352 Å` MD RMSD are at high risk of being a **non-specific hydrophobic packing artifact** rather than productive ATP-competitive ROCK2 inhibition.

### 2. PK Species Conflation & Unbound `Cmax` vs. Primary Pharmacology
- **Rat vs. Human PK Conflation:** `prior_reason` cites `F = 25%` alongside `t1/2 = 30–40 h`. ChEMBL ADMET records (`CHEMBL376`, *Rattus norvegicus*; `CHEMBL612558`) show `F = 25.4%` (`25.0%`) is **rat** oral bioavailability (`t1/2 = 1.8 h`, high clearance `CL = 89.3 mL/min/kg`), whereas `t1/2 = 30–40 h` (`Tmax = 1–2 h`, steady state in 6–8 days QD) is **human** PK.
- **Sub-Nanomolar CNS KOR Liability Wall:** Aticaprant is a potent, BBB-penetrant **kappa-opioid receptor (KOR) antagonist**:
  - **KOR (`CHEMBL237`):** `Ki = 0.949 nM`, `Kb = 0.813 nM`
  - **MOR (`CHEMBL233`):** `Ki = 22.7 nM`, `Kb = 17.4 nM` (~24-fold selectivity)
  - **DOR (`CHEMBL236`):** `Ki = 166.0 nM`, `Kb = 110.0 nM`
- **Free-Drug Exposure Realism:** Human PET studies confirm high central KOR occupancy at low clinical oral doses (`10 mg` QD in Phase 3; `2–60 mg` studied in Phase 1). Coupled with high lipophilicity (`alogp = 5.67`, implying high plasma protein binding and low unbound fraction `fu,p`), unbound plasma/brain concentrations at `10 mg` QD sit in the low-nanomolar range (~single-digit nM or lower). Unless aticaprant unexpectedly inhibits ROCK2 with single-digit nanomolar potency (`IC50 << 20 nM`), any dose escalated to reach micromolar/sub-micromolar unbound ROCK2 inhibition will **fully saturate central KOR and spill onto MOR**, invalidating peripheral/chronic ROCK2 repurposing.

### 3. Clinical Status, Safety & Regimen Critique
- **Phase 3 Discontinuation (Correction to `phase: Phase 2`):** ChEMBL records `max_phase = 3.0`. Trial `NCT06514742` (Phase 3 VENTURA program, `10 mg` adjunctive in MDD with anhedonia) is **TERMINATED** (J&J discontinued the program in March 2025 for **insufficient efficacy**, not toxicity). Trial `NCT02218775` (Phase 1) was **WITHDRAWN**, while `NCT02641028` (Phase 2 smoking) and `NCT04791332` (Phase 1 healthy Japanese) are **COMPLETED**, and `NCT07615426` (Phase 1 schizophrenia) is **RECRUITING**.
- **DILI, hERG & CNS BBB Risk:** No prominent clinical DILI signal has been flagged, and `10 mg` QD was reported safe/well-tolerated in Phase 2/3 (common AEs: headache, diarrhea, nasopharyngitis, pruritus). However, quantitative `hERG IC50` values are not curated in ChEMBL, and the basic tertiary-amine + `alogp = 5.67` scaffold poses a known hERG risk if high doses are needed. Moreover, high BBB penetration—desirable for MDD—is an **unwanted CNS off-target driver** (central KOR/MOR blockade) for systemic ROCK2 aging indications.

### 4. Vendor Access & Required Gatekeeping Experiments
- **Supply:** Verified commercially available via CAS `1174130-61-0` (MedChemExpress, Selleckchem, Cayman Chemical, InvivoChem, MedKoo).
- **Mandatory Go/No-Go Counter-Screens (Before Any Further MD):**
  1. Biochemical **ROCK2** and **ROCK1** `IC50` dose-response (`[ATP]` at `Km` and physiological `1 mM`) to test whether binding translates to catalytic inhibition.
  2. Parallel **hERG patch-clamp `IC50`** and **human `fu,p` (plasma protein binding)** to compute whether `Cmax,u / ROCK2 IC50` can compete with `KOR Ki = 0.949 nM` within tolerated clinical doses (`≤10–60 mg`).