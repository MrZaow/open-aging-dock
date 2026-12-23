## Executive Summary & Regimen Classification

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable as either a `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` longevity/aging regimen)*  

Although **duvelisib** (`BROAD_01542`, `CHEMBL3039502`, PubChem CID `50905713`, CAS `1201438-56-3`) scored `-9.958 kcal/mol` (`conf1: -9.895`, `conf2: -10.021 kcal/mol`; `9` contacts, `3` polar) in silico against **Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, UniProt `O75116`)**, it fails both experimentally and clinically:
1. **Experimental refutation of ROCK2 binding:** Direct radiometric HotSpot kinase profiling in ChEMBL (`CHEMBL5720544`, document `CHEMBL5715954`, `PMID:27784673`) demonstrated **103.42% residual human ROCK2 enzyme activity at 1 uM (`1000 nM`)** — i.e., **0% inhibition** of `CHEMBL2973`.
2. **Severe clinical toxicity (FDA Black Box Warnings):** Duvelisib is a potent immunosuppressive dual **PI3Kdelta/PI3Kgamma** oncology drug carrying **FDA Boxed Warnings** for fatal and/or serious toxicities, including treatment-related mortality, opportunistic infections, colitis, cutaneous reactions, and pneumonitis.

---

## 1. Target Novelty & Experimental Pharmacology (ChEMBL / PubMed)

- **PubMed Novelty vs. ROCK2 Aging:** `0` PubMed articles link duvelisib to ROCK2 inhibition or aging/longevity repurposing (`pubmed_novelty: []`). Any literature co-occurrence reflects indirect PI3K pathway cross-talk with Rac/Rho migration signaling rather than direct ROCK2 engagement.
- **Direct ROCK2 Assay (`CHEMBL2973`, UniProt `O75116`):** In `CHEMBL5720544` (*Blood* 2017, `PMID:27784673`), duvelisib tested at `1 uM` against human ROCK2 showed **103.42% activity** (no inhibition), establishing that the `-9.958 kcal/mol` docking score is a **virtual screening false positive**.
- **Primary Pharmacology & Off-Targets (`CHEMBL3039502`):**
  - **PI3Kdelta (`CHEMBL3130` / `CHEMBL2111432`):** `IC50 = 0.5–2.5 nM` (literature biochemical values down to `2.5–23 pM`).
  - **PI3Kgamma (`CHEMBL3267`):** `IC50 = 2.0–2.9 nM`.
  - **PI3Kbeta (`CHEMBL3145` / `CHEMBL3038510`):** `IC50 = 8–85 nM`.
  - **PI3Kalpha (`CHEMBL4005` / `CHEMBL2111367`):** `IC50 = 400–1602 nM`.

---

## 2. Human Pharmacokinetics & Unbound Exposure vs. Affinity

Per the FDA prescribing information for **Copiktra (duvelisib)** (Section 12.3) and PubChem (`CID 50905713`, `MW = 416.9 g/mol`, `XLogP = 4.1`):
- **Approved Clinical Dose:** `25 mg` orally twice daily (`BID`).
- **Oral Bioavailability (`%F`):** `42%` (healthy volunteers, `25 mg` oral dose).
- **Steady-State Total `Cmax`:** `1.5 ug/mL` geometric mean (`CV 64%`), equivalent to **`3.60 uM`** total plasma concentration.
- **Plasma Protein Binding (PPB):** `>98%` (`fu < 0.02`, concentration-independent).
- **Unbound Plasma `Cmax,u`:** **`<0.072 uM` (`<72 nM`)**.
- **Target Engagement Margin:** Unbound clinical `Cmax,u` (`<72 nM`) is **`>13-fold` below `1000 nM` (`1 uM`)**, where duvelisib still showed **no ROCK2 inhibition (`103.42%` activity)**. Conversely, `<72 nM` unbound exposure exceeds `PI3Kdelta`/`PI3Kgamma` `IC50` (`0.5–2.9 nM`) by `25–140x`, guaranteeing profound off-target pan-immune PI3Kdelta/gamma suppression at any dose capable of approaching ROCK2 affinity.

---

## 3. Clinical Safety, Regulatory Status & Commercial Availability

- **FDA Boxed Warnings (Copiktra):**
  - **Treatment-Related Mortality:** Increased overall mortality observed in randomized oncology testing (DUO trial).
  - **Fatal/Serious Infections:** Opportunistic infections including *Pneumocystis jirovecii* pneumonia and cytomegalovirus (CMV).
  - **Diarrhea or Colitis:** Severe and fatal non-infectious intestinal inflammation.
  - **Cutaneous Reactions:** Severe and fatal skin toxicities.
  - **Pneumonitis:** Fatal and/or serious non-infectious lung inflammation.
- **Additional Toxicities & Pharmacovigilance:** Hepatotoxicity/transaminase elevation (DILI risk), severe neutropenia, and embryo-fetal toxicity per FDA warnings and FAERS post-marketing analyses (`PMID:43080246`, `PMID:42547343`), alongside oncology clinical evaluation (`NCT02049515`, `NCT03534323`, `NCT05508659`, `PMID:43052095`).
- **CAS & Commercial/OTC Status:** CAS **`1201438-56-3`** is verified for **duvelisib** (brand name **Copiktra**, `15 mg` and `25 mg` capsules). It is a **prescription-only oncology agent (not OTC)**. Notably, its US accelerated approval for relapsed/refractory follicular lymphoma was voluntarily withdrawn (Dec 2021 / Apr 2022), and EU marketing authorization was withdrawn; remaining US use is restricted to relapsed/refractory CLL/SLL after at least two prior therapies.

---

## 4. Conclusion

Duvelisib is **experimentally inactive on ROCK2 at `1 uM`** (`CHEMBL5720544`, `PMID:27784673`) and carries **unacceptable FDA Black Box toxicities** driven by `0.5–2.9 nM` PI3Kdelta/gamma immunosuppression. Neither chronic daily nor intermittent pulse dosing is justifiable for ROCK2 aging repurposing.