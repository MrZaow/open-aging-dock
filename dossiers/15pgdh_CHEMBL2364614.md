# Primary Scientific Audit: Liafensine (`CHEMBL2364614`) vs. 15-PGDH (`CHEMBL1293255`)

## 1. Executive Summary & Verdict
* **Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (explicitly favored over `CHRONIC_DAILY_CANDIDATE` due to potent CNS monoaminergic off-target engagement and long half-life; not `REJECTED_CLINICAL_SAFETY` as human Phase 1/2b safety is acceptable at 1–2 mg/day).
* **Rationale:** Liafensine (`BMS-820836` / `DB104`) exhibits strong *in silico* binding to the aging gerozyme 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `UniProt:P15428`; consensus docking `-10.433 kcal/mol`, `STABLE_BINDER` MD with `RMSD = 1.007 Å`, interaction energy `-35.64 kcal/mol`) and complete novelty for this target. However, no experimental 15-PGDH enzymatic (`IC50`/`Ki`) or cellular PGE2 data exist, while clinical dosing is capped at **1–2 mg/day** because liafensine is a single-digit nanomolar triple monoamine reuptake inhibitor (`IC50 = 1.1–8.8 nM`) that already achieves ~80% brain SERT occupancy at 0.5 mg/day (`PMID:25116481`).

---

## 2. Target Novelty & *In Silico* Evidence
* **Aging Target:** `15-PGDH` (`HPGD`, `UniProt:P15428`, `CHEMBL1293255`).
* **Literature Novelty:** PubMed queries combining `liafensine` / `BMS-820836` with `15-PGDH`, `HPGD`, or aging returned **0 publications** (`pubmed_novelty = []`). Structural similarity to known 15-PGDH ligands is low (`max_tanimoto = 0.175`).
* **Structural Interaction:** Consensus docking (`-10.433 kcal/mol`; `conf1: -10.644`, `conf2: -10.222`) predicts `14` contacts (`1` polar) across `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, PHE185_A`, and cofactor `NAD302_A`, remaining stable in MD (`1.007 Å` mean RMSD).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
According to ChEMBL (`CHEMBL2364614`), liafensine is a high-potency triple monoamine reuptake inhibitor (SNDRI):
* **Serotonin transporter (SERT, `CHEMBL228`):** `IC50 = 1.1 nM` (`pChEMBL = 8.96`)
* **Dopamine transporter (DAT, `CHEMBL238`):** `IC50 = 5.7 nM` (`pChEMBL = 8.24`)
* **Norepinephrine transporter (NET, `CHEMBL222`):** `IC50 = 8.8 nM` (`pChEMBL = 8.06`)

Human PET imaging confirmed **82 ± 8% striatal SERT occupancy** after a single 3 mg dose (`PMID:24337079`) and **~80% steady-state striatal SERT occupancy** plus **14–35% DAT occupancy** at just **0.5 mg/day** (`NCT00892840`, `PMID:25116481`). Any repurposing for 15-PGDH inhibition would face severe CNS serotonergic, noradrenergic, and dopaminergic off-target engagement unless 15-PGDH potency is comparable to or stronger than SERT (`~1 nM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Gap
* **Physicochemical Profile:** PubChem `CID:58212050`, MW `366.5 g/mol`, `XLogP = 3.7`, `2` rotatable bonds, `QED = 0.5691`.
* **Human Clinical PK (`PMID:24337079`, `PMID:25116481`):**
  * **Oral Dosing:** Evaluated at `0.025–5 mg` (SAD) and `0.1–4 mg QD` (14-day MAD); Phase 2b therapeutic doses are **1–2 mg once daily (QD)** (`NCT05113771`, `PMID:40928787`; `NCT01309945`, `NCT01369095`, `PMID:25961781`).
  * **Absorption & Half-Life:** Oral absorption achieves median `Tmax = 4.0–7.2 h` and long terminal elimination `t1/2 = 34–57 h` (single dose) and `44–74 h` (multiple dose, supporting QD dosing).
  * **Metabolism & Excretion:** Primarily cleared via hepatic **CYP3A4** (minor CYP1A1/2, CYP2C9/19, CYP2D6), with ~62% fecal and ~21% urinary excretion.
* **Bioavailability (%F) & Unbound `Cmax` vs. Predicted Affinity:** Exact absolute human oral `%F` and plasma protein binding (`fu`) are not disclosed in public peer-reviewed reports. At clinical doses (`1–2 mg QD`), total plasma `Cmax` is in the **low ng/mL (low nM)** range, implying sub-nanomolar to low-nanomolar unbound `Cmax,u` given `XLogP = 3.7`. Even if docking (`-10.433 kcal/mol`) translates to ~`20 nM` affinity—and docking frequently overestimates true `IC50` by 10–100×—unbound plasma concentrations at tolerable human doses (`≤2–4 mg/day`) are unlikely to robustly inhibit peripheral 15-PGDH without triggering CNS monoaminergic saturation.

---

## 5. Clinical Safety, Regulatory & Commercial Availability
* **Clinical Safety Profile:** Across Phase 1 (`NCT00892840`, `PMID:24337079`, `PMID:25116481`), a Thorough QT study (`PMID:25904041`), and three Phase 2b TRD trials (`PMID:25961781`, `NCT05113771`, `PMID:40928787`), liafensine was generally well tolerated at `0.5–4 mg/day`:
  * **hERG / Cardiac:** Wide `>400×` margin between *in vitro* hERG `IC50` and free human plasma concentration; **no QT/QTc prolongation** at therapeutic (`2 mg`) or supratherapeutic (`4 mg`) doses, though **dose-dependent heart rate increases** were observed (`PMID:25904041`).
  * **Hepatotoxicity / DILI & Tolerability:** No DILI, cytotoxicity, or black-box warning signals identified. Common AEs were mild-to-moderate (nausea, headache, constipation, insomnia, anxiety); AE discontinuation in ENLIGHTEN (`NCT05113771`, `PMID:40928787`) was `4.0%` vs `14.1%` placebo. Earlier BMS Phase 2b studies (`PMID:25961781`) failed superiority over duloxetine/escitalopram (leading to termination of `NCT01361555`), whereas Denovo Biopharma's *ANK3*-biomarker-guided `NCT05113771` met its primary MADRS endpoint (`-4.4`, `P = 0.006`).
* **Regimen Fit (`INTERMITTENT_PULSE_ONLY`):** Chronic daily (`CHRONIC_DAILY_CANDIDATE`) repurposing in non-depressed aging populations is inappropriate given ~80% SERT occupancy at `0.5 mg/day` and dose-dependent tachycardia. If experimental validation confirms nanomolar 15-PGDH potency, only an `INTERMITTENT_PULSE_ONLY` regimen could be considered (further constrained by the long `44–74 h` half-life).
* **CAS & Availability:** Verified CAS **`1198790-53-2`**. Liafensine is an **unapproved investigational Phase 2b drug** (`ChEMBL max_phase = 2.0`, `first_approval = None`; FDA Fast Track for *ANK3*-positive TRD in Oct 2024). It is **not commercially available as a prescription or OTC product**, only as a specialty research chemical.

---

## 6. Critical Next Experiments
1. Biochemical human recombinant `15-PGDH` (`UniProt:P15428`) enzymatic inhibition assay (`IC50`/`Ki`) and thermal shift / SPR validation.
2. Determination of human plasma protein binding (`fu`) and exact unbound `Cmax,u` at `1–2 mg` to evaluate the `15-PGDH` vs. SERT (`1.1 nM`) selectivity window.