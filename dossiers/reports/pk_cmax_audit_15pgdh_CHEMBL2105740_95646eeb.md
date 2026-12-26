<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL2105740 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: Sitaxentan Sodium (`CHEMBL2105740`) for 15-PGDH

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Sitaxentan sodium (Thelin) — `15pgdh_CHEMBL2105740` (PubChem CID `11477084`, CAS `210421-74-2`, MW `476.9 g/mol` as sodium salt)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**In Silico Profile:** Consensus docking `-10.439 kcal/mol` (`STABLE_BINDER`); ChEMBL 15-PGDH bioactivity records = `0`.

---

## 1. Clinical Dosing Regimen & Oral Bioavailability (`%F`)
* **Approved / Historical Clinical Regimen:** **100 mg orally once daily (QD)** for pulmonary arterial hypertension (PAH) prior to market withdrawal.
* **Oral Bioavailability (`%F`):** High, estimated at **70%–100%** per EMA EPAR documentation.
* **Absorption & Food Effect:** Median $T_{\max}$ is **0.5–4 hours**. A high-fat meal reduces $C_{\max}$ by ~43% and doubles $T_{\max}$ without altering overall AUC.
* **Elimination & Non-Linearity:** Terminal $t_{1/2}$ is **7–10 hours** at 100 mg QD (primarily metabolized by **CYP2C9** and **CYP3A4/5**; excreted ~50–60% renal, ~40–50% fecal/biliary). Higher doses ($\ge 300\text{ mg}$) display **non-linear PK** with disproportionate plasma accumulation and $t_{1/2}$ extending up to 13 hours.

## 2. Human Plasma $C_{\max}$, Unbound Exposure, & BBB Penetration
* **Total Peak Plasma Concentration ($C_{\max}$):** Following 100 mg oral dosing (fasted single-dose renal pharmacology cohorts and steady-state ~5 days QD), mean total $C_{\max}$ is **10.3–13.9 µg/mL** (steady-state ~13 ± 5 µg/mL), corresponding to **~21.6–29.1 µM** (`21,600–29,150 nM` using salt MW `476.9 g/mol`; or ~22.6–30.6 µM on free-acid basis).
* **Plasma Protein Binding & Free Fraction ($f_u$):** Extensively bound to plasma proteins (predominantly albumin) at **>99% to >99.5%**, giving an estimated unbound fraction **$f_u \approx 0.005\text{–}0.01$** (0.5%–1%).
* **Unbound Peak Plasma Concentration ($C_{\max,u}$):**
  * At $f_u = 0.01$ (1%): **~216–306 nM** (`0.22–0.31 µM`).
  * At $f_u = 0.005$ (0.5%): **~108–153 nM** (`0.11–0.15 µM`).
* **Blood-Brain Barrier (BBB) Penetration:** Preclinical EMA distribution data indicate sitaxentan crosses the **blood-brain barrier** and placenta in animals; however, quantitative human CSF/unbound brain-to-plasma ($K_{p,uu,\text{brain}}$) data are unavailable and high plasma protein binding limits free CNS exposure.

## 3. Target Potency Comparison & ClinicalTrials.gov Review
* **PK vs. Potency Gap:** No experimental 15-PGDH $\text{IC}_{50}$ exists in ChEMBL (`chembl_total_nM_records: 0`) or published literature. While `108–306 nM` unbound systemic $C_{\max}$ at 100 mg QD would cover a potent nanomolar inhibitor ($\text{IC}_{50} \le 100\text{–}300\text{ nM}$), any weak/micromolar 15-PGDH activity ($\text{IC}_{50} \ge 1\text{ }\mu\text{M}$) would fall well above achievable unbound concentrations, and dose escalation is blocked by non-linear PK and toxicity.
* **ClinicalTrials.gov & PubMed Evidence:**
  * Sampled trials cover PAH, PK, and cardiovascular remodeling rather than aging/longevity: `NCT00981968` (Phase 1 single/multiple-dose PK), `NCT00303498` (Phase 2 diastolic heart failure / HFpEF), `NCT01445873` (PAH chart review), `NCT00744211` (myocardial interstitium proteolytic enzymes), and `NCT00995566` (Thelin safety registry, **TERMINATED**), alongside STRIDE PAH studies (`NCT00034307`, `NCT00080457`, `NCT00795639`).
  * Relevant safety/DDI literature includes `PMID:22890981` (rat reproductive/developmental toxicity), `PMID:20078609` (sildenafil PK/PD DDI), and `PMID:30235531` (EMA vs. FDA regulatory discrepancy; sitaxentan was never FDA-approved).

## 4. Safety & Regulatory Assessment (`PK_SAFETY_BLOCK`)
* **Fatal Idiosyncratic Hepatotoxicity & Global Withdrawal:** In **December 2010**, Pfizer voluntarily withdrew sitaxentan (Thelin) worldwide and terminated all ongoing trials, and the EMA revoked its marketing authorization due to **unpredictable, severe, and fatal drug-induced liver injury** that could progress rapidly even after drug discontinuation.
* **Additional Liabilities:** Strong **CYP2C9 inhibition** (clinically significant bleeding/DDI risks, e.g., warfarin) and **teratogenicity** (`PMID:22890981`).
* **Conclusion:** Although oral bioavailability (70%–100%) and unbound $C_{\max}$ (~108–306 nM at 100 mg QD) provide moderate systemic free exposure, **chronic dosing for 15-PGDH inhibition or healthy aging is strictly contraindicated** by fatal idiosyncratic hepatotoxicity and global regulatory withdrawal (`PK_SAFETY_BLOCK`).