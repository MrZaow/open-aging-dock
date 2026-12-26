<!-- task_key=deep_red_team:ephx2_CHEMBL2364638:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Audit (Round 3): Ubrogepant (`CHEMBL2364638`) on EPHX2 (`CHEMBL2409`)

## Executive Decision
**Verdict: `PATENT_BLOCK`** (with concurrent high **selectivity/pharmacology downgrade risk**).  
Ubrogepant (Ubrelvy; NDA 211765, AbbVie/Allergan; CAS `1374248-77-7`) is an actively patent-protected, prescription-only CGRP receptor antagonist with **zero experimental evidence** of soluble epoxide hydrolase (sEH / `EPHX2`) inhibition. Active Orange Book composition-of-matter and drug-product patents block unencumbered commercial or generic repurposing until **2032–2035** (and method-of-use patents extend to **2041**), while ultra-potent primary-target CGRP blockade ($K_i = 0.067\text{ nM}$) precludes clean EPHX2-selective pharmacology at clinical doses.

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior Art
* **Orange Book Protection (NDA 211765, AbbVie):**
  * **Composition of Matter / Core Compound:** **US 8,754,096** expires **July 19, 2032**.
  * **Drug Substance / Product / Use:** **US 9,499,545** and **US 9,833,448** expire **November 10, 2031**.
  * **Drug Product Cluster:** **US 10,117,836**, **11,925,709**, **12,168,004**, **12,220,408**, **12,310,953**, **12,458,632**, and **12,458,633** expire **January 30, 2035**.
  * **Method of Use:** **US 11,717,515**, **11,857,542**, **12,194,030**, and **12,329,750** expire **December 22, 2041**.
* **FTO Assessment:** No generic ubrogepant exists; any human translation, formulation, or commercial repurposing of the NCE requires licensing from AbbVie until at least 2032–2035.
* **PubMed / Literature Novelty:** Pre-fetched PubMed novelty query returned `0` hits (`[]`). EuropePMC search for `"ubrogepant" AND ("EPHX2" OR "epoxide hydrolase")` returned only 2 tangential reviews (`PMID: 37006753` on biocatalysis; `PMID: 35222013` on headache pharmacogenetics). No published experimental link exists between ubrogepant and sEH/EPHX2 inhibition, leaving the `-11.364 kcal/mol` (`STABLE_BINDER`) docking score unvalidated.

---

## 2. ChEMBL Potency, Close-Analog Selectivity & Counter-Screen Requirements
* **Primary Target Dominance (`CHEMBL2364638`):** All 4 quantitative ChEMBL bioactivity records show ultra-potent antagonism at the human CGRP receptor (`CHEMBL2107838` CALCRL/RAMP1 and `CHEMBL3798` CGRP type 1 receptor) with $K_i = 0.067\text{ nM}$ ($\text{pChEMBL} = 10.17$).
* **Close-Analog Selectivity ($\ge 0.70$ Tanimoto):** Querying ChEMBL at $\ge 70\%$ Tanimoto similarity returned **8 close analogs**: `CHEMBL3944519` (84.3%), `CHEMBL3921970` (84.1%), `CHEMBL3971313` (83.3%), `CHEMBL3991065` (**atogepant**, 81.2%, $K_i = 0.015\text{ nM}$), `CHEMBL3981883` (81.2%), `CHEMBL3924687` (80.2%), `CHEMBL3990832` (79.3%), and `CHEMBL3914484` (79.3%). **0/8 analogs** have any reported activity on `CHEMBL2409` (EPHX2); all recorded activities are picomolar–subnanomolar CGRP receptor antagonism ($K_i = 0.015\text{–}0.17\text{ nM}$).
* **Required Counter-Screens:**
  1. Direct biochemical human recombinant sEH/EPHX2 hydrolase inhibition assay (e.g., PHOME / t-DPPO) to test whether docking affinity ($-11.364\text{ kcal/mol}$) translates to real $\text{IC}_{50}$.
  2. Mandatory primary-target counter-screen at **CALCRL/RAMP1** (`CHEMBL2107838`)—since clinical exposure completely saturates CGRP receptors at $0.067\text{ nM}$.

---

## 3. Clinical PK, Oral Bioavailability & Dose Realism
* **Physicochemical Profile (PubChem CID `68748835`):** MW `549.5` g/mol, XLogP `3.1`, 4 rotatable bonds.
* **Oral Absorption & Metabolism:** Rapid oral absorption in humans ($T_{\max} \approx 1.5\text{ h}$; high-fat meal delays $T_{\max}$ ~2 h and lowers $C_{\max}$ 20–22% with unchanged AUC). Apparent clearance $CL/F \approx 87\text{ L/h}$, central $V_d \approx 350\text{ L}$, $t_{1/2} \approx 5\text{–}7\text{ h}$. Eliminated predominantly via **hepatic CYP3A4** (not polyphenol-style gut glucuronidation/sulfation); no phytosome, liposomal, or sublingual reformulation is required for systemic absorption.
* **Unbound $C_{\max}$ vs. Affinity:** At the approved **100 mg** oral dose (max daily dose 200 mg), mean total $C_{\max} \approx 274\text{ ng/mL}$ ($\approx 499\text{ nM}$). With **87%** concentration-independent plasma protein binding ($f_u = 0.13$), unbound plasma $C_{\max}$ is **$\approx 35.6\text{ ng/mL}$ ($\approx 65\text{ nM}$)**. Although 65 nM could cover a low-nanomolar binding event if real ($\Delta G = -11.364\text{ kcal/mol} \approx 5\text{–}10\text{ nM}$ theoretical $K_d$), it requires full prescription migraine dosing and delivers ~970-fold saturation of CGRP receptors ($K_i = 0.067\text{ nM}$). Active clinical trials (`NCT07680686`, `NCT05654298`, `NCT05827887`, `NCT06692881`, `NCT05503082`) all evaluate migraine/CGRP pharmacology, not sEH/aging.

---

## 4. Safety, Toxicity Flags & Regimen Classification
* **Genetic Toxicology & Carcinogenicity:** **Negative** in Ames bacterial reverse mutation, *in vitro* chromosomal aberration, and *in vivo* rat bone marrow micronucleus assays; 2-year rodent carcinogenicity studies raised no persistent tumorigenic signal at clinical exposures.
* **hERG / QT Liability:** *In vitro* hERG $\text{IC}_{50} = 63\text{ }\mu\text{M}$ (~970× margin above unbound clinical $C_{\max} \approx 65\text{ nM}$ at 100 mg). Thorough QT (TQT) clinical study showed no clinically relevant QTcF prolongation.
* **DILI & Drug–Drug Interactions:** Unlike first-generation gepants, ubrogepant lacks a major idiosyncratic DILI warning on the FDA label, though severe hepatic impairment (Child-Pugh C) increases exposure and requires dose reduction to 50 mg. **Strong CYP3A4 inhibitors are contraindicated**; moderate/weak CYP3A4 modulators require dose adjustments.
* **Regimen & Safety Fit:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable as a `CHRONIC_DAILY_CANDIDATE`). Ubrogepant is indicated solely for acute intermittent migraine ($t_{1/2} = 5\text{–}7\text{ h}$; AbbVie developed atogepant specifically for daily prophylaxis) and chronic daily systemic CGRP antagonism carries vascular/GI/off-target liabilities unrelated to EPHX2.

---

## 5. Lab & OTC Access
* **CAS:** `1374248-77-7` (verified via PubChem).
* **Availability:** Available as an analytical/research standard from specialty chemical suppliers (e.g., MedChemExpress) for *in vitro* EPHX2 biochemical validation. **Not available OTC** and **not available as a cheap generic** (branded Rx Ubrelvy only).