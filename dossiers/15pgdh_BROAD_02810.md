# OpenAgingLab Tier 1 Primary Audit — MK-2295 (NGD-8243) vs. 15-PGDH

## 1. Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Task / Candidate** | `primary_audit:15pgdh_BROAD_02810` (`BROAD_02810`, BroadHub) |
| **Verified Identity** | **NGD-8243 / MK-2295 / MK-2295-005** (`CHEMBL214796`, PubChem `CID 11247522`, `CAS 573678-04-3`, `UNII K3S4K8ACHE`) |
| **Target** | 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (**15-PGDH** / `HPGD`, `CHEMBL1293255`, UniProt `P15428`) |
| **Docking Score** | Consensus **−10.104 kcal/mol** (`conf1`: −10.151; `conf2`: −10.058); nominal *Kd* ≈ **39.2 nM** (298 K) / **75.9 nM** (310 K) |
| **Primary Target** | **TRPV1 (VR1) antagonist**: human *IC50* = **0.8–1.1 nM**; rat low-pH *IC50* = **1.4 nM** (`CHEMBL4794`/`CHEMBL5102`) |
| **Clinical Status** | Discontinued **Phase 2** (`NCT00387140`, ended May 2007, no results posted); **unapproved**, **not OTC** |
| **Regimen Class / Verdict** | **`REJECTED_CLINICAL_SAFETY`** |

**Rationale:** MK-2295 (NGD-8243) is **strictly disqualified** for systemic repurposing against 15-PGDH. It is an unapproved, discontinued, brain-penetrant, **sub-nanomolar polymodal TRPV1 antagonist** (*IC50* = 0.8–1.1 nM) whose nominal 15-PGDH docking affinity (~39–76 nM, likely weaker in practice) is **~35× to >1,000× worse** than on-target TRPV1 blockade. Achieving free exposure for 15-PGDH engagement would enforce saturating TRPV1 inhibition (`Cmax,u/IC50_TRPV1` ≥ 36×–1,250×), carrying well-documented TRPV1-antagonist **hyperthermia and impaired noxious heat/burn-perception liabilities**. Compounded by **zero aqueous solubility at pH 7.4** (`F = 8.0%` in standard suspension), extreme lipophilicity (`XLogP = 5.8`, `ALogP = 6.47`), absent human PK/safety disclosures, and **on-target 15-PGDH colon-tumorigenesis concerns**, this molecule is unfit for either chronic daily or intermittent pulse anti-aging dosing.

---

## 2. Critical Identity Discrepancy (Pre-Fetched PubChem Collision)

> **Data Integrity Alert:** The pre-fetched name query `"MK-2295"` in PubChem resolved to an **unrelated molecule** via a synonym collision. All downstream analyses here use the **docked SMILES structure** (`CID 11247522`).

| Property | **Docked Structure (TRUE NGD-8243 / MK-2295-005)** | **Pre-Fetched Collision (WRONG Molecule)** |
| :--- | :--- | :--- |
| **PubChem CID** | **`11247522`** | `126961388` |
| **CAS / UNII** | **`573678-04-3`** / `K3S4K8ACHE` | `1855897-95-8` / `X7ZL2B4O1U` |
| **ChEMBL ID** | **`CHEMBL214796`** (synonyms: `MK-2295`, `MK-2295-005`, `Ngd-8243`) | Not present in ChEMBL |
| **Formula / MW** | `C21H12F6N4` / **434.34 g/mol** (Exact: 434.0966) | `C28H35FN6O5S` / 586.7 g/mol |
| **InChIKey** | `VTANGSDRFFLTSQ-UHFFFAOYSA-N` | `RYLIMKGOFDRDRX-STYNFMPRSA-N` |
| **Chemical Class** | `N-[4-(CF3)phenyl]-7-[3-(CF3)pyridin-2-yl]quinazolin-4-amine` | Fluorophenyl-pyrimidinyl-methylpiperazinyl nicotinic acid mesylate |
| **XLogP / TPSA / HBD** | **5.8** (`ALogP`: **6.47**) / **50.70 Å²** / **1** | — / 148 Å² / 2 |
| **HBA / RotB / ArRings** | **4** (ChEMBL; 10 w/ F) / **3** / **4** | 12 (w/ F) / 5 / — |
| **Fsp³ / QED / Ro5** | **0.095** (2 CF₃ / 21 C) / **0.3755** / **1 violation** (LogP > 5) | — |
| **ClinicalTrials Link** | `NCT00387140` (`MK-2295-005`, Merck/Neurogen) | Mis-linked in PubChem via `MK-2295` synonym |

*Note:* FDA GSRS API lookups returned HTTP 404 for both `K3S4K8ACHE` and `X7ZL2B4O1U`, and OpenFDA Drugs@FDA returned HTTP 404 for `"MK-2295"` and `"NGD-8243"`, confirming zero regulatory approval.

---

## 3. Literature Novelty, Structural Biology & SAR Context

### 3.1 Target Novelty (`15-PGDH` / `HPGD`, `P15428`)
- **EuropePMC / PubMed:** `0` hits for `TITLE_ABS:"MK-2295"` or `TITLE_ABS:"NGD-8243"`, `0` hits for `("573678-04-3" OR "VTANGSDRFFLTSQ")`, and **no primary evidence** linking MK-2295/NGD-8243 to direct 15-PGDH inhibition. The 14 full-text EuropePMC overlaps with `"prostaglandin"` stem exclusively from TRPV1 pain/inflammation reviews.
- **ChEMBL (`CHEMBL1293255`) & PubChem BioAssays (`CID 11247522`):** **0 / 71** ChEMBL bioactivities and **0 / 57** PubChem BioAssay rows target 15-PGDH. All **7 active** PubChem BioAssay records reflect TRPV1 potency (`AID 271331`, `271332`, `366773`, `476738`, `476740`) or rat oral `Cmax` (`AID 366799`, `366800`).
- **Conclusion:** Predicted 15-PGDH binding is **computationally novel**, though completely **unvalidated experimentally** (`md_verdict = null`).

### 3.2 Binding Pose, Catalytic Triad & Close-Analog SAR
- **Docked Contacts (12 contacts, 3 polar):** `LEU139_A`, `ALA140_A`, `MET143_A`, `SER138_A`, `GLN148_A`, `TYR151_A`, `GLY184_A`, `PHE185_A`, `THR246_A`, `NAD302_A`. UniProt `P15428` confirms **`TYR151`** as the SDR catalytic proton acceptor (`NAD+` site 151–155) and **`SER138`/`GLN148`** as substrate-binding residues, alongside `NAD+` cofactor (`NAD302`).
- **Rigid-Docking Caution:** Cryo-EM/X-ray structures (`PDB 2GDZ`, 1.65 Å; `8CVN`, 2.4 Å w/ `SWL`/`SW209415`; `8CWL`, 2.9 Å w/ `RLD`/`SW222746`; `9PFL`, 1.65 Å; `9PFM`, 1.88 Å) show potent 15-PGDH inhibitors exploit a **dynamic induced-fit closing loop** (`PMID:36774348`). Consensus static docking (−10.104 kcal/mol) carries ±1.5–2.5 kcal/mol error and uncomfortably low **lipophilic ligand efficiency**: **`LE = 0.326 kcal/mol/HA`**, **`LipE = 1.61`** (`XLogP`) / **`0.94`** (`ALogP`) (target ≥ 5), signaling nonspecific hydrophobic/π-stacking bias from four aromatic rings and two CF₃ substituents.
- **Related 15-PGDH Benchmark Inhibitors:**
  - **SW033291** (`CHEMBL4061483`): thieno[2,3-b]pyridine sulfoxide; *Ki* = **0.1 nM**, *IC50* = **2.2 nM** (`CHEMBL4049436`, `PMID:28398755`, `CHEMBL5214995`, `PMID:34641449`); rejuvenates aged muscle (`PMID:33303683`), cartilage (`PMID:41308124`), MuSCs (`PMID:40513560`), and BBB/AD/PD models (`PMID:40397680`, `PMID:42398271`).
  - **Quinoxaline Amide 15-PGDH Series** (`CHEMBL5214995`, `PMID:36322935`, J Med Chem 2022): 6,6-bicyclic diazaheterocycle analogs (`CHEMBL1488523` *IC50* = **17 nM**; `CHEMBL5218789` *IC50* = **20 nM**; `PDB 8CWL` `RLD`). Crucially, **cyclic tertiary amides** (piperidine/azepane) are required for potency — `NH2`/`NHMe`/`NHEt` amides and pyrrolidine lose potency (*IC50* > 2,500 nM). While `NGD-8243` shares a 6,6-diazaheterocycle (`4-aminoquinazoline`) core (`max_tanimoto = 0.20`), it lacks this polar H-bond-accepting amide vector and instead carries hydrophobic bis-CF₃ aryl substituents optimized for TRPV1. *(De-novo, non-TRPV1-binding quinazoline/quinoxaline fragments could be designed, but MK-2295 itself should not be repurposed.)*

---

## 4. Quantitative Pharmacology, PK & Free-Concentration Math

### 4.1 Verified ChEMBL Bioactivity & Off-Target Profile (`CHEMBL214796`)
- **Primary Target (TRPV1):**
  - Human TRPV1 capsaicin FLIPR *IC50*: **0.8 nM** (`pChEMBL 9.10`, `PMID:18662872`), **1.1 nM** (`pChEMBL 8.96`, `PMID:16870426`, `PMID:20307063`).
  - Rat TRPV1 low-pH (5.0–5.5) *IC50*: **1.4 nM** (`pChEMBL 8.85`, `PMID:16870426`); no agonist activity up to 4 µM.
  - In vivo rat efficacy (carrageenan thermal hyperalgesia, PO): **MED = 0.1 mg/kg** (`PMID:18662872`, `PMID:20307063`).
- **Off-Target / Repurposing Screens (Inactive / Weak):**
  - **hERG (KCNH2, `CHEMBL240`):** **8.0%** inhibition at **3 µM** (COS7 whole-cell patch clamp; `PMID:18662872`, `PMID:20307063`). Solubility limit (0.0 µg/mL at pH 7.4) precludes defining true *IC50* > 3 µM.
  - **HDAC6 (`CHEMBL4808148`):** −21.46% (commercial) / +6.46% (custom substrate).
  - **SARS-CoV-2 (`CHEMBL4303101`, `4495564`, `4495565`):** inactive (Caco-2 −13.09% @ 10 µM; Vero-E6 −0.08% @ 10 µM; 3CL-Pro 0.60% @ 20 µM).
  - **EUbOPEN DNA Glycosylase Panel (`CHEMBL5665443`, single-conc):** weak/null (`UNG` 1.01%, `NEIL2` 2.71%, `NTHL1` −4.39%, `OGG1` 5.12%, `NEIL1` 11.72%, `MPG` 12.8%, `MBD4` 18.43%, `SMUG1` 19.71%, `TDG` 24.96%, `MUTYH` 26.36%).
  - **EUbOPEN IncuCyte 24 h Viability @ 10 µM (`CHEMBL5303304`):** HEK-293T GR = **0.88–0.92**; U2OS GR = **0.71–1.00** (normal). Primary human fibroblasts (`CHEMBL4725213`): rep 1 6 h GR = 0.97, 12 h GR = −1.0; rep 2 showed **−1.0** (6 h; *artifact: DMSO control GR = 1,680,030.0*), **−0.24** (12 h), **0.27** (18 h), **0.37** (24 h), while confluency still rose **12.99% → 18.47%** (6→24 h), indicating mild cytostasis/precipitation artifact at 10 µM rather than overt necrosis.

### 4.2 PK, Oral Bioavailability & Delivery Assessment

| Parameter | Value / Measurement | Source / Notes |
| :--- | :--- | :--- |
| **Human Oral `%F`, `Cmax`, `t1/2`, `fu`** | **Not publicly disclosed (`NR`)** | Zero PK publications; `NCT00387140` has `hasResults=False` |
| **Aqueous Solubility (pH 7.4 / 0.1 N HCl)** | **0.0 µg/mL** / **16.0 µg/mL** (4 h) | `pKa = 4.54`; extreme lipophilicity (`ALogP 6.47`) |
| **Acid Stability (0.1 N HCl, 6 h)** | **3.0% degradation** (stable) | `CHEMBL1156178` (`PMID:20307063`) |
| **Permeability / P-gp (MDR1-LLC-PK1)** | `Papp` = **11.0 × 10⁻⁶ cm/s**; efflux ratio = **1.1** | High passive permeability; **not P-gp substrate** → **likely BBB+** |
| **Rat Microsomal Stability (1 µM, 10 min)** | **93.0% remaining** | Low-moderate in vitro Phase I turnover; CYP/UGT phenotyping `NR` |
| **Rat IV PK (2.7–3.0 mg/kg, 50% PEG-400)** | `CL` = **23.0 mL/min/kg**; `Vdss` = **12.5–13.0 L/kg**; `t1/2` = **8.0–8.1 h** | High tissue distribution (basic amine + logP 5.8–6.5); `MRT` ≈ 9.4 h |
| **Rat PO PK (2 mg/kg, 0.5% MC / 0.1% triacetin)** | **`F = 8.0%`**; `Cmax` = **29.93 nM**; `AUC` = **121 ng·h/mL**; `Tmax` = **3.0 h** | **Dissolution-limited absorption** (`PMID:18662872`, `20307063`) |
| **Rat PO PK (2 mg/kg, 2% TPGS surfactant)** | **`F = 99.0%`**; `Cmax` = **232.54 nM**; `AUC` = **1,426 ng·h/mL**; `Tmax` = **0.67 h** | **~11.8× AUC gain** w/ enabling surfactant (`PMID:18662872`) |
| **Expected Human `fu` / Metabolism** | **`fu` ≈ 0.001–0.01** (inferred; **unmeasured**) | CYP/UGT/SULT first-pass profile **not disclosed**; lipophilic clearance |

*Delivery Flag:* Poor oral absorption (`F = 8.0%`) in conventional suspension is driven by **insolubility at intestinal pH 7.4** (0.0 µg/mL), *not* chemical instability (3% acid loss) or rapid microsomal turnover (93% @ 10 min). Enabling lipid/surfactant formulation (e.g., **TPGS, SEDDS, or amorphous solid dispersion**) rescues oral `%F` to **99%** in rats (`20307063` / `18662872`; `AUC_iv(2 mg/kg)` check = `2000/1.38 = 1,449 ng·h/mL` → `1426/1449 = 98.4%`, internally consistent). OTC phytosome/sublingual approaches are moot because **toxicity, not absorption, is disqualifying**.

### 4.3 Free-Concentration (`Cmax,u`) vs. Potency & Selectivity Math

| Scenario (Rat 2 mg/kg PO Basis) | `Cmax,total` | Assumed `fu` | **`Cmax,u` (nM)** | `Cmax,u / IC50_TRPV1` (0.8 nM) | `Cmax,u / Kd_15PGDH` (75.9 nM @ 310 K) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Standard MC suspension (`F = 8%`) | 29.93 nM | 0.01 | **0.30 nM** | **0.37×** | **0.004×** (253× short) |
| Enabling 2% TPGS (`F = 99%`) | 232.54 nM | 0.001 | **0.23 nM** | **0.29×** | **0.003×** (326× short) |
| Enabling 2% TPGS (`F = 99%`) | 232.54 nM | 0.01 | **2.33 nM** | **2.9×** | **0.031×** (33× short) |
| TPGS — optimistic high `fu` bound | 232.54 nM | 0.05 | **11.63 nM** | **14.5×** | **0.153×** (6.5× short) |
| Target exposure for 15-PGDH (`Kd` 310 K) | 7,590 nM* | 0.01 | **75.9 nM** | **94.9×** (saturating!) | **1.00×** |

*\*Hypothetical `Cmax,total` ≈ 7.6 µM (~3.3 mg/mL equivalent? No: 3.3 µg/mL, **>30× above** measured 2 mg/kg TPGS `Cmax`) — at 10× higher potency-gap (1 µM real *IC50*), `Cmax,u/IC50_TRPV1` exceeds **1,250×**.*

---

## 5. Clinical Safety, Toxicity & Target-Biology Risk Matrix

| Safety Domain | Finding / Status | Evidence |
| :--- | :--- | :--- |
| **Clinical Trial History** | **1 completed Phase 2** (`NCT00387140`, postoperative dental pain, `n = 89` males 18–45 y, Oct 2006–May 2007, Merck; **no results posted**, no subsequent trials) | ClinicalTrials.gov v2 |
| **On-Target TRPV1 Liability (CRITICAL)** | **Polymodal TRPV1 blockade** (capsaicin + acid; *IC50* 0.8–1.4 nM) carries class-wide risks of **hyperthermia** and **elevated heat-pain threshold / burn & scald injury**, driving development setbacks for first-gen TRPV1 antagonists including MK-2295 | `PMID:28924972`, `24102319`, `41722000`, `22520471`, `30706039` |
| **CNS / BBB Exposure** | High passive permeability (`Papp` 11 × 10⁻⁶ cm/s), efflux ratio `1.1`, `TPSA` 50.7 Å² → likely central TRPV1 engagement & thermoregulatory disturbance | `CHEMBL1156178` (`PMID:20307063`) |
| **Cardiotoxicity / hERG / QT** | **8.0%** inhibition @ 3 µM (COS7 whole-cell); QTc data `NR`; true *IC50* unconstrained due to pH 7.4 insolubility | `CHEMBL1156554`, `1156178` |
| **Cytotoxicity** | HEK-293T & U2OS unaffected @ 10 µM (24 h); mild human fibroblast slowdown (GR 0.27–0.37 @ 18–24 h, w/ 6 h control artifact) | `CHEMBL5303304` |
| **DILI / CYP / DDI / Genotox / Black Box** | **Not publicly disclosed (`NR`)**; no regulatory label, FDA/EMA warning, or ChEMBL drug warning exists (`black_box_warning = 0` reflects unapproved status, *not* proven safety) | ChEMBL / OpenFDA |
| **15-PGDH On-Target Risk** | `HPGD` acts as a **tumor suppressor** in colon carcinogenesis; inhibition promotes EMT/metastasis via sustained PGE₂ (`PMID:36288851`); human `HPGD` LoF causes PHO & soft-tissue giant tumors (`PMID:31063976`) | EuropePMC |
| **Regimen Classification** | **`REJECTED_CLINICAL_SAFETY`** — unsuitable for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` | Integrated audit |

---

## 6. Commercial Availability & Access Check

- **Verified CAS:** **`573678-04-3`** (free base; **do not order `1855897-95-8`** — wrong compound!).
- **Vendor / Library Availability:** **63 PubChem SIDs**; listed as a **research-use-only chemical** (not GMP, not FDA/EMA approved, **not OTC**, **no generic**): MedChemExpress (`HY-W517163`), TargetMol (`T9818`), GLXC (`GLXC-20294`), AKos (`AKOS015993894`), `BC-0200`, `DB-144092`, Broad (`BRD-K43316319-001-01-8`), `BDBM50191726`.
- **Recommendation:** Do **not** advance MK-2295 (NGD-8243) as a repurposing candidate. If the 6,6-diazaheterocycle pharmacophore is of academic interest, benchmark instead against **validated non-TRPV1 quinoxaline amides** (`CHEMBL1488523` / `PDB 8CWL`, `PMID:36322935`) or **SW033291** (`CHEMBL4061483`) using tissue-restricted/local delivery strategies to mitigate systemic PGE₂/oncologic risk.

---

## 7. Key References
- Discovery / Rat PK / TRPV1: `PMID:16870426` (`CHEMBL1149508`), `PMID:18662872` (`CHEMBL1156554`), `PMID:20307063` (`CHEMBL1156178`), `PMID:21804597` (`nrd3456`).
- Clinical Trial: `NCT00387140` (`MK-2295-005`, Phase 2 dental pain).
- TRPV1 Class Safety: `PMID:22520471`, `PMID:24102319`, `PMID:28924972`, `PMID:30706039`, `PMID:41722000`.
- 15-PGDH Biology, Structure & Safety: `PMID:28398755` (`CHEMBL4049436`), `PMID:33303683`, `PMID:34641449`, `PMID:36322935` (`CHEMBL5214995`), `PMID:36774348` (`8CVN`/`8CWL`), `PMID:40513560`, `PMID:41308124`, `PMID:36288851`, `PMID:31063976`.