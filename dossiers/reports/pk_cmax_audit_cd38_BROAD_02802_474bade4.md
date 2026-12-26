<!-- task_key=pk_cmax_audit:cd38_BROAD_02802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: MK-0557 (`cd38_BROAD_02802`)

## 1. Candidate & Physicochemical Profile
- **Compound:** MK-0557 (`MK0557`, `DB12168`, ChEMBL `CHEMBL595573`, PubChem CID `11491176`, CAS `328232-95-7` / `935765-76-7`)
- **Primary Mechanism:** Potent, selective, non-peptide neuropeptide Y5 receptor (`NPY5R`) antagonist (`IC50 = 1.3 nM` in human `[125I]PYY` displacement; `IC50 = 1.259 nM` in HEK293 FLIPR Ca2+ assay; `Ki = 1.6 nM` in Sf9 `[125I]PYY` displacement; rat Y5 `IC50 = 2.1 nM` per `CHEMBL595573`).
- **Physicochemical Properties:** MW `406.4` g/mol (`406.42` in ChEMBL), XLogP `2.6` (ALogP `3.60`, LogD pH 7.4 `3.2`), TPSA `86.11` A^2, HBD `1`, HBA `6`, rotatable bonds `3`.
- **Target Under Audit:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`), docking `consensus_kcal = -10.693` kcal/mol (`md_verdict = STABLE_BINDER`).

## 2. Human Dosing Regimen & Regulatory Status
- **Regulatory Status:** Discontinued after Phase 2/3 obesity trials due to lack of clinically meaningful weight loss (`PMID 17011500`, `PMID 17426325`, `PMID 17712121`). **No FDA or EMA prescribing label exists.**
- **Verified Human Oral Dosing:**
  - **Obesity Phase 2/3 trials:** **1 mg/day orally once daily (QD)** for 24–104 weeks (`PMID 17011500`, `PMID 17426325`, `PMID 17712121`), selected via a multiple-dose `[11C]MK-0233` PET occupancy study and a 12-week dose-ranging study (`PMID 17011500`).
  - **Schizophrenia cognitive impairment Phase 2 (`NCT00482430`):** **10 mg tablet orally QD** for 15 weeks.

## 3. Pharmacokinetics, Bioavailability (`%F`), `Cmax`, and BBB Penetration
- **Human `%F`, `fu`, `t1/2`, and Absolute `Cmax`:** **Not publicly disclosed** in FDA/EMA labels (none exist) or PubMed/EuropePMC open abstracts.
- **Preclinical PK & BBB Data (`CHEMBL595573`, `PMID 19720539`):**
  - **Rat oral PK (`10 mg/kg PO`, 2 h):** Total plasma = `1.59 uM` (`1,590 nM`), Brain = `2.15 nmol/g` (Brain:Plasma ratio ~`1.35`), CSF = `0.152 uM` (`152 nM`; CSF:Plasma ratio = `0.096`, consistent with ~`90%` plasma protein binding / `fu ~ 0.10` if passive CSF equilibration applies).
  - **P-gp Efflux (LLC-PK1):** Minimal efflux liability (human MDR1 B->A/A->B ratio `1.05`; mouse MDR1a `1.74`), supporting good CNS permeability.
  - **Rat Hepatocyte Clearance:** Low (`9.0 mL/min/kg`).
  - **Mouse Ex Vivo Occupancy:** Brain Y5R occupancy achieved at `10–20 ng/mL` (`24.6–49.2 nM`) total plasma.
- **Human CNS Penetration & Inferred Unbound Exposure:**
  - Human PET imaging with `[11C]MK-0233` (`PMID 21437342`, `PMID 17011500`) confirmed BBB penetration with **>90% (up to ~98%) central NPY5R occupancy** sustained for 24 h at **1–1.25 mg/day PO**, indicating adequate oral absorption and a half-life supporting QD dosing.
  - *Inferred unbound exposure:* Because `NPY5R Ki = 1.6 nM`, >=90% receptor occupancy over 24 h implies sustained unbound brain/plasma concentrations in the **low-nanomolar range (~1–15 nM)** at `1 mg/day` (and roughly 10-fold higher, still sub-micromolar, at `10 mg/day` assuming dose linearity).

## 4. Target Potency Comparison (`CD38`) & Off-Target Context
- **CD38 Experimental Data:** None reported in ChEMBL (`CHEMBL595573`) or PubMed.
- **Potency vs. Exposure Gap:** A docking score of `-10.693 kcal/mol` corresponds formally to `Kd ~ 14 nM` ($\Delta G = RT \ln K_d$), but consensus docking scores against an unvalidated ectoenzyme typically overestimate biochemical potency by 10–1,000x (plausible real-world IC50 `~0.1–10+ uM`). MK-0557 is highly selective for NPY5R (>7,500-fold over NPY1/2/4R) and showed negligible off-target activity up to `1 uM` across broad panels (only weak `DRD3 Ki = 3,566 nM` and `49.5%` `C5AR1` inhibition at `10 uM` in PDSP screens, `CHEMBL595573`). Even if human unbound `Cmax` reaches low-nanomolar levels (`~1–15 nM` at 1 mg/d), it falls well short of micromolar off-target enzymatic thresholds and lacks verified human `Cmax` / `fu` measurements.

## 5. ClinicalTrials.gov Review (Aging / Age-Related Trials)
All 5 registered trials (`COMPLETED`) evaluated adult obesity or schizophrenia cognition—**none** tested aging, frailty, senescence, or longevity endpoints:
- `NCT00092859` (Phase 3, 2-yr obesity, ages 18+)
- `NCT00092872` (Phase 3, 1-yr post-VLCD weight maintenance, ages 18–65)
- `NCT00533598` (Phase 2, obesity, ages 21–65)
- `NCT00533481` (Phase 2, MK-0557 + sibutramine or orlistat, ages 18–65)
- `NCT00482430` (Phase 2, cognitive impairment in schizophrenia, `10 mg QD` x 15 wk, ages 21–55)

## 6. Conclusion & Verdict
- **Safety:** Well tolerated in 1- and 2-year Phase 3 trials (`PMID 17011500`, `17426325`, `17712121`); no safety block observed at 1–10 mg/day.
- **Verdict:** **`PK_LOW_EXPOSURE`** — Exact human `%F`, `fu`, `t1/2`, and `Cmax` are undisclosed (discontinued, no FDA/EMA label), and the ultra-low clinical dose (`1 mg/day` Phase 3; `10 mg/day` Phase 2) yields only low-nanomolar inferred unbound exposure, which is insufficient/unverified to engage CD38 without experimental sub-15 nM CD38 potency validation.