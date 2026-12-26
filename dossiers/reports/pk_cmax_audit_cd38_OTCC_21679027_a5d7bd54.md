<!-- task_key=pk_cmax_audit:cd38_OTCC_21679027 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK & Exposure Audit: Withanone (`OTCC_21679027`) for CD38

**Verdict:** `PK_LOW_EXPOSURE`  
**Candidate:** Withanone (`CID 21679027`, `CHEMBL516703`, CAS `27570-38-3`; MW `470.6 g/mol`, XLogP `3.1`, H-rotatable `2`)  
**Target:** CD38 (consensus score `-11.405 kcal/mol`, MD `STABLE_BINDER`)

---

## 1. Dosing Regimen & Oral Bioavailability (`%F`)

* **Regulatory / Pure-Agent Status:** Withanone is **not** an FDA/EMA-approved drug and has **no clinical PK data as an isolated compound**. In humans, exposure occurs solely as a minor constituent of over-the-counter *Withania somnifera* (Ashwagandha) botanical extracts.
* **OTC / Clinical Extract Dosing:** Typical clinical regimens use **125–600 mg/day** of standardized root/leaf extract (e.g., KSM-66 300–600 mg/day delivering ~15–30 mg total withanolides; Zenroot 125 mg; Shoden/WS-35 120–480 mg/day delivering up to 185 mg total withanolides in single-dose PK studies; [PMID 40748423](https://pubmed.ncbi.nlm.nih.gov/40748423/), [PMID 40792075](https://pubmed.ncbi.nlm.nih.gov/40792075/), [PMID 42198398](https://pubmed.ncbi.nlm.nih.gov/42198398/)).
* **Preclinical Absolute Bioavailability (`%F`):** In Sprague-Dawley rats dosed with pure Withanone (5 mg/kg IV; 10, 20, and 40 mg/kg PO), **absolute oral bioavailability was `<15%`**, with **saturable, non-proportional systemic exposure** above 20 mg/kg ([PMID 39793220](https://pubmed.ncbi.nlm.nih.gov/39793220/)).
* **Extract Abundance Gap:** Commercial extracts contain minimal Withanone (e.g., `0.021 mg/kg` in 500 mg/kg PO rat root extract, [PMID 35268576](https://pubmed.ncbi.nlm.nih.gov/35268576/); `<0.01 µmol/mg` in Shoden powder, [PMID 42353009](https://pubmed.ncbi.nlm.nih.gov/42353009/)).

---

## 2. Human & Preclinical PK (`Cmax`, `fu`, `t1/2`, BBB)

| Parameter | Human Data (WS Extracts) | Preclinical Rat Data (Pure WN / Extract) | Source |
| :--- | :--- | :--- | :--- |
| **Total `Cmax`** | **Not quantified** for Withanone (`<LLOQ`). Isomer *withanolide A*: **0.09–4.74 ng/mL (`0.19–10.1 nM`)**; all individual withanolides: **0.09–49.50 ng/mL (`0.19–105.2 nM`)** | Pure WN PO: **60.53 ng/mL (`128.6 nM`)** @ 10 mg/kg; **116.30 ng/mL (`247.1 nM`)** @ 20 mg/kg; **91.62 ng/mL (`194.7 nM`)** @ 40 mg/kg. Extract (NMITLI-118R AF1, 50 mg/kg): **6.28 ng/mL (`13.3 nM`)**; WS root (500 mg/kg): **`<3 ng/mL` (`<6.4 nM`, `<LLOQ`)** | [PMID 39599622](https://pubmed.ncbi.nlm.nih.gov/39599622/) (`PMC11597739`), [PMID 39793220](https://pubmed.ncbi.nlm.nih.gov/39793220/), [PMID 37481788](https://pubmed.ncbi.nlm.nih.gov/37481788/), [PMID 35268576](https://pubmed.ncbi.nlm.nih.gov/35268576/) |
| **Protein Binding (`fu`)** | Direct WN `fu` unreported; analog *withanolide A* shows **high PPB** (≥90% bound, estimated `fu ≤ 0.10`) | High PPB for steroidal lactone analog withanolide A via equilibrium dialysis | [PMID 30284738](https://pubmed.ncbi.nlm.nih.gov/30284738/) |
| **Estimated Unbound `Cmax`** | **`<1 nM`** (sub-nanomolar at OTC extract doses; `~0.02–1.0 nM` inferred from isomer range and `fu ≤ 0.10`; undetectable in older-adult urine @ 240–480 mg Shoden) | **`≤25 nM`** at saturating 20 mg/kg pure WN PO (assuming `fu ≤ 0.10`); **`≤1.3 nM`** from extract | Derived from [PMC11597739](https://pmc.ncbi.nlm.nih.gov/articles/PMC11597739/), [PMID 42353009](https://pubmed.ncbi.nlm.nih.gov/42353009/), [PMID 39793220](https://pubmed.ncbi.nlm.nih.gov/39793220/) |
| **Half-life (`t1/2`) & `Tmax`** | Not determined for WN in humans | `Tmax = 0.95 ± 0.11 h`, **`t1/2 = 2.04 ± 0.59 h`** (rat extract PK) | [PMID 37481788](https://pubmed.ncbi.nlm.nih.gov/37481788/) |
| **BBB Penetration** | No human CSF/brain data; *in silico* ADMET predicts **non-BBB-penetrant** | Detected in unperfused rat brain homogenate ([PMID 37481788](https://pubmed.ncbi.nlm.nih.gov/37481788/)), but residual blood confounding unexcluded (`PMC11597739`); withanolide A brain exposure lowest of all tissues (`C_lung > C_liver > ... > C_brain`, [PMID 30284738](https://pubmed.ncbi.nlm.nih.gov/30284738/)) | [PMID 40509344](https://pubmed.ncbi.nlm.nih.gov/40509344/), [PMID 37481788](https://pubmed.ncbi.nlm.nih.gov/37481788/), [PMID 30284738](https://pubmed.ncbi.nlm.nih.gov/30284738/) |

---

## 3. Target Potency Margin, Clinical Trials & Safety Risk

* **Potency vs. Unbound Exposure:** ChEMBL (`CHEMBL516703`) reports no biochemical CD38 IC50 for Withanone; cellular growth-inhibition IC50s across tumor lines (HCT-15, SK-MEL-2, SK-OV-3, A549) are **`5,900–10,000 nM` (`5.9–10 µM`)**, and *in vitro* cellular efficacy assays routinely require **`5 µM`** ([PMID 39859209](https://pubmed.ncbi.nlm.nih.gov/39859209/)). Compared to an estimated human unbound `Cmax < 1 nM` (and unquantifiable plasma levels), systemic exposure is **>1,000-fold below** typical cellular potency, with a short ~2 h half-life precluding sustained chronic CD38 occupancy.
* **ClinicalTrials.gov (Aging / PK):**
  * **`NCT07008300`** (*Safety, Tolerability, and Pharmacokinetics of an Oral Withania Somnifera Product in Older Adults*, Early Phase 1, ≥65 y, Shoden 120/240 mg, intended to quantify 11 withanolides including Withanone): **WITHDRAWN** prior to enrollment due to time/budgetary constraints.
  * **`NCT03780621`** (Phase 1, ages 60–75 y, *Andrographis* + *Withania* cognitive EEG): **COMPLETED** (no Withanone PK).
  * **`NCT06261476`** (12-week hepatic/renal/thyroid safety of Ashwagandha root extract): **UNKNOWN**.
  * A 2026 older-adult Shoden study (240/480 mg, [PMID 42353009](https://pubmed.ncbi.nlm.nih.gov/42353009/)) confirmed Withanone was absent from participant urine.
* **Safety / Escalation Barrier:** While standardized Ashwagandha root extracts (125–600 mg/day, ≤180 days) are generally well tolerated in healthy adults (23 RCTs, n=2,317; [PMID 42198398](https://pubmed.ncbi.nlm.nih.gov/42198398/)), Withanone carries a reactive α,β-unsaturated enone capable of covalent cysteine alkylation ([PMID 38969301](https://pubmed.ncbi.nlm.nih.gov/38969301/)) and **non-labile nucleoside/DNA adduct formation (`dG`, `dA`, `dC`) under GSH depletion**, implicated as a mechanistic cause of Ashwagandha herb-induced liver injury (HILI; [PMID 34345852](https://pubmed.ncbi.nlm.nih.gov/34345852/) / `PMC8320610`, [PMID 42529606](https://pubmed.ncbi.nlm.nih.gov/42529606/), [PMID 41502355](https://pubmed.ncbi.nlm.nih.gov/41502355/)). Co-occurring withaferin A also induces neuronal apoptosis at `0.6–2.4 µM` ([PMID 40695418](https://pubmed.ncbi.nlm.nih.gov/40695418/)).

---

## 4. Conclusion

Withanone fails pharmacokinetic reachability for chronic CD38 inhibition in humans (**`PK_LOW_EXPOSURE`**): OTC extracts deliver negligible Withanone with unquantified human plasma levels (`<1 nM` estimated unbound `Cmax`), pure Withanone exhibits low saturable oral bioavailability (`%F < 15%`) and short `t1/2` (~2 h) in rats, and dose escalation is further constrained by GSH-dependent DNA-adduct hepatotoxicity risk.