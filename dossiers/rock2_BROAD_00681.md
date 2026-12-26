# Tier 1 Primary Audit: BFH772 (`rock2_BROAD_00681`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** for chronic daily systemic dosing (`CHRONIC_DAILY_CANDIDATE` excluded); **`UNCERTAIN` / unviable** for `INTERMITTENT_PULSE_ONLY` unless experimental ROCK2 binding and human oral PK/safety demonstrate a therapeutic window above potent systemic VEGFR2 blockade.
- **Compound Identity:** **BFH772** (`BFH-772`, `NVP-BFH772`; `CHEMBL4080062`, max clinical phase 2.0; PubChem `CID: 24756034`; CAS `890128-81-1`; formula `C23H16F3N3O3`, MW `439.39` Da; `XLogP = 4.2` / ChEMBL `alogp = 5.19`; `TPSA = 84.34` Å²; `HBD = 2`, `HBA = 5`, `QED = 0.4474`).
- **Commercial / Regulatory Status:** Unapproved investigational Novartis compound (`first_approval: None`, `oral: False`, `topical: False` in ChEMBL). Available strictly as a research chemical (e.g., Cayman, Selleckchem, MedChemExpress, AdooQ); **not OTC** and not clinically marketed.

---

## 2. Computational Docking & MD Evidence (ROCK2, `CHEMBL2973` / UniProt `O75116`)
- **Docking Affinity & Novelty:** Consensus score **`-9.907 kcal/mol`** (`conf1 = -10.147`, `conf2 = -9.667 kcal/mol`), with `max_tanimoto = 0.2366` relative to known ROCK2 ligands (high structural novelty).
- **Binding Interface:** `12` total contacts (`4` polar) engaging ROCK2 ATP-pocket residues `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA119_A`, `MET169_A`, `ASP218_A`, `LEU221_A`, `ALA231_A`, and `ASP232_A`.
- **MD Stability:** Classified `STABLE_BINDER` with mean RMSD **`1.595 Å`** and mean interaction energy **`-31.26 kcal/mol`**.

---

## 3. PubMed Novelty & Target Validation Gap
- Pre-fetched PubMed queries (`pubmed_novelty`, `pubmed_pk_safety`) returned `0` hits, and targeted NCBI PubMed searches for `BFH772` / `890128-81-1` returned only **`PMID:39168013`** (2024 rosacea drug-repositioning *in silico* study), while ChEMBL links two medicinal chemistry publications: **`PMID:26629594`** (2016, *J Med Chem*) and **`PMID:29400470`** (2018, *J Med Chem*).
- **Zero published literature** associates BFH772 with **ROCK2 (`O75116`)**, senescence, or aging. Furthermore, ChEMBL contains **no experimental `IC50`/`Ki` measurements** for `CHEMBL4080062` against `CHEMBL2973`.

---

## 4. Known ChEMBL Pharmacology & Off-Target Liability
BFH772 was specifically optimized as a potent, selective, orally active **VEGFR2 (`CHEMBL279`)** kinase inhibitor (`PMID:26629594`, `PMID:29400470`):
- **Primary Target (`CHEMBL279`, VEGFR2):**
  - Recombinant human VEGFR2 kinase domain: `IC50 = 2.7 nM`
  - Cellular VEGFR2 autophosphorylation: `IC50 = 3.0 nM` (HUVEC), `IC50 = 4.6 nM` (CHO)
  - Ba/F3 KDR proliferation: `IC50 = 1.3 nM` (`PMID:29400470`) / `2.0 nM` (`PMID:26629594`)
  - VEGF-stimulated HUVEC proliferation (`CHEMBL613979`): **`IC50 < 0.01 nM`** (vs. bFGF-stimulated HUVEC `IC50 > 3000 nM` and parental Ba/F3 `IC50 > 10000 nM`, confirming target-driven anti-angiogenic arrest rather than non-specific cytotoxicity).
- **Kinase Off-Targets (`PMID:26629594`):**
  - **RET (`CHEMBL2041`):** `IC50 = 30.0 nM` (NIH3T3 autophosphorylation), `104.0 nM` (PTC3-RET Ba/F3)
  - **PDGFRβ (`CHEMBL1913`):** `IC50 = 30.0 nM` (BALB/3T3 autophosphorylation), `27.0 nM` (Tel-PDGFRβ Ba/F3)
  - **KIT K642E (`CHEMBL1936`):** `IC50 = 30.0 nM` (GIST882 cells; wild-type GST-c-KIT `IC50 > 2000 nM`)
  - ~500-fold selective over VEGFR3 (`CHEMBL1955`, `IC50 = 1100 nM`) and VEGFR1 (`CHEMBL1868`, `IC50 = 1700 nM`), and weak/inactive (`IC50 > 500–10000 nM`) against EGFR (`CHEMBL203`), ERBB2 (`CHEMBL1824`), INSR (`CHEMBL1981`), IGF1R (`CHEMBL1957`), BCR-ABL (`CHEMBL2096618`), FLT3-ITD, MET, ALK, and FGFR3 (`6540 nM`).

---

## 5. Pharmacokinetics, Oral Bioavailability (%F), and Exposure Margin
- **Preclinical Rat PK (`CHEMBL612558`, `PMID:26629594`, OFA rat):**
  - IV (`1 mg/kg`): `CL = 3.0 mL/min/kg`, `Vdss = 0.63 L/kg`, `T1/2 = 2.5 hr`.
  - Oral (`3 mg/kg` PO): **`F = 46.0%`**, `Tmax = 2.0 hr`, `T1/2 = 4.1 hr`, dose-normalized `Cmax/dose = 1.57 µmol/L`, `AUC/dose = 13.2 µmol·hr/L`.
  - Preclinical mouse models showed anti-angiogenic and anti-metastatic efficacy (`B16-BL6` `TGI = 54–71%`) at `0.3–3 mg/kg/day` PO.
- **Human PK & Unbound `Cmax` vs. Affinity Gap:**
  - **No public human oral PK data exist.** Both completed clinical trials—**`NCT00987870`** (Phase 1/2, psoriasis, n=15) and **`NCT01449591`** (Phase 2, rosacea, n=36, 12-week **1% topical ointment**)—used **topical** delivery and posted **no results (`hasResults=False`)**.
  - Human `%F`, plasma protein binding (`fu`), and human unbound `Cmax` are unpublished. Even assuming rat-like oral absorption, achieving nanomolar-to-micromolar unbound plasma concentrations to engage a putative off-target like ROCK2 would completely saturate **VEGFR2 (`IC50 = 1.3–4.6 nM`; HUVEC `< 0.01 nM`)** and likely engage **RET/PDGFRβ/KIT (`30 nM`)**.

---

## 6. Clinical Safety & Translational Risk Assessment
- **Database Safety Flags:** ChEMBL `drug_warnings = []` and `black_box_warning = 0` (reflecting unapproved Phase 2 status). No public **hERG** `IC50`, **DILI** assessment, or human systemic AE tables are available.
- **Translational Liability:** Systemic VEGFR2 inhibition (`< 0.01–4.6 nM`) carries well-established anti-angiogenic class risks—hypertension, endothelial dysfunction, impaired wound healing, proteinuria, and microvascular rarefaction—which are incompatible with chronic systemic aging prophylaxis and explain Novartis's pivot to topical dermatology trials (`NCT00987870`, `NCT01449591`).
- **Required Next Data (to resolve `UNCERTAIN_NEEDS_DATA`):** (1) Direct biochemical `IC50`/`Ki` profiling against human ROCK2 (`CHEMBL2973`) vs. VEGFR2 (`CHEMBL279`), (2) hERG and hepatotoxicity/DILI panels, and (3) human plasma protein binding (`fu`) and oral PK/safety data if any systemic dosing were ever contemplated.