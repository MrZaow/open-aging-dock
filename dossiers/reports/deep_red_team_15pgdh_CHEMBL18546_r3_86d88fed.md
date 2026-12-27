<!-- task_key=deep_red_team:15pgdh_CHEMBL18546:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL18546` (`CHEMBL18546`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`/`HPGD`, `CHEMBL1293255`, `UniProt:P15428`)  
**Candidate:** `CHEMBL18546` | PubChem `CID:13163170` | `DZOOMZBMCVCDDF-UHFFFAOYSA-N` | `C16H12N2O2` (MW `264.28`) | CAS: none listed  
**Verdict:** **`DOWNGRADE_RISK`** *(replaces Round-2 `PROMISING_NOVEL`)*

> **Executive Summary:** `CHEMBL18546` is **not** an unprofiled catalog novelty — it is **des-methyl, des-4-hydroxy linomide (roquinimex)** (`PMID:12643940`, `CHEMBL1136663`). Strong docking/MD (`-9.872 kcal/mol`, `RMSD 1.261 Å`, `-35.55 kcal/mol`) is outweighed by: (1) omitted **HUVEC `IC50 = 22.26 µM`** (`>4.5×` over PC-3 `>100 µM`); (2) **3 tautomer-masked `>=0.70` ChEMBL analogs**; (3) severe **Q3C class toxicity** (roquinimex Phase III MI/pericarditis/death, laquinimod CHMP refusal/AhR, tasquinimod HDAC4 `Kd 10 nM`); (4) **`Fsp3=0.000` + masked aniline**; (5) **zero 15-PGDH/hERG/Ames/DILI/PK data**; and (6) **zero CoM novelty + 12 PubChem-linked patents** (incl. `US-12479822-B2`, unverified claims).

---

## 1. Identity, Tautomerism & Prior-Art Correction

| Property | ChEMBL (Lactim Tautomer) | PubChem (Lactam, Predominant) | Red-Team Note |
| :--- | :--- | :--- | :--- |
| **SMILES** | `O=C(Nc1ccccc1)c1cc2ccccc2nc1O` | `C1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O` | `2-oxo-N-phenyl-1H-quinoline-3-carboxamide`; same `InChIKey`/`CID:13163170`. |
| **Physchem** | `ALogP 3.19`, `PSA 62.22 Å²`, HBD `2`, HBA `3`, `QED 0.75` | `XLogP 2.4`, `TPSA 58.2 Å²`, HBD `2`, HBA `2`, RotB `2` | Intramolecular H-bond (NH···O=C2) locks planar pseudo-tricycle. |
| **Flatness / Alerts** | **`Fsp3 = 0.000`** (`0/16` sp³ C), `3` Ar rings, PAINS `0` | `Complexity 424`, NP-likeness `-1.33`, Ro5 `0` | Solubility, π-stacking, CYP1A/AhR & intercalation risk; masked aniline. |
| **Source / Cells** | `CHEMBL1136663`: **HUVEC `IC50 = 22.26 µM`** (`CHEMBL691555`), PC-3 `>100 µM` (`CHEMBL764512`) | `PMID:12643940` (*Bioorg Med Chem Lett* 2003, DOI `10.1016/s0960-894x(03)00047-7`), CAM `>100 µg/embryo` (`AID 52145`) | Prior review omitted **`22.26 µM` endothelial antiproliferation** (`AID 84809`). |

*Pocket Audit (`UniProt:P15428`):* Human crystal/cryo-EM structures (`PDB:2GDZ`, 1.65 Å NAD⁺; `8CVN`, `8CWL`, `9PFL`, `9PFM`, `12YV`) annotate `GLN148`/`SER138` (substrate), `TYR151` (proton acceptor), and `186–188` (NAD⁺). Docked residues (`ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`) overlap the substrate/NAD⁺ interface (`GLN148_A`, `NAD302_A`) like `SW033291` (`PMID:34641449`), creating **pan-SDR selectivity risk** (`17β-HSD1/2`, `11β-HSD1/2`, `CBR1`). **Zero** experimental `15-PGDH` (`CHEMBL1293255`, `26,086` records) IC50/Ki data exist for `CHEMBL18546` or its close analogs.

---

## 2. Patent / FTO & Competitor Landscape

- **CoM Novelty:** **None** — exact compound disclosed in 2003 (`PMID:12643940`); only method-of-use (`15-PGDH`/aging) or novel derivatives remain patentable.
- **12 Unique PubChem-Linked Patents (`CID:13163170`, 13 entries incl. duplicate `WO2015050379A1`):**
  - *US:* **`US-12479822-B2`**, **`US-20230159493-A1`**
  - *PCT/EP/Regional:* `WO-2015175424-A1`, `WO-2015050379-A1`, `EP-3143399-A1`, `WO-2003106425-A2`, **`EP-1517896-A2`** *(EuropePMC `SRC:PAT`: 2005 TNF-modulating diazaheterocycles, not 15-PGDH)*, `AU-2011274502-A1`, `CA-2804989-A1`, `EA-201492029-A1`, `NZ-518296-A`, `TW-201350467-A`.
  - *FTO Verification Gap:* Google Patents (`HTTP 503`) and Justia/FreePatentsOnline (`HTTP 403`) blocked automated retrieval; EuropePMC `SRC:PAT` had `0` hits for `US-12479822-B2`, `US-20230159493-A1`, `WO-2015175424-A1`, `WO-2015050379-A1`, and `EP-3143399-A1`. **No active 15-PGDH claim is confirmed** (hence `DOWNGRADE_RISK`, not `PATENT_BLOCK`), but **manual counsel claim review is mandatory.**
- **Key `15-PGDH` Patent Benchmarks (Distinct Chemotypes):**
  - `US-9790233-B2` (`CHEMBL5726509`, 2017) & `US-9789116-B2` (`CHEMBL5726493`): thieno[2,3-b]pyridines (`SW033291`/`CHEMBL4061483`, `IC50 1.23 nM`, `Ki 0.1 nM`, `PMID:28398755`, MW `412.61`, `ALogP 6.18`, QED `0.38`).
  - `US-11345702-B1` (`CHEMBL5729136`, 2022): imidazo[4,5-c]pyridines (`IC50 0.5–0.6 nM`; `CHEMBL5901364` `57.4 nM`).
  - `CHEMBL5214995` (`PMID:36322935`, 2022): quinoxaline-6-carboxamides (`CHEMBL1488523` `IC50 17.0 nM`).
  - `CHEMBL6115043` (`PMID:40104792`, 2025, DOI `10.1021/acsmedchemlett.5c00010`): 5,6-/6,6-fused bicyclics (`CHEMBL6170291` `IC50 0.05–0.22 nM`).
  - Clinical **`MF-300`** (Epirium Bio): Phase 1 completed Oct 2025 (`NCT07613684`); Phase 2b sarcopenia `75`/`200 mg` QD × 24 wk (`NCT07921420`, est. Jan 2027; `PMID:43176735`).

---

## 3. ChEMBL Analog Selectivity (`>=0.70` Tautomer-Corrected) & Assay Risks

Querying the **lactim** SMILES returns **`0` analogs `>=0.70`**. Querying the **2-oxo lactam** tautomer (`O=c1[nH]c2ccccc2cc1C(=O)Nc1ccccc1`) finds **`3` analogs `>=0.70`** (`1,183` Q3C substructures vs `161` lactim):

| ID | Relation (Tanimoto) | Experimental Activity | Ref (`Doc` / `PMID`) | Liability Flag |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL4855645`** | `3'-Cl` (`0.756`, lactam) | MAO-A `2.65%`, MAO-B `8.9%` inh | `CHEMBL4808210` (`PMID:34269579`) | Unprofiled beyond MAO. |
| **`CHEMBL4875412`** | `3',4'-diMe` (`0.714`, lactam) | MAO-A `1.32%`, MAO-B `8.1%` inh | `CHEMBL4808210` (`PMID:34269579`) | Unprofiled beyond MAO. |
| **`CHEMBL4861522`** | `3',4'-diCl` (`0.714`, lactam) | Phosphate solubility `>10 µM` only | `CHEMBL4808210` (`PMID:34269579`) | Zero target panel. |
| **`CHEMBL454487`** | Indole-2-carb (`0.658`, lactam) | **MAO-A `Ki 130 nM`; MAO-B `Ki 230 nM`** | `CHEMBL1142552` (`PMID:18951803`) | Bicyclic amide MAO hit. |
| **`CHEMBL2208239`** | N-benzyl (`0.643`, lactam) | **PI3Kα/H1047R** modulation; HCT-116 `330–420 µM` | `CHEMBL2203278` (`PMID:23121722`) | 4-OH `CHEMBL17368` GI50 `2.5 µM`. |
| **`CHEMBL3120737`** | N-(2-aminoethyl) (`0.605`) | `APC^Min/+` polyp study (`150 ppm` diet) | `CHEMBL3120151` (`PMID:24507628`) | GI neoplasia intersection. |
| **`CHEMBL3827999`** | Anthracene (`0.590`, lactim) | BoNT/E `IC50 2.4 µM` | `CHEMBL3826967` | Planar promiscuity. |
| **`CHEMBL1271837`** | Pyridone-3-carb (`0.565`, lactim) | **VEGFR2 `IC50 32.7 nM`**; HUVEC `14.5 nM` | `CHEMBL1269001` (`PMID:20943391`) | Kinase hinge-mimic alert. |
| **`CHEMBL11672`** | **Roquinimex** (parent SAR) | HUVEC `13.95 µM`; **Luciferase `25.1 µM`**; PR `29.0 µM` | `CHEMBL1136663` (`PMID:12643940`); `CHEMBL1201862` | **Luciferase interference**. |
| **`CHEMBL2107784`** | **Tasquinimod** (3rd-gen Q3C) | **HDAC4 `Kd 10 nM`** (`pChEMBL 8.00`); S100A9 | `CHEMBL4765362`; `PMID:37559436` | Epigenetic/myeloid off-target. |
| **`CHEMBL66092`** | **Laquinimod** (2nd-gen Q3C) | **AhR agonist**; coagulation shifts | `PMID:30808363`; `PMID:41303589` | CYP1A1/1A2, teratogenicity. |

*Metabolic / Assay Alerts:* Unsubstituted **anilide (`-CONH-Ph`)** risks hydrolysis to **aniline** (Ames/methemoglobinemia/hepatotoxicity; clinical Q3Cs all N-alkylate this N). **`Fsp3=0.000`** drives aggregation/fluorescence-quenching risk — mandate orthogonal **LC-MS `PGE2`** or UV-NADH assays (`±0.01% Triton X-100`), never luciferase-coupled screens.

---

## 4. Q3C Class PK, Free-Concentration (`Cmax,u`) Math & Target Safety

| Agent (Status) | Dose / Verified Human PK | Clinical Safety / Failure | Quantitative Exposure Context |
| :--- | :--- | :--- | :--- |
| **Roquinimex** (`CHEMBL11672`, Ph3 halted) | `1–7.5 mg/d` PO; `F≈100%`, `CL=4.9 mL/h/kg`, `Vd=0.22 L/kg`, `t1/2=27–32 h`, EHC (`PMID:10760843`, `11100907`) | **MI, pericarditis, pleural effusion, possible PE, pancreatitis, death**; stop rebound `P=0.01` (`PMID:10802775`, `10773855`) | Derived `Cav,ss` (70 kg, `MW 308.34`): **`0.39 µM`** (`1 mg`), **`0.99 µM`** (`2.5 mg`), **`2.96 µM`** (`7.5 mg`); 5 mg IV `C0≈1.05 µM`. *Exact `f_u` not in retrieved abstracts.* |
| **Laquinimod** (`CHEMBL66092`, CHMP refused) | `0.6 mg/d` PO (`n=1,988`, `PMID:28243182`) | **CHMP refused MAA** on animal risk/benefit (`PMID:27042003`); liver enzyme/fibrinogen shifts, appendicitis, AhR | Meta-analysis `n=3,665` (`PMID:39917858`) warrants monitoring; low dose relies on nM potency. |
| **Tasquinimod** (`CHEMBL2107784`, Ph3 no OS) | `1 mg/d` PO mCRPC (`PMID:37559436`) | Improved rPFS **without OS gain** (`PMID:26834836`) | Confirms potent HDAC4 (`10 nM`) / S100A9 activity at mg/d exposure. |
| **`CHEMBL18546`** | **No PK/PPB/`t1/2`/`hERG` data.** Neutral (no 4-OH enol → likely higher `Vd`/tissue distribution). | HUVEC `IC50 22.26 µM`; masked aniline. | See `Cmax,u` gate below. |

**Explicit `Cmax,u` Gating Math:** For **90% target inhibition** (`f_occ = Cmax,u / (Cmax,u + IC50) = 0.90`), **`Cmax,u = 9 × IC50`**.
- Hypothetical docking-hit `IC50 = 1–10 µM` → `Cmax,u = 9–90 µM` → **HUVEC SI = `22.26 / (9–90) = 0.25–2.5×` (FAIL)**.
- Holding **`>=30×` margin vs HUVEC (`22.26 µM`)** caps `Cmax,u <= 0.74 µM` → demands **`IC50 <= 82 nM`** for 90% coverage (`<=742 nM` gives only 50%).
- Redfern **hERG (`IC50 / Cmax,u >= 30×`)**: at `Cmax,u = 0.74 µM`, requires **`hERG IC50 >= 22.2 µM`** (at `10 nM` potency, `Cmax,u = 90 nM` → `hERG >= 2.7 µM`).

**Aging vs Tumor-Suppressor Risk:** Preclinical efficacy spans sarcopenia (`PMID:33303683`), NMJs (`PMID:37820010`), heart fibrosis (`PMID:36475698`), BBB/AD (`PMID:40397680`), OA cartilage (`PMID:41308124`), and GLP-1 muscle sparing (`PMID:42228536`). However, **`HPGD` suppresses tumorigenesis** in colon (`PMID:19470469`, `30931980`), cholangiocarcinoma (`PMID:37140231`), and ESCC (`PMID:41039452`). **Pulse/intermittent or local dosing** is strongly favored over chronic systemic blockade.

---

## 5. Structured FTO & Liability Table

| Domain | Risk | Evidence / Gap | Mandatory De-Risking Gate |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | **MED-HIGH** | `0` CoM novelty; 12 linked patents incl. **`US-12479822-B2`**, `US-20230159493-A1`, `WO-2015175424-A1`, `WO-2015050379-A1`, `EP-3143399-A1` (unverified). | Counsel claim chart on `US-12479822-B2` family + `MF-300` FTO. |
| **15-PGDH Potency** | **HIGH (Gap)** | Zero IC50/Ki; competitors at `0.05–17 nM`. | Orthogonal LC-MS `PGE2` + UV-NADH IC50 (`±Triton X-100`); **Go: `<=100 nM`**. |
| **Cardio / QT / hERG** | **HIGH (Class)** | Roquinimex MI/pericarditis/PE (`PMID:10802775`); zero hERG/QT. | Patch-clamp `hERG` (`>30× Cmax,u`), Nav1.5/Cav1.2, troponin/pericardium. |
| **AMES / DILI** | **HIGH (Alert)** | Masked aniline, `Fsp3=0`, laquinimod LFT shifts (`PMID:28243182`). | Ames `±S9`, aniline metID, MNT, BSEP/GSH trapping, CYP1A2/2D6/3A4. |
| **Selectivity** | **HIGH (Class)** | HUVEC `22.26 µM`; analog HDAC4/VEGFR2/MAO/PI3Kα/AhR/luciferase hits. | SDR (`17β/11β-HSD`, `CBR1`), AhR/CYP1A1, HDAC4, S100A9, VEGFR2, PI3Kα, MAO, Safety44. |
| **On-Target Cancer** | **MED-HIGH** | `HPGD` tumor suppressor (`PMID:19470469`, `37140231`, `41039452`). | Pulse/local regimen; GI polyp & `PGE2`/`PGEM` monitoring. |

**Decision:** **HOLD / `DOWNGRADE_RISK`.** Gate any follow-up on `15-PGDH IC50 <= 100 nM`, `US-12479822-B2` claim clearance, and `SDR`/`AhR`/`HDAC4`/`S100A9` counter-screens; MedChem must raise **`Fsp3 > 0.25`** and **remove the unsubstituted aniline/Q3C motif**, or prioritize non-Q3C scaffolds.