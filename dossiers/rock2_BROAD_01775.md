# Primary Audit Dossier: Fenoverine vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Candidate:** Fenoverine (`BROAD_01775` | `CHEMBL1512949` | PubChem CID `72098` | CAS `37561-27-6`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent pulse longevity repurposing).
- **Rationale:** Despite strong *in silico* docking (`-10.024 kcal/mol`) and stable MD binding (`RMSD 1.887 Å`, `-51.82 kcal/mol`) with genuine target novelty against `ROCK2`, fenoverine carries an unacceptable risk of **life-threatening acute rhabdomyolysis**, **acute renal failure (ARF)**, **cardiac conduction block**, and **fatalities** (`PMID:32334639`, `PMID:7576832`), alongside withdrawal/phase-out in France and other European markets.

---

## 2. In Silico Binding & Target Novelty (`ROCK2` / `O75116`)
- **Docking & MD Metrics:** Consensus docking score `-10.024 kcal/mol` (`conf1: -9.775`, `conf2: -10.272`), `15` contacts (`2` polar) engaging `ILE98_A, ARG100_A, GLY101_A, ALA102_A, GLY104_A, GLU105_A, ALA119_A, GLU170_A, ALA231_A, ASP232_A`. MD confirms `STABLE_BINDER` (`md_rmsd_mean_A = 1.887 Å`, `md_interaction_kcal = -51.82 kcal/mol`). Low structural similarity to known `ROCK2` ligands (`max_tanimoto = 0.1875`; QED `0.5777`).
- **PubMed Novelty:** **0 PubMed records** link fenoverine to `ROCK2`, `Rho-associated protein kinase 2`, or Rho-kinase signaling (`pubmed_novelty: []`, confirmed across 26 total PubMed records for `"fenoverine"`).
- **ChEMBL Pharmacology (`CHEMBL1512949`):** `max_phase = 3.0`, `0` curated mechanism-of-action entries, and `0` `ROCK2` bioassays among 28 screening records. Known micromolar off-target potencies include Histone-lysine N-methyltransferase EHMT2 (`CHEMBL6032`, potency `1,584.9 nM`), Peripheral myelin protein 22 (`CHEMBL2007624`, `12,817.8 nM`), Tyrosyl-DNA phosphodiesterase 1 (`CHEMBL1075138`, `21,136.0 nM`), 4'-phosphopantetheinyl transferase (`CHEMBL1293248`, `25,118.9 nM`), Ubiquitin carboxyl-terminal hydrolase 1 (`CHEMBL1795087`, `56,234.1 nM`), and SARS-CoV-2 (`CHEMBL4303835`, `IC50 = 20,000.0 nM`).
- **Primary Established Mechanism:** Musculotropic spasmolytic (phenothiazine-piperazine derivative) acting as a voltage- and state-dependent calcium channel inhibitor (`PMID:1786520`): in rat smooth muscle patch-clamp assays, fenoverine inhibited slow `Ca2+` currents with `IC50 = 1.9 uM` (portal vein, -40 mV) and `2.3 uM` (myometrium, -70 mV), and fast `Ca2+` currents with `IC50 = 7.5 uM` (portal vein, -70 mV), with 5–7-fold higher potency on inactivated channels.

---

## 3. Clinical PK, Oral Bioavailability & Dose Realism
- **Clinical Regimen & Trials:** Historically dosed orally at **100 mg TID** (or **200 mg BID** with food) for irritable bowel syndrome (e.g., Phase 4 trial `NCT01507922`, COMPLETED; 8-week RCT at 100 mg TID vs trimebutine, `PMID:24262593`).
- **Oral Bioavailability (`%F`) & First-Pass Metabolism:** Quantitative human absolute `%F` and unbound plasma `Cmax` are **not published in open-access PubMed literature** (pre-registration dossier data; `MW = 459.6 Da`, `XLogP = 4.2`, `4` rotatable bonds). Fenoverine is orally absorbed with a ~5–7 h half-life (`PMID:20228043`, gastroretentive sustained-release formulation developed to flatten peak-trough swings) and undergoes **significant hepatic clearance/metabolism**, evidenced by dramatic systemic accumulation and toxicity in liver disease (`PMID:32334639`, `PMID:7576832`).
- **Plasma Exposure vs. Activity:** Human plasma HPLC assay validation spans `10–1,000 ng/mL` (`~21.8 nM – 2.18 uM` total plasma concentration, `PMID:1619577`). Because fenoverine is lipophilic (`XLogP = 4.2`, phenothiazine scaffold) and likely highly protein-bound, **unbound human plasma `Cmax` is expected to sit well below micromolar off-target `IC50`s** (`1.58–7.5 uM`) and cannot safely be escalated without triggering skeletal myotoxicity. Delivery workarounds (liposomal/sublingual/floating matrices) would not mitigate intrinsic systemic myotoxicity.

---

## 4. Clinical Safety Assessment (`REJECTED_CLINICAL_SAFETY`)
- **Acute Rhabdomyolysis & Fatalities (`PMID:32334639`):** In a 15-year South Korean hospital cohort (`N = 8,257` fenoverine prescriptions, 1999–2014), fenoverine-associated rhabdomyolysis occurred in **0.27%** overall (`22/8,257`), rising nearly 8-fold to **2.03%** (`19/936`, `p < 0.001`) in patients with liver cirrhosis versus `0.04%` (`3/7,321`) in non-cirrhotics. Among the 22 cases, **7 (31.8%) developed acute renal failure (ARF)** and **4 (18.2%) died**, driven by oliguric ARF (`p = 0.005`) and severe liver dysfunction (`p = 0.017`).
- **Cardiac Conduction, Drug Interactions & Genetic Susceptibility:**
  - `PMID:7576832`: Two clinical cases of fenoverine-induced rhabdomyolysis (1 fatal); **both patients exhibited transient left-bundle-branch block**, with pre-existing hepatopathy and **concomitant fibrate therapy** identified as major precipitants.
  - `PMID:8906430`: Muscle biopsy/31P-NMR workup of 7 patients with fenoverine myotoxicity/rhabdomyolysis showed 100% had underlying subclinical myopathies (mitochondrial myopathy, lipid storage myopathy, malignant hyperthermia susceptibility, oxidative metabolism defects).
  - Additional severe case reports document ARF (`PMID:1412146`, `PMID:1789536`, `PMID:1769482`, `PMID:2256602`) and **necrotizing enterocolitis** (`PMID:1426831`).
- **Regulatory Standing:** Withdrawn/phased out in France (*Spasmopriv*) and several European jurisdictions due to unfavorable risk-benefit balance.

---

## 5. Lab & OTC Access
- **CAS:** `37561-27-6` (verified via PubChem CID `72098`).
- **Availability:** **Not OTC** in major Western markets; strictly available as a **research chemical / analytical reference standard** from MedChemExpress, Sigma-Aldrich (via third-party partners), LGC Standards, and Toronto Research Chemicals.