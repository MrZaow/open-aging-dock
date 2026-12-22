## Tier 1 Primary Audit: Trilaciclib (`BROAD_04485`) vs. ROCK2 (`CHEMBL2973`)

### 1. Compound Identity & Commercial / Regulatory Status
- **Name / IDs:** Trilaciclib (`BROAD_04485`; `CHEMBL3894860`; dihydrochloride `CHEMBL4650272`; PubChem CID `68029831`; CAS `1374743-00-6`).
- **Physicochemical Properties:** MW `446.5` g/mol, XLogP `2.6`, 3 rotatable bonds, QED `0.6392`. SMILES: `CN1CCN(c2ccc(Nc3ncc4cc5n(c4n3)C3(CCCCC3)CNC5=O)nc2)CC1`.
- **Availability & Regulatory Phase:** Although flagged as `Phase 2` in the BroadHub metadata, trilaciclib (Cosela) is an **FDA-approved (Phase 4, `max_phase: 4.0`) prescription-only (`Rx`) intravenous oncology supportive-care drug** (`oral: False`, `parenteral: True`), with 5 sampled ongoing Phase 2/3 trials (`NCT06699472`, `NCT05862610`, `NCT07881705`, `NCT06332287`, `NCT06992739`). It is **not** available OTC and has no approved oral formulation; non-clinical material is restricted to research chemical suppliers.

### 2. Target Novelty & In Silico Docking Assessment (`ROCK2`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **PubMed / Literature Novelty:** EuropePMC queries (`trilaciclib AND ROCK2`, 4 hits including `PMID:41960283`, `PMID:36349142`, `PMID:34207383`) show **zero experimental reports** of trilaciclib inhibiting ROCK2 or being repurposed as a ROCK2-targeted geroprotector. ChEMBL records no ROCK2 bioactivity for `CHEMBL3894860`, and FDA nonclinical kinase profiling indicates high selectivity for CDK4/6 (~10,000-fold margin at clinical plasma exposures over secondary kinases).
- **Docking & MD Status:** Consensus docking score is `-9.958 kcal/mol` (`conf1: -9.516 kcal/mol`, `conf2: -10.4 kcal/mol`) with 9 contacts (2 polar) across `ALA231_A, ARG100_A, ASP232_A, ILE98_A, LEU221_A, LYS121_A, MET169_A, PHE384_A, VAL106_A` and `max_tanimoto = 0.2564`. Molecular dynamics validation is pending (`md_verdict: null`), leaving predicted ROCK2 affinity unverified experimentally or dynamically.

### 3. ChEMBL Pharmacology & Off-Target Liability
- **Primary Mechanism:** Potent ATP-competitive inhibitor of **CDK4** (`CHEMBL331`) and **CDK6** (`CHEMBL2508`).
- **Verified ChEMBL Potencies (`CHEMBL3894860`):**
  - `CDK4/cyclin D1` (`CHEMBL1907601`): `IC50 = 0.8–1.0 nM` (`CHEMBL3886995`, `CHEMBL4406837`, `CHEMBL6096685`).
  - `CDK6/cyclin D3` (`CHEMBL2111448`): `IC50 = 4.0–5.64 nM`; `CDK6` (`CHEMBL2508`): `IC50 = 5.0 nM` (`CHEMBL6096691`).
  - `CDK9/cyclin T1` (`CHEMBL2111389`): `IC50 = 50.0 nM` (`CHEMBL6096685`).
  - `CDK2/cyclin E1` (`CHEMBL1907605`): `IC50 = 50,500 nM` (`CHEMBL5726291`); `CDK2` (`CHEMBL301`) `IC50 = 1,660–1,670 nM` (with one discordant entry at `1.66–1.67 nM` in `CHEMBL3886995`).
  - Cytotoxicity (`CHEMBL6096691`): `CC50 = 15,670 nM` (Caco-2), `22,700 nM` (HaCaT), `28,420 nM` (ARPE-19), `43,270 nM` (HUVEC), `50,250 nM` (HK-2).
- **On-Target Liability:** Sub-nanomolar CDK4/6 inhibition causes systemic G1 cell-cycle arrest in proliferating progenitors. Any exposure intended to engage an unvalidated off-target like ROCK2 would profoundly saturate CDK4/6.

### 4. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Route & Oral %F:** Administered **exclusively by 30-minute IV infusion** (`240 mg/m2` prior to chemotherapy; `PMID:38760542`, `PMID:41133004`, `PMID:42876373`). Human oral bioavailability (`%F`) is **not established / N/A** (`oral: False` in ChEMBL).
- **Clinical Cmax & Protein Binding:** At `240 mg/m2` IV, total plasma `Cmax` is `~1,000–1,100 ng/mL` (`~2.24–2.46 uM`, up to `2,210 ng/mL` in bridging cohorts). Human plasma protein binding is `70–91%` (free fraction `9–30%`), yielding an unbound `Cmax` of `~300–400 ng/mL` (`~0.8 uM`; or `~0.2–0.22 uM` at 91% binding).
- **Clearance & Half-Life:** Terminal `t1/2 ~14 h`, systemic clearance `~158 L/h`, volume of distribution `~1,130 L`, with extensive hepatic metabolism (aldehyde oxidase, CYP3A4, CYP2C8) and primarily fecal excretion (`79.1%` fecal, `14%` urinary).
- **Affinity vs. Exposure:** Even if `-9.958 kcal/mol` translated to low-nanomolar ROCK2 affinity below unbound IV `Cmax` (`~0.2–0.8 uM`), systemic exposure is ~100–1,000-fold above `CDK4/6 IC50` (`0.8–5.6 nM`), precluding selective ROCK2 engagement.

### 5. Clinical Safety & Regimen Fit Classification
- **hERG & Cardiac Safety:** In vitro hERG `IC50 = 9.07 ug/mL` (`~20 uM`), giving a `22–30x` margin over unbound clinical `Cmax` without QTc prolongation `>10 ms` at `240 mg/m2`.
- **FDA Label Warnings & Adverse Reactions:** Warnings/precautions include **interstitial lung disease (ILD) / pneumonitis**, **acute drug hypersensitivity / anaphylaxis**, **injection-site phlebitis/thrombophlebitis**, and **embryo-fetal toxicity**. Common AEs (`>=10%`) include fatigue, hypocalcemia, hypokalemia, hypophosphatemia, **AST elevation**, headache, and pneumonia.
- **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` and impractical/unsafe for `INTERMITTENT_PULSE_ONLY` aging repurposing due to IV-only delivery, unverified ROCK2 activity, potent `0.8–5.6 nM` CDK4/6 cell-cycle arrest, and ILD/hypersensitivity/embryo-fetal toxicity risks).