<!-- task_key=synthesis_dossier:15pgdh_AI_DES_fbdd1794 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Wet-Lab Dossier: `HI-AZETIDINE-ACID` (`15pgdh_AI_DES_fbdd1794`)

## 1. Candidate Summary & Identification
- **Candidate ID / Mol ID:** `15pgdh_AI_DES_fbdd1794` / `AI_DES_fbdd1794`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **IUPAC Name:** `4-((1-(4-hydroxy-1H-indole-2-carbonyl)azetidin-3-yl)methyl)benzoic acid`
- **SMILES:** `O=C(c1cc2c(O)cccc2[nH]1)N1CC(Cc2ccc(C(=O)O)cc2)C1` (Formula: $\text{C}_{20}\text{H}_{18}\text{N}_2\text{O}_4$)
- **Computational Status:** AI Design hit; consensus docking score **-10.111 kcal/mol**; MD validation pending (`md_verdict: null`, `md_rmsd_mean_A: null`).

---

## 2. CAS Verification & Commercial Sourcing Feasibility

### Registry & Catalog Audit
- **PubChem & ChEMBL Status:** Exact SMILES queries against PubChem returned **no entry** (`HTTP 404 PUGREST.NotFound` / `CID: 0`), and a ChEMBL 2D similarity search ($\ge 70\%$ Tanimoto) returned **0 matches**. No CAS Registry Number is assigned.
- **Pre-fetched Trial Exclusion:** The two pre-fetched ClinicalTrials.gov records (`NCT00267267` Torcetrapib; `NCT02227784` Evacetrapib) are unrelated CETP-inhibitor Phase 3 trials and carry zero relevance to `HI-AZETIDINE-ACID` or `15-PGDH`.
- **<= 1-Week Off-the-Shelf Delivery Verdict:** **Not available off-the-shelf** at MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich. Because this is a novel *de novo* AI-designed scaffold, **custom synthesis (3–6 weeks)** via an on-demand CRO (e.g., Enamine REAL/Custom, WuXi GalaXI, ChemBridge) is required.

### Recommended 2-Step Custom Synthesis Route
1. **Amide Coupling:** Couple commercially available **4-hydroxy-1H-indole-2-carboxylic acid** with **methyl 4-(azetidin-3-ylmethyl)benzoate** (or *tert*-butyl ester) using HATU/DIPEA in DMF.
2. **Deprotection:** Saponify with $\text{LiOH}$ ($\text{THF/H}_2\text{O}$) or cleave with TFA/DCM, purify by prep-HPLC ($\ge 95\%$ purity by LC-MS/NMR, $5\text{–}10\text{ mg}$ scale for Tier-1 assay + Tier-2 ADME).

### Immediate <= 1-Week Assay Benchmark Sourcing
To stand up and QC the biochemical assay immediately while custom synthesis runs, order the reference inhibitor **SW033291** (**CAS `459147-39-8`**, PubChem **CID `3337839`**, ChEMBL **`CHEMBL4061483`**, $\text{C}_{21}\text{H}_{20}\text{N}_2\text{OS}_3$, MW `412.6 g/mol`), stocked for $\le 1$-week delivery by MedChemExpress, Cayman Chemical, and Selleckchem (optional kit QC control: **ML148**, PubChem **CID `3243760`**).

---

## 3. Clinical PK/Dose & Unbound $C_{\max}$ vs. $\text{IC}_{50}$ Feasibility

Because `HI-AZETIDINE-ACID` is an un-synthesized AI-designed structure, no experimental PK, plasma protein binding ($f_u$), or $\text{IC}_{50}$ data exist. Translational feasibility is evaluated against validated 15-PGDH benchmarks:

| Parameter | `HI-AZETIDINE-ACID` (Predicted / Risk) | **SW033291** (Preclinical Benchmark) | **MF-300** (Clinical Benchmark) |
| :--- | :--- | :--- | :--- |
| **Biochemical Potency** | Untested (`-10.111 kcal/mol`) | $K_{i,\text{app}} \approx 0.1\text{ nM}$; $\text{IC}_{50} \approx 1.5\text{ nM}$ | Enzyme $\text{IC}_{50} = 1.6\text{ nM}$ |
| **Cellular / PD Potency** | Untested | Cellular $\text{PGE}_2$ $\text{EC}_{50} \approx 75\text{ nM}$ | $>50\%$ urinary PGE-MUM reduction |
| **PK / Dosing Profile** | Anionic carboxylate ($\text{p}K_a \approx 4\text{–}4.5$) + 4-OH indole | i.p./i.v. $5\text{–}10\text{ mg/kg}$ (mouse tool) | Oral $75\text{–}800\text{ mg}$ SAD; $75\text{–}200\text{ mg}$ QD MAD ($T_{\max} 1.2\text{–}2.6\text{ h}$, $T_{1/2} 12\text{–}16\text{ h}$) |

### Translational Risks & Regimen Assessment (Chronic vs. Pulse)
- **Unbound $C_{\max,u}$ vs. $\text{IC}_{50}$ Gate:** The benzoic acid moiety introduces strong albumin binding risk (likely $f_u \le 0.01\text{–}0.05$), meaning total plasma $C_{\max}$ would need to be $20\text{–}100\times$ higher than unbound target coverage. To remain translationally viable, wet-lab biochemical $\text{IC}_{50}$ should be **$\le 10\text{–}20\text{ nM}$** (ideally matching MF-300's $\sim 1.6\text{ nM}$) so that achievable unbound exposures ($C_{\max,u} > 1\text{–}3\times \text{EC}_{50}$) drive target engagement.
- **Metabolic & Permeability Liabilities:** Both the carboxylic acid (acyl glucuronidation, OATP/MRP efflux, moderate passive permeability) and the 4-hydroxyindole (Phase II O-glucuronidation/sulfation, oxidation) threaten oral bioavailability and $T_{1/2}$.
- **Pulse vs. Chronic Regimen Recommendation:** **Pulse / intermittent dosing** (e.g., 3–5 day bursts as used with SW033291 for bone marrow/tissue regeneration) is far more feasible initially, as transient $\text{PGE}_2$ elevation avoids needing MF-300's $12\text{–}16\text{ h}$ $T_{1/2}$ for continuous once-daily chronic suppression (e.g., sarcopenia) and reduces chronic prostanoid-pathway desensitization risk.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Assay Protocol & Wet-Lab Pitch

### Primary Kinetic Fluorescence Assay (96/384-Well Black Plates)
- **Enzyme:** Recombinant human 15-PGDH (`HPGD`), titrated to linear initial velocity (typically low-nM $[E]$; verify $[E] \ll K_i$ or use Morrison tight-binding fit).
- **Assay Buffer:** **50 mM Tris-HCl (pH 7.5)**, **0.01% Tween-20** (supplemented with 40 mM NaCl and 0.1 mM DTT in enzyme stock/handling buffer).
- **Cofactor & Substrate:** **150 µM $\text{NAD}^+$** and **5–25 µM $\text{PGE}_2$** (initiated after 15-min enzyme + compound pre-incubation at room temperature).
- **Detection:** Continuous kinetic readout of **NADH fluorescence** at **Ex 340 nm / Em 485 nm**.
- **Controls & QC:** Vehicle (`DMSO` $\le 1\%$ v/v) and **SW033291** (`459147-39-8`) 10-point curve ($1\text{ µM}$ down to $0.05\text{ nM}$); target assay **$Z'$-factor $> 0.8$** (literature HTS kits achieve **$0.82\text{–}0.87$** with ML148).
- **$\text{IC}_{50}$ & $K_i$ Determination:** Run `HI-AZETIDINE-ACID` in a 10-point, 3-fold dilution series ($30\text{ µM}$ to $1.5\text{ nM}$, $n = 3$). For hits with $\text{IC}_{50} < 1\text{ µM}$, run a $3 \times 8$ matrix across three $\text{PGE}_2$ concentrations ($0.5\times, 1\times, 3\times K_m$) to derive $K_i$ and confirm competitive vs. non-competitive inhibition.

### Mandatory Counter-Screens & Go/No-Go Pitch
1. **Optical Interference & Aggregation Counter-Screen:** Test `HI-AZETIDINE-ACID` in buffer + NADH without enzyme (to rule out 4-hydroxyindole autofluorescence/quenching at 340/485 nm) and repeat $\text{IC}_{50}$ with $0.05\%$ Triton X-100 to exclude colloidal aggregators.
2. **Orthogonal LC-MS/MS Assay:** Confirm 15-keto-$\text{PGE}_2$ suppression directly by LC-MS/MS (removes optical artifacts).
3. **Cellular & ADME Gate:** If $K_i \le 50\text{ nM}$, advance to cellular $\text{PGE}_2$ induction (A549 or primary myoblasts, benchmarked vs. SW033291 $\text{EC}_{50} \approx 75\text{ nM}$), mouse/human PPB ($f_u$), and hepatocyte $CL_{\text{int}}$.
4. **Immediate Pre-Synthesis Action:** Run a 100 ns MD simulation (`md_verdict` currently `null`) before releasing the CRO synthesis PO to confirm stable Azetidine-Indole-Acid binding pose in the 15-PGDH pocket.