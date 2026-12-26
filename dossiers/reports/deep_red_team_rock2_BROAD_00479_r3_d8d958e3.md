<!-- task_key=deep_red_team:rock2_BROAD_00479:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: Aticaprant (`rock2_BROAD_00479`) vs ROCK2 (`CHEMBL2973`)

**Verdict: `PATENT_BLOCK`** *(+ severe translational, PK/selectivity & safety downgrade risks)* | **Date:** 2026-12-26 | **Round:** 3 (`deep_red_team`) | **Prior:** `PROMISING_NOVEL` → **Overturned**

## 1. Identity & Executive Verdict

- **Molecule:** Aticaprant (`CHEMBL1921847`; `LY2456302`, `CERC-501`, `JNJ-67953964`, `JSPA-0658`, Opra Kappa) | PubChem CID `44129648` | CAS `1174130-61-0` | `DB12341` | UNII `DE4G8X55F5` | `DTXSID90151777` | InChIKey `ZHPMYDSXGRRERG-DEOSSOPVSA-N` | `C26H27FN2O2`, MW `418.51 Da`.
- **Target:** ROCK2 (`CHEMBL2973`, UniProt `O75116`, 1,388 aa; kinase `92-354`, proton acceptor `D214`).
- **Physchem:** ChEMBL `aLogP=5.67` (`XLogP3-AA=5`), `TPSA=55.56 Å²`, `HBD=1`, `HBA=3` (PubChem `4`), `RTB=6`, `ArRings=3`, `Ro5 viol=1`, `QED=0.56`.
- **Status / Chain:** Max Phase 3 (**MDD terminated Mar 2025**); Ph1 schizophrenia recruiting (`NCT07615426`). Eli Lilly → Cerecor (2015) → Janssen (2017).

**Why `PATENT_BLOCK`:** Active exact composition-of-matter (CoM) patents **`US7709522B2` (Claims 1–4)** and **`EP2252581B1`** block `(S)`-aticaprant and any pharmaceutical composition thereof until **2029-01-13**, while Janssen holds active oral tablet (`US12201610B2`, `EP4489730B1`), crystalline Form I–III (`US11998524B2`, `US12171743B2`), and MDD patents through **2041–2043**. Independently, **0** literature/bioassay records link aticaprant to ROCK2, the docked pose **misses the ROCK2 hinge (`M172`/`E170`)**, KOR/MOR potency precludes repurposing at 10 mg QD, and **TQT (`NCT05387759`) & gastric parietal-cell biopsy (`NCT04185051`) CSRs are unposted**.

## 2. Patent / FTO & Prior-Art Audit

PubChem CID `44129648` links to **241 PatentIDs** (`US:91`, `EP:36`, `WO:31`, `CN:21`, `AU:10`, `JP:10`, `KR:8`, `CA:6`, `TW:5`). **None** claim aticaprant for `ROCK2`, `ROCK1`, `aging`, or `senescence`; `WO2023144127A1`/`EP4472649B1` (microalgae EV media) and `EP3870261B1` (Bird Rock Bio antibody) are incidental text hits.

| Patent | Assignee | Status | Priority/Filing | Expiry | Scope / FTO Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`US7709522B2`** | Eli Lilly | **Active** (2010) | 2008-01-22 / 2009-01-13 | **2029-01-13** | **BLOCKING CoM:** Cl.1 racemate; **Cl.2 `(S)`-aticaprant**; Cl.3–4 pharm. comp. |
| **`EP2252581B1`** | Eli Lilly | **Active** (2012) | 2008-01-22 / 2009-01-13 | **2029-01-13** | **BLOCKING CoM (EU):** Exact compound/salt (`WO2009094260A1` ceased) |
| `US8173695B2` | Eli Lilly | Active (2012) | 2008-01-22 / 2010-04-09 | 2029-05-25* | Anxiety method-of-use (*adjusted) |
| **`US12201610B2`** | Janssen | **Active** (2025) | 2022-03-07 / 2024-03-27 | **2043-03-06** | **BLOCKING Form.:** 5–10 mg oral tablet (intra/extragranular wt 1.5–3) |
| **`EP4489730B1`** | Janssen | **Active** (2026) | 2022-03-07 / 2023-03-06 | **2043-03-06** | **BLOCKING Form. (EU):** 10 mg oral tablet (~200 mg core) |
| `US11998524B2` / `US12171743B2` | Janssen | Active (2024) | 2022-03-07 / 2023–24 | **2043-03-06** | Crystalline Forms I–III for MDD (solid-state design-around check) |
| `US11266627B1` / `US11998525B2` / `US12150929B2` / `US12161622B2` / `US12419859B2` | Janssen | Active (2022–25) | 2021-05-04 / 2021–24 | 2041-05-04 to 2041-10-06 | MDD/anhedonia/10 mg QD adjunctive (`EP4333835B1` exp. 2042-05-03) |
| `US10316021B2` | Pfizer | Active (2019) | 2016-11-28 / 2017-11-22 | ~2037 | Adjacent heteroarylphenoxy benzamide KOR ligands |
| `EP4141001B1` | Scripps/Neumora | Active (2025) | 2017-03-17 / 2018-03-16 | 2038-03-16 | Related KOR antagonist Markush estate |
| `WO2025217612A1` | Individual | Pending | 2024-04-11 / 2025-04-11 | TBD | Substituted benzylpyrrolidines (monitor prosecution) |

Third-party active methods (non-blocking for ROCK2): `US10154988B2`/`US10624875B2` (JHU, schizophrenia), `US11491144B2` (Avekshan/FSU, Fragile X), `US12564586B2` (U. Arizona, pain-sleep), `US10376506B2` (Lundbeck, vortioxetine combo). Before **2029-01-13**, any commercial use infringes Eli Lilly's CoM patents; post-2029, generic API repurposing must still design around Janssen's 2043 tablet/crystal-form estate and verify no PTE/SPC or pending continuations.

## 3. Target Validation, Docking Pose & ChEMBL Analogs (`>=0.70` Tanimoto)

**Pose Critique (`O75116`):** Docked contacts (`ILE98, GLY99, ARG100, GLY101, ALA102, GLY104, ALA119, ASP218, ALA231, ASP232`) map to the **P-loop (`98-104: IGRGAFG`)**, **β3 (`A119`)**, **catalytic loop (`D218`, near `D214`)**, and **DFG-1/DFG-Asp (`A231-D232`)**, completely **missing the canonical hinge (`170-173: EYMP`, `M172`/`E170`)**. This reflects lipophilic/electrostatic artifact binding (protonated pyrrolidine vs `D218`/`D232`, `aLogP=5.67`), not validated ATP-competitive ROCK2 inhibition (benchmark **belumosudil**, `CHEMBL2005186`: ROCK2 `Ki/IC50=60–105 nM`, ROCK1 `CHEMBL3231` `Ki=40–24,000 nM`).

**ChEMBL `>=0.70` Tanimoto Set (`12` hits; `0` hits on `CHEMBL2973`, `CHEMBL3231`, `CHEMBL240` hERG):**

| ChEMBL ID | Sim | Delta vs Parent | KOR `Ki` (nM) | MOR `Ki` (nM) | DOR `Ki` (nM) | MOR/KOR | Notes |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL1921847`** | 100% | Parent `(S)` | **0.597–0.949** | **16.4–22.7** | 122–166 | **24–30×** | `Kb` 0.81/17.4/110 nM (outlier Na+/GDP `Kb` 264/40.1/2.12) |
| `CHEMBL4063074` | 100% | Racemate | 11.9–14.0 | 90.9–93.7 | 91.5–105 | 6.7–7.6× | `PMID:28237793`/`32386980` |
| `CHEMBL1921848` | 100% | `(R)` distomer | 14.0 | 101.0 | 165.0 | 7× | `PMID:21958337` |
| `CHEMBL4069892` | 89.7% | Internal F | 29.4 | 62.8 | 267 | **2.1×** | Eroded selectivity |
| `CHEMBL4062024` | 86.2% | Bis-F | 42.7 | **27.9** | 429 | **0.65×** | **MOR-preferring** |
| `CHEMBL4090064` | 82.3% | Cl + F | 15.7 | 220.0 | 191 | 14× | `PMID:28237793` (`IC50=9.32 nM`) |
| `CHEMBL4082214` | 77.4% | Cl, des-F | 37.6 | **32.3** | 489 | **0.85×** | **MOR-preferring** |
| `CHEMBL1921845` | 76.2% | 3-F-Ph `(S)` | 0.565 | 35.8 | 211 | 63× | `PMID:21958337` |
| `CHEMBL1921844` | 76.2% | 3-F-Ph rac. | 0.617 | 41.1 | 187 | 67× | `PMID:21958337` |
| `CHEMBL1921846` | 76.2% | 3-F-Ph `(R)` | 53.7 | >500 | >500 | >9× | Distomer |
| `CHEMBL5409676` | 72.7% | `[18F]` 3-pyridyl | — | — | — | — | `LogP=3.27`, **`LogD7=2.07`, `pKa=8.448`** |
| `CHEMBL5499267` | 72.7% | `19F` 3-pyridyl | — | — | — | — | No activities |

All assayed analogs are potent opioid antagonists with **fragile selectivity** (single halogen flips preference to MOR). In rat midbrain slices (`PMID:33373369`), aticaprant inhibited KOR (`IC50=3.0±4.6 nM`) and **partially blocked MOR/DOR at `10 nM`**.

## 4. Clinical PK, Unbound `Cmax` Math & Dose Feasibility

**Prior-Review Error Corrected:** **`F=25%` (`25.0–25.4%`) is rat PO bioavailability** (`10 mg/kg`, `Cmax=227 nM / 95 ng/mL`, `CL=89.3 mL/min/kg`, `t1/2=1.8 h IV / 3.8 h PO`; `PMID:24071566`, `CHEMBL5361016`/`PMID:36179400`), **not human `F`** (human absolute `F` is unpublished).

**Verified Human Single-Dose PK (`PMC4368892` Table 1, `PMID:25637376`; `PMID:24619932`):**
- **10 mg PO (Ph2/3 QD):** `Cmax=27.6 ng/mL (65.9 nM)`, `tmax=1.5 h`, `AUC=348 ng·h/mL`, `t1/2=38.5 h` (`30–40 h` range; `CHEMBL5361025` lists `21.0 h`), `CL/F=28.7 L/h`, **`Vss/F=1,160 L` (~16.6 L/kg)**. QD steady state (6–8 d): `R_acc=2.85×` → **`Cmax,ss≈188.0 nM` (`78.7 ng/mL`), `Cavg,ss≈34.6 nM`**.
- **25 mg PO (gastric biopsy dose):** `Cmax=72.2 ng/mL (172.5 nM)`, `AUC=924 ng·h/mL`, `t1/2=34.1 h`, `Vss/F=977 L` (`Cmax,ss≈446.9 nM`). **60 mg PO:** `Cmax=129 ng/mL (308.2 nM)`, `AUC=1,730 ng·h/mL`, `t1/2=35.1 h`, `Vss/F=1,320 L`.
- **Human PET KOR Occupancy (`PMID:26628406`):** `r_max=93%`, total plasma **`IC50=0.58–0.65 ng/mL (1.39–1.55 nM)`** (`0.83 ng/mL=1.98 nM` if `r_max=100%`). Ratio `Ki/IC50,total ≈ 0.30–0.68`, implying high `f_u×Kp,uu`, active brain uptake, or slow dissociation.

**Free-Concentration Sensitivity at `10 mg QD` SS (`f_u,p` unpublished):**

| `f_u,p` | `Cmax,u` SD (nM) | `Cmax,u` SS (nM) | `Cavg,u` SS (nM) | `Cmax,u,SS / KOR` (0.95 nM) | `Cmax,u,SS / MOR` (22.7 nM) | `Cmax,u,SS / ROCK2` (100 nM) | KOR Occ (`Cavg,u,SS`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.01` | 0.66 | 1.88 | 0.35 | 2.0× | 0.08× | **0.019×** | 27–37% |
| `0.02` | 1.32 | 3.76 | 0.69 | 4.0× | 0.17× | **0.038×** | 42–54% |
| `0.05` | 3.30 | 9.40 | 1.73 | 9.9× | 0.41× | **0.094×** | 65–74% |
| `0.10` | 6.59 | 18.80 | 3.46 | **19.8×** | **0.83×** | **0.188×** | **79–85%** |

*At `25 mg QD`, `Cmax,u,SS/MOR Ki` hits `0.98–1.97×` (`f_u=0.05–0.10`), explaining clinical fentanyl-miosis MOR blockade at `25–60 mg` (`PMID:25637376`). Even at `f_u=0.10`, a `100 nM` ROCK2 hit is **5.3× under-exposed at peak and 29× at average**.*

## 5. Safety, Structural Alerts & Clinical Liability Matrix

- **Alerts/Interference:** `0` ChEMBL structural alerts/warnings (no PAINS/Michael acceptors). Benzylic tertiary amine + diaryl ether risks CYP N-debenzylation (`M3` tracked to Day 39 in `NCT05197062`). PubChem flags *"Potential endocrine disrupting compound"* (ACTH/cortisol rise in humans, `PMID:28857070`). High `aLogP=5.67` risks **colloidal aggregation** ≥1–10 µM.
- **VENTURA Ph3 Outcomes (`17` CT.gov studies):** `NCT05550532` (n=505): MADRS `-0.5`, `p=0.670`; other AEs `18.0%` vs `8.1%` (`RR=2.23×`), **pruritus `11.5%` vs `4.0%` (`RR=2.85×`)**, diarrhoea `7.8%` vs `4.0%`. `NCT05455684` (n=513): MADRS `-0.9`, `p=0.467`; SAEs `3/253 (1.2%)` vs `1/258 (0.4%)` (`acute pancreatitis`, `suicidal behaviour`, `asthma`); **pruritus `12.3%` vs `2.3%` (`RR=5.27×`)**. `NCT05518149` (OL, n=870, terminated `06Mar2025`): **`1` death (completed suicide)**, **`29/870 (3.3%)` SAEs** (`acute cholecystitis`, `bile duct stone`, `acute pancreatitis` [FU], `intentional overdose` ×2, `suicidal ideation` ×2, `depression` ×3, `pneumonia` ×2, `sepsis`); pruritus `8.3%`, headache `7.0%`. `NCT06514742`/`NCT06635135`: terminated (insufficient efficacy). `NCT03559192` (`PMID:38649428`): pruritus `5.9%` vs `0%`.

| Domain | Key Evidence | Risk | Required Gate |
| :--- | :--- | :---: | :--- |
| **FTO / Patents** | `US7709522B2`/`EP2252581B1` active → **2029-01-13**; tablet/form/MDD → **2041–43** | **BLOCKING** | License Eli Lilly/Janssen or defer post-2029 + design-around |
| **hERG / QTc** | No public hERG `IC50`; CAD (`aLogP=5.67`, `pKa~8.45`, `Vss/F=1,160 L`); **`NCT05387759` TQT unposted** | **HIGH** | Patch-clamp hERG + TQT CSR (`IC50/Cmax,u ≥30×`) |
| **Gastric Toxicity** | **FDA-mandated gastrin/pepsinogen monitoring** (`PMC9949770`); **`NCT04185051` parietal-cell biopsy (`25 mg QD ×28d`) unposted** | **HIGH** | Obtain `NCT04185051` CSR + 28d gastric histopath |
| **AMES / DILI** | No public Ames/micronucleus/BSEP; Ph3 hepatobiliary/pancreatic SAEs (`cholecystitis`, `bile duct stone`, `pancreatitis` ×2) | **MOD–HIGH** | Ames (±S9), micronucleus, BSEP/hepatocytes, CYP TDI, `M3` ID |
| **KOR / MOR / Endo** | KOR `Ki=0.6–0.95 nM`; MOR `16–23 nM`; cortisol/ACTH rise; pruritus 8–12% | **CRITICAL** | Unviable unless ROCK2 `Ki <0.3 nM` |
| **ROCK2 Pose / Assay** | 0 wet-lab hits; misses hinge `M172`/`E170`; aggregation risk | **HIGH** | Biochemical ROCK2/ROCK1 (`+0.01%` Triton) + kinome |
| **Overall** | **Active CoM (`2029`) + tablet (`2043`) + unvalidated target + unresolved safety** | **`PATENT_BLOCK`** | **Halt; do not advance without IP + ROCK2 + CSRs** |

**Refs:** `PMID:21958337`, `24071566`, `24619932`, `25637376` (`PMC4368892`), `26628406` (`PMC4727157`), `28237793`, `28857070`, `31240842`, `32231295` (`PMC9949770`), `32386980`, `33125454`, `33373369`, `36179400`, `38649428`, `39019223`.