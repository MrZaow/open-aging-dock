# Tier 1 Primary Audit: Talniflumate (`BROAD_04224`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (Disqualified from `CHRONIC_DAILY_CANDIDATE` due to non-selective COX-1/COX-2 NSAID GI, renal, and cardiovascular liabilities; not `REJECTED_CLINICAL_SAFETY` outright given clinical launch history and active Phase 4 investigation `NCT06777537`, but requires direct biochemical validation of both the parent ester and active metabolite against ROCK2).
- **Candidate Overview:** Talniflumate (`CAS: 66898-62-2`, PubChem `CID: 48229`, `CHEMBL1081506`, MW `414.3 g/mol`, `XLogP 5.3`, `QED 0.6141`) is a lipophilic phthalidyl ester **prodrug** of the fenamate NSAID **niflumic acid** (`CHEMBL63323`). Although intact talniflumate scored strongly in docking against **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, UniProt `O75116`; `consensus_kcal = -10.132 kcal/mol`, `conf1 = -10.298 kcal/mol`, `conf2 = -9.966 kcal/mol`, 17 contacts / 3 polar contacts involving `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`; `max_tanimoto = 0.2418`), **rapid first-pass esterase hydrolysis converts talniflumate to niflumic acid**, leaving systemic exposure of intact talniflumate negligible.

---

## 2. PubMed Novelty & Target Evidence
- **Aging / ROCK2 Novelty:** Pre-fetched `pubmed_novelty` returned `0` hits, and targeted PubMed queries confirmed **no published evidence** linking talniflumate to ROCK2 (`CHEMBL2973`, UniProt `O75116`), cellular senescence, or longevity. Only two tangential PubMed records appeared when broadening to `niflumic acid` + `Rho kinase/ROCK` (`PMID:28864467` on PGE2/Epac-1 in hepatic stellate cells; `PMID:19389160` using niflumic acid as a Ca²⁺-activated Cl⁻ channel blocker tool in rat pulmonary arteries), neither testing direct ROCK2 inhibition.
- **Molecular Dynamics Status:** `md_verdict: null` (`md_rmsd_mean_A: null`, `md_interaction_kcal: null`). Stability of the docked phthalidyl ester pose—and whether the hydrolyzed carboxylate metabolite niflumic acid retains ROCK2 affinity—is unverified.

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **ROCK2 (`CHEMBL2973`):** **0 recorded biochemical assays** (`IC50`/`Ki`) for either talniflumate (`CHEMBL1081506`) or niflumic acid (`CHEMBL63323`) in ChEMBL.
- **Talniflumate (`CHEMBL1081506`) Off-Targets:** Only weak micromolar HTS activities are annotated: `CHEMBL2007624` (PMP22 potency `7,208.0 nM`), `CHEMBL1795087` (USP1 potency `15,848.9 nM`), and `CHEMBL2093862` (RUNX1/CBFβ potency `39,810.7 nM`); inactive on `CHEMBL230` COX-2 (`AC50 > 30,000 nM`), `CHEMBL240` hERG/KCNH2 (`AC50 > 30,000 nM`), and `CHEMBL6020` BSEP (`IC50 > 1,000,000 nM`) prior to ester cleavage.
- **Active Metabolite Niflumic Acid (`CHEMBL63323`) Primary & Off-Targets:** Potent non-selective cyclooxygenase inhibition—**COX-1** (`CHEMBL221`, `IC50 = 1,064.0 nM`) and **COX-2** (`CHEMBL230`, `IC50 = 918.0 nM`, `AC50 = 9,400.0 nM`)—plus Ca²⁺-activated Cl⁻ channel (CaCC/TMEM16A) blockade, `NF-κB p105` (`CHEMBL3251`, potency `2,238.7 nM`), `TDP1` (`CHEMBL1075138`, potency `3,162.3 nM`), and `HIF-1α` (`CHEMBL4261`, potency `6,309.6 nM`). Direct hERG liability is low (`CHEMBL240`, `AC50 > 30,000 nM`).

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
- **Clinical Dosing & Commercial Status:** Verified `CAS: 66898-62-2`. Developed by Laboratorios Bagó (Argentina) and marketed as **prescription-only (Rx)** tablets (e.g., *Somalgen* `370 mg` in South Korea; **not OTC**, not FDA/EMA-approved). Standard oral clinical doses are **370–740 mg** (`PMID:27879193`, `PMID:32095470`), with `2` ClinicalTrials.gov records (`NCT02384928` completed; `NCT06777537` Phase 4 breast cancer neoadjuvant study).
- **Oral %F & First-Pass Metabolism:** Poor intrinsic aqueous solubility causes dissolution-limited absorption and a strong positive food/antacid effect (2–5× higher systemic exposure postprandially). Upon oral absorption, gut/hepatic/plasma esterases rapidly hydrolyze talniflumate into **niflumic acid** (`t1/2 ~2 h`, `Vd ~0.12 L/kg`, `CL ~45 mL/min`).
- **Human Plasma Cmax vs. Predicted Affinity:**
  - Single oral `370 mg` fasted dose (`PMID:27879193`): niflumic acid `Cmax = 286.8–290.7 µg/L` (`~1.02–1.03 µM` total; `AUClast = 1,151–1,154 µg·h/L`).
  - Single oral `740 mg` dose: fasted `Cmax ~224 ng/mL` (`~0.79 µM`), rising postprandially to `~800–1,150 ng/mL` (`~2.8–4.1 µM` total).
  - Because niflumic acid is **>90% bound to plasma proteins** (albumin), **unbound plasma Cmax of niflumic acid is ~80–100 nM (fasted 370 mg) to ~280–410 nM (fed 740 mg)**, whereas **unbound circulating intact talniflumate approaches 0 nM**. Even if intact talniflumate's docking score (`-10.132 kcal/mol`, theoretical `Kd ~37 nM`) were accurate, the docked phthalidyl ester does not survive first-pass metabolism in meaningful unbound concentrations.

---

## 5. Clinical Safety & Next-Step Gates
- **Safety Risks:** Systemic niflumic acid carries classical non-selective fenamate NSAID toxicities driven by `~1 µM` COX-1/COX-2 inhibition: gastric/duodenal mucosal erosion and GI bleeding, prostaglandin-dependent acute kidney injury (AKI), hyperkalemia, fluid retention, hypertension/cardiovascular thrombotic risk, and potential fenamate transaminitis/DILI. These preclude chronic daily administration (`CHRONIC_DAILY_CANDIDATE`) in aging populations.
- **Required Validation Before Progression:**
  1. Enzymatic ROCK2 (`CHEMBL2973`, `O75116`) kinase `IC50`/`Ki` assay comparing **niflumic acid** (`CHEMBL63323`) vs. intact **talniflumate** (`CHEMBL1081506`).
  2. MD simulation of both ligands in ROCK2 to check whether the cleaved carboxylate retains binding stability.
  3. Only proceed (strictly as an `INTERMITTENT_PULSE_ONLY` senomorphic probe) if niflumic acid demonstrates sub-micromolar (`IC50 < 300 nM`) ROCK2 inhibition matching its unbound clinical Cmax.