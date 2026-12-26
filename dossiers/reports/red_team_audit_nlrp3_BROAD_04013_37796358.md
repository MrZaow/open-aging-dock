<!-- task_key=red_team_audit:nlrp3_BROAD_04013 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Silibinin (Silybin A, `BROAD_04013`) vs. NLRP3

**Candidate:** `nlrp3_BROAD_04013` | **Target:** NLRP3 (`UniProt:Q96P20`, 1,036 aa) | **Docking:** −9.379 kcal/mol | **MD:** None (`md_verdict: null`)
**Prior:** `UNCERTAIN_NEEDS_DATA` → **Verdict:** **`DOWNGRADE_RISK`**
**Regimen:** `CHRONIC_DAILY_CANDIDATE` *only as sub-therapeutic OTC supplement* (≤420–600 mg/d); **`INTERMITTENT_PULSE_ONLY`** / non-viable chronically at 13 g/d phytosome needed to approach µM exposure.

## 1. Critique of `prior_verdict` & `prior_reason`
`prior_reason` catches missing binding data and poor rat oral F%, but **misses three major disqualifiers/corrections**:
1. **Exposure–Toxicity Catch-22:** OTC safety (140–600 mg/d) holds *because* systemic exposure stays low-nM (`PMID:16278402`, `26904384`). Escalating phytosome to 13 g/d caused **Grade 1–2 hyperbilirubinemia in 9/13 patients (69%) and Grade 3 ALT in 1/13** (`PMID:17077998`), matching **UGT1A1 IC50 = 1.4 µM** (`PMID:15155549`). In HCC (2 g/d Siliphos), 3/3 patients died of hepatic failure (drug role not excluded; `PMID:23757319`).
2. **Underestimated `Cmax,u` gap:** Factoring **83–90% Phase II conjugation** (`PMID:1572758`, `17913795`) + protein binding (`fu=0.30` rat measured; `0.05–0.10` human HSA sensitivity), **OTC `Cmax,u` is ~0.7–9 nM (>1,100–40,000× below 10 µM)**, not 10–385×. Even at 13 g/d peak (19.7 µM, `PMID:20127732`), unconjugated `Cmax,u` (0.20–0.59 µM) is **17–51× below 10 µM** (trough **278–833×** below).
3. **Phase & F% corrections:** Task labels `phase: "Launched"`, but **OpenFDA returns 404** and **ChEMBL `CHEMBL431701` shows `max_phase=3.0`**. Only IV **silibinin dihemisuccinate disodium** (`Legalon SIL`, `CHEMBL4298011`) is an EU hospital antidote for *Amanita* poisoning via **OATP1B3 blockade** (`PMID:16495352`, `22352731`), distinct from oral OTC silymarin (`PMID:43091916`). Rat oral F% is **0.73%** (`PMID:17692492`) to **0.95%** (`PMID:36559222`).

## 2. Identity, Stereochemistry & Physicochemical Profile
Exact SMILES matches **silybin A** (`CHEMBL431701`), *not* commercial **1:1 silybin A+B** sold as "silibinin" or crude silymarin (`PMID:17548790`, `20231449`).

| Property | Value | Note / Impact |
| :--- | :--- | :--- |
| **SMILES / InChIKey** | `COc1cc([C@H]2Oc3cc([C@H]4Oc5cc(O)cc(O)c5C(=O)[C@@H]4O)ccc3O[C@@H]2CO)ccc1O` / `SEBFKMXJBCUCAI-HKTJVKLFSA-N` | Exact match `CHEMBL431701` (`SILYBIN A`); C25H22O10, **MW 482.44 Da** |
| **Cross-IDs** | CAS **22888-70-6**, `CID 31553`, `DB09298`, UNII `33X338MNE4`, KEGG `D08515`/`C07610` | Silybin B: CAS `142797-34-0`, `CHEMBL592675`; mix: CAS `1265089-69-7`; silipide: `134499-06-2` |
| **Physchem** | ALogP 2.36, **TPSA 155.14 Å²**, HBD 5, HBA 10, RotB 4, QED **0.37**, NP 1.96 | 0 Ro5, **1 Veber violation** (TPSA>140 Å² → poor passive BBB) |
| **Solubility / BCS** | **40.8–92 µg/mL** (`PMID:21170082`, `22487867`, `32363152`; 0.4 mg/mL `24991800`) | **BCS IV** (`PMID:38794280`) or **II** (`PMID:38625641`, `24495272`) |
| **ChEMBL Alerts** | BMS `flavanoid` (id `232`); MLSMR `Ketone` (id `1029`) | Guaiacyl (not catechol) → no catechol PAINS, yet polyphenol promiscuity risk |
| **Access** | Cheap OTC generic mix; **pure silybin A requires HPLC** (`PMID:23807808`) | Assay must use stereopure silybin A |

## 3. Target Novelty & Direct-Binding Audit
NLRP3 (`Q96P20`; PDB **7ALV** 2.835 Å, **7PZC** 3.9 Å CRID3, **8RI2** 2.8 Å, **8EJ4** 3.4 Å, **6NPY** 3.8 Å) has **0 ChEMBL assays** for `CHEMBL431701` (218 total) or `CHEMBL9509` on human (`CHEMBL1741208`) or mouse (`CHEMBL3779755`) NLRP3. EuropePMC lists 715 `(silibinin OR silybin) AND NLRP3` papers (7 both-in-title), **0 silibinin+NLRP3 trials** (`NCT07863648` tests crude silymarin 420 mg in MASLD), and **zero SPR/ITC/MST/CETSA/DARTS/ATPase direct-binding studies**:

| Mechanism | Assay Type | Key Finding |
| :--- | :--- | :--- |
| **Docking-only NLRP3** (`PMID:37731666`, `37261627`) | CB-Dock / HepG2 | Claims MCC950-like score without `KD`/biophysics; 7 flavonoids score similarly (non-selective) |
| **NAD+/SIRT2** (`PMID:28970254`) | HFD mice / cells | NLRP3/ASC blockade **abolished by SIRT2 KD or AGK2** |
| **TREM2** (`PMID:41996954`) | BV2 + **CETSA** | Direct TREM2 binding stabilizes mitochondria upstream of STING/NLRP3 |
| **Pannexin1** (`PMID:40773896`) | ATP efflux / dock | Blocks Panx1 ATP release upstream of NLRP3/IL-1β |
| **Hsp90** (`PMID:39022366`, `42276435`) | HFD mice / HepG2 | Direct Hsp90 suppression modulates Hsp90/NLRP3 & PPARγ |
| **STAT3 SH2/DBD** (`PMID:29660364`) | Biophysical / MD | Direct STAT3 inhibitor (Y705); drives BrM studies (`PMID:40703266`, `41441207`) |
| **HDAC6 / TLR4 / NF-κB / P2X7** (`PMID:41358532`, `31010153`, `28350048`, `28483599`, `34221267`, `36846719`, `39615401`) | In vivo / monocytes / in silico | Suppresses NF-κB priming (*NLRP3* mRNA), ROS/Nrf2, or P2X7 |

Cellular effects appear at **5–90 µM** (`PMID:23316804`, `31612353`, `17341659`, `17230508`) — classic polypharmacology. Docking −9.379 kcal/mol lacks MD stability proof.

## 4. Quantitative PK & Free-Concentration Math
**ADME bottlenecks:** Rat oral **F% = 0.73–0.95%** (`PMID:17692492`, `36559222`). Human oral doses undergo rapid **UGT1A1/1A3/1A8/1A10 glucuronidation & sulfation** (`PMID:21524189`): at `Tmax` (1–3 h), plasma is **~17% free, ~28% sulfated, ~55% glucuronidated** (`PMID:17913795`; conj. AUC 4–30× free; free `t1/2` 1–3 h) or **~10% unconjugated** (`PMID:1572758`, free `t1/2` <1 h, total ~6 h). **ABCB1/BCRP/MRP2** efflux limits uptake (`PMID:26595166`: CC 2× TT; `PMID:30668388`: piperine boosts rat F 146–181%). Human `fu` is unmeasured in retrieved abstracts, but **HSA Site I (Trp214/Arg218)** binding displaces warfarin (`PMID:28250272`, `29710546`); rat measured **70.3±4.6% bound (`fu=0.30`, `PMID:17692492`)**.

**Math:** `Cmax,u = Cmax,rep × f_unconj × fu` (`f_unconj = 0.10`; `fu = 0.30` rat upper bound vs `0.10` human HSA sensitivity bound — *labeled unmeasured*). Gap vs **10 µM** cellular floor (typical assays 25–50 µM):

| Human Regimen / Study | Rep. `Cmax` (µM)\* | `f_unconj=0.10` (µM) | `Cmax,u` `fu=0.30/0.10` (nM) | Gap vs 10 µM (`0.30/0.10`) |
| :--- | :---: | :---: | :---: | :---: |
| **Milk thistle 200 mg TID** (`PMID:16278402`) | 0.025–0.257 | 0.0025–0.0257 | 0.7–7.7 / 0.2–2.6 | **1,300–13,387× / 3,891–40,161×** |
| **Silymarin 140 mg** (`PMID:26595166`, TT/CC) | 0.125–0.300 | 0.0125–0.0300 | 3.7–9.0 / 1.2–3.0 | **1,111–2,676× / 3,332–8,027×** |
| **Legalon 120 mg eq.** (`PMID:14692709`) | 2.76 | 0.276 | 82.7 / 27.6 | **121× / 363×** |
| **Silipide 360–1,440 mg/d** (`PMID:16675592`) | 0.30–4.00 | 0.030–0.400 | 9.0–120 / 3.0–40.0 | **83–1,111× / 250–3,333×** |
| **Silybin-PC 280 mg eq.** (`PMID:17315537`) | 8.79 | 0.879 | 263.8 / 87.9 | **38× / 114×** |
| **Phytosome 13 g/d, 1 h peak** (`PMID:20127732`) | **19.70** | 1.970 | **591 / 197** | **17× / 51×** |
| **Phytosome 13 g/d, trough** (`PMID:20127732`) | **1.20** | 0.120 | **36 / 12** | **278× / 833×** |
| **Prostate tissue max, 13 g/d** (`PMID:20127732`) | 0.497 nmol/g | 0.050 | 14.9 / 5.0 | **671× / 2,014×** |

*\*Abstracts often omit hydrolysis status; even treating 19.7 µM as 100% unconjugated × `fu=0.30` yields transient 5.9 µM peak (1.7× < 10 µM) collapsing to 0.36 µM trough.*

**Tissue/CNS nuance:** Colorectal mucosa hits **20–141 nmol/g** (liver 0.3–2.5 nmol/g; `PMID:16675592`), offering a **GI-local niche** (e.g., colonic IBD). Free oral drug poorly crosses BBB (`TPSA 155 Å²`, `PMID:35278428`); BrM reports (`PMID:40703266`, `41441207`, `NCT05689619`) lack CSF `Kp,uu`.

## 5. Safety, DDIs, Delivery & Competitive Landscape
- **Toxicity:** High-dose phytosome (2.5–20 g/d; RP2D 13 g/d): **69% Gr 1–2 hyperbilirubinemia**, 1 Gr 3 ALT (`PMID:17077998`), 4/6 diarrhea + 1 Gr 4 VTE (`PMID:20127732`). HCC 2 g/d: 3/3 hepatic deaths (`PMID:23757319`). Crude silymarin is Ames +S9 mutagenic; pure silybin non-genotoxic at 100 µM (`PMID:31069872`).
- **DDIs & Off-targets:** MBI of **CYP2C9** (`K_I=5 µM`, `k_inact=0.14 min⁻¹`, `t1/2=7 min`) and **CYP3A4** (`K_I=32/166 µM`); **UGT1A1 IC50=1.4 µM** (`PMID:15155549`; rev. CYP2C9 43 µM, CYP3A4 29–46 µM, `PMID:10895987`). **OATP1B1/1B3/2B1 IC50 = 9.7/2.7/4.5 µM** (A) and **8.5/5.0/0.8 µM** (B) (`PMID:23401473`). Silent at OTC doses (`PMID:16278402`, `26904384`), but hazardous if exposure rises (warfarin HSA Site I displacement, `PMID:29710546`). **Silybin B** is a weak ER partial agonist (`PMID:16076518`); silibinin activates **ERβ** driving T-cell immunosuppression (`PMID:30174672`). **hERG:** `CHEMBL240` = **0 records**; an unreviewed 2026 preprint predicts pore binding (−8.93 kcal/mol; hypothesis only).
- **Formulations:** Phytosome (`PMID:2088770`), solid dispersion (`43031350`), TSP nanophytophospholipid (1.28× AUC, `36559222`), Pickering emulsion (3.8× AUC, `29878730`), chitosan prodrug NPs (5.17× AUC, `43166322`), glycosyl/ribonucleotide prodrugs (`37457888`, `34695708`), piperine (`30668388`) — *none* decouple higher exposure from UGT1A1/OATP/CYP2C9 DDIs.
- **Benchmarks & FTO:** Rivals reach **11–39 nM**: **MCC950** (14.08 nM, `PMID:40451138`; halted for hepatotoxicity, `34117094`, `41548294`), **M48** (11.9 nM, 89.7% rat F%, `41548294`), **F34** (38.81 nM, 91.36% mouse F%, SPR `KD=2.12 µM`, hERG >40 µM, `43095978`), **B6** (10.69 nM, `40451138`), **BAL-0028** (`40892070`). Clinical Phase 2/3 rivals: **dapansutrile** (`NCT05658575`, `NCT07157735`), **DFV890** (`NCT06097663`), **VTX2735** (`NCT06836232`), **NT-0796** (`NCT07055516`, `NCT07220629`). EuropePMC `SRC:PAT` shows **0 silibinin+NLRP3 hits** (vs 169 silibinin patents), but incomplete US/CN coverage leaves FTO uncleared (parent off-patent; formulations protected).

## 6. Risk Matrix
| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Engagement** | 0 ChEMBL NLRP3 hits; 0 SPR/ITC/CETSA/ATPase; 6 upstream confounders | **Critical** | `CHEMBL1741208`/`3779755`, `PMID:28970254`, `41996954`, `40773896`, `39022366`, `29660364` |
| **Oral PK / `Cmax,u`** | 0.73–0.95% rat F%; 83–90% conjugated; OTC 0.7–9 nM (>1,100× <10 µM) | **Critical** | `PMID:17692492`, `36559222`, `17913795`, `1572758`, `16278402`, `20127732` |
| **Safety / DDI Catch-22** | 69% hyperbilirubinemia + Gr 3 ALT (13 g/d); UGT1A1 1.4, CYP2C9 `K_I` 5, OATP1B3 2.7 µM | **High** | `PMID:17077998`, `23757319`, `15155549`, `23401473`, `29710546` |
| **CNS / Tissue** | TPSA 155.14 Å²; prostate 0.50 vs 19.7 µM blood; GI mucosa 20–141 nmol/g | **High** | `CHEMBL431701`, `PMID:20127732`, `35278428`, `16675592` |
| **Stereochem / Off-Target** | 1:1 A+B mix; B ER agonist; ERβ immunosuppression; BMS/MLSMR alerts | **Medium** | `PMID:17548790`, `16076518`, `30174672`, `CHEMBL431701` |
| **hERG / QT** | `CHEMBL240` = 0 records; unreviewed 2026 preprint flags −8.93 kcal/mol | **Medium** | `CHEMBL240`; `10.20944/preprints202611.1539.v1` |
| **Rivals / FTO** | 11–39 nM Phase 2/3 rivals; `SRC:PAT`=0 (incomplete US/CN) | **Medium** | `PMID:40451138`, `41548294`, `43095978`, `NCT05658575`, `NCT07055516` |

## 7. Recommendation & Falsification Gate
**`DOWNGRADE_RISK`.** Deprioritize oral silibinin for systemic NLRP3 repurposing in favor of Phase 2/3-validated chemotypes (dapansutrile, VTX2735, DFV890, NT-0796) or non-sulfonylurea leads (B6/M48/F34/BAL-0028). Revisit **silybin A (`CAS 22888-70-6`)** only for **GI-local inflammasome** delivery (`PMID:16675592`) or analoging *after* passing: (1) cell-free **NLRP3-NACHT SPR + ATPase** vs MCC950 (kill if `KD`/IC50 >1 µM); (2) **TREM2/SIRT2/Panx1/Hsp90 KO** epistasis; (3) 100–200 ns MD (`7ALV`/`7PZC`), **human plasma `fu`** (equilibrium dialysis), and **manual hERG patch-clamp**.