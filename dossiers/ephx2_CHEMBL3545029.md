# Tier 1 Primary Audit: ABT-288 (`CHEMBL3545029`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
* **Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit:** **`INTERMITTENT_PULSE_ONLY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` geroprotection without biochemical separation from H3R antagonism; requires experimental EPHX2 `IC50`/`Ki` and MD stability validation)*
* **Compound Identity:** ABT-288 (`CHEMBL3545029`, PubChem CID `24743471`, CAS `948845-91-8`), MW `372.5 g/mol`, XLogP `3`, `3` rotatable bonds, QED `0.7087`.

ABT-288 is a discontinued Phase 2 **histamine H3 receptor ($H_3R$) antagonist** developed by Abbott/AbbVie for cognitive disorders. While it exhibits strong consensus docking (`-11.095 kcal/mol`) and high structural novelty (`max_tanimoto = 0.1688`) toward **EPHX2** (`CHEMBL2409`), there is **zero biochemical or literature evidence** that it inhibits sEH, and its potent nanomolar $H_3R$ antagonism (`Ki = 1.9 nM`) creates a narrow CNS tolerability ceiling (`3 mg/day` in healthy humans) driven by insomnia and neuropsychiatric adverse events.

---

## 2. Target Engagement Hypothesis & PubMed Novelty
* **PubMed / ChEMBL Novelty:** Literature and ChEMBL queries confirm **0 prior reports or bioactivity records** (`chembl_total_nM_records = 0`) linking ABT-288 to `EPHX2` / sEH (`CHEMBL2409`). All published pharmacology centers on $H_3R$ antagonism (`PMID:22815533`).
* **Docking & Structural Profile:**
  * **Consensus Affinity:** `-11.095 kcal/mol` (`conf1: -11.189`, `conf2: -11.001 kcal/mol`), corresponding theoretically to `~7.3 nM` at 298 K if free energy estimates held experimentally.
  * **Binding Site Interactions:** `11` contacts (`2` polar) engaging EPHX2 pocket residues `ASP335_A`, `TYR383_A`, `GLN384_A`, `TRP336_A`, `MET339_A`, `THR360_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, and `TRP525_A`.
  * **Pharmacophore Caveat:** Very low similarity (`max_tanimoto = 0.1688`) to reference EPHX2 inhibitors reflects absence of the canonical sEH urea/amide transition-state mimetic; `md_verdict` is `null`, leaving pocket residence stability unverified.

---

## 3. Pharmacology, Off-Target Liability & Human PK/Exposure Margin
* **Primary On-Target Off-Target ($H_3R$):** ABT-288 is a potent, competitive antagonist at human $H_3R$ (`Ki = 1.9 nM`; rat $H_3R$ `Ki = 8.2 nM`, `PMID:22815533`).
* **Oral Bioavailability & PK:**
  * Preclinical oral bioavailability (`%F`) in rodents is **37%–66%** (`PMID:22815533`).
  * In humans (`PMID:23039648`), oral absorption is dose-proportional with no clinically relevant food effect (`<5%` change in `Cmax` and AUC) and a prolonged elimination half-life (`t1/2`) of **40–61 hours** in healthy adults (`28–51 hours` in schizophrenia patients, `PMID:24215171`), causing multi-day accumulation upon daily dosing.
  * CNS penetration is substantial, with steady-state trough CSF concentrations reaching ~**40% of total plasma** (`PMID:24215171`).
* **Unbound Plasma `Cmax` vs. Predicted Affinity:**
  * In Phase 1/2 PK modeling (`PMID:23039648`, `PMID:24215171`), low-dose clinical plasma concentrations in the **0.1–2 ng/mL** range correspond to **~0.27–5.4 nM total**. Given human plasma protein binding of **~70%** (`fu ≈ 0.30`), **unbound plasma `Cmax` is ~0.08–1.6 nM**.
  * **Therapeutic Window Mismatch:** At tolerated healthy-subject doses (`≤3 mg QD`), unbound exposure (`~0.08–1.6 nM`) sits below the docking-estimated `~7.3 nM` threshold while already approaching/engaging human $H_3R$ (`Ki = 1.9 nM`). Achieving double-digit nanomolar free sEH coverage would require doses far exceeding the healthy human tolerability ceiling.

---

## 4. Clinical Safety, Trials & Commercial Availability
* **Clinical Trial History:**
  * `NCT00888693` (Phase 1, Schizophrenia): Tolerated up to `45 mg QD` (with ~12-fold higher systemic exposure than healthy controls, `PMID:24215171`).
  * `NCT01018875` (Phase 2, Mild-to-Moderate Alzheimer's, `PMID:25024314`): `1 mg` and `3 mg QD` for 12 weeks; terminated early for **futility**.
  * `NCT01077700` (Phase 2, Schizophrenia CIAS, `PMID:24516190`): `10 mg` and `25 mg QD` for 12 weeks; failed cognitive primary endpoints.
* **Safety Profile:**
  * **Cardiovascular / Organ Toxicity:** Preclinical profiling demonstrated a favorable **hERG** safety margin (`PMID:22815533`), and no FDA black-box warning or DILI signal halted development.
  * **Dose-Limiting CNS & Psychiatric AEs:** In healthy young and elderly volunteers (`PMID:23039648`), `5–6 mg/day` was **intolerable**; `3 mg QD` was the maximum tolerated chronic dose. Across trials (`PMID:23039648`, `PMID:24215171`, `PMID:24516190`), central histaminergic/monoaminergic activation caused frequent **insomnia, middle insomnia, abnormal dreams, headache, dizziness, tachycardia, dysgeusia**, and an elevated incidence of **psychosis-related adverse events and hallucinations**.
* **CAS & Availability:** CAS **`948845-91-8`** is **not approved and not OTC**; it is available strictly as a laboratory research tool (e.g., MedChemExpress `HY-19881`, Sigma-Aldrich).

---

## 5. Actionable Next Steps
1. **Biochemical Assay:** Screen ABT-288 (`CHEMBL3545029`) in a recombinant human `EPHX2` (`CHEMBL2409`) hydrolase `IC50` assay to test whether true potency is `<1 nM` (below $H_3R$ `Ki = 1.9 nM`) or inactive.
2. **Molecular Dynamics:** Run `md_verdict` simulation to verify pocket stability of the non-urea scaffold (`max_tanimoto = 0.1688`).
3. **Analogue De-risking:** If active on EPHX2, pursue medicinal chemistry decoupling of sEH binding from the basic pyrrolidinyl-methylamine $H_3R$ pharmacophore before considering chronic aging regimens.