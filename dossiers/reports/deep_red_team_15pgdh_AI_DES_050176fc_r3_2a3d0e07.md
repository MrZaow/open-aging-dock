<!-- task_key=deep_red_team:15pgdh_AI_DES_050176fc:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `BIARYL-CPA` (`15pgdh_AI_DES_050176fc`, Round 3)

**Verdict: `DOWNGRADE_RISK`** *(No blocking CoM patent verified; downgraded from `PROMISING_NOVEL` due to convergent docking-artifact, dual-metabolite/NSAID-analog DILI, off-target cross-reactivity, CYP MBI, high-PPB free-fraction, and 15-PGDH on-target oncology liabilities pending MD and wet-lab gating.)*

---

## 1. Chemical Identity, Building Blocks & Physicochemical Profile

- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `UniProt P15428`, `CHEMBL1293255`; 26,086 total ChEMBL activities; 911 with `pChEMBL ≥ 6.0`).
- **Candidate:** `BIARYL-CPA` (`AI_DES_050176fc`) — 1-[2-(3'-methyl-[1,1'-biphenyl]-4-yl)acetamido]cyclopropane-1-carboxylic acid.
- **SMILES:** `Cc1cccc(-c2ccc(CC(=O)NC3(C(=O)O)CC3)cc2)c1` | **InChIKey:** `NVMBEIYYOYIXJV-UHFFFAOYSA-N` *(NCI CACTUS verified)*.
- **Formula / Mass:** `C19H19NO3` | MW `309.36 g/mol` (`309.364` CACTUS; exact mass `309.1365 Da`) | Heavy atoms `23` | DBE `11`.
- **Topological Descriptors (analytical/Ertl):** Neutral TPSA `66.40 Å²` (monoanionic carboxylate at pH 7.4) | HBD `2` | Lipinski HBA (`N+O`) `4` | RotB `5` | `Fsp3 = 0.263` (`5/19`) | Rings `3` (2 aromatic, 1 cyclopropyl) | Stereocenters `0` (achiral) | Prior QED `0.8922`. *(RDKit unavailable locally; exact `cLogP` not computed — qualitatively lipophilic biaryl acid, ionized `logD7.4` ~2–3 log units lower than neutral `cLogP`.)*
- **1-Step Commercial Modularity:** Direct amide coupling of **2-(3'-methyl-[1,1'-biphenyl]-4-yl)acetic acid (`CAS 296777-83-8`, `C15H14O2`, MW `226.27 g/mol`)** — a *3'-methyl* close analog of the NSAID **felbinac** (`CHEMBL413965`) — with **1-aminocyclopropane-1-carboxylic acid (ACC, `CAS 22059-21-8`, `C4H7NO2`)**, an achiral NMDA glycine-site agonist.
- **Database Novelty:** ChEMBL global similarity search returned **0 hits ≥70%**, **0 hits ≥60%**, and **1 hit ≥50%** (`CHEMBL5931665`, Tanimoto `50.00%`). Exact IUPAC/string patent searches returned 0 hits. *Verification note:* PubChem REST API returned HTTP 429 in both pre-fetch and retry; round-2 `CID 0` could not be independently re-verified live.

---

## 2. Structural & Docking Red-Team Audit (No MD Data)

- **Critical Gap:** `md_verdict = null`, `md_rmsd_mean_A = null`, `md_interaction_kcal = null`. Consensus docking score `-10.053 kcal/mol` implies `LE = 0.437 kcal/mol/HA` (23 HA) — unusually optimistic for an unanchored biaryl-acid.
- **Missing Catalytic Anchors:** Reported contact shell (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`) is dominated by the hydrophobic substrate tunnel and **omits catalytic `Ser138` and `Tyr151`**.
- **Comparison vs. Verified `CHEMBL1293255` Carboxylic Acids & Clinical-Grade Chemotypes:**
  - Contrary to naive bias against `-COOH`, ChEMBL `pChEMBL ≥ 6` contains **15 carboxylic-acid records** that achieve **single-digit nM potency**: `CHEMBL5908068` (`IC50 = 2.71 nM`, pChEMBL `8.57`, phenoxyacetic `-OCH2COOH`), `CHEMBL4070888` (`IC50 = 3.4 nM`, pChEMBL `8.47`, *para*-benzoic `-COOH`, `CHEMBL4049436`, `PMID:28398755`), `CHEMBL5782369` (`IC50 = 20.2 nM`, *meta*-benzoic `-COOH`), and `CHEMBL4097312` (`IC50 = 71.0 nM`, `CHEMBL4049436`).
  - **Crucial mechanistic caveat:** Every sub-100 nM acid in ChEMBL retains the **butylsulfinyl-thienopyridine / `SW033291` core** (`Ki,app ~0.1 nM`, `IC50 ~1.5 nM`, `PMID:26068857`; `CHEMBL4070789` `Ki = 0.06 nM`, `CHEMBL4061483` `Ki = 0.1 nM`), where `-COOH` is a **solvent-exposed solubilizing vector** and the sulfoxide/`3-NH2` heterocyclic core drives tight binding. Other verified nM benchmarks include **5,6-/6,6-fused bicyclics** (`CHEMBL6170291`/`CHEMBL6151495` `IC50 = 0.05 nM`, `CHEMBL6115043`, `PMID:40104792`), **quinoxalines** (`CHEMBL5214995`, `PMID:36322935`), **Epirium/Myoforte series** (`CHEMBL5915247` `IC50 = 0.5 nM`, doc `CHEMBL5729136`), **cyclopropa-naphthyridine `HW201877`** (`IC50 = 3.6 nM`, `PMID:40568827`), and neutral benzimidazole-piperidine **`ML148`** (`IC50 ~19–56 nM`).
  - `BIARYL-CPA` contains **none** of those polar H-bond acceptor/donor cores; its docking score is at high risk of **hydrophobic-burial/electrostatic-scoring inflation** rather than true nM affinity.
- **Induced-Fit Lid Risk:** RCSB PDB holds **7 verified `P15428` structures**: `2GDZ` (2006, X-ray, `1.65 Å`, NAD⁺), `8CVN` (2023, cryo-EM, `2.4 Å`, SW209415), `8CWL` (2023, cryo-EM, `2.9 Å`, SW222746), `8FD8` (2023, cryo-EM, `3.3 Å`, NADH), `9PFL` (2025, X-ray, `1.65 Å`, cpd 1), `9PFM` (2025, X-ray, `1.88 Å`, cpd 8b), and `12YV` (2026, X-ray, `1.9 Å`, cpd 2). Docking against static `2GDZ` alone ignores dynamic lid closure; re-dock + ≥100 ns MD in `8CVN`/`9PFL`/`9PFM` is mandatory (`PMID:40864846`, Nimbus *J Med Chem* 2025).

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No exact composition-of-matter (CoM) patent hit was found for `BIARYL-CPA`. Major active `15-PGDH` patent families claim structurally orthogonal heterocyclic cores:

| Patent / Publication | Assignee / Origin | Disclosed Chemotype / Scope | CoM Risk vs. `BIARYL-CPA` | Method-of-Use / FTO Note |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2013158649`** | CWRU / UT → Rodeo → **Amgen** (2021) | Thienopyridines / sulfinyl cores (`SW033291`, `SW209415`; `PMID:29472361`) | **Low** (no biaryl-acetamido-ACC core) | Foundational tissue-repair / BMT use claims |
| **`WO2020160151A1`** | **Kyorin Pharmaceutical** | Heterocycloalkyl / cycloalkylsulfonylamino scaffolds | **Low** | Distinct sulfonamide-heterocycle Markush |
| **`WO2021151014A1`** | **Myoforte / Epirium Bio** / CWRU | Pyridine / triazolopyridone heterocycles (Formulas I–III) | **Low** | Covers neuromuscular/aging methods (`PMID:33303683`) |
| **`WO2023078461A1`** | PCT (heterocyclic series) | Fused/spiro heterocycles (e.g., cyclopropane-isoindoline) | **Low** | Cyclopropane mentions are Markush R-groups |
| **`WO2023088425`** | CN2022/132863 | Fused pyrrolopyridine heterocycles | **Low** | Orthogonal bicyclic scaffold |
| **`WO2023137353A1`** | **Ventyx Biosciences** | Multicyclic pyridine/pyrimidine heterocycles | **Low** | IBD/UC & fibrotic indications |
| **`WO2025042785A1`** | **Epirium Bio** | Dosing regimens & biomarkers (`p75ECD`, `PGE-MUM`) | **Low (CoM)** | **Moderate–High (MoU):** claim-chart required for sarcopenia dosing/PD |

- **Patentability & Obviousness (`35 U.S.C. §103`):** Despite 1-step synthesis from commercial `CAS 296777-83-8` + `CAS 22059-21-8`, CoM patentability is feasible **if** unexpected nM potency and COX/SDR selectivity are demonstrated.
- **Search Limitation:** Open Google Patents/WIPO indexing cannot substitute for a formal Markush substructure search in SciFinder/Reaxys/SureChEMBL; execute prior to lead commitment.

---

## 4. ChEMBL Selectivity, Structural Alerts, Assay Interference & Toxicology

### Verified ChEMBL Analog / Motif Off-Target Signals
- **Global Closest Hit (`50.00%` Tanimoto):** `CHEMBL5931665` (`doc CHEMBL5726806`, 2019 patent) — **Wnt-3a (`CHEMBL1255137`) `IC50 = 0.87 nM`**. While structurally distinct (bis-aryl pyridine/acetanilide), Wnt pathway modulation requires counter-screening given cross-talk with muscle regeneration and CRC.
- **`biaryl-acetamide` Substructure (1,304 ChEMBL hits):** Potent metalloprotease actives include **MMP-1 (`CHEMBL332`, `CHEMBL280824`, `IC50 = 102 nM`)** and **MMP-13 (`CHEMBL280`, `CHEMBL20160`, `IC50 = 182 nM`)** — high translational relevance in sarcopenia/OA matrix remodeling.
- **`aryl-acetamido-ACC` Substructure (5 ChEMBL hits):** All map to macrocyclic/peptidic HCV NS3 protease inhibitors (e.g., `CHEMBL243256`, `Ki = 790 nM`, `doc CHEMBL1146301`) — low immediate risk for small-molecule `BIARYL-CPA`, useful only as precedent for ACC metabolic handling.
- **NSAID Reference Class (ChEMBL verified):**
  - **Felbinac (`CHEMBL413965`):** `COX-1 (CHEMBL221) IC50 = 894 nM`; `hERG (CHEMBL240) AC50 > 30,000 nM`; `BSEP (CHEMBL6020) IC50 > 133,000 nM`; ChEMBL warnings `[]`.
  - **Fenbufen (`CHEMBL277522`, prodrug of felbinac):** `hERG AC50 > 30,000 nM`; **mitochondrial ATP synthesis inhibition** (`PMID:26612354`); withdrawn/discontinued in UK/EU markets due to idiosyncratic DILI & severe cutaneous reactions (SJS/TEN). *(ChEMBL metadata lists `withdrawn=False`, but UK MHRA/IE HPRA authorizations are withdrawn.)*
  - **Flurbiprofen (`CHEMBL563`):** `COX-1 IC50 = 10–21 nM`; `COX-2 (CHEMBL230) IC50 = 10–359 nM`; `hERG AC50 > 30,000 nM`; `BSEP IC50 = 724,700 nM`; **FDA Black Box Warnings: cardiotoxicity, GI toxicity, neurotoxicity**.

### FTO & Liability Matrix

| Liability Dimension | Risk | Evidence / Mechanism | Required Mitigation / Counter-Screen |
| :--- | :--- | :--- | :--- |
| **CoM Patent / FTO** | **Low** | 0 ChEMBL hits ≥60%; distinct from `WO2013158649`–`WO2023137353A1` cores | Paid Markush search + `WO2025042785A1` MoU claim chart |
| **Target Validation / MD** | **High** | `md_verdict=null`; lacks `Ser138`/`Tyr151` & sulfoxide anchor; static `2GDZ` risk | Re-dock + ≥100 ns MD (`8CVN`/`9PFL`/`9PFM`) + SPR/biochemical `IC50` |
| **Amide Hydrolysis → Felbinac Analog** | **High** | Releases `CAS 296777-83-8` → **COX-1/2 inhibition opposes 15-PGDH PGE₂ elevation** + NSAID GI/CV/DILI (`PMID:26612354`); `NCT07921420` excludes chronic COX inhibitors | Human/mouse plasma, S9 & hepatocyte stability; `COX-1/2` `IC50` on parent & acid |
| **Amide Hydrolysis → ACC** | **Mod** | Releases `CAS 22059-21-8`, an **NMDA glycine-site agonist** (`PMID:20716669`, `PMID:2171955`) | Quantify free ACC LC-MS/MS; CNS `Kp,uu`; NMDA radioligand screen |
| **Acyl Glucuronidation / DILI** | **Mod** | Terminal `-COOH` forms acyl glucuronides/CoA conjugates (`PMID:26558897`); α-cyclopropyl *slows* acyl migration sterically but does not abolish UGT/CoA risk | UGT phenotyping, acyl-glucuronide `t1/2` (pH 7.4 buffer), covalent binding |
| **CYP MBI ("Radical Clock")** | **Mod** | *N*-acyl cyclopropyl motif can undergo 1e⁻ oxidation → ring-opened reactive intermediate | CYP3A4/2C9/2D6 **time-dependent inhibition (TDI)** + GSH trapping |
| **hERG / QT Prolongation** | **Low** | Anionic carboxylate disfavors hERG pore (`felbinac`/`fenbufen`/`flurbiprofen >30 µM`); still requires empirical check (`NCT07613684` QTcF `>450/470 ms` excl.) | Automated patch-clamp `hERG IC50` (target `≥30× Cmax,u`) |
| **BSEP / Cholestasis & AMES** | **Low–Mod** | Reference biaryl acids weak on BSEP (`>133–725 µM`), though lipophilic acids warrant screening (`PMID:32943412`); no Ames alert in core | BSEP/OATP1B1/1B3 assay; Mini-Ames ±S9 |
| **Assay Interference / PAINS** | **Low–Mod** | No PAINS/azo/Michael alert (cleaner than azo-ester `CAY10397`, `IC50 ~10 µM`); UV biphenyl only; possible high-`µM` colloidal aggregation | `±0.01% Triton X-100`, DLS, orthogonal CETSA/SPR |
| **SDR & Off-Target Panel** | **Mod** | Homologs (11β-HSD1, 17β-HSDs, CBR1, PTGR1; `PMID:21072165`); Wnt-3a (`CHEMBL5931665`), MMP-1/13 motifs | SDR family panel, COX-1/2, MMP-1/13, Wnt/β-catenin |
| **On-Target Oncology (Chronic)** | **High** | 15-PGDH is a **GI tumor suppressor** (`PMID:15574495`, `PMID:16880406`); `SW033291` boosts **CRC metastasis via EMT** (`PMID:36288851`); both `NCT07613684`/`NCT07921420` exclude cancer ≤5 yr | **Intermittent/pulse dosing** or muscle-targeted delivery; adenoma/CRC biomarker gating |

---

## 5. Clinical Benchmark, PK & Unbound `Cmax` Safety-Margin Math

- **Clinical Precedent (`MF-300`, Epirium Bio, structure undisclosed):**
  - **`NCT07613684`** (Phase 1, `COMPLETED`, `N=100`, Dec 2024–Oct 2025): SAD `75–800 mg`, MAD `75–200 mg QD × 5d`, rapid absorption, QD-supporting `t1/2`, dose-dependent urinary PGE₂ rise / PGE-MUM drop; strict exclusions for cancer (`≤5 yr`), `AST/ALT > ULN`, `QTcF >450/470 ms`.
  - **`NCT07921420`** (Phase 2, `NOT_YET_RECRUITING`, est. `N=225`, start Jan 2027): 75 mg & 200 mg vs. placebo, primary endpoint 5xCST; excludes active/recent cancer (`≤5 yr`), hepatotoxic liver conditions, and chronic COX-1/2 inhibitors (`>7 d`).
  - *(Note: `SW033291` rat liver microsome `t1/2 ~7.3 min` underscores metabolic clearance vulnerability in early 15-PGDH leads; `PMID:39855045`, `PMID:43176735`, `PMID:43017731`.)*
- **Explicit Free-Concentration Math (`MW = 309.36 g/mol`; assumed PPB = `98–99.5%`, `fu = 0.005–0.02`, typical of lipophilic biaryl carboxylic acids):**

| Scenario `Cmax,total` | `fu` (PPB) | `Cmax,u` (nM) | Req. 15-PGDH `IC50` for 80% occ. (`Cmax,u/4`) | 30× Margin Floor (`hERG` / `BSEP` / `COX`) |
| :--- | :--- | :--- | :--- | :--- |
| `1 µM` (`0.31 µg/mL`) | `0.010` (`99.0%`) | `10.0 nM` | `≤2.5 nM` | `≥0.30 µM` |
| `5 µM` (`1.55 µg/mL`) | `0.020` (`98.0%`) | `100.0 nM` | `≤25.0 nM` | `≥3.00 µM` |
| **`5 µM` (`1.55 µg/mL`)** | **`0.010` (`99.0%`)** | **`50.0 nM`** | **`≤12.5 nM`** | **`≥1.50 µM`** |
| **`10 µM` (`3.09 µg/mL`)** | **`0.010` (`99.0%`)** | **`100.0 nM`** | **`≤25.0 nM`** | **`≥3.00 µM`** |
| `10 µM` (`3.09 µg/mL`) | `0.005` (`99.5%`) | `50.0 nM` | `≤12.5 nM` | `≥1.50 µM` |
| `30 µM` (`9.28 µg/mL`) | `0.010` (`99.0%`) | `300.0 nM` | `≤75.0 nM` | `≥9.00 µM` |

**Quantitative Takeaway:** At clinically realistic oral exposure (`Cmax,tot = 5–10 µM`, `99%` PPB → `Cmax,u = 50–100 nM`), `BIARYL-CPA` must achieve **15-PGDH `IC50 ≤ 12.5–25 nM`** (matching `HW201877` `3.6 nM` rather than `CAY10397` `10 µM`) **with ≥100× selectivity over `COX-1/2`** and zero hydrolytic release of `CAS 296777-83-8`. **Chronic daily dosing is NOT supported** for aging/sarcopenia given 15-PGDH tumor-suppressor biology (`PMID:15574495`, `PMID:36288851`); **intermittent pulse dosing** is mandatory if promoted.

---

## 6. Go / No-Go Gating Plan
1. **In silico (Week 1):** Re-dock + ≥100 ns MD in `8CVN` / `9PFL` / `9PFM` (verify persistence of `NAD302`, `GLN148`, lid-domain contacts; assess `-COOH` desolvation).
2. **Tier-1 Biochemical & Selectivity (Weeks 2–4):** Synthesize in 1 step from `CAS 296777-83-8` + `CAS 22059-21-8`; measure human `15-PGDH IC50` (`±0.01% Triton X-100`, SPR), `COX-1/2`, `SDR` panel (`11β-HSD1`, `17β-HSD`, `CBR1`, `PTGR1`), `MMP-1/13`, and Wnt-3a. **Kill criterion:** `15-PGDH IC50 > 500 nM` or `COX-1/2` selectivity `<100×`.
3. **Tier-2 ADME/Safety (Weeks 4–6):** Plasma/hepatocyte amide hydrolysis (track free `CAS 296777-83-8` & ACC), PPB (`fu`), UGT acyl-glucuronide `t1/2`, CYP TDI (`3A4/2C9/2D6`) + GSH trap, `hERG`, `BSEP`, Mini-Ames `±S9`, plus paid Markush FTO & `WO2025042785A1` claim chart.