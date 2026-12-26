<!-- task_key=deep_red_team:nnmt_CHEMBL58164:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `nnmt_CHEMBL58164` vs. NNMT (`CHEMBL2346486`)

**Verdict: `DOWNGRADE_RISK`** *(overturns Tier 5 `PROMISING_NOVEL`)*  
**Candidate:** `CHEMBL58164` — racemic **5-chloro-4-oxo-1,2,3,4-tetrahydroquinoline-2-carboxylic acid** (`2,3-dihydro-5-chlorokynurenic acid`)  
**SMILES / InChIKey:** `O=C1CC(C(=O)O)Nc2cccc(Cl)c21` | `LJWQVSYHJDFKQC-UHFFFAOYSA-N` *(stereoundefined C2 racemate)*  
**Physicochemical Profile (ChEMBL):** `C10H8ClNO3`, MW `225.63`, HA `15`, ALogP `1.79`, TPSA `66.40 Å²`, HBD `2`, HBA `3`, RotB `1`, aromatic rings `1`, Ro5 violations `0`, Ro3 pass `N`, QED `0.7649`, NP-likeness `0.13`, `max_phase: None`. *(Prior metadata cited PubChem CID `15168452`; PubChem REST returned HTTP 429 during this audit, so CID `15168452` could not be independently re-verified.)*  
**Primary Computational Input:** Consensus docking `-8.671 kcal/mol` (`Kd,app = 0.441 µM` at 298.15 K; `LE = 0.578 kcal/mol/HA`), `max_tanimoto = 0.2143` vs. known NNMT ligands, **`md_verdict: null` (zero MD validation)**.

---

## 1. Executive Summary of Red-Team Findings

Five converging liabilities warrant downgrading `CHEMBL58164` from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`**:

1. **Prior-Round Novelty Error ("0 PubMed hits" is false):** `CHEMBL58164` is explicitly published in **`PMID:1534583`** (`DOI:10.1021/jm00089a003`, Carling et al., *J. Med. Chem.* 1992, 35(11), 1942–1953; `CHEMBL1126052`) as a kynurenic acid-derived **competitive NMDA receptor glycine-site (GlyN) antagonist** (`IC50 = 6.96 µM`, racemate, `[3H]glycine` displacement, assay `CHEMBL746728`).
2. **Severe Protonation / Electrostatic Artifact Risk in NNMT Pocket (`3ROD`, no MD):** At pH 7.4, the C2 carboxylic acid (`pKa ~3.0–4.0`) is **99.96–99.996% ionized (`-COO⁻`)**. In human NNMT (`PDB:3ROD`, 2.72 Å, `PMID:21823666`), **`ASP197.OD1`** sits `2.98 Å` from nicotinamide's primary amide `N7` as a hydrogen-bond acceptor, alongside nearby **`ASP167.OD2`** (`4.58 Å` to `NCA302.N7`). Docking a neutral `-COOH` or forcing `-COO⁻` into this di-aspartate / apolar (`LEU164`/`ALA168`/`ALA198`/`ALA247`) pocket produces an inflated apparent score (`-8.671 kcal/mol`), contradicted by ChEMBL NNMT SAR showing a **>=12.7× potency collapse** when replacing JBSNF-000088's primary amide with an acidic tetrazole (`CHEMBL4206735`, `30.0 µM` vs. `2.37 µM`).
3. **Inadequate / Potentially Inverted NMDA GlyN Selectivity (Racemate):** `CHEMBL58164` is a C2 racemate; if one enantiomer dominates binding (~2× shift), the eutomer hits NMDA GlyN at **`~3.48 µM`**. At `10×` free target coverage, required `Cmax,u` (`4.4–20 µM`) exceeds or approaches NMDA `IC50` (**0.6–2.9× racemate; 1.3–5.8× eutomer**). Worse, `5-Cl` is the exact NMDA-enabling motif (`CHEMBL58404`, des-Cl: `IC50 > 100 µM`).
4. **Chemical & Metabolic Instability (Oxidative Aromatization → 5-Chlorokynurenic Acid):** The 2,3-dihydro-4-quinolone core has a **configurationally labile C2 stereocenter** (α to `-COOH`, β to `4-C=O`) and risks oxidative dehydrogenation (air/CYP/oxidase) to **5-chlorokynurenic acid (`CHEMBL22493`)**, which retains/enhances NMDA GlyN potency (`IC50 = 5.20 µM`, `Kb = 37 µM`) and introduces kynurenic-acid-class polypharmacology (OAT1/OAT3, NR3A, GPR35/AhR/α7 nAChR class flags).
5. **Zero Experimental PK / Safety / Clinical Data:** `0` NNMT-inhibitor interventional trials exist on ClinicalTrials.gov (`NCT04052464` and `NCT01144169` are unrelated biomarker/HCQ studies), and no `CHEMBL58164` ADME, hERG, Ames, CYP, or DILI data exist. **FTO Verdict:** **Not `PATENT_BLOCK`** — scaffold appears public-domain (1992 literature); active NNMT patents claim distinct chemotypes (cationic quinoliniums, SAH-mimic bisubstrates, piperidines/triazolones), though broad indication claims warrant legal counsel review before commercial filing.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

Direct searches across Google Patents, WIPO/PCT references, ChEMBL, and EuropePMC found **zero patent claims specifically reciting `5-chloro-4-oxo-1,2,3,4-tetrahydroquinoline-2-carboxylic acid` or `NNMT` + tetrahydrokynurenic acids**.

| Patent / Prior Art | Assignee / Authors (Priority / Pub.) | Claimed Chemotype / Scope | Overlap with `CHEMBL58164` | FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| **`PMID:1534583`** (`10.1021/jm00089a003`, `CHEMBL1126052`) | Carling, Leeson et al., Merck Sharp & Dohme (1992) | Exact compound disclosed as NMDA GlyN antagonist (`IC50 = 6.96 µM`); companion paper *J. Med. Chem.* 1992, 35:1954–1968 | **Identical composition** (prior art defeats CoM novelty; any 1990s Merck patents are expired >30 yr; exact US/EP number not indexed via Google Patents query) | **Prior Art (No block; blocks CoM patenting)** |
| **`US11401243`** (`US20200102274A1` / `WO2018183668A1`) | Univ. of Texas System / Watowich, Neelakantan et al. (pri. 2017-03-30) | Cationic quinoline / isoquinoline / 1,2,3,4-tetrahydroisoquinoline NNMT inhibitors (e.g., `5-amino-1-MQ`); metabolic, cancer, muscle indications | **Low structural overlap** (anionic 4-oxo-THQ-2-COOH vs. cationic aminoquinolinium/THIQ); check independent method-of-use claim wording | **Low–Moderate (MoU review)** |
| **`WO2022211627A1`** (`PCT/NL2022/050176`) | Leiden Univ. / Martin, Gao, van Haren, Buijs (pri. 2021-03-30, pub. 2022-10-06) | Bisubstrate Formula (I) linking adenosine/SAM mimic + quinolinium/pyridine headgroup via C2–C5 linker; cancer, metabolic, aging/neuro | **No overlap** (monocyclic/bicyclic fragment lacking nucleoside/linker) | **None / Low** |
| **`WO2023129512` / `WO2023129513`** | NNMT tumor-growth filings (2023) | Small-molecule NNMT inhibitors for oncology | Distinct chemotype claims; verify claim scope before oncology MoU | **Low** |
| **`WO2025149628A1`** | AstraZeneca AB (2025) | Piperidine derivatives as NNMT inhibitors for CKD, AKI, heart failure | **No overlap** (4-oxo-THQ-2-COOH ≠ piperidine) | **None** |
| **`WO2025129168A1`** | Triazolone-piperidine NNMT filings (2025) | Triazolone-piperidine oral NNMT inhibitors for cancer, metabolic, liver disease | **No overlap** | **None** |

**FTO Takeaway:** **Clear composition FTO** against active NNMT patents, **zero composition-of-matter novelty** (pre-disclosed in `PMID:1534583`, requiring novel derivative/use claims if salvaged). Aging/sarcopenia/metabolic repurposing would require counsel audit of `US11401243` and `WO2022211627A1` method-of-use claims.

---

## 3. Structural Biology Critique & Benchmarking (`PDB:3ROD`)

Direct inspection of human NNMT ternary crystal structure **`PDB:3ROD`** (2.72 Å, Peng et al., *Biochemistry* 2011, `PMID:21823666`, `DOI:10.1021/bi2007614`, Chain A) clarifies the mismatch between the docking pose and NNMT's true recognition chemistry:

| `3ROD` Chain A Residue | Nearest `NCA302` Atom (Dist.) | Nearest `SAH301` Atom (Dist.) | Native Role vs. `CHEMBL58164` `-COO⁻` Liability |
| :--- | :--- | :--- | :--- |
| **`ASP197.OD1`** | `N7` (**2.98 Å**) | `CG` (7.62 Å) | H-bond acceptor for neutral `-NH2` amide donor → **electrostatic clash with `-COO⁻` (pH 7.4)** |
| **`SER213.OG`** | `O7` (**2.77 Å**) | `C5'` (8.57 Å) | H-bond donor to amide `=O`; plausible acceptor match |
| **`TYR20.OH`** | `C6` (**2.90 Å**) | `OXT` (**3.07 Å**) | Bridges substrate & cofactor; polar contact likely plausible |
| **`ASP167.OD2`** | `N7` (4.58 Å; `OD1` 6.06 Å) | `C5'` (10.32 Å) | Secondary acidic pocket rim → **adds negative charge repulsion** |
| **`TYR204.CE1 / OH`** | `N1` (3.39 Å) / `C2` (4.19 Å) | `C5'` (3.92 Å) | Aromatic sandwich wall (π-stacking with pyridine) |
| **`LEU164.O`** | `C2` (3.46 Å) | `C5'` (3.30 Å) | Hydrophobic / backbone rim lining NAM/SAM junction |
| **`ALA168/198/247.CB`** | 4.79 / 3.44 / 5.50 Å | 4.26 / 9.71 / 11.20 Å | Apolar clamp → **high desolvation penalty** for buried anion |

**Benchmark vs. Verified ChEMBL `CHEMBL2346486` NNMT Inhibitors (593 records scanned; 99 at `pChEMBL >= 7`):**
- **`CHEMBL4206972` (JBSNF-000088, 6-methoxynicotinamide; `CHEMBL4184280`):** `IC50 = 2,365 nM` (`pChEMBL = 5.63`, `11 HA`, `LE = 0.698 kcal/mol/HA`; `PMID:29483571` reports human `~1.8 µM`, mouse `~5.0 µM`, `CL ~21 mL/min/kg`, `Vss ~0.7 L/kg`, Ames/MN negative, CYP `>20 µM` clean).
- **`CHEMBL4218848` (6-MeNH-nicotinamide):** `IC50 = 512 nM` (`pChEMBL = 6.29`); **`CHEMBL4207500` (d3-OMe):** `IC50 = 922.1 nM` (`pChEMBL = 6.04`).
- **Critical SAR Red Flag — `CHEMBL4206735` (tetrazole bioisostere of JBSNF-000088, `CHEMBL4184280`):** **`IC50 = 30,000 nM`** (**>=12.7× potency loss** from swapping neutral amide for acidic heterocycle). Similarly, N-ethyl amide (`CHEMBL4209022`), amidine (`CHEMBL4205858`), and reversed amide (`CHEMBL4202617`) all fail at `30,000 nM`.
- **`5-amino-1-MQ` (`PMID:29155147`):** cationic quinolinium, `IC50 ~1.2 µM` (`12 HA`, `LE = 0.673 kcal/mol/HA`; rodent `t1/2` 3.8 h IV / 6.9 h PO).
- **Acid-containing NNMT actives in ChEMBL:** Out of `83` unique carboxylic-acid actives with `pChEMBL` in `CHEMBL2346486`, **`80` are adenosine/SAH bisubstrate amino-acid tails** (e.g., `CHEMBL4553052`, `Ki = 0.19 nM`, `CHEMBL4414609`, `PMID:31589440`; `CHEMBL4321848`, `PMID:31724854`; `CHEMBL5096197`, `PMID:34424711`; `CHEMBL5360633`, `PMID:37523719`), and `3` are non-adenosine (1 bisubstrate ribose derivative `CHEMBL4437201`, `Ki = 77.6 µM`, plus 2 macrocyclic peptides `CHEMBL5274948`/`CHEMBL5276952`; cf. `CHEMBL4867273`, `IC50 = 0.15 nM`, `PMID:34267879`). **Zero verified `MW < 300` carboxylic-acid fragments inhibit NNMT at sub-micromolar potency.** Additional active NNMT series include pyrimidine-5-carboxamides (`CHEMBL4706725`, `PMID:33859793`), uncompetitive leads (`CHEMBL5214992`, `PMID:36288465`), tricyclics (`PMID:36104373`), and 2026 non-SAM-mimetic bisubstrates (`PMID:41982718`).

---

## 4. ChEMBL Close-Analog Selectivity & SAR Cliff Audit

ChEMBL ECFP4/Morgan similarity search returns **only 1 molecule at `>= 0.70` Tanimoto (`CHEMBL58164` itself, 100%)** — an orphan cluster with **no selectivity profiling** outside NMDA GlyN. Expanding to `0.50–0.67` Tanimoto and the `4-oxo-THQ-2-COOH` substructure (`10` total ChEMBL hits, all from `CHEMBL1126052`, `PMID:1534583`) plus direct **aromatization/KYNA products** reveals a **sharp, unforgiving NMDA GlyN SAR cliff**:

| ChEMBL ID | Relationship / Substituent | Sim. vs. `58164` | NMDA GlyN `IC50` / `Ki` | `Kb` (NMDA/AMPA) | Other Verified Targets / Significance |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL58164`** | **5-Cl, 4-oxo-THQ-2-COOH (rac)** | **100%** | **`6.96 µM`** (`pChEMBL 5.16`) | ND | Est. active enantiomer **`~3.48 µM`** |
| `CHEMBL58586` | 5,7-diCl, 4-oxo-THQ-2-COOH | 66.7% | `2.31 µM` | `14 µM` | Single 7-Cl addition boosts NMDA 3× |
| `CHEMBL58249` | 5-Cl, 7-I, 4-oxo-THQ-2-COOH | 61.9% | `3.84 µM` | `60 µM` | Retains µM NMDA activity |
| `CHEMBL58404` | **Unsubstituted (des-Cl) 4-oxo-THQ** | 60.5% | **`>100 µM`** | `473 µM` | **5-Cl causes >14× NMDA potency gain** |
| `CHEMBL61315` | 7-Cl, 5-I, 4-oxo-THQ-2-COOH | 55.8% | **`360 nM`** | `2.5 µM` | Sub-µM NMDA danger (`CHEMBL1127805`) |
| `CHEMBL58163` | 7-Cl, 4-oxo-THQ-2-COOH | 53.5% | `2.36 µM` | `39 µM` | Confirms Cl regioposition sensitivity |
| `CHEMBL61502` | 5,7-diBr, 4-oxo-THQ-2-COOH | 50.0% | `1.29 µM` | `12 µM` | Broad halo-THQ NMDA activity |
| **`CHEMBL22493`** | **5-Cl kynurenic acid** *(direct ox.)* | oxidized | **`5.20 µM`** | `37 µM` | AMPA `Kb = 97 µM`; likely metabolite |
| `CHEMBL50267` | 5,7-diCl kynurenic acid (5,7-DCKA) | oxidized | `46–200 nM` (`Ki 40–90 nM`) | `3.0 µM` | `LogD = -0.56`; `CHEMBL330` GluN1 active |
| `CHEMBL311389` | 7-Cl kynurenic acid (7-CKA) | oxidized | `320–560 nM` | `7.0 µM` | VGLUT3 `Ki = 590 µM` (`CHEMBL3472`) |
| `CHEMBL22895` | 7-Cl, 5-I kynurenic acid | oxidized | **`14–32 nM`** | `410 nM` | Picomolar/nM GluN1 scaffold risk |

*Class-level KYNA off-target risks* (unmeasured directly for `CHEMBL58164` or `CHEMBL22493`): renal **OAT1/OAT3-MRP4** transport/DDI (`PMID:38024860`), **NMDA NR3A** (`PMID:16641235`) and **GluN1** (`PMID:24072709`), plus endogenous KYNA class pharmacology (**GPR35**, **AhR**, **α7 nAChR** at low-to-mid µM; must be counter-screened).

---

## 5. Comprehensive FTO, PK/Safety Margin & Liability Matrix

### Quantitative Free-Concentration Margin Math (`Cmax,u` vs. `IC50` / `Kd`)
No human or animal PK exists for `CHEMBL58164` (`Cmax,u = unmeasured`). Evaluating required exposure windows exposes an **unsustainable therapeutic index**:
- **Scenario A — Docking-implied potency (`NNMT Kd = 0.44 µM`):** `1×` target = `0.44 µM`; `10×` target = **`4.4 µM`**. At `Cmax,u = 4.4 µM`: `Cmax,u / IC50,NMDA(rac 6.96 µM) = 0.63×` (margin **1.58×**); **`Cmax,u / IC50,NMDA(eutomer ~3.48 µM) = 1.26×` (margin 0.79× — inverted!)**.
- **Scenario B — Realistic fragment potency (`NNMT IC50 = 2.0 µM`, matching `JBSNF-000088`/`5-A1MQ`):** `10×` target = **`20 µM`**. At `Cmax,u = 20 µM`: `2.87×` racemate / **`5.75×` eutomer** NMDA occupancy if CNS-penetrant.
- **Required ceiling for `10×` margin vs. NMDA eutomer:** `Cmax,u <= 0.35 µM` (requiring NNMT `IC50 <= 35 nM` for `10×` target coverage, a **13×–57× potency gain** without raising NMDA affinity). For chronic aging indications (`>=30–100×` margin, `Cmax,u <= 0.035–0.12 µM`), no viable systemic/CNS window exists. Note: while anionic `TPSA 66.4 Å²` + `-COO⁻` suppresses passive BBB (`Kp,uu,brain` likely low, similar to KYNA/5,7-DCKA), **active CNS uptake/efflux (OATs/MRP4)** and peripheral NMDA/NR3A/AhR/GPR35 engagement remain uncharacterized.

| Risk Domain | Rating | Mechanistic Evidence & Key Citations | Required Counter-Screen / Mitigation |
| :--- | :---: | :--- | :--- |
| **FTO / Patents** | **Low–Mod** | CoM prior-art in `PMID:1534583` (1992); active patents (`US11401243`, `WO2022211627A1`, `WO2025149628A1`, `WO2025129168A1`) target distinct scaffolds | Patent-counsel MoU check for aging/metabolic indications; new analog required for CoM IP |
| **NNMT Target Validity / Pose** | **HIGH** | `md_verdict: null`; `-COO⁻` (>99.9% at pH 7.4) clashes with `ASP197`/`ASP167` (`3ROD`); `CHEMBL4206735` tetrazole loses >=12.7× potency | Explicit-solvent MD (pH 7.4 `-COO⁻`!) + biochemical hNNMT `IC50` (with/without SAM/SAH) |
| **NMDA GlyN Off-Target** | **HIGH** | Verified `IC50 = 6.96 µM` (`CHEMBL1907608`, `PMID:1534583`); ~3.48 µM eutomer est.; SAR cliff to `360 nM` (`CHEMBL61315`) | Chiral separation; GluN1/GlyN & NR3A binding; AMPA/kainate/α7 nAChR panel; `Kp,uu,brain` |
| **Chemical / Metabolic Stability** | **HIGH** | C2 epimerization + oxidation to `5-Cl-KYNA` (`CHEMBL22493`, NMDA `5.20 µM`); 2,3-dihydro-4-quinolone retro-Michael/ring-opening risk | Solution stability (pH 2/7.4, O2, 24 h), HLM/hepatocyte MetID screening for `m/z -2` (`5-Cl-KYNA`) |
| **Acyl Glucuronide / DILI** | **Moderate** | Aliphatic/tetrahydroquinoline `-COOH` can form reactive acyl glucuronides (cf. carboxylic-acid DILI literature `PMID:42050376`, `PMID:37515456`); chronic hepatic NNMT exposure (`GNMT`/methylation balance) | UGT/hepatocyte trapping + GSH/CVL adduct ID; 14-day tox AST/ALT/homocysteine/SAM:SAH |
| **hERG / QT Liability** | **Low** | MW `225.6`, ALogP `1.79`, anionic `-COO⁻` at pH 7.4 (generally disfavors hERG pore block; **unmeasured**) | Confirm automated patch-clamp hERG `IC50` (>30 µM target) |
| **AMES / Genotox / Photo** | **Low–Mod** | Partially saturated arylamine (`N1-H`) + 4-quinolone chromophore; lacks nitro/primary aniline; **no experimental Ames/3T3 NRU** | Bacterial Ames (±S9), micronucleus, 3T3 NRU phototoxicity (if UV >290 nm ε >1,000) |
| **Renal DDI (OAT1/OAT3)** | **Moderate** | KYNA class is an established **OAT1/OAT3** substrate/inhibitor (`PMID:38024860`); acidic small molecules accumulate in proximal tubule | hOAT1/hOAT3/MRP4 substrate & inhibition assays |
| **PAINS / Assay Artifacts** | **Low–Mod** | No canonical PAINS substructure; dihydro-4-quinolone can auto-oxidize/fluoresce and quench coupled assays; **unverified via RDKit** | Orthogonal LC-MS NNMT assay (1-MNA quantification) + detergent/redox counter-screen |
| **Chronic vs. Pulse Feasibility** | **Poor (as-is)** | Zero human Phase 1/2 NNMT inhibitor safety data exist (2025/2026 reviews `PMID:41301471`, `PMID:42286598`); glycine-site antagonists historically tolerable (gavestinel/licostinel lacked PCP psychosis) but chronic NMDA modulation + hepatic SAM/NAD+ shift risky | Restrict to **pulse / probe** validation only until potency/selectivity gap (>100×) is solved |

---

## 6. Go / No-Go Gating Plan (Path to Resalvage vs. Kill)

1. **Immediate Computational Gate (48 h, $0):** Run 3×100 ns explicit-solvent MD of **both enantiomers** `(2R)` and `(2S)` **as `-COO⁻` carboxylates** in `PDB:3ROD` (`SAH301` bound). If pose ejects or disrupts `ASP197`/`SER213` H-bonding → **KILL** immediately.
2. **Primary Experimental Gate (Before Any Optimization):** Purchase pure racemate + resolve `(2R)/(2S)` (or test des-Cl `CHEMBL58404` first to decouple NMDA!) and measure **orthogonal LC-MS hNNMT `IC50`** (`JBSNF-000088` positive control) alongside **`[3H]glycine` NMDA GlyN** & **chemical stability/MetID (`5-Cl-KYNA` formation)**.
   - **Go criteria:** hNNMT `IC50 <= 1 µM`, NMDA/NNMT selectivity **`>= 100×`**, <5% oxidation to `CHEMBL22493` over 24 h at 37 °C pH 7.4.
   - **Medicinal Chemistry Pivot (if weak hit):** Replace C2 `-COO⁻` with a **neutral primary amide (`-CONH2`)** or bioisosteric H-bond donor targeting `ASP197.OD1`/`SER213.OG`, and **remove `5-Cl`** (`CHEMBL58404` backbone shows >14× loss in NMDA affinity) — effectively migrating off this NMDA-privileged kynurenic scaffold toward safer nicotinamide/tricyclic chemotypes.

**Final Red-Team Decision:** **`DOWNGRADE_RISK`** — Retain only as an unvalidated computational hypothesis pending pH-7.4 MD and orthogonal LC-MS NNMT assay; **do NOT advance** as a prioritized aging lead in its current carboxylate/5-chloro/racemic form.