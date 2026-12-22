# Primary Audit: MK-0557 (`BROAD_02802`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` (conditionally safe for chronic oral daily dosing at `1 mg/day` based on 52-week Phase 3 human trials, **pending experimental ROCK2 potency and human unbound PK validation**).

---

## 2. Compound Identity & Commercial Availability
- **Name / ID:** MK-0557 (`BROAD_02802`, `CHEMBL595573`, PubChem `CID 11491176`)
- **CAS Numbers:** `328232-95-7` (primary), `935765-76-7` (verified via PubChem)
- **Physicochemical Profile:** MW `406.4` g/mol, XLogP `2.6` (ChEMBL LogD `3.2`), 3 rotatable bonds, `QED = 0.6719`
- **Regulatory & Commercial/OTC Status:** Discontinued Phase 3 investigational agent (Merck & Co.). **Not FDA/EMA-approved and not available OTC or as a prescription medicine.** Available solely as a research-grade reagent from chemical suppliers (e.g., Sigma-Aldrich, Cayman Chemical, MedChemExpress).

---

## 3. PubMed & Literature Novelty (ROCK2 / Aging)
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).
- **Pre-fetched & EuropePMC Verification:** Zero experimental literature links MK-0557 to ROCK2 inhibition or aging/longevity/senescence. Pre-fetched PubMed novelty returned `0` hits; EuropePMC query `"MK-0557" AND ("ROCK2" OR "ROCK-2" OR "Rho kinase" OR "Rho-associated")` returned only 1 tangential anti-obesity review (`PMID:24105257`), and `"MK-0557" AND (aging OR longevity OR senescence)` returned 12 unrelated NPY/cancer/neuroendocrine articles.
- **Structural Novelty:** Low similarity to known ROCK2 ligands (`max_tanimoto = 0.2568`). Docking suggests favorable binding (`consensus_kcal = -10.076` kcal/mol; `conf1 = -10.394`, `conf2 = -9.758` kcal/mol; 12 contacts, 2 polar interactions involving `LYS121_A`, `ASP218_A`, `ASP232_A`, `ALA102_A`, `ARG100_A`, `GLY99_A`-`PHE103_A`, `ILE98_A`, `LEU221_A`), but molecular dynamics (`md_verdict: null`) and biochemical assays are lacking.

---

## 4. ChEMBL Pharmacology & Off-Target Profile
- **Primary Known Target:** Highly potent, selective **Neuropeptide Y receptor type 5 (NPY5R)** antagonist:
  - Human NPY5R (`CHEMBL4561`): `IC50 = 1.259–1.3 nM` (`CHEMBL1152582` / `PMID:19720539`; `CHEMBL1287671` / `PMID:20951033`), `Ki = 1.6 nM` (`CHEMBL2016500` / `PMID:22445286`).
  - Rat NPY5R (`CHEMBL2548`): `IC50 = 2.1 nM` (`PMID:19720539`).
- **Selectivity & Kinase/ROCK2 Risk:** Literature profiling reports `>7,500`-fold selectivity for NPY5R over other GPCRs, receptors, enzymes, and ion channels (no notable off-target activity up to `1 uM`). No ROCK2 (`CHEMBL2973`) or kinase inhibition data exist in ChEMBL for `CHEMBL595573`. Given the `>1 uM` clean panel profile, potent sub-micromolar ROCK2 inhibition is unproven and potentially unlikely without direct `IC50`/`Ki` confirmation.
- **Cell Viability Screens:** ChEMBL (`CHEMBL4689842`) lists `Growth Rate = 0.0` in HEK-293T (`CHEMBL3706568`), U2OS (`CHEMBL615023`), and fibroblasts (`CHEMBL5314315`), without reported cytotoxicity flags.

---

## 5. Pharmacokinetics, Oral Bioavailability & Unbound Cmax vs. Affinity
- **Preclinical ADME (`PMID:19720539` / `CHEMBL1152582`):** Orally active in rats (`MED = 1–3 mg/kg`), metabolically stable (`hepatocyte CL = 9.0 mL/min/kg`), low P-gp efflux liability (`LLC-PK1` efflux ratio `1.05–1.74`), CNS-penetrant (rat brain uptake `2.15 nmol/g`, CSF `0.152 uM`, plasma/uptake `1.59 uM` at `3.0 mg/kg`).
- **Human PK Gap:** In human trials, `1 mg/day` oral dosing achieved near-complete central NPY5R occupancy by PET (`PMID:17011500`), and `10 mg/day` was tested in Phase 2 (`NCT00482430`). However, **exact human absolute oral bioavailability (`%F`), human `Cmax`, plasma protein binding (`PPB`/`fu`), and `t1/2` are not publicly reported** in open PubMed or ChEMBL records.
- **Exposure vs. Target Margin:** At `1 mg/day` (MW `406.4`), achieving `>90%` occupancy of NPY5R (`Ki = 1.6 nM`) implies unbound human plasma/CNS concentrations in the low nanomolar range (`~1–10 nM`). Even if docking (`-10.076` kcal/mol) translated to mid-nanomolar ROCK2 binding, **unbound `Cmax` at `1 mg/day` is expected to be dominated by NPY5R blockade (`1.6 nM`)** and likely sub-therapeutic for an off-target kinase interaction unless confirmed to have low-nanomolar ROCK2 `IC50` and adequate human unbound `Cmax` at higher doses (`10 mg/day`).

---

## 6. Clinical Safety Summary
- **Human Trial Exposure:** 5 completed Phase 2/3 trials (`NCT00092859` 2-year Phase 3, `NCT00092872` 1-year Phase 3, `NCT00533598`, `NCT00533481`, `NCT00482430`), including `n = 1,661` patients over 52 weeks (`PMID:17011500`), `n = 359` randomized over 52 weeks (`PMID:17426325`), and `n = 497` over 24 weeks (`PMID:17712121`) at `1 mg/day`.
- **Safety Findings:** Safe and well-tolerated over 1–2 years with no black-box warnings, DILI, hERG/QT signals (clean up to `1 uM` in preclinical ion-channel screens), or clinically meaningful vital-sign/metabolic lab abnormalities vs. placebo. Discontinuation stemmed exclusively from insufficient weight-loss efficacy (`~1.1–1.6 kg` placebo-subtracted at 52 weeks, `PMID:17011500`, `PMID:17426325`).

---

## 7. Required Next Steps to Resolve Uncertainty
1. **Biochemical Assay:** Measure experimental human ROCK2 (`O75116`) `IC50`/`Ki` (and ROCK1 selectivity) to confirm whether `-10.076` kcal/mol docking reflects true activity or a false positive.
2. **MD Simulation:** Run MD on `rock2_BROAD_02802` (`md_verdict` currently `null`) to assess pose stability at `LYS121`/`ASP218`–`ASP232`.
3. **Human PK Margin:** Obtain human `%F`, `Cmax`, and `fu` at `1–10 mg/day` to verify unbound `Cmax >= ROCK2 IC50`, and account for obligate on-target central NPY5R antagonism (`Ki = 1.6 nM`).