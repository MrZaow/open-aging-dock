# Primary Scientific Audit: Inzomelid (`CHEMBL4650350`) on ROCK2 (`CHEMBL2973` / UniProt `O75116`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` *(provisional; pending human PK/safety disclosure and experimental ROCK2 validation)*

---

## 1. Compound Identity & Commercial Status
- **Primary Name / Synonyms:** Inzomelid, Emlenoflast (INN), IZD174 / IZD-174, MCC7840 / MCC-7840 (`CHEMBL4650350`, PubChem CID `122480653`, UNII `SC4RYG0M76`, BindingDB `BDBM50636753`).
- **CAS Registry Number:** `1995067-59-8` (verified via PubChem CID `122480653`).
- **SMILES:** `CC(C)n1ccc(S(=O)(=O)NC(=O)Nc2c3c(cc4c2CCC4)CCC3)n1`
- **Physicochemical Profile:** MW `388.5`, XLogP `3.6`, Rotatable Bonds `4`, QED `0.8421`.
- **Commercial / OTC Availability:** **Not approved and not OTC.** Inzomelid is an investigational small molecule originally developed by Inflazome Ltd. and acquired by Roche; it is available strictly as a research reagent (e.g., MedChemExpress `HY-137245`, TargetMol `T9222`) rather than a prescription or over-the-counter product.

---

## 2. Target Biology & PubMed Novelty
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).
- **Aging Rationale for ROCK2:** Literature links RhoA/ROCK1/2 signaling to age-related tissue dysfunction and senescence. Genetic disruption of `ROCK1`/`ROCK2` in cardiomyocytes promotes autophagy and reduces age-dependent cardiac fibrosis (`PMID:30848941`), while RhoA-ROCK1/ROCK2 activation exacerbates microglial neuroinflammation (`PMID:37408199`), ROCK2 signaling contributes to fibrotic kidney senescence (`PMID:41839244`), and ROCK2 inhibition enhances adipose thermogenic programming in mice (`PMID:31914704`).
- **Novelty Assessment:** PubMed contains **0 hits** connecting Inzomelid (`MCC7840`/`IZD174`/`Emlenoflast`) to `ROCK2` (verified via NCBI E-utilities; the sole direct PubMed hit for Inzomelid is `PMID:41099134` on NLRP3 in Parkinson's models). Structurally, Inzomelid shows very low similarity to known ROCK2 actives (`max_tanimoto = 0.1912`), representing a highly novel sulfonylurea-hexahydroindacene scaffold relative to canonical isoquinoline/indazole ROCK inhibitors.
- **Docking & Structural Plausibility:** Consensus docking affinity is strong (`-10.02 kcal/mol`; conf1 `-10.188 kcal/mol`, conf2 `-9.852 kcal/mol`) with `12` contacts spanning kinase hinge (`MET169_A`) and ATP-pocket/DFG residues (`ALA119_A`, `LYS121_A`, `ASP218_A`, `ALA231_A`, `ASP232_A`, `ILE98_A`, `GLY99_A`, `ARG100_A`, `LEU221_A`). However, only `1` polar contact is formed, and MD validation (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) has not yet been performed (`null`).

---

## 3. Known Pharmacology & Off-Target Profile
- **Primary Verified Mechanism (NLRP3):** Although the ChEMBL REST API returned `HTTP 500`, PubChem BioAssays (CID `122480653`) and PubMed establish Inzomelid as a potent, selective **NLRP3 inflammasome** inhibitor:
  - Human NLRP3 (UniProt `Q96P20`): `IC50 = 0.0395 uM` (`39.5 nM`) in LPS-activated human THP-1 cells (`PMID:38686671`); `IC50 = 1.74 uM` in PMA-primed THP-1 cells (`PMID:40036600`).
  - Mouse NLRP3 (UniProt `Q8R4B8`): `IC50 = 0.014 uM` (`14 nM`, `PMID:38751194`) and `IC50 = 0.016 uM` (`16 nM`, `PMID:37639823`) in mouse BMDMs.
- **Experimental ROCK2 Gap:** Neither PubChem BioAssays nor PubMed record any experimentally measured `IC50`, `Ki`, or `Kd` for Inzomelid against human ROCK2 (`O75116`). Thus, ROCK2 modulation remains an unvalidated *in silico* repurposing hypothesis, though its primary nanomolar NLRP3 inhibition independently targets inflammaging (`PMID:41099134`).

---

## 4. Oral Bioavailability, PK & Unbound Cmax vs. Affinity
- **Preclinical PK:** Designed as an improved, brain-penetrant analog of MCC950, Inzomelid demonstrated superior systemic exposure, half-life, BBB permeability, and oral bioavailability over MCC950 in rodent models (`PMID:41099134`), with vendor-cited murine PK reporting `%F ~ 67.2%` and `t1/2 ~ 5.02 h` (`20 mg/kg` PO total `Cmax = 60,467 ng/mL`).
- **Human Clinical PK (`NCT04015076`):** Phase 1 SAD/MAD, food-effect, and CAPS open-label evaluation (`NCT04015076`, Inflazome UK Ltd, `COMPLETED` March 2020) reportedly showed linear, dose-proportional plasma exposure and IL-1beta target engagement. However, **exact human doses (mg), human oral `%F`, plasma protein binding (`fu`), and human unbound `Cmax` are not posted on ClinicalTrials.gov or published in PubMed**.
- **Exposure-Affinity Margin:** Because human unbound `Cmax` and experimental ROCK2 `Ki`/`IC50` are both unavailable—and sulfonylureas frequently exhibit high plasma protein binding (low `fu`)—a quantitative unbound `Cmax / Kd` margin against ROCK2 cannot yet be established.

---

## 5. Clinical Safety & Development Status
- **Clinical Trials:**
  - `NCT04015076` (Phase 1 SAD/MAD + CAPS): `COMPLETED` with no reported safety halt.
  - `NCT04338997` (Phase 1 PK in Parkinson's disease with IZD174): `WITHDRAWN` due to *"Strategic decision by Sponsor"* following Roche's acquisition of Inflazome.
- **Safety Gaps:** No FDA black-box warning, hERG/QTc liability, carcinogenicity, endocrine toxicity, or clinical DILI has been publicly reported for Inzomelid. Nevertheless, its parent scaffold MCC950 suffered from safety/hepatotoxicity and PK liabilities (`PMID:41099134`), full Phase 1 liver enzyme and hERG datasets for Inzomelid remain unpublished, and potent systemic ROCK1/2 inhibition carries theoretical hypotension risks.
- **Regimen Fit (`CHRONIC_DAILY_CANDIDATE`):** Oral bioavailability, linear MAD PK, and chronic daily efficacy in 12-month neurodegeneration models (`PMID:41099134`) align with a **chronic daily** oral regimen rather than intermittent senolytic pulsing—contingent on obtaining human PK/DILI data and confirming selective ROCK2 binding via MD and kinase assay.