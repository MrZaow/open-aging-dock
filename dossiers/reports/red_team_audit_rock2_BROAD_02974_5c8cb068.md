<!-- task_key=red_team_audit:rock2_BROAD_02974 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: Nebivolol (`BROAD_02974`) on ROCK2 (`CHEMBL2973`)

**Candidate:** `rock2_BROAD_02974` | **Compound:** Nebivolol (`CHEMBL434394`, `PubChem CID 71301`, CAS `99200-09-6` / `118457-14-0`)
**Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`)
**Computational Inputs:** `consensus_kcal = -9.975 kcal/mol` (Tanimoto `0.2571`), `md_verdict = STABLE_BINDER`, `md_rmsd_mean_A = 2.284`
**Audit Verdict:** `DOWNGRADE_RISK` — **Halt further GPU MD compute.** Despite a stable MD pose, systemic ROCK2 engagement is pharmacologically unreachable in humans due to potent $\beta_1$-adrenergic blockade (`AC50 = 3.0 nM`), `hERG` liability (`IC50 = 316.23 nM`), and a >280-fold unbound exposure gap.

---

## 1. PubMed Novelty & Target Validation

* **Zero Direct ROCK2/ROCK1 Biochemical Data:** ChEMBL records **0 bioactivities** for `CHEMBL434394` against `ROCK2` (`CHEMBL2973`) or `ROCK1` (`CHEMBL3231`), and no kinase-panel IC50/Ki confirms direct ATP-competitive binding.
* **Existing Indirect Literature Precedent (`PMID 23603323`):** Nebivolol is already published as modulating Rho-kinase signaling in vascular cells (*2014*, endothelial cells [ECs] and smooth muscle cells [SMCs]). However:
  * The study used **200 µM (`200,000 nM`)** nebivolol in vitro — over **1,000,000×** human unbound clinical `Cmax`.
  * In ECs, Rho-kinase activity decreased only transiently (0–1 h) before rebounding (>3 h) alongside actin cytoskeleton polymerization and eNOS/NO activation; sustained decreases (1–24 h) occurred in SMCs. This reflects downstream actin/RhoA/NO pathway cross-talk rather than validated direct ROCK2 kinase inhibition.
* **ClinicalTrials.gov (`5` trials sampled):** `NCT01248338`, `NCT00999752`, `NCT07513883`, `NCT01885988`, and `NCT01605370` all evaluate cardiovascular/endothelial/hypertension or heart failure endpoints, with no ROCK2-directed or geroprotective trials.

---

## 2. Oral Bioavailability, Metabolism & Unbound PK vs. Affinity Realism

* **Physicochemical Profile (`PubChem CID 71301`):** MW `405.4` g/mol, `XLogP = 3`, `6` rotatable bonds, basic amine (`pKa = 8.22`).
* **Oral Absorption & CYP2D6 First-Pass (`FDA/DailyMed`):**
  * **Extensive Metabolizers (EMs):** Mean absolute oral bioavailability (`%F`) is **~12%** due to extensive hepatic first-pass metabolism (CYP2D6 oxidation/N-dealkylation and direct glucuronidation). `Tmax ≈ 1.2–4 h`, `t1/2 = 12–19 h`.
  * **Poor Metabolizers (PMs):** Bioavailability is **nearly complete** with minimal first-pass clearance (`t1/2 = 30–56 h`; AUC 23–30× higher than EMs).
* **Plasma Protein Binding:** **~98%** bound (primarily albumin; ChEMBL `Fu = 0.02`).
* **Unbound `Cmax` vs. Predicted Affinity:**
  * At 10 mg/day repeat dosing: EM total `Cmax ≈ 3.5 ng/mL` (`8.6 nM`) → **unbound `Cmax ≈ 0.17 nM`** (`~0.07–0.09 nM` at 5 mg/day, matching the prior estimate). PM total `Cmax ≈ 32 ng/mL` (`78.9 nM`) → **unbound `Cmax ≈ 1.58 nM`**.
  * Converting `consensus_kcal = -9.975 kcal/mol` via $\Delta G = RT \ln K_d$ yields a theoretical $K_d \approx 48\text{ nM}$ — **~280× higher than EM unbound `Cmax`** (and **~30× higher than PM unbound `Cmax`**). Given the low Tanimoto similarity (`0.2571`) to known ROCK2 ligands and the `200 µM` concentration required in `PMID 23603323`, true biochemical `IC50` is likely micromolar, widening the deficit to >1,000–10,000×.
* **Delivery Reformulation Will Not Rescue:** Liposomal, phytosome, or sublingual delivery cannot overcome the therapeutic ceiling because the dose-limiting constraint is not gut absorption (`%F` is already near-complete in PMs), but potent systemic $\beta_1$ antagonism.

---

## 3. Regimen Fit, Off-Target Profiling & Clinical Safety

* **On-Target $\beta_1$ Ceiling & Polypharmacology (ChEMBL `CHEMBL434394`):**
  * `ADRB1` (`CHEMBL213`): **`AC50 = 3.0 nM`** (`pChEMBL = 8.52`) — ~16× more potent than the optimistic `48 nM` predicted ROCK2 `Kd`.
  * `ADRB2`: **`AC50 = 70.0 nM`** (risk of bronchospasm/vasoconstriction at supratherapeutic exposure).
  * `5-HT1A`: `AC50 = 140.0 nM`; `SERT`: `AC50 = 750.0 nM`.
* **hERG / Cardiac Safety (`CHEMBL240`):** ChEMBL reports `hERG` **`IC50 = 316.23 nM`** (`pChEMBL = 6.50`), `AC50 = 830.0 nM` (`pChEMBL = 6.08`), and `6,309.57 nM` (`pChEMBL = 5.20`), plus `Nav1.5` `IC50 = 6.31–7.94 µM`. Safe at standard clinical unbound concentrations (`0.07–1.58 nM`), but pushing unbound plasma levels toward `≥50–300 nM` for ROCK2 occupancy directly encroaches on hERG QT-prolongation risk.
* **Hepatotoxicity (DILI):** LiverTox classifies nebivolol as very low likelihood of clinically apparent DILI; ChEMBL lists `HepSE = 0.0` and `DILI_Concern = Ambiguous-Dili-Concern` (`DILI_severity_class = 3.0`), with `black_box_warning = 0` (FDA approved 2007).
* **Regimen Classification:** Approved **`CHRONIC_DAILY_CANDIDATE`** only at 5–40 mg/day for hypertension/cardiovascular indications; **unsuitable for `INTERMITTENT_PULSE_ONLY`** high-dose ROCK2 repurposing due to acute $\beta_1$/$\beta_2$ hemodynamic toxicity (bradycardia, hypotension, AV block) and hERG encroachment.

---

## 4. Lab & OTC Access

* **CAS Identifiers:** `99200-09-6` (nebivolol free base), `118457-14-0` (racemic/dl-nebivolol).
* **Commercial Availability:** **Prescription-only (Rx) generic drug** (`availability_type = 1`, FDA approved 2007), **not OTC** and not a dietary supplement; widely available from standard chemical vendors for biochemical assay testing.

---

## 5. Red-Team Recommendation

Downgrade `rock2_BROAD_02974` (`DOWNGRADE_RISK`) and **do not allocate additional GPU MD compute**. Even though MD classifies the docked pose as `STABLE_BINDER` (`RMSD 2.284 Å`), clinical repurposing of nebivolol as a ROCK2 inhibitor is blocked by its `3.0 nM` $\beta_1$ ceiling, `316 nM` hERG liability, and `0.17 nM` EM unbound `Cmax`. Only if an independent scaffold-hopping interest exists should a single cheap biochemical `ROCK2` `IC50` counter-screen (up to 10 µM) be run before archiving.