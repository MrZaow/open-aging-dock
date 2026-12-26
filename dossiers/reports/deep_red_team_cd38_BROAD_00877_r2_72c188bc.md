<!-- task_key=deep_red_team:cd38_BROAD_00877:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: Cabotegravir (`cd38_BROAD_00877`) vs CD38 (`CHEMBL4660`)

## Executive Verdict: `DOWNGRADE_RISK`
Despite a strong consensus docking score (`-10.636 kcal/mol`) and `STABLE_BINDER` MD classification, **cabotegravir** (`CHEMBL2403238`; CID `54713659`) faces severe translational barriers for CD38-targeted aging repurposing: (1) **zero experimental CD38 bioactivity** across cabotegravir and 38 close ChEMBL analogs, (2) **extreme plasma protein binding (>99%, Fu 0.001–0.007)** capping free human $C_{\max}$ at ~20–140 nM, (3) **sub-nanomolar HIV-1 integrase activity** (`CHEMBL3471`, $\text{IC}_{50}$ = 0.22–3.0 nM) creating viral resistance risk, (4) an **FDA hepatotoxicity/DILI warning**, and (5) **active Orange Book/genus patents** restricting US/EU commercial FTO until 2028–2032.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Assessment
* **FTO & Exclusivity Landscape:**
  * 5-year FDA NCE exclusivity for NDA 212888 (*Cabenuva*) expired **January 21, 2026**, and Orange Book patent **US 8,410,103** (covering *Vocabria* cabotegravir sodium drug substance/product) expired **April 28, 2026**.
  * **Remaining Blocks:** Foundational integrase genus patent **US 8,129,385** (Shionogi/GSK/ViiV) runs until **October 5, 2027** (**April 5, 2028** with pediatric exclusivity), while Orange Book secondary patents on crystalline forms, manufacturing processes, and extended-release nanosuspensions (*Apretude*, *Cabenuva*) push broad US generic entry into the **early 2030s (~2032)**.
  * ViiV/GSK's Medicines Patent Pool (MPP) voluntary license covers **133 LMICs strictly for HIV PrEP/treatment**—providing no FTO for aging/CD38 indications in US/EU markets.
* **PubMed Novelty (`PMID:42300985`):**
  * `PMID:42300985` (*Immunology*, Sep 2026: *"Long-Acting Cabotegravir/Rilpivirine Reduces Immune-Activation and -Senescence in People With HIV With CMV Co-Infection"*) tracks **CD38 strictly as a T-cell surface activation/senescence biomarker**, not as an enzymatic target inhibited by cabotegravir. Direct CD38 NADase/hydrolase inhibition remains **computationally novel and experimentally unvalidated**.

---

## 2. ChEMBL Close-Analog Selectivity ($\ge 0.70$ Tanimoto)
* **CD38 (`CHEMBL4660`) Overlap:** Across **1,284** recorded CD38 bioactivities in ChEMBL, **0** belong to cabotegravir or any of its **38** structural analogs ($\ge 0.70$ Tanimoto).
* **Key Analogs & Off-Target Profile:**
  * `CHEMBL2403238` (cabotegravir) & `CHEMBL3137330` (cabotegravir sodium, 100%): Potent HIV-1 integrase inhibition (`CHEMBL3471` $\text{IC}_{50}$ = **0.22–3.0 nM**) and HIV-1 antiviral activity (`CHEMBL378` $\text{IC}_{50}$ = **0.2–1.3 nM**).
  * `CHEMBL2403239` (100%): HIV $\text{IC}_{50}$ = 5.4–39.0 nM.
  * `CHEMBL1229211` / `CHEMBL1213165` (dolutegravir / sodium, 84.62%): `CHEMBL3471` $\text{IC}_{50}$ = **2.7 nM**; human $C_{\max}$ 550.8–10,873 nM.
  * `CHEMBL2403236` (84.62%): HIV $\text{IC}_{50}$ = 0.5–4.0 nM; `CHEMBL4303416` (84.62%): inactive on SARS-CoV-2 (`CHEMBL4303835`); `CHEMBL2403240`/`CHEMBL2403241` (83.33%); `CHEMBL2403246` (82.09%).
  * Panel screening of `CHEMBL2403238` showed minimal/weak activity across kinases (`CHEMBL2828`, `CHEMBL301`, `CHEMBL262`, `CHEMBL4040`, `CHEMBL4722`, `CHEMBL1862`, `CHEMBL4142`), `CHEMBL1865` HDAC6 (26.0% / -5.0%), `CHEMBL3132741` Peregrin ($\Delta T_m$ +2.22 °C), and `CHEMBL1163125` BRD4 ($\Delta T_m$ -2.15 °C).
* **Selectivity Liability:** The carbamoyl-pyridone $\text{Mg}^{2+}$-chelating warhead drives sub-nanomolar HIV-1 integrase potency. Any CD38 hit-to-lead work must include a **CD38 enzymatic $\text{IC}_{50}$ + HIV-1 integrase counter-screen**, and ideally scaffold-hop away from the integrase pharmacophore.

---

## 3. Clinical PK, Bioavailability & Dose Realism
* **Oral Absorption (`%F`) & Delivery:** Absolute human `%F` is **not established** in FDA labeling (preclinical ChEMBL `%F` is low: 6.2% in cynomolgus monkey `CHEMBL613847`, 8.0% in dog `CHEMBL373`; MDCK $P_{\text{app}}$ = 425 nm/s, LogD 3.49, solubility 42.0 µg/mL). Clinically, oral *Vocabria* (30 mg QD) absorbs rapidly ($T_{\max}$ ~3 h; high-fat meal increases AUC/$C_{\max}$ ~14%), so liposomal/sublingual delivery is unnecessary for oral PK, and LAI IM formulations (*Apretude*/*Cabenuva*) exist.
* **Metabolism:** Hepatic **UGT1A1** glucuronidation (minor **UGT1A9**); FDA population PK indicates UGT1A1 polymorphisms do not require dose adjustments.
* **Unbound $C_{\max}$ vs Target Engagement:** At 30 mg QD oral *Vocabria*, steady-state geometric mean **$C_{\max}$ = 8.0 µg/mL (~19.7 µM total; 5th–95th: 5.3–11.9 µg/mL)**. Because plasma protein binding exceeds **99%** (ChEMBL $f_u$ = **0.001–0.007**), **unbound $C_{\max}$ is only ~20–138 nM**. Unless recombinant CD38 NADase $\text{IC}_{50}$ is $\le 100$ nM, clinical oral exposure will be sub-therapeutic for CD38.

---

## 4. Safety, Toxicity & Regimen Classification
* **AMES / Genotoxicity:** **Negative** (non-mutagenic in FDA Ames bacterial reverse mutation battery).
* **hERG / QT:** **Negative** — non-clinical hERG and human thorough QT study (150 mg BID, ~2.8× standard $C_{\max}$) showed no clinically relevant QTc prolongation.
* **DILI / Hepatotoxicity:** **Positive FDA Label Warning** — hepatotoxicity/DILI cases reported in clinical use; transaminase/bilirubin monitoring and prompt discontinuation upon suspected DILI are required (Child-Pugh C unstudied).
* **Regimen & Safety Fit:** **`INTERMITTENT_PULSE_ONLY`** (mechanistic probe only; unsuitable as a `CHRONIC_DAILY_CANDIDATE` in HIV-negative aging populations due to FDA DILI warning, >99% protein binding, and risk of selecting integrase-resistant HIV in undiagnosed carriers).
* **Lab & OTC Access:** Verified CAS **`1051375-10-0`** (free acid) and **`1264720-72-0`** (sodium salt); available from commercial chemical suppliers for *in vitro* CD38 assays, but clinically **Rx-only** (not OTC, not a cheap generic; trials include `NCT05660980`, `NCT00920296`, `NCT05112939`, `NCT06411223`, `NCT01593046`).

---

## 5. Recommended Next Gates
1. Run cell-free human CD38 (`CHEMBL4660`) NADase/cADPR hydrolase $\text{IC}_{50}$ assay with cabotegravir (CAS `1051375-10-0`).
2. Require biochemical potency **$\text{IC}_{50} < 100$ nM** (to overcome $f_u < 0.01$) and counter-screen against HIV-1 integrase (`CHEMBL3471`) before any cellular or *in vivo* senomorphic testing.