# Tier 1 Primary Audit: Olaparib (`BROAD_03147`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Verdict: `REJECTED_CLINICAL_SAFETY`

Although **olaparib** (`CHEMBL521686`, PubChem `CID:23725625`, CAS `763113-22-0`) displays strong *in silico* docking (`-10.152 kcal/mol`) and stable molecular dynamics binding (`STABLE_BINDER`, `md_rmsd_mean_A = 2.914 Å`, `md_interaction_kcal = -30.15 kcal/mol`) to **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH; *HPGD*, `UniProt:P15428`, `CHEMBL1293255`)**—with no prior literature evidence linking olaparib to 15-PGDH inhibition—it is **rejected for geroprotective repurposing** due to severe on-target **PARP1/2** (`IC50 = 1–5 nM`) genotoxicity and life-threatening clinical toxicities (fatal MDS/AML, pneumonitis, myelosuppression, and embryo-fetal lethality).

---

## 1. Computational Binding & Target Context
- **Target Biology:** 15-PGDH (`CHEMBL1293255`, `UniProt:P15428`) degrades prostaglandin E2 (PGE2); pharmacological inhibition of 15-PGDH has been shown to rejuvenate aged muscle mass and strength (`PMID:33303683`).
- **Docking & MD Profile:**
  - Consensus score: **`-10.152 kcal/mol`** (`conf1: -10.144 kcal/mol`, `conf2: -10.159 kcal/mol`), QED `0.6831`, `max_tanimoto = 0.2051` (structurally novel scaffold relative to known 15-PGDH ligands).
  - Binding pocket interactions: `13` total contacts (`3` polar) across `LEU139_A, ALA140_A, MET143_A, PRO144_A, ALA146_A, GLN147_A, GLY184_A, PHE185_A, ILE210_A, MET213_A`.
  - MD stability: **`STABLE_BINDER`** (`RMSD mean = 2.914 Å`, interaction energy `-30.15 kcal/mol`).

---

## 2. PubMed Novelty & ChEMBL Pharmacology
- **PubMed / Literature Novelty:** Pre-fetched PubMed (`[]`), ChEMBL bioactivity (`0` records for `CHEMBL521686` on `CHEMBL1293255`), and EuropePMC searches confirm **no published experimental evidence** that olaparib inhibits or modulates 15-PGDH (*HPGD*). Tangential literature hits (e.g., `PMID:23738712`, `PMID:34717701`) do not establish enzymatic 15-PGDH engagement.
- **Primary Pharmacology (`CHEMBL521686`, `PMID:18800822`):** Olaparib (AZD2281) is a launched, ultra-potent competitive **PARP1/2 inhibitor** designed for synthetic lethality in homologous-recombination-deficient tumors:
  - **PARP1 (`CHEMBL3105`):** `IC50 = 4.0–6.0 nM` (`5.0 nM` canonical)
  - **PARP2 (`CHEMBL5366`):** `IC50 = 1.0 nM`
  - **PARP1/2/3 (`CHEMBL3390820`):** `IC50 = 20.9 nM`
  - **Tankyrase-1 (`CHEMBL6164`):** `IC50 = 1500.0 nM` (`1.5 uM`)

---

## 3. Human Oral Bioavailability, PK & Dose Realism
- **Oral Bioavailability (`%F`):** Absolute human oral bioavailability has **not been determined** (BCS Class IV drug with poor aqueous solubility and permeability). The commercial tablet formulation (300 mg BID) achieves 77% higher steady-state AUC than the earlier 400 mg BID capsule formulation.
- **Clinical Exposure (`300 mg` tablet BID; MW `434.5 g/mol`):**
  - Single-dose geometric mean `Cmax`: `5.8 µg/mL` (`~13.35 µM` total; `Tmax = 1.5 h`, CV 36%).
  - Steady-state geometric mean `Cmax`: `7.7 µg/mL` (`~17.72 µM` total; CV 40%).
  - Plasma protein binding: **`~82%`** at `10 µg/mL` (`fu ≈ 0.18`).
  - **Estimated Unbound Steady-State `Cmax`:** `7.7 µg/mL × 0.18 = 1.39 µg/mL` **`≈ 3.19 µM` (`3,190 nM`)** (single-dose unbound `Cmax ≈ 2.40 µM`).
- **Selectivity / Target Engagement Mismatch:** While unbound `Cmax` (`~3.19 µM`) could theoretically engage a high-affinity off-target if confirmed *in vitro*, it exceeds olaparib's primary **PARP1 (`5 nM`) and PARP2 (`1 nM`) IC50s by ~640× to ~3,190×**, guaranteeing complete, systemic DNA-repair inhibition at clinical exposures.

---

## 4. Clinical Safety & Regimen Classification
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** (not suitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY`).
- **FDA Label Warnings & Oncology Safety Profile (`PMID:31157963`, `PMID:31806540`; `NCT03951415`, `NCT04236414`, `NCT05174832`):**
  - **Myelodysplastic Syndrome / Acute Myeloid Leukemia (MDS/AML):** Reported in `<1.5%` of monotherapy patients, with the **majority of cases having a fatal outcome**; mandates baseline and monthly CBC monitoring and permanent discontinuation upon confirmation.
  - **Pneumonitis:** Reported in `<1%` of monotherapy patients, including **fatal cases**.
  - **Embryo-Fetal Toxicity / Teratogenicity:** Causes fetal harm and embryo-fetal lethality below recommended human doses; requires contraception during therapy and for 6 months (females) or 3 months (males, plus sperm-donation restriction).
  - **Myelosuppression:** Frequent dose-limiting anemia, neutropenia, and thrombocytopenia driven by systemic PARP1/2 blockade and DNA damage accumulation.

---

## 5. Commercial & OTC Availability
- **CAS Numbers:** `763113-22-0` (free base; also `937799-91-2`, `1021843-02-6`).
- **Access:** Strictly **prescription-only antineoplastic (Lynparza)**; **not available OTC** and **no AB-rated generic** is commercially marketed in the US (FDA tentative generic approvals exist for 100 mg/150 mg tablets, e.g., NATCO Pharma, delayed by compound patent protection until late 2027). Available solely as a research reagent for preclinical *in vitro* screening.