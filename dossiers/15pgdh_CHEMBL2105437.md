# Primary Scientific Audit — Setoperone (`CHEMBL2105437`) vs 15-PGDH (`CHEMBL1293255`)

## Executive Verdict: `REJECTED_CLINICAL_SAFETY`
- **Target:** Human 15-hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`, gene `HPGD`, UniProt `P15428`, 266 aa, `CHEMBL1293255`).
- **Candidate:** **Setoperone** (`CHEMBL2105437`; Janssen `R 52245` / `R 52,245`; PubChem `CID:68604`; CAS `86487-64-1`; KEGG `D02686`; ChEBI `229894`; FDA UNII `BQ67CS3Q3E`; EPA `DTXSID9057848`; `InChIKey:RBGAHDDQSRBDOG-UHFFFAOYSA-N`).
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** — unsuitable as either a `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` translational repurposing agent for aging/sarcopenia/tissue regeneration.
- **Core Rationale:** Setoperone is a **discontinued, never-approved (max Phase 2; openFDA HTTP 404)** Janssen butyrophenone-class 5-HT2A/D2 antagonist prototype later relegated to `[18F]setoperone` PET neuroimaging. It displays **single-digit nM CNS GPCR blockade** (`5-HT2A Kd 0.7 nM`, `Ki 2.3 nM`; `alpha1 Ki 12 nM`; `D2 Ki 24 nM`), induces **prolactin elevation in healthy humans at 5 mg oral** (`PMID:2879803`) and **haloperidol-like acute dystonia/EPS in nonhuman primates** (`PMID:2516634`), is a **potent sub-uM CYP2D6 inhibitor** (`0.275-0.522 uM`), and hits **hERG (`9.52-12.10 uM`)** and **HEK293 cytotoxicity (`5.24-6.03 uM`)** in Tox21/NCGC assays. Moreover, **no experimental 15-PGDH activity exists** (0 hits in PubMed/EuropePMC and 539 PubChem BioAssays), and docking likely overestimates binding because setoperone lacks H-bond donors (`HBD = 0`) and misses catalytic `SER138`/`TYR151` and lid-hinge `TYR217`.

> **Data Availability Note:** Live ChEMBL REST endpoints timed out during audit execution; ChEMBL-originating binding records were verified via PubChem BioAssay mirrors (`AID:1855085-1855087`), alongside direct PubMed E-utilities, EuropePMC, PubChem PUG-View/BioAssay/SIDs, KEGG, openFDA, UniProt, and RCSB PDB (`2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`) queries.

---

## 1. Chemical Identity, Properties & Structural/Docking Assessment

| Parameter | Setoperone (`CID:68604`) | SW033291 (`CID:3337839`, Ref. 15-PGDHi) | Risperidone (`CID:5073`, Janssen Analog) |
| :--- | :--- | :--- | :--- |
| Formula / MW (g/mol) | `C21H24FN3O2S` / `401.50` | `C21H20N2OS3` / `412.6` | `C23H27FN4O2` / `410.5` |
| XLogP / TPSA (A^2) | `2.8` / `78.3` | `5.7` / `132.0` | `2.7` / `61.9` |
| HBD / HBA / RotB | `0` / `6` / `5` | `1` / `6` / `6` | `0` / `6` / `4` |
| Heavy Atoms / QED | `28` / `0.5696` | — | — |
| Chem. Class | 4-(4-fluorobenzoyl)piperidine thiazolopyrimidinone (`DG01940`) | Thieno[2,3-b]pyridine sulfoxide | Benzisoxazolylpiperidine pyridopyrimidinone |
| Clinical Status | Phase 2 discontinued; `[18F]` PET tracer | Preclinical probe (`Ki = 0.1 nM`) | Approved antipsychotic (FDA Boxed Warning) |

**SMILES (verified):** `CC1=C(C(=O)N2CCSC2=N1)CCN3CCC(CC3)C(=O)C4=CC=C(C=C4)F` (ExactMass `401.1573`, charge `0` neutral input; note the basic piperidine tertiary amine is protonated at physiological pH 7.4).

### Docking Pose vs Cryo-EM 15-PGDH Structures (`8CVN`, `8CWL`)
- **Docking metrics:** Consensus **`-10.099 kcal/mol`** (`conf1 -10.395`, `conf2 -9.804`); `max_tanimoto = 0.1852`; `16` contacts, `5` polar.
- **Docked residues (10):** `LEU139_A, ALA140_A, MET143_A, GLN148_A, GLY184_A, PHE185_A, ILE190_A, LEU191_A, ILE194_A, NAD302_A` (all protein positions verified in UniProt `P15428`).
- **Comparison with active-site contacts (`<4.5 A`, Chain A):**
  - **`PDB:8CVN`** (`2.4 A`, cryo-EM, `NAI` + `SW209415`/`SWL`, `PMID:36774348`): 18 residues (`ASN95, SER138, LEU139, ALA140, MET143, PRO144, VAL145, GLN148, TYR151, GLY184, PHE185, ILE190, LEU191, SER193, ILE210, MET213, TYR217, THR246`; `NAI` min dist `3.60 A`). **8/9** docked protein residues overlap.
  - **`PDB:8CWL`** (`2.9 A`, cryo-EM, `SW222746`/`RLD`): 19 residues (adds `ILE194, THR247, SER248`). **9/9** docked protein residues overlap.
- **Critical Structural Skepticism:** Although the pose occupies the canonical substrate/inhibitor channel adjacent to `NAD+`, potent 15-PGDH inhibitors (`SW033291`, `Ki = 0.1 nM`, `PMID:28398755`; `(+)-SW209415`, `PMID:29472361`) rely on **H-bond donor/polar anchoring at `SER138`, `TYR151`, and `GLN148`** (`PMID:34641449`) and trap an **induced-fit closed lid via BOTH hinge residues `PHE185` and `TYR217`** (`PMID:36774348`). Setoperone has **`HBD = 0`**, **misses `SER138`, `TYR151`, `TYR217`, `ILE210`, `MET213`, and `THR246`**, and introduces a basic piperidinium cation into a largely hydrophobic/neutral groove. Thus, `-10.099 kcal/mol` likely reflects classic hydrophobic/aromatic scoring-function bias rather than bona fide sub-nM/nM inhibition.

---

## 2. Literature & Database Novelty Audit (15-PGDH / HPGD)

- **Direct novelty (`setoperone` + `15-PGDH/HPGD`):** **Zero published evidence.** PubMed returned 3 incidental matches (zero direct studies), and EuropePMC returned 6 non-specific matches (reviews/abstracts such as `PMID:33370241`, `PMID:17514356`). Analog searches (`risperidone`, `paliperidone`, `ketanserin`, `ritanserin`, `haloperidol` + `15-PGDH/HPGD`) returned **0** PubMed hits showing direct enzymatic inhibition.
- **PubChem BioAssay cross-check:** Across all **539** PubChem BioAssays recorded for `CID:68604` (**45 active**), **0** target 15-PGDH/HPGD. Direct concise queries confirmed `CID:68604` has **no test record** in major `P15428` assays (`AID:894` [148,480 CIDs], `AID:2407`, `AID:2427`, `AID:2429`, `AID:504606`, `AID:504638`, `AID:1063371`, `AID:1345220`, `AID:1482373`, `AID:1918507`).
- **Context of Target Biology:** 15-PGDH inhibition elevates PGE2 and regenerates aged muscle (`PMID:33303683`), neuromuscular junctions (`PMID:37820010`), bone marrow/liver/colon (`PMID:26068857`, `PMID:29472361`), BBB in AD/TBI (`PMID:40397680`), cartilage/OA (`PMID:41308124`), and GLP-1RA muscle loss (`PMID:42228536`). However, chronic systemic PGE2 elevation also carries a **oncologic caveat**: `HPGD` knockout/PGE2 activates YAP1 and promotes colon carcinogenesis in DSS/Sav1 mouse models (`PMID:27864128`) — making clean selectivity and cautious intermittent/targeted pharmacology paramount. Setoperone fails that bar completely.

---

## 3. Pharmacology, Human PK & Free-Concentration Math

### Primary CNS Pharmacology & Off-Target Screening (Verified)
| Target / Assay | Source ID | Metric / Potency | Assay Context |
| :--- | :--- | :--- | :--- |
| **5-HT2A** (rat frontal cortex) | `PMID:3255742` | `Kd = 0.7 nM` | `[18F]setoperone` binding |
| **5-HT2A** (rat frontal cortex) | `AID:1855085` (ChEMBL) | `Ki = 2.3 nM` | `[3H]-spiperone` displacement |
| **HTR2A** (cell-based qHTS) | `AID:1963586` (Tox21) | `Potency = 4.1 nM` | Antagonist qHTS |
| **alpha1-Adrenergic** (rat forebrain) | `AID:1855087` (ChEMBL) | `Ki = 12 nM` | `[3H]-WB4101` displacement |
| **D2** (rat striatum) | `AID:1855086` (ChEMBL) | `Ki = 24 nM` | `[3H]-haloperidol` displacement |
| **DRD2** (cell-based qHTS) | `AID:1963595` / `2061105` | `Potency = 66.8 / 101.9 nM` | Antagonist qHTS / summary |
| **CYP2D6** (luciferase / P450-Glo) | `AID:1645840`, `1671196`, `2284394` | **`0.275, 0.490, 0.522 uM`** | Active strong inhibition |
| **HEK293 Viability** (RealTime-Glo MT) | `AID:1224886`, `2283877`, `2283882` | **`5.24-6.03 uM`** (24-40 h) | Cytotoxicity (`6.26-9.52 uM` 8-16 h) |
| **hERG (`KCNH2`)** (cell-based fluor.) | `AID:1671200` / `2284432` | **`9.52 uM` / `AC50 12.10 uM`** | Confirmatory / Tox21 U2OS |
| **AChE** (colorimetric / fluor.) | `AID:1347398`, `2283944`, `1347395` | `9.77, 12.67, 13.80 uM` | Cell-based antagonism (`29.9 uM` cell-free) |
| **ERR** / **ER-alpha** (luciferase) | `AID:2283857` / `2283855` | `AC50 = 12.48 / 14.68 uM` | Tox21 nuclear receptor antagonism |
| **Nrf2/ARE** (HepG2 beta-lactamase) | `AID:2283545` | `AC50 = 17.70 uM` | Oxidative-stress reporter activation |
| **CYP1A2** (P450-Glo) | `AID:2284393` (`1671199`) | `AC50 = 32.83 uM` (`27.5 uM` inc.) | Weak inhibition; 2C9/2C19/3A4 inact./inc. |

### Human Oral PK & Metabolism Assessment
- **Clinical oral doses studied:** `5 mg t.i.d.` (`15 mg/day`) in 40 chronic schizophrenic patients (34 completed, 1 month; `PMID:3923519`); `5 mg` and `40 mg` single oral doses in 8 healthy male volunteers (`PMID:2879803`).
- **Missing published PK parameters:** Quantitative human oral **`%F`, `Cmax`, `AUC`, `t1/2`, and exact `fu`** are **not publicly reported** in PubMed, EuropePMC, KEGG, or openFDA (typical for a 1980s discontinued candidate).
- **Verified human tracer/metabolism data (`[18F]setoperone`, i.v.):**
  - Rapid systemic metabolism to hydrophilic metabolites: intact `[18F]setoperone` in deproteinated plasma falls to **82%, 74%, 53%, 45%, 30%, and 22% at 5, 10, 20, 30, 60, and 110 min** post-injection (`PMID:2182776`, n=10; qualitative **significant plasma protein binding** confirmed).
  - Major metabolite = **reduced setoperone** (ketone-to-alcohol reduction of the 4-fluorobenzoyl carbonyl): hydrophilic, minimal initial BBB entry, blood-CSF barrier entry into choroid plexus, **no 5-HT2 binding** (`PMID:1573409`).
  - **High CNS/BBB penetration** of parent drug: frontal cortex/cerebellum ratio `2.53 +/- 0.12` and striatum/cerebellum `2.38 +/- 0.11` at 1-2 h (`PMID:2182776`). In rats, brain levels dropped `<1 ng/g` after `>1 day` washout (`PMID:3010361`).
- **Structural-analog PK benchmark — Risperidone (`openFDA` label, `12.3 PK`):** Janssen's direct marketed successor shows **`%F = 70%`**, `Tmax ~ 1 h`, `Vd = 1-2 L/kg`, **PPB `~90%` (`fu = 0.10`)**, hepatic CYP2D6 hydroxylation (`t1/2 = 3 h` EM / `20 h` PM; active 9-OH metabolite `~20 h`), renal excretion `70%` / fecal `14%`.

### Explicit Free-Concentration Math (`MW = 401.50 g/mol`) — *Illustrative Analytical Bounds*
Because measured human oral `Cmax`/`%F`/`fu` are unpublished, we bound `Cmax,u` assuming single-dose instantaneous distribution (`Cmax,tot = Dose * F / Vd`) across risperidone-like (`F = 0.70, Vd = 70-210 L, fu = 0.05-0.10`) and extreme (`F = 1.00, Vd = 70 L, fu = 0.10`) scenarios:

| Oral Dose | Scenario (`F`, `Vd`, `fu`) | Est. `Cmax,tot` | Est. `Cmax,u` | `5-HT2A Ki / Cmax,u` | `D2 Ki / Cmax,u` | `CYP2D6 / Cmax,u` | `hERG / Cmax,u` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `5 mg` | `F=0.70, Vd=210 L, fu=0.05` | `41.5 nM` (`16.7 ng/mL`) | **`2.1 nM`** | `1.1x` (saturated) | `11.5x` | `132x` | `4,577x` |
| `5 mg` | `F=0.70, Vd=70 L, fu=0.10` | `124.5 nM` (`50.0 ng/mL`) | **`12.5 nM`** | `0.18x` (saturated) | `1.9x` | `22x` | `765x` |
| `15 mg` | `F=0.70, Vd=210 L, fu=0.05` | `124.5 nM` (`50.0 ng/mL`) | **`6.2 nM`** | `0.37x` (saturated) | `3.9x` | `44x` | `1,528x` |
| `40 mg` | `F=0.70, Vd=210 L, fu=0.10` | `332.1 nM` (`133.3 ng/mL`) | **`33.2 nM`** | `0.07x` (saturated) | `0.72x` | `8.3x` | `287x` |
| `40 mg` | `F=1.00, Vd=70 L, fu=0.10` (abs. cap) | `1,423 nM` (`571 ng/mL`) | **`142.3 nM`** | `0.02x` (saturated) | `0.17x` | **`1.9x`** | `67x` |

**Translational Implication (Inverted Therapeutic Window):** At **any** realistic systemic oral dose (`5-40 mg`), `Cmax,u` (`~2-33 nM`, upper cap `~142 nM`) **already saturates 5-HT2A (`0.7-2.3 nM`), alpha1 (`12 nM`), and D2 (`24 nM`)** receptors — driving endocrine/motor/autonomic toxicity (confirmed by prolactin elevation at `5 mg` in humans, `PMID:2879803`). Reaching hypothetical low-uM `15-PGDH` exposure (`>=0.5-1 uM` free) would require toxic doses approaching **strong CYP2D6 inhibition (`0.28-0.52 uM`)**, **HEK293 cytotoxicity (`5.24 uM`)**, and **hERG blockade (`9.52 uM`)**.

---

## 4. Clinical Safety, Toxicity & Regulatory Profile

| Liability Domain | Finding & Quantitative Evidence | Risk Severity |
| :--- | :--- | :--- |
| **CNS / Motor (EPS & TD)** | Acute dystonia indistinguishable from haloperidol in Cebus monkeys (`0.01-0.25 mg/kg i.m.`, `PMID:2516634`); dyskinesias in squirrel monkeys (`PMID:2524857`); chronic striatal D2 upregulation to `150%` & supersensitivity persisting `>20 d` post-withdrawal (`PMID:3010361`, `PMID:3625598`). | **CRITICAL** |
| **Endocrine / HPA** | Significant **plasma prolactin elevation at `5 & 40 mg` oral in healthy men** (`PMID:2879803`); rat corticosterone/ACTH elevation (`PMID:2682728`). | **HIGH** |
| **Cardiovascular / hERG / QT** | Active **hERG antagonist** in `AID:1671200` (`9.52 uM`) & `AID:2284432` (`AC50 12.10 uM`); `alpha1 Ki = 12 nM` (`AID:1855087`, orthostatic hypotension). Note: QT risk rises sharply in CYP2D6-inhibited/escalated exposure. | **HIGH** |
| **Geriatric Mortality (Class)** | Marketed Janssen analog **risperidone** carries **FDA Boxed Warning** for *increased mortality in elderly patients with dementia-related psychosis* (`openFDA`). Unacceptable class risk in aged target population. | **CRITICAL** |
| **CYP / Polypharmacy DDI** | Strong **CYP2D6 inhibitor** (`0.275, 0.490, 0.522 uM`; `AID:1645840/1671196/2284394`); weak CYP1A2 (`32.8 uM`). High DDI risk in older adults. | **HIGH** |
| **Cytotoxicity & Endocrine NR** | HEK293 viability `AC50 = 5.24-6.03 uM` (24-40 h, `AID:2283877/2283882`); HCT116 active (`AID:1117342`); ER-alpha (`14.7 uM`), ERR (`12.5 uM`), Nrf2/ARE (`17.7 uM`). | **MODERATE-HIGH** |
| **DILI / Mutagenicity / Carc.** | **No human DILI or carcinogenicity studies published**; HepG2 Nrf2/ARE activation at `17.7 uM` flags mild cellular stress; target-level PGE2/YAP1 colon cancer concern (`PMID:27864128`). | **DATA GAP / MOD.** |

---

## 5. Commercial Access, IP & Regulatory Summary
- **CAS:** `86487-64-1` (verified via PubChem & KEGG `D02686`).
- **Clinical / Generic / OTC Status:** **NOT FDA-approved** (`openFDA` HTTP 404), **NOT OTC**, **NOT a generic drug**. `0` active trials on ClinicalTrials.gov. Never marketed clinically; early Janssen patents (`EP0070053A2`, `US4443451`, `US4529727`, `US4548938`; `1,236` total PubChem patent xrefs) are expired.
- **Research Reagent Availability:** Available strictly as a research chemical (`74` PubChem SIDs, `67` RegistryIDs; catalog synonyms include MedChemExpress `HY-119800` and `AKOS030530828`).
- **Recommendation:** Do **not** advance setoperone clinically or in vivo for aging/15-PGDH. Redirect effort to dedicated, non-CNS-active 15-PGDH scaffolds (e.g., `SW033291`/`SW209415` or quinoxaline amides, `PMID:36322935`) or verify whether any **non-CNS-penetrant** chemical matter exists via biochemical `P15428` screening before modeling.