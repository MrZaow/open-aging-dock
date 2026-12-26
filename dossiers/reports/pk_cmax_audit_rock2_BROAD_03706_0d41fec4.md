<!-- task_key=pk_cmax_audit:rock2_BROAD_03706 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Regorafenib (`rock2_BROAD_03706`)

## 1. Candidate & Physicochemical Profile
- **Candidate ID:** `rock2_BROAD_03706` (`BROAD_03706`)
- **Compound:** Regorafenib (Stivarga; BAY 73-4506)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`)
- **Identifiers:** PubChem CID `11167602` | CAS `755037-03-7`
- **Physicochemical Properties:** MW `482.8 g/mol` | XLogP `4.2` | Rotatable Bonds `5`
- **Canonical SMILES:** `CNC(=O)C1=NC=CC(=C1)OC2=CC(=C(C=C2)NC(=O)NC3=CC(=C(C=C3)Cl)C(F)(F)F)F`
- **Computational Prior:** Consensus docking `-9.982 kcal/mol` (`STABLE_BINDER`)

---

## 2. Human Clinical Dosing & Pharmacokinetics (FDA Stivarga Label)
- **Approved Oncology Regimen:** **160 mg orally once daily** (with a low-fat meal) for Days 1–21 of each 28-day cycle.
- **Bioavailability (`%F`):** Mean relative bioavailability of commercial film-coated tablets vs. oral solution is **69%–83%** (absolute oral bioavailability is not established in the FDA label).
- **Plasma Protein Binding (`fu`):** **99.5%** bound (`fu = 0.005`) for parent regorafenib; active metabolites **M-2** (`99.8%`, `fu = 0.002`) and **M-5** (`99.95%`, `fu = 0.0005`) exhibit even higher binding.
- **Elimination Half-Life (`t1/2`):** Geometric mean **28 hours** (range 14–58 h) for regorafenib; **25 hours** (14–32 h) for M-2; **51 hours** (32–70 h) for M-5.
- **Human Peak Plasma Concentration (`Cmax`):**
  - **Single 160 mg dose:** Geometric mean total `Cmax` = **2.5 µg/mL** (`5,178 nM` / `5.18 µM`, median `Tmax` 4 h) -> **Unbound `Cmax,u` = 25.9 nM** (`0.026 µM`).
  - **Steady state (160 mg QD):** Geometric mean total `Cmax` = **3.9 µg/mL** (`8,078 nM` / `8.08 µM`) -> **Unbound `Cmax,u` = 40.4 nM** (`0.040 µM`).
- **Blood-Brain Barrier (BBB) / CSF Penetration:** Clinical LC-MS/MS studies in glioma/CNS tumor patients detect regorafenib and M-2/M-5 in human CSF, but exposure is heavily restricted by extreme plasma protein binding (`fu = 0.005`) and efflux. Serum concentrations are **4- to 540-fold higher** than CSF, and pediatric Ommaya reservoir measurements report moderate CSF concentrations of **1–10 nM**.

---

## 3. Target Potency Comparison (ROCK2 vs. Primary Kinase Targets) & Safety Liability
- **Primary Kinome Potency vs. ROCK2:** Regorafenib is a multi-kinase inhibitor with **1–30 nM** biochemical potency against VEGFR1–3, TIE2, PDGFR-β, FGFR, KIT, RET, RAF-1, and BRAF. Standard kinome-wide profiling does **not** identify ROCK2 as a primary or high-affinity target (typically `Kd > 100 nM` or weak/undetectable direct inhibition, whereas selective ROCK2 inhibitors such as belumosudil exhibit IC50 ~105 nM).
- **Exposure-Potency Gap:** Even at the maximum oncology steady-state exposure (`Cmax,u = 40.4 nM` in plasma; `1–10 nM` in CSF), unbound concentrations fall short of validated ROCK2 enzymatic potency (`>100 nM`) while completely overlapping the **1–30 nM** window of VEGFR/PDGFR/RAF inhibition.
- **Severe Clinical Safety Block:** Stivarga carries an **FDA Boxed Warning for severe and fatal hepatotoxicity**, requiring intensive liver function monitoring, dose interruptions, or permanent discontinuation. Chronic systemic dosing is further limited by anti-angiogenic/multi-kinase toxicities (hand-foot skin reaction, severe hypertension, hemorrhage, GI perforation), necessitating an intermittent 21/28-day oncology cycle and precluding geroprotective or chronic non-oncology administration.

---

## 4. ClinicalTrials.gov Landscape
- **Sampled PK / Oncology Trials:**
  - `NCT01002378` (Phase 1, Completed): Food effect (high-fat and low-fat breakfast) on regorafenib PK.
  - `NCT00960258` (Phase 1, Completed): PK and safety of BAY73-4506 in Japanese patients with solid tumors.
  - `NCT04718909` (Phase 2, Unknown): Regorafenib + sintilimab vs. regorafenib in second-line HCC.
  - `NCT05608044` (Phase 2, Active, not recruiting): Botensilimab and balstilimab in colorectal cancer.
  - `NCT07148427` (Phase 2, Not yet recruiting): Immunotherapy + anti-angiogenic therapy and chemotherapy in gastric/GEJ adenocarcinoma.
- **Aging / Senescence Relevance:** Despite preclinical literature exploring senomorphic effects (e.g., SASP suppression in murine emphysema/COVID-19 models) and reduced neuroinflammation in Alzheimer's disease models, **no dedicated clinical trials** evaluate regorafenib for aging, cellular senescence, fibrosis, or neurodegeneration.

---

## 5. Audit Verdict: `PK_SAFETY_BLOCK`
Regorafenib cannot be repurposed for chronic or pulse ROCK2-mediated geroprotection. At the maximum approved oncology regimen (160 mg QD, 21/28 days), unbound plasma `Cmax` (`40.4 nM`) and CNS CSF exposure (`1–10 nM`) remain constrained by `99.5%` protein binding, sit below plausible ROCK2 direct inhibition (`Kd > 100 nM`), and already trigger severe multi-kinase toxicities governed by an **FDA Boxed Warning for fatal hepatotoxicity**.