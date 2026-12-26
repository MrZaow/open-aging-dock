# Primary Scientific Audit: NVP-BEZ235 (`BROAD_03112`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict & Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**

---

## 1. Compound Identity & Commercial / Regulatory Status
- **Name / Synonyms:** NVP-BEZ235, Dactolisib, RTB101 (`CHEMBL1879463`, PubChem `CID:11977753`)
- **CAS Numbers:** `915019-65-7` (free base) / `1028385-31-0` (tosylate/salt form)
- **Target Evaluated:** Rho-associated protein kinase 2 (ROCK2, `CHEMBL2973`, `UniProt:O75116`)
- **Physicochemical Profile:** MW `469.5 Da`, `XLogP = 5.2`, rotatable bonds `3`, `QED = 0.3236`, `max_tanimoto = 0.186`
- **Commercial / OTC Availability:** **Not FDA/EMA-approved and not available OTC.** Available solely as an investigational/research chemical reagent. Oncology development was discontinued, and aging-focused repurposing (as RTB101) failed to achieve regulatory approval.

---

## 2. In Silico Screen vs. Experimental Target Validation (PubMed & ChEMBL)
- **Computational Prediction:** NVP-BEZ235 scored `-9.899 kcal/mol` consensus docking (`conf1`: `-10.556 kcal/mol`, `conf2`: `-9.243 kcal/mol`) with `8` contacts (`3` polar; ATP-hinge/P-loop residues including `LYS121_A`, `MET169_A`, `MET172_A`, `ASP218_A`, `ASP232_A`) and a `STABLE_BINDER` MD profile (`RMSD = 1.702 Å`, interaction energy `-31.35 kcal/mol`).
- **Experimental Disproof (ChEMBL Kinome Profiling):** Direct target-landscape profiling of clinical kinase drugs (`CHEMBL3991601`, `PMID:29191878`) explicitly tested NVP-BEZ235 (`CHEMBL1879463`) against **ROCK2 (`CHEMBL2973`)** and measured **`Kd > 30,000 nM` (`> 30 uM`)**—confirming **no meaningful direct binding or inhibition** of ROCK2.
- **PubMed Novelty:** `0` PubMed co-citations linking NVP-BEZ235/dactolisib directly to ROCK2 inhibition (`pubmed_novelty = []`). Thus, the docking/MD hit represents an **experimental false positive** rather than a valid ROCK2 repurposing lead.

---

## 3. ChEMBL Primary Pharmacology & Off-Target Liability
NVP-BEZ235 is a potent, ATP-competitive **dual pan-class I PI3K / mTOR inhibitor** (ChEMBL mechanisms on `CHEMBL2842` and `CHEMBL3559703`) with nanomolar potency on growth/survival and DNA-damage kinases:
- **PI3Kα (`CHEMBL4005`):** `IC50 = 4.0 nM` (`<10–20 nM`)
- **PI3Kγ (`CHEMBL3267`):** `IC50 = 5.0 nM`
- **PI3Kδ (`CHEMBL3130`):** `IC50 = 7.0 nM`
- **mTOR (`CHEMBL2842`):** `IC50 = 21.0 nM` (`<10–21 nM`)
- **PI3Kβ (`CHEMBL3145`):** `IC50 = 75.0 nM`
- **Additional Kinome Off-Targets:** `CSF1R` (`CHEMBL1844`, `Ki = 316.23 nM`), `LTK` (`CHEMBL5627`, `Ki = 316.23 nM`), `ALK` (`CHEMBL4247`, `Ki = 794.33 nM`), and ATR kinase (`PMID:29685176`).

---

## 4. Human Pharmacokinetics (%F, Clinical Dose, Cmax vs. Affinity)
- **Oral Bioavailability (%F) & Variability:** Human Phase Ib evaluation (`PMID:28480601`) demonstrated **low oral bioavailability**, slow absorption, and **high inter-patient pharmacokinetic variability** (CV frequently `>100%`), driven by poor aqueous solubility and high lipophilicity (`XLogP = 5.2`).
- **Clinical Exposure (`Cmax`) vs. ROCK2 Affinity:**
  - At oncology oral doses (`200–400 mg BID`), total plasma `Cmax` ranges from **`22–370 ng/mL` (`~47–788 nM`)**, with unbound `Cmax` substantially lower.
  - At the low-dose geroscience regimen (`10 mg/day` RTB101, `PMID:33977284`), systemic exposure is ~20–40-fold lower still.
  - Even peak total oncology `Cmax` (`<= 788 nM`) is **>38-fold below** the experimental ROCK2 `Kd > 30,000 nM`, whereas PI3K/mTOR isoforms (`IC50 = 4–21 nM`) are completely saturated. Direct ROCK2 engagement in humans is pharmacologically unachievable.

---

## 5. Clinical Safety & Trial Outcomes
- **Oncology Dose-Limiting Toxicities:** Pan-PI3K/mTOR blockade at therapeutic oncology doses causes severe GI and systemic toxicities (diarrhea, nausea/vomiting, mucositis/stomatitis, rash, fatigue, hyperglycemia, and immunosuppression). Multiple oncology trials were halted (`NCT01453595` terminated; `NCT01690871` withdrawn), prompting nanoparticle/liposomal reformulation attempts (`PMID:31581445`, `PMID:29482386`, `PMID:35413842`).
- **Aging / Geroprotection Trial Outcomes:** Tested at low dose (`10 mg/day`) as RTB101 in older adults (`PMID:33977284`, *Lancet Healthy Longevity* 2021), it was tolerable at `10 mg/day` but **failed its Phase 3 primary efficacy endpoint** for reducing respiratory tract infections, and `NCT04409327` (Phase 2 in older nursing home residents) was terminated.

---

## 6. Conclusion & Regimen Fit
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` against ROCK2).
- **Rationale:** NVP-BEZ235 is experimentally inactive against ROCK2 (`Kd > 30,000 nM`, `PMID:29191878`), exhibits poor/erratic oral PK (`PMID:28480601`), and induces severe pan-PI3K/mTOR/ATR off-target toxicity (`IC50 = 4–21 nM`) at doses orders of magnitude below any theoretical ROCK2 occupancy.