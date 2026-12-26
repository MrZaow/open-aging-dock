<!-- task_key=deep_red_team:15pgdh_CHEMBL114823:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL114823`

**Verdict:** `DOWNGRADE_RISK`  
**Compound:** `CHEMBL114823` | PubChem `CID 10498624` | `BDBM50091644` | `5-[4-(4-benzylpiperidin-1-yl)but-1-ynyl]-1,3-dihydroindol-2-one`  
**SMILES:** `O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1` | **InChIKey:** `CZEXVXQIAFWROO-UHFFFAOYSA-N`  
**Target:** Human 15-hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, `HPGD`, `CHEMBL1293255`, `UniProt: P15428`, `ENSG00000164120`, 266 aa)  
**Pipeline Context:** `Catalog` | `consensus_kcal = -11.168 kcal/mol` | `md_verdict = STABLE_BINDER` | `md_rmsd_mean_A = 1.574 Å` | `md_interaction_kcal = -51.17 kcal/mol` | `max_tanimoto = 0.1974` | `QED = 0.8415`  
**Prior Review Discrepancy Flag:** `prior_reason` cites `STABLE_BINDER 0.920 A`, which **contradicts** the structured task field `md_rmsd_mean_A = 1.574 Å`. This telemetry mismatch must be audited before trusting MD ranking.

---

## Executive Verdict & Rationale

`CHEMBL114823` **cannot be confirmed as a clean preclinical lead (`PROMISING_NOVEL`)**. Although no granted active patent specifically indexing `CID 10498624` was found in PubChem (so a formal `PATENT_BLOCK` is **not** substantiated), the compound carries **five converging translational, chemical, cardiac, IP, and target-biology red flags**:

1. **Zero 15-PGDH activity evidence vs. confirmed nanomolar NR2B antagonism:** Neither `CHEMBL114823` nor any of its 57 ChEMBL analogs (`>= 45%` Tanimoto) has any reported `15-PGDH` (`CHEMBL1293255`) bioactivity. Conversely, `CHEMBL114823` is a published, cell-based **NR1A/2B NMDA receptor antagonist** (`IC50 = 320 nM`, `pChEMBL = 6.50`, `PMID:10978188`).
2. **Prohibitive selectivity & free-concentration hurdle:** Reaching 90% reversible `15-PGDH` inhibition with a 30× unbound margin over NR2B (`Cmax,u <= 10.7 nM`) requires an **unverified 15-PGDH `IC50 <= 1.19 nM`**—matching sub-nanomolar clinical/tool benchmarks (`SW033291` `Ki = 0.1 nM`).
3. **Class-wide hERG, alpha-1 adrenergic, and D2 off-target liabilities:** It embodies the canonical lipophilic basic-amine hERG pharmacophore (`TPSA = 32.34 Å²`, `XLogP = 4.2`, ~93–98% protonated at pH 7.4). Benchmark `4-benzylpiperidine` NR2B antagonist **ifenprodil (`CHEMBL305187`)** hits **hERG (`CHEMBL240`) at `IC50 = 100 nM`**. Series congeners hit **alpha-1 (`500–55,000 nM`)** and **D2 (`1,700–86,000 nM`)**.
4. **Structural alert (`C#C` triple bond) & reactive-metabolite risk:** ChEMBL flags **Dundee `alert_id = 160` (`triple bond`, SMARTS `C#C`)**. Internal/aryl alkynes drive **CYP450 mechanism-based inactivation (MBI)** via oxirene/ketene intermediates (`PMID:31203694`, `PMID:29352069`), risking DILI and severe DDIs in elderly sarcopenia patients.
5. **No composition-of-matter (CoM) IP & crowded 15-PGDH method-of-use (MoU) landscape:** The 2000 *J. Med. Chem.* disclosure (`PMID:10978188`) permanently destroys CoM novelty; **183** PubChem patents link to `SW033291` (`CID 3337839`), and **5 granted US patents** in ChEMBL cover 15-PGDH inhibitors/modulators. *(Audit caveat: `search_web` returned HTTP 429 and SureChEMBL returned SPA HTML rather than JSON, so full-text Markush-claim USPTO/EPO/WIPO FTO clearance remains incomplete.)*

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Source / Patent / Pub | Scope / Entity | Relation to `CHEMBL114823` | FTO / IP Status & Risk |
| :--- | :--- | :--- | :--- |
| `PMID:10978188` (`DOI:10.1021/jm000023o`, `CHEMBL1133639`, 2000) | Wright et al., *J. Med. Chem.* 43:3408–3419 (Parke-Davis/Warner-Lambert; 58 citations) | **Exact prior-art disclosure** of `CHEMBL114823` as NR1A/2B antagonist (`IC50 = 320 nM`) | **Blocks CoM patentability**; original 1999–2000 filings expired (~2019–2020) |
| PubChem `xrefs/PatentID` (`CID 10498624`, `10569480`, `10809420`) | Direct compound-to-patent index for `CHEMBL114823`, `CHEMBL116224`, `CHEMBL324940` | HTTP 404 (0 indexed patents across exact & top 2 close oxindole analogs) | **No direct CoM hit indexed**, *not* conclusive proof of absence of Markush claims |
| `WO2011076946` / `EP-2338492-A1` / `US-2015119327-A1` (2011–2015) | Alberdi & Matute — *"Methods and compositions for the treatment of Alzheimer"* | Linked to PubChem `CID 9863010` (benzimidazolone propyne tautomer of `CHEMBL117260` / cpd `46b`, ~56% sim) | **Adjacent CNS MoU prior art**; verify whether claims cover indolin-2-one alkynyl analogs |
| `US-9789116-B2` (`CHEMBL5726493`, 2017) & `US-10869871-B2` (`CHEMBL5728183`, 2020) | Short-chain dehydrogenase / `15-PGDH` modulators (includes `SW033291`, `0.97 nM`) | Broad target/method-of-use coverage for `15-PGDH` inhibition | **Crowded MoU thicket** for systemic regenerative indications |
| `US-9790233-B2` (`CHEMBL5726509`, 2017) & `US-10301320-B2` (`CHEMBL5727011`, 2019) | Compositions & methods of modulating `15-PGDH` activity (`0.76–0.97 nM` series) | Method-of-use claims around `15-PGDH` elevation of PGE2 | **MoU FTO check required** before any therapeutic filing |
| `US-11345702-B1` (`CHEMBL5729136`, 2022) & `PMID:40104792` (`CHEMBL6115043`, 2025) | `PGDH` inhibitors & 5,6-/6,6-fused bicyclic modulators (`IC50 = 0.22–0.60 nM`) | Next-gen potency bar + GI/tissue-repair patents | **High competitive & MoU barrier**; `CHEMBL114823` is structurally distinct (`Tanimoto 0.197`) |
| `WO2010129712` / `US2010284989` (2010) | Markowitz & Bertagnolli — *"15-PGDH in colon cancer"* | Target biology / oncology caveat prior art | Highlights **tumor-suppressor liability** |
| `US7705041` / `US2011014250` (2010–2011); `FR2846232` / `FR2846230` (2004) | Michelet, Commo, Boulle, Rozot (hair/skin `15-PGDH` inhibitors) | Historical topical cosmetic `15-PGDH` MoU prior art | Low overlap with systemic sarcopenia, confirms 20+ yr MoU saturation |

**Clinical Competitive Bar (ClinicalTrials.gov v2):** Zero trials exist for `CHEMBL114823`. By contrast, Epirium Bio's **`MF-300`** completed Phase 1 SAD/MAD/Food Effect in non-elderly and elderly healthy adults (`NCT07613684`, completed `2025-10-09`, `n = 100`) and is advancing into **Phase 2b for age-related sarcopenia** (`NCT07921420`, `75 mg` and `200 mg` PO QD × 24 weeks, primary endpoint `5xCST`, `n = 225`, est. start `2027-01-01`). **FTO Action Item:** Commission legal counsel search in USPTO/EPO/WIPO/CAS SciFinder for `5-(alkynyl)-1,3-dihydroindol-2-one` + `15-PGDH` Markush/MoU claims (specifically Stanford/Epirium Bio sarcopenia & OA filings around `PMID:33303683`, `PMID:41308124`, `PMID:42228536`, and `PMID:42881169`), which could not be retrieved due to `search_web` HTTP 429 and SureChEMBL SPA HTML responses.

---

## 2. ChEMBL Close-Analog Selectivity & SAR (`>= 0.70` Tanimoto + Key Series Neighbors)

*Curation note:* In `CHEMBL1133639`, assay `CHEMBL747072` is annotated `NR1A/2AB` (ChEMBL target `CHEMBL2015`, NMDA 1); the source abstract (`PMID:10978188`) explicitly specifies **`NR1A/2B`** (*Xenopus* oocytes). No analog at `>= 45%` ChEMBL Tanimoto (`n = 57`) has any `15-PGDH` (`CHEMBL1293255`) data.

| ChEMBL ID (CID) | Sim (%) | Key Modification | NR1A/2B `IC50` (nM) | NR1A/2A / 2C (nM) | alpha-1 `IC50` (nM) | D2 `IC50` (nM) | hERG / In Vivo Note |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL114823`** (`10498624`) | **100.0** | **Oxindole, butyne, Bn-pip** | **320** (`pChEMBL 6.50`) | **52,000 / >100,000** | *NT* | *NT* | **LE 0.33, LLE 2.61**; *NT* hERG; `0` 15-PGDH |
| `CHEMBL116224` (`10569480`) | 81.8 | Oxindole, propyne, Bn-pip | **110** (`6.96`) | >100,000 / >100,000 | *NT* | *NT* | Propyne 2.9× more potent at NR2B |
| `CHEMBL324940` (`10809420`) | 72.1 | Benzoxazin-3-one, butyne | 1,100 (`5.96`) | >100,000 / >100,000 | *NT* | *NT* | 3.4× weaker NR2B |
| `CHEMBL113936` | 70.0 | Isatin (2,3-dione), butyne | 1,800 (`5.75`) | 57,000 / >100,000 | *NT* | *NT* | 5.6× weaker NR2B |
| `CHEMBL19957` | 67.2 | Oxindole, propyne, 4-F-Bn | **56** (`7.25`, `[3H]ifenprodil`) | *NT* | *NT* | *NT* | `CHEMBL1147596` (2004, `PMID:14980668`) |
| `CHEMBL310632` | 62.1 | *o*-Phenylenediamine, butyne | **190** (`6.72`) | >100,000 / >100,000 | **1,000** | **1,100** | `CHEMBL1132273` (`PMID:10395488`); aniline risk |
| `CHEMBL117940` | 56.1 | Benzimidazolone, butyne | **89** (`7.05`) | 39,000 / >100,000 | *NT* | *NT* | 3.6× more potent NR2B |
| `CHEMBL115883` | 56.1 | 2-SH-benzimidazole, butyne | **180** (`6.75`) | 75,000 / >100,000 | *NT* | *NT* | Free thiol liability |
| `CHEMBL172807` | 52.2 | Oxindole-ethanol hybrid | 231 (`6.64`) | — | **100** | *NT* | `TI (α1/NMDA) = 0.4` (`CHEMBL1126814`, 1993) |
| `CHEMBL427116` | 52.2 | Oxindole-ethanol isomer | 111 (`6.96`) | — | **710** | *NT* | `TI (α1/NMDA) = 6.4` (`CHEMBL1126814`, 1993) |
| `CHEMBL117260` (cpd `46b`) | <50 | Benzimidazolone, propyne | **5.3** | — | *NT* | *NT* | **6-OHDA rat `MED = 10 mg/kg PO`** |
| `CHEMBL19506` | <50 | Benzimidazolone, propyne, 4-F | **8.2** | — | **1,200** | **1,700** | 6-OHDA rat `MED = 30 mg/kg PO` |
| `CHEMBL19636` | <50 | Benzimidazolone, propyne, 3-F | **6.1** | — | **700** | **3,900** | Potent dual α1/D2 liability |
| `CHEMBL305187` (ifenprodil) | Ref | 4-Bn-piperidine NR2B ref | — | — | Class ref | Class ref | **hERG `IC50 = 100 nM`** (`CHEMBL1671772`) |
| `CHEMBL4076130` | ≥45 | **Non-basic amide** oxindole | — | — | — | — | **hERG 12.1% @ 1 µM** (`CHEMBL4052799`) |

**SAR Takeaway:** Across the entire `CHEMBL1133639` series (8 profiled congeners), **alpha-1 (`[3H]prazosin`) `IC50 = 500–55,000 nM`** and **D2 (`[3H]raclopride`) `IC50 = 1,700–86,000 nM`**. Replacing the phenol eliminated rapid first-pass glucuronidation, giving **oral CNS activity (`MED = 10–30 mg/kg PO` in 6-OHDA rats)**—confirming **high CNS penetration risk** for `CHEMBL114823` (`TPSA = 32.34 Å²`, `HBD = 1`, `MW = 358.49`). Furthermore, comparing **ifenprodil (`hERG IC50 = 100 nM`)** against the non-basic amide oxindole `CHEMBL4076130` (`12.1%` @ `1 µM`) confirms the **basic 4-benzylpiperidine nitrogen is the dominant hERG driver** (echoed by `Kawai et al., 2007`, `PMID:17768047`, who required amide replacement to reach `hERG IC50 > 30 µM`). Note also sigma-receptor cross-reactivity is a known liability of `4-benzylpiperidine` scaffolds (`PMID:34076441`, `PMID:17460149`) and must be counter-screened.

---

## 3. Physicochemical, Structural Alert, Reactive-Metabolite & Assay-Interference Audit

- **Properties (`CHEMBL114823` / `CID 10498624`):** `C24H26N2O`, `MW 358.49 Da` (`1 µM = 0.358 mg/L`), `ALogP 3.88` (`XLogP 4.2`), `TPSA 32.34 Å²`, `HBD 1`, `HBA 2`, `RTB 4–5`, `2` aromatic rings, `Ro5 = 0` violations. Assuming a typical tertiary `N`-alkyl-4-benzylpiperidine `pKa = 8.5–9.2`, Henderson–Hasselbalch yields **92.6–98.4% protonated cation at pH 7.4**, placing estimated **`logD7.4 ≈ 2.07–2.75`** (from `ALogP 3.88`) or **`2.39–3.07`** (from `XLogP 4.2`)—prime **amphiphilic basic-amine territory** for **hERG**, **phospholipidosis**, **lysosomal trapping**, **high `Vdss`**, and **low plasma `f_u` (typically 0.01–0.05)**.
- **Structural Alerts:** **ChEMBL Dundee `alert_id = 160` (`triple bond`, SMARTS `C#C`)**. *(Note: RDKit is unavailable in this environment, so automated PAINS/Brenk/NIH execution was not performed; manual inspection shows no catechol, rhodanine, Michael acceptor, or quinone, though the oxindole C3-methylene is oxidizable.)*
- **Reactive Metabolites / CYP MBI / DILI:**
  - **Internal aryl-alkyne (`Ar–C≡C–CH2–CH2–NR2`):** Cytochrome P450 oxidation of aryl/internal alkynes produces **oxirene → ketene** electrophiles causing **irreversible CYP3A4/CYP2D6/CYP2C9 MBI/TDI** and covalent protein adducts (`Drug Metab Rev 2019`, `PMID:31203694`; `Chem Res Toxicol 2021`, `PMID:33769041`; erlotinib ketene precedent `PMID:29352069`).
  - **Oxindole (`1,3-dihydroindol-2-one`) C3-methylene:** Peroxidase/CYP oxidation can yield **3-methylene/quinone-imine-like electrophiles** reactive toward glutathione/thiols (`PMID:12067256`), a recognized DILI liability class shared with oxindole drugs such as sunitinib (`PMID:17136543`, `PMID:19894779`).
- **Assay Interference:** No classic PAINS chromophore; however, **high lipophilicity (`XLogP 4.2`)** raises **colloidal aggregation** risk at `>= 10 µM` in biochemical `15-PGDH` NADH-fluorescence assays (`ex/em = 340/485 nm`, `CHEMBL5738135`). Require `0.01–0.05%` Tween-20 detergent sensitivity tests, orthogonal `15-[15-3H]-PGE2` / LC-MS turnover, and cellular `A549` PGE2 HTRF confirmation (`CHEMBL6119830`).
- **15-PGDH Structural Audit (`UniProt: P15428`, 7 PDB structures incl. `2GDZ` [1.65 Å], `8CVN` [2.4 Å], `9PFL` [1.65 Å], `12YV` [1.9 Å]):** Docked contacts include **`GLN148`** (verified substrate-binding residue; mutagenesis abolishes activity), **`ALA140`** (natural variant `rs121434480` in `COA`, inactive), and **`NAD302`**, **but omit the catalytic proton acceptor `TYR151` and `SER138`**. Sub-nanomolar `15-PGDH` potency depends on **induced-fit closing and ordered water networks** (`PMID:43097690`, `12YV`), not rigid static docking alone.

---

## 4. Quantitative PK, Unbound `Cmax` Math & Safety-Margin Matrix

No human or rodent PK, `CL_int`, `t1/2`, `F%`, `f_u`, or `Kp,uu` data exist for `CHEMBL114823`. Using the Free Drug Hypothesis (`Cmax,u = Cmax,total × f_u`) and `Hill = 1` competitive occupancy against **verified `NR1A/2B IC50 = 320 nM`**:

- **NR2B occupancy thresholds:** `10%` blockade occurs at `C_u = 320 × (0.1/0.9) = 35.6 nM`; `20%` blockade at `C_u = 80.0 nM`.
- **Target 30× unbound margin over NR2B:** `Cmax,u <= 320 / 30 = 10.7 nM`. To achieve **90% reversible `15-PGDH` inhibition** (`C_u = 9 × IC50`) within that ceiling demands **`15-PGDH IC50 <= 10.7 / 9 = 1.19 nM`**. For a minimal **10× margin at 50% inhibition**, **`IC50 <= 32.0 nM`** is required.

| Assumed `f_u,p` | `Cmax,total` (nM) | `Cmax,u` (nM) | `Cmax,u / IC50_NR2B` (320 nM) | `Cmax,u / IC50_hERG` (100 nM ifenprodil proxy) | `Cmax,total` needed for 10× `IC50_15PGDH = 100 nM` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.01` (1%) | `500` | `5.0` | `0.016×` (64× margin) | `0.050×` (20× — **<30× Red-Line!**) | **`100,000 nM` (impossible)** |
| `0.01` (1%) | `3,000` | `30.0` | `0.094×` (10.6× margin) | `0.300×` (3.3× — **QT FAIL**) | `100,000 nM` |
| `0.03` (3%) | `1,000` | `30.0` | `0.094×` (10.6× margin) | `0.300×` (3.3× — **QT FAIL**) | **`33,333 nM` (impossible)** |
| `0.03` (3%) | `3,000` | `90.0` | `0.281×` (~22% NR2B block) | `0.900×` (1.1× — **SEVERE QT**) | `33,333 nM` |
| `0.05` (5%) | `1,000` | `50.0` | `0.156×` (~14% NR2B block) | `0.500×` (2.0× — **SEVERE QT**) | **`20,000 nM` (impossible)** |

*Interpretation:* Even if `CHEMBL114823` achieves a **potent 100 nM `15-PGDH IC50`**, driving sustained `90%` inhibition (`Cmax,u = 1,000 nM`) would **saturate NR2B (`3.1× IC50`)** and exceed the ifenprodil hERG proxy **`10×`**—and requires `20–100 µM` total plasma exposure! Furthermore, **brain penetration** (proven for `CHEMBL117260` in 6-OHDA rats) exposes CNS GluN2B/α1/D2 receptors (risk of sedation, dissociation, cognitive impairment, orthostasis, extrapyramidal symptoms).

---

## 5. Target-Biology & Chronic-Dosing Liabilities (`15-PGDH` / `HPGD`)

- **Carcinogenesis / Pro-proliferative Risk:** `HPGD` is an established tumor suppressor that degrades **PGE2**, lipoxins, and resolvins E1/D1/D2 (`UniProt: P15428`). `Kim et al., Gastroenterology 2017` (`PMID:27864128`) demonstrated that **PGE2 activates a YAP1→COX-2/EP4 positive feedback loop** promoting **both** colon regeneration **and carcinogenesis** in mice. Chronic systemic inhibition in aged populations (elevated occult adenoma/neoplasia prevalence; OpenTargets `MONDO_0005070` score `0.107`) carries material oncogenic-promotion risk.
- **Genetic Loss-of-Function Phenotype:** Biallelic `HPGD` deficiency causes **`PHOAR1`** (`MONDO_0024546`, OT score `0.756`), **`COA`** (`MONDO_0015466`, `0.707`; `Ala140` variant), and **`DIGC`** (`MONDO_0007343`, `0.695`)—manifesting as digital clubbing, periostosis, painful joint swelling, acroosteolysis, pachydermia, and patent ductus arteriosus.
- **Chronic vs. Pulse Feasibility:** Epirium's Phase 2b `MF-300` regimen is **24 weeks PO QD** (`NCT07921420`). For `CHEMBL114823` specifically, **chronic systemic dosing is infeasible** without complete scaffold redesign (eliminate alkyne + basic amine + CNS penetration). **Pulse/intermittent** or **compartment-restricted** dosing (e.g., intra-articular for OA, `PMID:41308124`, `PMID:42881169`) is preferred across the target class.

---

## 6. Consolidated FTO & Liability Matrix

| Liability Domain | Finding / Evidence | Risk Level | Required Gate / Mitigation |
| :--- | :--- | :---: | :--- |
| **Primary Target (`15-PGDH`)** | `0` experimental records (`CHEMBL114823` + 57 analogs); MD RMSD discrepancy (`1.574` vs `0.920 Å`) | **CRITICAL** | Recombinant h15-PGDH (`±0.05%` Tween-20) + `A549` PGE2 HTRF; target `IC50 <= 1 nM` |
| **CoM Patentability & FTO** | Disclosed 2000 (`PMID:10978188`); `0` PubChem patents on CID `10498624`; 5 US 15-PGDH patents + 183 `SW033291` patents | **HIGH** | Legal FTO search on USPTO/EPO/WIPO Markush & Stanford/Epirium MoU claims; redesign for CoM IP |
| **NMDA NR2B Off-Target** | Confirmed `IC50 = 320 nM` (`CHEMBL747072`); CNS-penetrant `TPSA = 32.34 Å²` | **CRITICAL** | `GluN1/2B` oocyte/FLIPR counter-screen; mandate `>= 100×` margin & polar periphery |
| **hERG / QT Prolongation** | Canonical basic-amine pharmacophore; ifenprodil `hERG IC50 = 100 nM` (`CHEMBL1671772`) | **CRITICAL** | Manual HEK293 hERG patch-clamp; target `IC50 > 30 µM` (replace basic piperidine w/ neutral amide) |
| **α1 / D2 / σ1-2 Off-Targets** | Series `α1 = 100–55,000 nM`, `D2 = 1,100–86,000 nM` (`CHEMBL1133639`, `1132273`, `1126814`) | **HIGH** | Eurofins SafetyScreen44 (`α1A/1B`, `D2`, `σ1/2`, `5-HT`, `M1–3`) |
| **CYP MBI / DILI / AMES** | Dundee `alert_id 160` (`C#C` alkyne); oxindole C3 oxidation; **0 AMES/TDI/DILI data** | **HIGH** | GSH trapping, CYP3A4/2D6/2C9 TDI (`IC50` shift), HepG2/spheroid DILI, mini-AMES (`±S9`) |
| **On-Target Aging Safety** | PGE2→YAP1 carcinogenesis (`PMID:27864128`); `PHOAR1`/`COA`/`DIGC` (`P15428`) | **MODERATE–HIGH** | Intermittent/pulse or local OA delivery; GI polyp/neoplasia exclusion & monitoring |
| **Assay Interference** | `XLogP 4.2` aggregation risk at `>= 10 µM` in fluorescence assay | **MODERATE** | Detergent shift + orthogonal LC-MS / radioligand PGE2 turnover |

**Recommended Decision:** **Downgrade & Deprioritize as a Lead**; **re-score MD logs** to resolve the `1.574` vs `0.920 Å` RMSD conflict. Only run a low-cost **single-point `15-PGDH` biochemical screen (`1` & `10 µM` ± Tween-20)** as a **scaffold-hopping proof-of-concept**. If confirmed (`IC50 < 1 µM`), immediately redesign away from the **alkyne linker** (→ saturated/amide/heteroaryl tether), **basic 4-benzylpiperidine** (eliminating hERG/NR2B/α1/D2), and **low-TPSA CNS-penetrant profile** (adding polar peripheral-restriction groups) to compete with `MF-300` (`NCT07921420`) and sub-nM `5,6`-fused bicyclic leads (`PMID:40104792`, `PMID:36322935`).