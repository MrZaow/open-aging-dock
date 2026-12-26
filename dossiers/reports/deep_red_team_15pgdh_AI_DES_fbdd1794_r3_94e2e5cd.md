<!-- task_key=deep_red_team:15pgdh_AI_DES_fbdd1794:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 `deep_red_team` Dossier — `HI-AZETIDINE-ACID` (`AI_DES_fbdd1794`)

- **Candidate / Target:** `HI-AZETIDINE-ACID` (`15pgdh_AI_DES_fbdd1794`) → Human 15-PGDH (`HPGD`, UniProt `P15428`, `CHEMBL1293255`)
- **SMILES / IUPAC:** `O=C(c1cc2c(O)cccc2[nH]1)N1CC(Cc2ccc(C(=O)O)cc2)C1` — `4-((1-(4-hydroxy-1H-indole-2-carbonyl)azetidin-3-yl)methyl)benzoic acid`
- **Round 3 Verdict:** **`DOWNGRADE_RISK`** (downgraded from Round 2 `PROMISING_NOVEL`)
- **Executive Rationale:** The prior round's core safety claim (*"acylated azetidine eliminating NR2B amine liability"*) is **mechanistically refuted** by live ChEMBL retrieval: neutral, already-acylated 4-hydroxy-1H-indole-2-carboxamide `CHEMBL124873` (**67.3% Tanimoto**, 2.7% shy of the 70% cutoff) is an **16–18 nM NR2B antagonist**, with sibling analogs down to **4.3–12 nM** and a **158 nM H4 ligand**. Coupled with an unvalidated docking pose (`md_verdict: null`, missing catalytic/lid-hinge residues `SER138`, `TYR151`, `PHE185`, `TYR217`, `THR246`), anionic intracellular permeability/acyl-glucuronide DILI risks, and chronic 15-PGDH oncology/PHO liabilities, this scaffold warrants **DOWNGRADE_RISK** pending experimental gating. No exact composition-of-matter patent block was found (`PATENT_BLOCK` not triggered), though active 15-PGDH method-of-use/dosing patents require counsel FTO review.

---

## 1. Pre-Fetch Evidence Audit & Data Hygiene

| Item | Pre-Fetch Status | Live Red-Team Verification |
| :--- | :--- | :--- |
| PubChem exact lookup | `HTTP 429` rate-limit | Re-confirmed `HTTP 429` transiently; no indexed web hits for full IUPAC name. Exact PubChem CID remains **unverified** (prior round reported CID 0). |
| `clinical_trials_sample` | `NCT00267267` (Torcetrapib), `NCT02227784` (Evacetrapib) | **INVALID ARTIFACT — DISCARDED.** Both are **terminated Phase 3 CETP-inhibitor dyslipidemia trials** unrelated to 15-PGDH. |
| Real 15-PGDH clinical trials | Missing from pre-fetch | Retrieved via ClinicalTrials.gov v2 API (`MF-300`, Epirium Bio): **`NCT07613684`** (Phase 1, COMPLETED, n=100, SAD/MAD/food effect) and **`NCT07921420`** (Phase 2, NOT_YET_RECRUITING, n=225, 75/200 mg PO QD × 24 wk in sarcopenia). |
| `max_tanimoto = 0.25` | Unspecified reference set | Reflects distance to *known 15-PGDH actives*, **NOT** global ChEMBL novelty: ChEMBL global similarity finds **`CHEMBL124873` at 67.3% Tanimoto**. |

---

## 2. Exact Molecular Properties & Structural Comparison

Graph-computed descriptors (verified by cross-checking `CHEMBL124873`: graph MW `334.42` vs ChEMBL `334.42`; Ertl TPSA `56.33 Å²` vs ChEMBL `56.33 Å²`):

| Property | `HI-AZETIDINE-ACID` | Nearest ChEMBL Analog `CHEMBL124873` | Medicinal Chemistry Impact |
| :--- | :--- | :--- | :--- |
| Formula / Heavy Atoms | `C20H18N2O4` / 26 (DBE = 13) | `C21H22N2O2` / 25 | Low MW, achiral (0 stereocenters) |
| MW / Exact Mass | `350.37 g/mol` / `350.1267 Da` | `334.42 g/mol` | Lead-like mass |
| Ertl TPSA | `93.63 Å²` | `56.33 Å²` | +37.3 Å² from `-COOH`; impairs passive permeability & BBB |
| HBD / HBA (N+O) | `3` / `6` (~4 RDKit HBA) | `2` / `2` (N+O=4) | Phenol OH + indole NH + benzoate `-COOH` |
| Rotatable Bonds / Fsp3 | `4` / `0.20` (4/20 carbons) | `3` / `0.29` | Flat aromatic scaffold (3 aryl + 1 azetidine); aggregation check needed |
| Task QED | `0.6743` | `0.76` (ChEMBL) | Acceptable; penalized by acid + phenol |
| `cLogP` / `LogD7.4` | `~2.7–3.0` [est.] / `~−0.5 to 0.0` [est.] | `alogp = 3.97` (neutral) | Benzoate `pKa ~4.0–4.2` [est.] → **~99.9% mono-anion at pH 7.4** |

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

No exact publication, CAS/CID record, or 15-PGDH composition-of-matter claim matching `HI-AZETIDINE-ACID` was identified across Google Patents, WIPO/PCT, USPTO ChEMBL patent links, and ACS patent highlights.

| Patent / Family | Assignee / Priority | Scope & Chemical Class | Direct CoM Overlap | Method / Adjacent FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| `WO2013158649A1`, `US-9789116-B2`, `US-9790233-B2`, `US-10301320-B2`, `US-10869871-B2`, `US-11345702-B1` | Case Western Reserve Univ. / collaborators (2013–2022) | Thienopyridines (`SW033291`, `SW209415`), SDR/15-PGDH modulators & tissue-regeneration methods | **None** (thienopyridine vs hydroxyindole-azetidine) | **MEDIUM** — broad method-of-use claims modulating 15-PGDH |
| `WO2024233550A1` (`PMID:40104792`) | Amgen Inc. (2024) | 5,6-/6,6-fused bicyclic alcohols/ethers (`CHEMBL6170291`, `IC50 = 0.22 nM`) | **None** (bicyclic alcohol vs acid-amide) | **LOW–MEDIUM** (GI/bowel indications; distinct core) |
| `WO2024254599A1`, `WO2024254601A1` | Nimbus Discovery (Dec 2024) | *"HPGD inhibitors and uses thereof"* (SBDD small-molecule Markush formulas) | **Unconfirmed** (full Markush claim chart required) | **MEDIUM** — recent active prosecution in aging/OA/IBD |
| `WO2025006810`, `WO2025042785` | Epirium Bio / 15-PGDH space (2025) | **Intermittent dosing** of 15-PGDH inhibitors & PD biomarker (`p75ECD`, `PGE-MUM`) treatment methods | **None** (method/regimen patents) | **MEDIUM–HIGH** for *any* aging/sarcopenia dosing protocol |
| `WO2006010965`, `WO2006010969`, `WO2006010964` | Gedeon Richter Plc. (priority 2004) | Indole-2-carboxamide/carboxamidine NR2B antagonists (`4-benzylpiperidine` cluster; companion azetidine/amide filings) | **Low / Likely Expired** (~20 yr term 2024–2026; non-15-PGDH) | **LOW–MEDIUM** — closest **prior-art core**; verify no pending continuations |
| `WO2021250648A1`, `US11351149B2`, `US20220257563A1` | Pfizer Inc. (2021–2022) | Nitrile-warhead SARS-CoV-2 3CLpro peptidomimetics citing `4-hydroxy-1H-indole-2-carboxamide` & azetidine motifs | **None** (covalent nitrile antiviral vs benzoic acid) | **LOW** — confirm no generic non-nitrile indole-azetidine subclaims |

**FTO Determination:** Not a **`PATENT_BLOCK`**, but full-text counsel claim-charting is required for `WO2024254599A1`, `WO2024254601A1`, `WO2025006810`, `WO2025042785`, and `US-10301320-B2`/`US-11345702-B1` prior to hit-to-lead investment.

---

## 4. ChEMBL Close-Analog Selectivity & Structural Binding Audit

**Zero** ChEMBL molecules reach ≥70% Tanimoto, **but 10+ analogs cluster at 44–67.3% Tanimoto** — overwhelmingly **potent neutral NR2B (GluN2B) antagonists** (`PMID:14552795`, `PMID:17290978`, `PMID:17074483`):

| ChEMBL ID | Tanimoto | Structure Key vs Candidate | Target (`ChEMBL ID`) | Verified Potency | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL124873`** | **67.3%** | **4-OH-indole-2-CO-N(4-benzylpiperidine)** (already acylated!) | NR2B (`CHEMBL311`), GRIN1/2B (`CHEMBL1907603`) | **`IC50 = 16.0 nM`** (func.), **`18.0 nM`** (bind.), **`39.0 nM`** (Ca²⁺) | `CHEMBL1136340` (`PMID:14552795`), `CHEMBL1142862` (`PMID:17290978`) |
| **`CHEMBL2047266`** | **52.7%** | 4-OH-indole-2-CO-(N-Me-piperazine) | Histamine H4 (`CHEMBL3759`) | **`Ki = 158.5 nM`** | `CHEMBL2046401` (`PMID:22749391`) |
| **`CHEMBL126929`** | **52.5%** | 4,6-diOH-indole-2-CO-(4-benzylpiperidine) | NR2B (`CHEMBL311`), GRIN1/2B | **`IC50 = 6.0–6.5 nM`**, `10.0 nM` | `CHEMBL1136340`, `CHEMBL1142862` |
| **`CHEMBL373977`** | **52.5%** | 4-NH₂-indole-2-CO-(4-benzylpiperidine) | NR2B (`CHEMBL311`) | **`IC50 = 4.3–12.0 nM`** | `CHEMBL1142862` (`PMID:17290978`) |
| `CHEMBL373890` | 49.2% | 4-BnNH-indole-2-CO-(4-benzylpiperidine) | NR2B (`CHEMBL311`) | `IC50 = 47.0–191.0 nM` | `CHEMBL1142862` |
| `CHEMBL220441` | 47.1% | 4-MsNH-indole-2-CO-(4-benzylpiperidine) | NR2B (`CHEMBL311`) | `IC50 = 119.0–215.0 nM` | `CHEMBL1142862` |
| `CHEMBL476625` | 46.7% | des-OH indole-2-CO-(4-benzylpiperidine) | p38 MAPK (`CHEMBL612545`) | `IC50 = 1090 nM` | `CHEMBL1153902` (`PMID:19195885`) |
| `CHEMBL231792` | 46.2% | Hydroxy-4-quinolone-2-CO-(4-Bn-pip) | NMDA (`CHEMBL1907608`) | `IC50 = 9.1 nM` | `CHEMBL1146273` (`PMID:17074483`) |
| `CHEMBL123908` | 46.0% | 7-OH-indole-2-CO-(4-benzylpiperidine) | NR2B (`CHEMBL311`) | `IC50 = 77.0–380.0 nM` | `CHEMBL1136340`, `CHEMBL1142862` |
| `CHEMBL219987` / `374853` | 45.5% / 44.8% | Indole-fused heterocycle carboxamides | NR2B (`CHEMBL311`) | `IC50 = 5.0–20.0 nM` / `6.0–50.0 nM` | `CHEMBL1142862` |
| `CHEMBL1518025` | 44.6% | diMe-indole-2-CO-(4-benzylpiperidine) | TXNRD1 (`CHEMBL6035`) / HepG2 | `501.2 nM` / `4466.8 nM` (qHTS) | `CHEMBL1201862` |
| `CHEMBL285303` | 51.0% | 4-OH-indole-2-carboxylic acid (metabolite!) | NMDA Gly site (`CHEMBL1907608`) | `Ki > 30,000 nM` | `CHEMBL1125656` (`PMID:1849994`) |

- **Substructure density:** 679 ChEMBL compounds match the 4-O-substituted indole-2-carboxamide core (`O=C(c1cc2c(O)cccc2[nH]1)N` query, incl. ethers/phenols).
- **Critical Refutation:** Acylation of the cyclic amine **does NOT eliminate NR2B affinity** — `CHEMBL124873`, `CHEMBL126929`, and `CHEMBL373977` are **all neutral, acylated carboxamides** with `4.3–39 nM` NR2B potency. Azetidine contraction and `para-COOH` *may* attenuate NR2B potency and CNS entry, but this is **unproven** and must be assayed directly.
- **Structural & 15-PGDH SAR Comparison (`CHEMBL1293255`: 26,086 activities / 38 assays / 19 docs):**
  - Experimental 15-PGDH benchmarks vastly outperform unvalidated docking (`-10.111 kcal/mol`, no MD): `SW033291` (`Ki ~0.1 nM`, `IC50 ~1.5 nM`, `PMID:26068857`), `SW209415` (`IC50 = 1.1 nM`, `Ki,app = 0.06 nM`, `8CVN`, `PMID:36774348`, `PMID:29472361`), `CHEMBL590265` TZD (`IC50 = 31 nM`, `PMID:20122835`), and Amgen 2025 bicyclic alcohols (`CHEMBL6170291` **`0.22 nM`**, `CHEMBL6173663` `0.27 nM`, `CHEMBL6151495` `0.3 nM`, `PMID:40104792`).
  - **Ring-contraction warning in 15-PGDH amides (`CHEMBL5214995`, `PMID:36322935`):** `CHEMBL1488523` (piperidine) `IC50 = 17.0 nM` and `CHEMBL5218789` (azepane) `20.0 nM` collapse to **`CHEMBL5219331` (pyrrolidine) `IC50 > 2500.0 nM` (>147× loss!)**. An even smaller 4-membered **azetidine** requires strict geometric validation.
  - **Pocket Contact Deficit (4.5 Å cutoff vs RCSB mmCIFs):** Candidate overlaps **8/10** docking residues with `8CVN` (`SW209415`, 2.40 Å) and **8/10** with `9PFL` (`A1CH2`, 1.65 Å) (`ALA140, ASN95, GLN148, GLY184, ILE190, LEU139, MET213`, plus `ILE210` [`8CVN`] / `ILE194` [`9PFL`]). **However**, it **misses ALL key catalytic and induced-fit lid-hinge residues** shared by both `8CVN` and `9PFL`: **`SER138_A`**, **`TYR151_A`** (proton acceptor, UniProt `P15428`), **`PHE185_A`** (lid hinge), **`TYR217_A`** (lid hinge), and **`THR246_A`** — raising high risk of a **non-productive open-lid docking pose**.

---

## 5. Clinical PK, Unbound `Cmax` Math & Safety/Toxicity Red-Team

### 5.1 Benchmark vs Hypothetical Unbound Exposure (`Cmax,u` vs `IC50`/`Ki`)
- **Clinical Benchmark `MF-300`** (`IC50 ~1.6 nM`, `NCT07613684` SAD 75–800 mg / MAD 75–200 mg QD × 5d; `NCT07921420` 75 & 200 mg QD × 24 wk): `Tmax = 1.17–2.58 h`, `t1/2 = 12.2–15.9 h`, dose-proportional+ exposure, PD confirmed (↑ urinary PGE2, ↓ PGE-MUM). Human `Cmax`/`f_u,p` absolute values are undisclosed publicly. Preclinical `SW033291` showed rapid microsomal turnover (RLM `t1/2 ~7.3 min`).
- **Candidate Free-Concentration Scenarios** (at assumed oral `Cmax,total = 1.0 µM = 350 ng/mL` [scenario], `f_u,p = 0.02` typical for mono-anionic aryl acid [98% PPB] → **`Cmax,u = 20 nM`**; sensitivity `f_u,p = 0.10` → **`100 nM`**):

| Scenario (`K_p,uu,muscle`) | `Cmax,u,plasma` | `C_u,muscle` | Required `15-PGDH IC50` (for 80–90% occ., `C_u/IC50 = 4–9×`) | NR2B Margin vs `CHEMBL124873` (`16 nM` / 10×-weakened `160 nM`) | H4 Margin vs `CHEMBL2047266` (`158 nM`) | Required `hERG IC50` (≥30× Redfern margin) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Low perm. (`K_p,uu = 0.2`, `f_u = 0.02`) | `20 nM` | **`4 nM`** | **`0.4–1.0 nM`** | `0.8×` (FAIL) / `8×` (FAIL <30×) | `7.9×` (borderline) | `>0.6 µM` |
| Neutral (`K_p,uu = 1.0`, `f_u = 0.02`) | `20 nM` | **`20 nM`** | **`2.2–5.0 nM`** | `0.8×` (FAIL) / `8×` | `7.9×` | `>0.6 µM` |
| Low PPB (`K_p,uu = 1.0`, `f_u = 0.10`) | `100 nM` | **`100 nM`** | **`11–25 nM`** | `0.16×` (FAIL) / `1.6×` (FAIL) | `1.6×` (FAIL) | `>3.0 µM` |

*Takeaway:* Because 15-PGDH is **cytosolic/intracellular** (`P15428`) and `HI-AZETIDINE-ACID` is 99.9% ionized at pH 7.4 (`TPSA 93.63 Å²`), passive skeletal-muscle entry is penalized unless active uptake occurs — yet active `OATP1B1` uptake concentrates the anion in **hepatocytes**, worsening **hepatic DILI risk** while starving muscle!

### 5.2 Toxicity, Bioactivation, Assay Interference & Target-Class Liabilities

| Risk Domain | Severity | Mechanism / Evidence | Mandatory Mitigation / Assay |
| :--- | :--- | :--- | :--- |
| **Off-target NR2B / H4** | **HIGH** | `CHEMBL124873` (67.3%) NR2B `IC50 = 16–18 nM`; `CHEMBL2047266` H4 `Ki = 158 nM`. | Human GluN1/GluN2B & H4 functional panels + MDR1/BCRP MDCK `K_p,uu,brain`. |
| **DILI / Acyl Glucuronide** | **HIGH** | `para-COOH` benzoate forms reactive 1-*O*-acyl glucuronides (acyl migration, protein haptenation); `OATP1B1`/`MRP2`/`BCRP` trapping exacerbates cholestatic/idiosyncratic DILI (esp. at `75–200 mg QD` benchmark doses). | Human hepatocyte/UGT incubation; acyl-glucuronide `t1/2` (>1–2 h target); BSEP/MRP2 inhibition; GSH/CN trapping. |
| **Phenol Metabolism / Oxidation** | **MEDIUM** | 4-OH-indole undergoes rapid UGT/SULT first-pass clearance (short `t1/2`) and theoretical peroxidase/CYP radical oxidation (note: 4-OH-indole also acts as a radical-trapping antioxidant and is **not** a classic catechol/4-aminophenol quinone generator). | HLM/RLM + human hepatocyte `CL_int`, Phase II MetID, amide-cleavage check (`CHEMBL285303` + free 3-benzylazetidine-acid amine). |
| **hERG / QT Prolongation** | **LOW–MED** | Net `−1` charge & absent basic amine structurally mitigate canonical hERG blockade; `NCT07613684` still enforces `QTcF > 450/470 ms` exclusion. | Manual/automated patch-clamp `hERG IC50 > 10 µM` (target >30–100× `Cmax,u`), NaV1.5/CaV1.2 screen. |
| **AMES / Genotoxicity** | **LOW** | No nitro, aromatic amine, epoxide, or Michael-acceptor alert; clean scaffold prior pending metabolites. | 5-strain Ames (±S9) + in vitro micronucleus before GLP tox. |
| **Assay Interference / PAINS** | **MEDIUM** | Non-TZD (avoids `CHEMBL590265` rhodanine/TZD reactivity), **but** planar anionic aromatic (`Fsp3 = 0.20`) risks colloidal aggregation & NADH-fluorescence quenching. | `0.01% Triton X-100` shift, orthogonal LC-MS (`PGE2→15-keto-PGE2`), SPR/ITC direct binding. |
| **SDR Superfamily Selectivity** | **MEDIUM** | Shared Rossmann-fold NAD(P)+/H active site (`2GDZ`). | Counter-screen `11β-HSD1/2`, `17β-HSD1/2/10`, `CBR1`, `AKR1C3`. |
| **Oncology / Metastasis (Target)** | **HIGH** | 15-PGDH is a tumor suppressor; `SW033291` **promotes colon cancer EMT (N-cadherin, Snail, Twist2), invasion & liver metastasis** (`PMID:36288851`). Both `MF-300` trials exclude cancer <5 yr. | Strict oncology exclusions; non-tumorigenic chronic tox; evaluate **pulse/intermittent** regimens. |
| **PHO Genetic Phenocopy & PDA (Target)** | **HIGH** | Biallelic `HPGD` loss (`OMIM 259100`, `PMID:18500342`) causes **PHOAR1** (clubbing, periostosis, pachydermia, arthralgia, **patent ductus arteriosus**, myelofibrosis/anemia in PHO `PMID:42453880`). PGE2 alters renal blood flow (`PMID:33135478`), MASH/fibrosis (`PMID:40643509`), and neuroinflammation (`PMID:42398271`, `PMID:42528719`). | **Contraindicated in pregnancy**; monitor urinary `PGE-MUM`/PGE2 ceiling, bone/periostosis markers, CBC/GI mucosa. |

---

## 6. Chronic vs Pulse Feasibility & Go/No-Go Experimental Gate

- **Chronic daily geroprotection (`24+ weeks` in 65+ adults):** **High translational risk** given latent neoplasia prevalence (colon cancer EMT/metastasis liability), periostosis/PHO ceiling, and cumulative benzoate acyl-glucuronide DILI burden. **Pulse / intermittent dosing** (aligned with `WO2025006810`) or **acute/subacute regenerative courses** (sarcopenia flare, fracture, acute muscle injury, AKI) offer a markedly superior therapeutic index.
- **Hard Go/No-Go Progression Criteria:**
  1. Biochemical human 15-PGDH `IC50 ≤ 10 nM` (with `0.01% Triton X-100` + orthogonal LC-MS confirmation) & cellular A549 `PGE2` `EC50 ≤ 100 nM`.
  2. ≥100 ns MD simulation confirming closed-lid stabilization contacting `SER138`/`TYR151`/`PHE185`/`TYR217` (or co-crystal).
  3. Selectivity: NR2B `IC50 > 1 µM` (>100× vs target), H4 `Ki > 5 µM`, SDR panel `>100×`, `hERG IC50 > 10 µM`.
  4. ADME/DILI: `Papp` & muscle `K_p,uu ≥ 0.3`, acyl-glucuronide `t1/2 > 2 h` (no GSH adducts), Ames negative.
  5. Formal IP counsel claim-chart clearing `WO2024254599A1`/`254601A1` and `WO2025006810`/`2025042785`.

*Design remediation options (if hit confirms):* replace `-COOH` with a **neutral/non-acyl-glucuronidating PGE2-head bioisostere** (sulfonamide, oxadiazolone, or tetrazole — testing muscle `K_p,uu` gain), test **4-OH → 4-OMe/F/5-aza** to tune Phase II clearance & NR2B selectivity, and screen **azetidine vs piperidine/spirocyclic** amides given the `CHEMBL5214995` >147× ring-size cliff.