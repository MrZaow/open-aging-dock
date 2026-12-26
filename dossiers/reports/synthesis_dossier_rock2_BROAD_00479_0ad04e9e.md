<!-- task_key=synthesis_dossier:rock2_BROAD_00479 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: Aticaprant (`rock2_BROAD_00479`) vs. ROCK2

## 1. Candidate Summary & Structural Identity
- **Candidate:** `aticaprant` (`BROAD_00479` | synonyms: `LY2456302`, `JNJ-67953964`, `CERC-501`)
- **Primary In Silico Hypothesis:** Rho-associated protein kinase 2 (`ROCK2`, `rock2`)
- **Computational Prioritization:** Consensus docking score `-10.569 kcal/mol`; MD verdict `STABLE_BINDER` (mean RMSD `1.352 Å`).
- **Identifiers & Physicochemical Properties (Verified):**
  - **CAS Registry Number:** `1174130-61-0`
  - **PubChem CID:** `44129648` | **ChEMBL ID:** `CHEMBL1921847` (clinical max phase `3.0`)
  - **Canonical SMILES:** `Cc1cc(C)cc([C@@H]2CCCN2Cc2ccc(Oc3ccc(C(N)=O)cc3F)cc2)c1`
  - **MW:** `418.5 g/mol` | **XLogP:** `5` | **Rotatable Bonds:** `6`

---

## 2. Commercial Vendor Sourcing (<= 1 Week Delivery Target)
Aticaprant is a commercially mature clinical-stage reagent stocked off-the-shelf by major life-science vendors under CAS `1174130-61-0` (typically 2–5 business day domestic/EU courier delivery when in stock):

| Vendor | Catalog Number | Form / Purity / Solubility Notes | Priority |
| :--- | :--- | :--- | :--- |
| **Cayman Chemical** | `Item No. 35464` | Solid, `>= 98%` purity; soluble in DMSO (`~5 mg/mL`, `~11.9 mM`), EtOH (`~3 mg/mL`), DMF (`~1 mg/mL`) | Primary |
| **MedChemExpress (MCE)** | `HY-101718` (`HY-101718R` analytical std) | Research-grade inhibitor / analytical standard | Primary |
| **TargetMol** | `TQ0082` | Catalog small molecule (also distributed via Tebubio / Sigma-Aldrich marketplace) | Backup |
| **Sigma-Aldrich Marketplace** | CAS `1174130-61-0` | Sourced via partner providers (TargetMol, BLD Pharmatech, Bide Pharmatech) | Backup |

**Procurement Recommendation:** Order **5–10 mg** of `Cayman #35464` or `MCE HY-101718` with Certificate of Analysis (HPLC purity `>= 98%`, LC-MS identity). Prepare a **10 mM DMSO stock** (requires warming/sonication given `~5 mg/mL` / `~11.9 mM` solubility ceiling in DMSO) and store aliquoted at `-20 °C` to avoid freeze–thaw degradation.

---

## 3. Clinical PK, Target Engagement & Unbound Cmax vs. IC50 Feasibility

### Verified Clinical & Pharmacology Baseline
- **Known Canonical Target (`CHEMBL1921847`):** Selective, centrally penetrant kappa-opioid receptor (`OPRK1` / `CHEMBL237`) antagonist with `Ki = 0.597–0.949 nM` and `Kb = 0.813 nM`, showing `>20-fold` selectivity over MOR (`CHEMBL233`, `Ki = 16.4–22.7 nM`) and `>130-fold` over DOR (`CHEMBL236`, `Ki = 122.0–166.0 nM`).
- **Clinical Trial Landscape:** Evaluated across 5 trials in ClinicalTrials.gov, including `NCT02641028` (Phase 2 smoking behavior, `COMPLETED`), `NCT04791332` (Phase 1 healthy Japanese adult males, `COMPLETED`), `NCT07615426` (Phase 1 schizophrenia adjunctive, `RECRUITING`), `NCT02218775` (Phase 1, `WITHDRAWN`), and `NCT06514742` (Phase 3 adjunctive MDD with anhedonia at `10 mg` QD, `TERMINATED`).
- **Human PK Profile (PMID `24619932`, J Clin Pharmacol 2014):**
  - **Doses Tested:** `2–60 mg` single ascending doses (SAD) and `2, 10, 35 mg` once-daily multiple ascending doses (MAD); well tolerated with no clinically significant findings.
  - **Absorption & Elimination:** Rapid oral absorption (`Tmax ~1–2 h`); terminal half-life **`t1/2 ~30–40 h`**; dose-proportional plasma exposure; steady state reached in **`6–8 days`** of QD dosing.
- **Brain KOR Target Engagement (PMID `26628406`, J Pharmacol Exp Ther 2016):**
  - In `[11C]LY2795050` PET scans (`0.5–25 mg` single oral dose), **`10 mg`** nearly saturated brain KOR at `2.5 h` post-dose (`rmax = 93%`; plasma `IC50 = 0.58–0.65 ng/mL` [`~1.39–1.55 nM`], or `0.83 ng/mL` [`~1.98 nM`] assuming `rmax = 100%`).

### Unbound Cmax vs. ROCK2 IC50 Feasibility (Chronic vs. Pulse Regimen)
- **Critical Translational Gap:** No biochemical ROCK2 activity for aticaprant appears in ChEMBL (`CHEMBL1921847`) or PubMed; ROCK2 engagement is currently an unvalidated *in silico* repurposing hypothesis. Moreover, exact numerical human `Cmax` (`ng/mL`) and human plasma protein binding (`fu`) were not reported in the retrieved public abstracts/ChEMBL summaries.
- **Feasibility Gates:**
  1. **Go / Repurposable Window (`ROCK2 IC50 <= 10–30 nM`):** Because `10 mg` QD achieves brain KOR saturation (`EC50 < 2 nM` total plasma) and MAD up to `35 mg` QD is well tolerated with linear PK, a sub-30 nM ROCK2 binder could realistically reach unbound `Cmax / IC50 >= 1`—provided `fu` is not severely restrictive despite high lipophilicity (`XLogP = 5`). Even then, near-complete central KOR blockade will occur concurrently at any chronic dose.
  2. **Conditional / Tool-Only Window (`ROCK2 IC50 = 100 nM – 1 µM`):** Given `XLogP = 5` (likely `fu < 0.05`) and `t1/2 = 30–40 h`, achieving sustained unbound exposure above `100 nM` would push beyond typical `10–35 mg` clinical exposure, raising risks of MOR cross-occupancy (`Ki ~16–23 nM`, `~30-fold` selectivity margin; PMID `25637376`). **Pulse dosing** (e.g., intermittent `35–60 mg` single/weekly dosing) offers minimal PK advantage over chronic QD dosing because the long `30–40 h` half-life yields high peak-to-trough accumulation (`6–8 days` to steady state) rather than sharp clearance.
  3. **No-Go for Direct Repurposing (`ROCK2 IC50 > 1 µM`):** Unbound clinical `Cmax` will remain far below ROCK2 `IC50`; scaffold would require medicinal chemistry optimization to strip KOR affinity and dial in hinge-binding potency.

---

## 4. Biochemical ROCK2 IC50 / Ki Assay Protocol & Wet-Lab Pitch

### Assay Design (Tier-1 Biochemical Validation)
- **Format:** Homogeneous ADP-Glo luminescent or HTRF KinEASE-STK assay (384-well low-volume plate, `10 µL` reaction volume).
- **Enzyme:** Recombinant human **ROCK2 catalytic domain** (e.g., N-terminal GST- or His-tagged ROCK2 `aa 1–543` or `5–554`, `1–2 nM` final).
- **Substrate & ATP:** Synthetic **Long S6K peptide** (or MYPT1-derived peptide, `10–20 µM`) with **ATP set at apparent `Km(ATP)`** (`~10–40 µM` depending on enzyme lot; determine `Km` empirically in a 12-point ATP titration prior to compound profiling so `IC50` directly converts to `Ki` via Cheng–Prusoff: `Ki = IC50 / (1 + [ATP]/Km)`).
- **Assay Buffer:** `50 mM` HEPES (pH 7.5), `10 mM` `MgCl2`, `1 mM` EGTA, `0.01%` Brij-35 (or Tween-20), `2 mM` DTT, `0.1 mg/mL` BSA (`<= 0.5%` final DMSO across all wells).
- **Dose-Response Layout:** 10-point 3-fold serial dilution of aticaprant starting at **`30 µM` top concentration** (`30 µM` down to `1.5 nM`, technical triplicates), pre-incubated with ROCK2 for `15 min` at room temperature prior to ATP/substrate initiation (`30–45 min` reaction at `25 °C`). Include detergent-sensitivity check (`0.01%` vs `0.1%` Triton X-100) if weak micromolar inhibition is observed to rule out colloidal aggregation (`XLogP = 5`).

### Reference Inhibitors, QC & Counter-Screens
- **Reference Controls (Parallel Plate Controls):**
  - **Pan-ROCK Control:** `Y-27632` (expected biochemical `IC50`/`Ki` `~100–300 nM`).
  - **ROCK2-Selective Control:** `belumosudil` (`KD025`; expected ROCK2 `IC50 ~60–105 nM`, ROCK1 `IC50 ~3–24 µM`).
- **Plate QC Acceptance:** **`Z'-factor >= 0.5`** (target `>= 0.7`), signal-to-background `>= 5:1`, and reference `IC50` within `2-fold` of historical control range.
- **Mandatory Counter-Screens (if ROCK2 `IC50 <= 1 µM`):**
  1. **ROCK1 Isoform Selectivity Screen:** Identical assay using recombinant human **ROCK1** catalytic domain (`~92%` kinase-domain identity with ROCK2) at `Km(ATP)` to quantify the `ROCK1 / ROCK2` selectivity ratio alongside belumosudil.
  2. **Orthogonal Cell-Based Target Engagement (if sub-100 nM):** Phospho-MYPT1 (`Thr696`/`Thr853`) or phospho-MLC2 Western/HTRF in human fibroblasts or VSMCs (`0.1–10 µM` aticaprant), paired with human plasma protein binding (`RED` equilibrium dialysis `fu`) to resolve the unbound `Cmax / IC50` margin.

### Decision-Gate Wet-Lab Pitch
> **Pitch:** For `< $350` in reagent cost and `1 week` turnaround (`Cayman #35464` or `MCE HY-101718`), run a single 384-well 10-point ROCK2 biochemical curve (`30 µM` top, ATP at `Km`) benchmarked against `Y-27632` and `belumosudil`. If aticaprant achieves **`ROCK2 IC50 <= 100 nM`** with detergent-insensitive Hill slope (`~1.0`), immediately advance to the **ROCK1 counter-screen** and **human `fu` equilibrium dialysis** to test whether its `10–35 mg` Phase 2/3 clinical exposure supports translational ROCK2 repurposing; if `IC50 > 1 µM`, close out the hit as a computational false positive or structure-guided starting point rather than a direct repurposing candidate.