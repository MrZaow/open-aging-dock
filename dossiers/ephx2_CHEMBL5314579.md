# Tier 1 Primary Audit: ZILURGISERTIB (`CHEMBL5314579`) for Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Classification:** `INTERMITTENT_PULSE_ONLY`
- **Candidate Identity:** Zilurgisertib (`INCB000928`, `CHEMBL5314579`, PubChem `CID 138628908`, CAS `2173389-57-4`), an investigational oral Phase 2 selective ALK2 (`ACVR1`) inhibitor developed by Incyte.
- **Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, `UniProt P34913`), a bifunctional enzyme whose C-terminal epoxide hydrolase domain degrades anti-inflammatory epoxyeicosatrienoic acids (EETs) and promotes cellular senescence, ER stress, and inflammaging.
- **Rationale:** While zilurgisertib demonstrates strong consensus docking (`-11.557 kcal/mol`), low structural similarity to known sEH ligands (`max_tanimoto = 0.2473`), key catalytic-site contacts (`ASP335_A`, `GLN384_A`, `TRP336_A`, `TRP525_A`), and robust human oral PK, there is **zero experimental EPHX2 biochemical validation**, **no MD simulation (`md_verdict: null`)**, and potent **18–23 nM ALK2 primary pharmacology** that alters hepcidin/iron homeostasis and BMP-SMAD signaling.

---

## 2. Target Novelty & In Silico Binding Assessment
- **Literature Novelty:** PubMed queries returned **0 prior publications** linking zilurgisertib/`INCB000928` to `EPHX2`/`sEH`.
- **Scaffold Novelty:** `max_tanimoto = 0.2473`, indicating a structurally distinct chemotype relative to canonical urea/amide-based sEH inhibitors.
- **Docking & Pocket Engagement:**
  - Consensus affinity: **`-11.557 kcal/mol`** (`conf1 = -11.626 kcal/mol`, `conf2 = -11.488 kcal/mol`), corresponding to a rough thermodynamic estimate of ~3–7 nM *if* translated into true binding (unvalidated).
  - Binding interactions: **13 total contacts** (1 polar), engaging `ASP335_A` (catalytic triad nucleophile), `GLN384_A`, `LEU408_A`, `LEU499_A`, `MET339_A`, `MET419_A`, `PHE381_A`, `PHE497_A`, `TRP336_A`, and `TRP525_A`.
  - **Gap:** `md_verdict`, `md_rmsd_mean_A`, and `md_interaction_kcal` are all `null`; stability of the docked pose in the `EPHX2` tunnel remains unverified.

---

## 3. Known ChEMBL Pharmacology & Off-Target Liability
Zilurgisertib is a potent, selective **ALK2 (`CHEMBL5903`)** inhibitor (`PMID: 41256990`):
- **Activin receptor type-1 / ALK2 (`CHEMBL5903`):** `IC50 = 18.0–23.0 nM` (`pChEMBL 7.64–7.75`)
- **Activin receptor type-1-like / ACVRL1 (`CHEMBL5311`):** `IC50 = 323.0 nM` (`pChEMBL 6.49`)
- **BMPR1A (`CHEMBL5275`):** `IC50 = 914.0 nM` (`pChEMBL 6.04`)
- **BMPR1B (`CHEMBL5476`):** `IC50 = 3,300.0 nM` (`pChEMBL 5.48`)
- **TGF-beta receptor type-1 (`CHEMBL4439`):** `IC50 = 6,280.0 nM` (`pChEMBL 5.20`)

**Repurposing Implication:** At any systemic exposure required to engage `EPHX2`, zilurgisertib will potently inhibit **ALK2 (`IC50` 18–23 nM)**, suppressing BMP/SMAD signaling and reducing hepcidin expression. While therapeutic in fibrodysplasia ossificans progressiva (FOP) and inflammatory anemia, chronic systemic hepcidin suppression and BMP perturbation pose non-trivial iron-overload and tissue-homeostasis risks in normoferremic aging adults.

---

## 4. Human Pharmacokinetics, Bioavailability & Exposure Margin
- **Physicochemical Profile:** `MW = 502.6 g/mol`, `XLogP = 3.4`, `RotatableBondCount = 5`, `QED = 0.5771` (`PubChem CID 138628908`).
- **Clinical Oral PK (`PMID: 39652202`):** Evaluated in Phase 1 healthy volunteers (SAD `10–500 mg`; MAD `50–400 mg` QD and `300 mg` BID).
  - Rapid oral absorption (`Tmax = 2.0–4.1 h`) with more-than-dose-proportional exposure (`AUC`, `Cmax`).
  - Geometric mean total **`Cmax` = `32.0 nM` (10 mg) to `2,460 nM` (500 mg)**.
  - Terminal half-life **`t1/2` ≈ `27.8 h`** (range ~23–31 h), supporting once-daily or intermittent schedules.
  - Plasma unbound fraction **`fu` ≈ `37%`** (moderate aqueous solubility and permeability).
- **Unbound `Cmax` vs. Affinity:** Estimated unbound `Cmax` spans **`~11.8 nM` (10 mg)** to **`~910 nM` (500 mg)**—readily exceeding ALK2 `IC50` (`18–23 nM`) and the hypothetical `EPHX2` affinity window, though `EPHX2` `IC50`/`Ki` is entirely unmeasured. Dedicated renal and hepatic impairment PK studies are published (`PMID: 41360500`).

---

## 5. Clinical Safety, Commercial Status & Regimen Fit
- **Clinical Development:**
  - `NCT05090891` (Phase 2 PROGRESS, FOP): `RECRUITING`.
  - `NCT04455841` (Phase 1/2, anemia in myeloproliferative disorders): `COMPLETED`.
  - `NCT04582539` (Phase 1/2, MDS or multiple myeloma): **`TERMINATED`**.
- **Safety Profile:** Generally well tolerated in Phase 1/2 with predominantly mild-to-moderate AEs (headache, upper respiratory tract infection, arthralgia, epistaxis, nausea). Dedicated concentration-QTc analysis (`PMID: 41127889`) excluded clinically relevant QTc prolongation (`>10 ms`) up to `300 mg` BID, with only a mild dose-dependent heart-rate effect.
- **Commercial / OTC Status:** Investigational Phase 2 asset (not FDA/EMA approved, **not OTC**; research-grade chemical supply only under CAS `2173389-57-4`).
- **Regimen Classification (`INTERMITTENT_PULSE_ONLY`):** Although `t1/2` (~27.8 h) and clean QTc safety permit oral dosing, potent `18–23 nM` ALK2/hepcidin/BMP inhibition and unverified `EPHX2` activity preclude recommendation as a chronic daily aging intervention (`CHRONIC_DAILY_CANDIDATE`) without selective `EPHX2` profiling.

---

## 6. Recommended Next Steps
1. Run MD simulation (`md_verdict`) on the `CHEMBL5314579`–`EPHX2` (`UniProt P34913`) complex to verify pose stability around `ASP335_A`.
2. Perform biochemical `EPHX2` epoxide hydrolase inhibition assay (`IC50`/`Ki`) and compare selectivity against `ALK2` (`IC50 = 18–23 nM`).
3. Review termination rationale for `NCT04582539` and iron/ferritin safety readouts from `NCT04455841`.