# Primary Translational Audit — Culmerciclib (`CHEMBL5095094` / TQB3616) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Verdict: `REJECTED_CLINICAL_SAFETY`

**Culmerciclib (TQB3616; brand name Saitanxin / Kumoxili in China)** is **not** a Phase 2 investigational candidate as listed in ChEMBL v37 — it is an **NMPA-approved oral CDK2/4/6 triple kinase inhibitor** granted first global approval in China in December 2025 (9 Dec 2025 per *Drugs* 2026, `PMID:42178468`; 11 Dec 2025 per *Acta Pharm Sin B* 2026, `PMID:43189393`) at **180 mg QD PO** plus fulvestrant for HR+/HER2− advanced/metastatic breast cancer. It has **no published activity against 15-PGDH (`HPGD`, `P15428`)**, making the computational hit nominally novel (`max_tanimoto = 0.1596`). However, it is **categorically unsuitable for aging/regenerative 15-PGDH repurposing** due to: (1) an **inverted selectivity window** driven by sub-nanomolar CDK4/6 (`IC50 = 0.35–0.49 nM`), low-nM CDK2 (`2.4 nM`), and CDK9 (`12.5 nM`) inhibition that completely saturates cell-cycle kinases at clinical `Cmax,u`; (2) **severe Phase 3 human toxicity** (`NCT05375461`, `PMID:41413016`: 61.3% Grade ≥3 TEAEs, 87.1% diarrhea, 80.4% neutropenia, 14.4% Gr ≥3 hypokalemia, 38.1% ALT/AST elevation); and (3) **mechanistic antagonism** — G1/S arrest and apoptosis/necroptosis directly oppose the stem-cell proliferation required for 15-PGDH-mediated tissue regeneration (`PMID:33303683`, `PMID:40608981`, `PMID:42228536`).

---

## 1. Compound Identity, Regulatory Status & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes / Brand** | Culmerciclib (`TQB3616`, `TQB-3616`); Saitanxin (China) / Kumoxili | PubChem `CID:122544510`, `NCT07900516` |
| **ChEMBL / DrugBank / NCI** | `CHEMBL5095094` / `DB21600` / `C203166` | ChEMBL v37, PubChem PUG-View |
| **CAS / FDA UNII** | `2004705-28-4` / `ZU5GL4E4WH` | PubChem `CID:122544510` |
| **Formula / MW / InChIKey** | `C24H27FN8` (freebase), `446.53 g/mol` / `LLFOBMRPWNABCB-UHFFFAOYSA-N` | ChEMBL; salt `·C4H4O4` noted in `PMID:38090281` |
| **Physicochemical Profile** | `XLogP = 3.4`, `ALogP = 3.84`, measured `LogD7.4 = 2.4`, `TPSA = 83.8 Å²`, HBD/HBA `2/8`, RTB `5`, 4 aromatic rings, Ro5 violations `0`, `QED = 0.48`, aqueous solubility `>2000 µg/mL` (pH ≤4.5) | PubChem, `CHEMBL5550128` (`PMID:38670537`) |
| **Regulatory Status** | **China NMPA Approved** (Dec 2025, 180 mg QD PO + fulvestrant, HR+/HER2− ABC); **NOT FDA/EMA approved** (0 openFDA Drugs@FDA hits); ChEMBL lags at `max_phase = 2` | `PMID:42178468`, `PMID:43189393`, openFDA |
| **Patents (21 records)** | Originator: Chia Tai Tianqing / Sino Biopharmaceutical (`US-10626107-B2`, `EP-3269715-B1`, `EP-3502103-B1`, `CN-107428731-B`, `WO2021259203A1`) | PubChem PatentID xrefs, `PMID:43189393` |
| **Clinical Footprint** | **25 registered trials** (10 `culmerciclib` + 15 `TQB3616`), incl. Phase 3 `NCT05375461` (completed), `NCT05365178` (`CULMINATE-2`), `NCT05780567` (adjuvant, `n=1946`) | ClinicalTrials.gov API |
| **Lab / OTC / Generic Access** | **No OTC / no generic** (Rx oncology drug under patent). Research chemical available via PubChem vendors (28 SIDs, incl. `MolPort-051-585-808`, Excenen Pharmatech `EX-A13096`, `MCULE-5809456488`; catalog refs `HY-147258`, `CS-0542314`) | PubChem `CID:122544510` |

---

## 2. PubMed / EuropePMC Novelty & 15-PGDH Structural Assessment

- **Novelty Check (EuropePMC):** Query `("culmerciclib" OR "TQB3616" OR "TQB-3616") AND ("15-PGDH" OR "HPGD" OR "prostaglandin dehydrogenase" OR "PGE2")` returned **0 hits**; `2004705-28-4` returned **0 hits**. Among 783 `IC50` records on `CHEMBL1293255` (15-PGDH), **`CHEMBL5095094` has zero entries**. Broader CDK4/6 queries (`abemaciclib`/`palbociclib`/`ribociclib` + `15-PGDH`/`HPGD`) yielded only indirect transcriptomic/review mentions (e.g., `PMID:40621945`, `PMID:41374952`), no direct enzymatic inhibition.
- **Aging Target Context:** 15-PGDH (`HPGD`, `P15428`) degrades PGE2; inhibiting it rejuvenates aged muscle mass/strength (`PMID:33303683`, *Science* 2021), reverses GLP-1 muscle loss (`PMID:42228536`, *PNAS* 2026), boosts hematopoietic regeneration in aging (`PMID:40608981`, *Stem Cells* 2025), and preserves BBB integrity in AD/TBI (`PMID:40397680`, *PNAS* 2025).
- **Docking & Active-Site Critique:** Culmerciclib scored `−10.044 kcal/mol` consensus (`conf1 = −10.733`, `conf2 = −9.356`, **1.38 kcal/mol conformer spread**, 17 contacts / **only 3 polar**, `md_verdict = null`). Per UniProt `P15428` and human crystal/cryo-EM structures (`PDB:2GDZ`, `8CVN`, `8CWL`, `9PFL`, `12YV`), the canonical catalytic/NAD⁺ triad comprises **`TYR151`** (proton acceptor), **`SER138`** (substrate), **`GLN148`** (substrate), and **`LYS155`** (NAD⁺). Culmerciclib contacts `GLN148`, `GLY184`, `ILE190`, `ILE194`, `LEU139`, `ALA140`, `MET143`, `ASN95`, `LEU191`, and `NAD302`, **missing `TYR151`, `SER138`, and `LYS155`**, consistent with opportunistic hydrophobic packing inside the PGE2 tunnel rather than true catalytic-center recognition.
- **Chemotype Contrast:** Unlike validated lipophilic neutral 15-PGDH inhibitors — e.g., **SW033291** (`CID:3337839`, MW `412.6`, `XLogP 5.7`) or bicyclic `CHEMBL6151495` (`PMID:40104792`, `IC50 = 0.05 nM`, MW `404.4`) — culmerciclib is a **U-shaped 2-aminopyrimidine-indazole-piperazine** hinge binder engineered for CDK2/4/6 (`PDB:7SJ3`/`5L2S`, `PMID:43189393`) and closely related to abemaciclib (`CHEMBL3301610`) and eciruciclib (`CHEMBL5095060`, 65.3% ChEMBL similarity). Its secondary piperazine amine confers a basic cationic state at pH 7.4, explaining its low passive permeability and high efflux (below).

---

## 3. ChEMBL Pharmacology & Target Selectivity (`CHEMBL5095094`, 90 Total Records)

| Target (ChEMBL ID) | Assay Context | `IC50` (nM) | `pChEMBL` | `Cmax,u,ss / IC50`* |
| :--- | :--- | :---: | :---: | :---: |
| **CDK4 / cyclin D1** (`CHEMBL1907601`) | Enzymatic (`PMID:38670537`) | **0.35** | 9.46 | **116–193×** |
| **CDK6 / cyclin D1** (`CHEMBL2111455`) | Enzymatic (`PMID:38670537`) | **0.49** | 9.31 | **83–138×** |
| **CDK2 / 4 / 6** (`CHEMBL301`/`331`/`2508`) | Enzymatic (`PMID:38569434`, `38670537`) | **2.4** | 8.62 | **17–28×** |
| **CDK4 / cyclin D1** (`CHEMBL1907601`) | Cellular NanoBRET (HEK293) | **5.2** | 8.28 | **7.8–13.0×** |
| **CDK9 / cyclin T1** (`CHEMBL2111389`) | Enzymatic (³³P-ATP) | **12.5** | 7.90 | **3.2–5.4×** |
| **MCF7 proliferation** (`CHEMBL387`) | Rb⁺ breast cancer cytotoxicity (72 h) | **32.1** | 7.49 | **1.3–2.1×** |
| **CDK5 / p25** (`CHEMBL1907600`) | Enzymatic (³³P-ATP) | **35.3** | 7.45 | **1.1–1.9×** |
| **CDK6 / cyclin D1** (`CHEMBL2111455`) | Cellular NanoBRET (HEK293) | 60.3 | 7.22 | 0.67–1.12× |
| **CDK1 / cyclin B1** (`CHEMBL1907602`) | Enzymatic (³³P-ATP) | 246.0 | 6.61 | 0.16–0.27× |
| **MDA-MB-436** (`CHEMBL4296465`) | Rb⁻ cell line (72 h) | 484.0 | 6.32 | 0.08–0.14× |
| **CDK2 / cyclin E1** (`CHEMBL1907605`) | Cellular NanoBRET (HEK293) | 556.0 | 6.25 | 0.07–0.12× |
| **CDK1 / cyclin E1** (`CHEMBL3038468`) | Cellular NanoBRET (HEK293) | 2,092 | 5.68 | 0.02–0.03× |
| **hERG / KCNH2** (`CHEMBL240`) | Channel inhibition | **5,300** | 5.28 | **0.008–0.013×** (79–131× safety margin) |
| **CYP2C19 / 2C9** (`CHEMBL3622`/`3397`) | Midazolam substrate assay | 9,330 / 23,000 | 5.03 / 4.64 | <0.01× |
| **CYP3A4 / 2D6 / 1A2** | Midazolam substrate assay | >50,000 | — | <0.002× |

*\*Calculated against estimated fed steady-state unbound `Cmax,u,ss = 40.5–67.5 nM` (see Section 4).* In addition, `PMID:38090281` showed potent growth inhibition across HR⁺ cell lines (`T47D` `IC50 = 82.4 nM`, `MCF-7` `115.5 nM`, `BT474` `136.4 nM`), complete colony abrogation at 1.5 µM, and **apoptosis/necroptosis** with ER/Golgi/lysosomal stress at 5–10 µM. Note `PMID:38670537` also documents 93% TGI in MCF7 xenografts at 15 mg/kg PO QD.

---

## 4. Human & Preclinical PK, Bioavailability & Free-Concentration Math

**Preclinical ADME (`CHEMBL5550128`, `PMID:38670537`):** High oral bioavailability across species: CD-1 mouse `F = 65.0%` (`CL = 31.3 mL/min/kg`, `Vdss = 5.0 L/kg`, `t1/2 = 2.3 h`, `fu = 0.026`), SD rat `F = 74.9%` (`CL = 30.4 mL/min/kg`, `Vdss = 11.0 L/kg`, `t1/2 = 4.2 h`, `fu = 0.025`), Beagle dog `F = 56.0%` (`CL = 32.0 mL/min/kg`, `Vdss = 17.1 L/kg`, `t1/2 = 7.8 h`, `fu = 0.051`), cynomolgus monkey `fu = 0.061`, and **human `fu = 0.08` (92% plasma protein bound)**. In vitro **Caco-2 permeability is poor with strong efflux** (`Papp,A→B = 0.40 × 10⁻⁶ cm/s`, `Papp,B→A = 3.21 × 10⁻⁶ cm/s`, **ER = 7.99**), implying active P-gp/BCRP efflux and poor passive BBB penetration despite an exploratory brain-metastasis trial (`NCT07745257`; no human CSF/`Kpuu` data published).

**Human Oral PK (`NCT05344729`, `n=16` healthy subjects, single 180 mg capsule, `PMID:40520159`):**
- **Absolute human `%F`:** Not publicly reported (`[14C]` mass-balance trial `NCT06149611` and CYP3A4 DDI study `NCT06662773` with itraconazole/rifampicin have status `UNKNOWN`, no posted results). Preclinical hepatic clearance appears low (HLM `CL` recorded in ChEMBL as `0.0125 mL·min⁻¹·kg⁻¹`, likely unscaled unit caveat); CYP3A4 is implied clinically as the primary clearance pathway (`NCT06662773` design). No UGT/SULT glucuronidation data published.
- **Note on dosing discrepancy:** Discussion text of `PMID:40520159` mentions "180 mg twice daily," whereas the pivotal Phase 3 trial (`NCT05375461`), NMPA review (`PMID:43189393`), and 2026 trials (`NCT07795424`, `NCT07857226`, `NCT07796880`) all specify **180 mg once daily (QD)**.

| PK Metric (180 mg PO, `MW = 446.53`, `fu = 0.08`) | Fasted (Single Dose, `n=11`) | Fed High-Fat (Single Dose, `n=13`) | Est. Fed Steady-State (QD, 3–5× accum.*) |
| :--- | :---: | :---: | :---: |
| **`Cmax` (ng/mL, mean ± SD / GeoMean)** | `60.39 ± 37.17` / `48.47` | `75.39 ± 28.34` / `71.76` | ~`226–377` (mean × 3–5) |
| **Total `Cmax` (nM)** | `135.2` (GM `108.6`) | `168.8` (GM `160.7`) | **`506.5–844.2`** |
| **Unbound `Cmax,u` (nM)** | **`10.8`** (GM `8.7`) | **`13.5`** (GM `12.9`) | **`40.5–67.5`** |
| **`AUC0-∞` (h·ng/mL, mean ± SD / GeoMean)** | `3,921 ± 2,325` / `3,585` | `5,711 ± 2,101` / `5,131` | ~`17,132–28,553` (single-dose × 3–5) |
| **Food Effect GMR (90% CI, Fed/Fasted)** | Ref | `Cmax` `148.0%` (`101–217%`); `AUC0-∞` `143.1%` (`116–176%`) | Recommend fed (`PMID:40520159`) |
| **Median `Tmax` (h, range) / `t1/2` (h)** | `6.0` (`5–24`) / `71.3 ± 11.8` | `7.0` (`7–12`) / `69.0 ± 10.7` | Steady state ~7 days |

*\*`PMID:40520159` reports 28-day multiple-dose `Cmax` and `AUC` are **3–5× higher** than single-dose (unpublished Phase 1 `NCT03850873`).* **Free-concentration math vs. docking:** If the Vina score (`−10.044 kcal/mol`) naïvely represented true `ΔG` (it does **not** — docking scores rarely correlate to experimental `Kd`), theoretical `Kd` would be `43.4 nM` (298 K) or `83.7 nM` (310 K). Achieving 80–90% 15-PGDH occupancy (`Cmax,u = 4–9× Kd`) would require **`174–753 nM` unbound**, which is **3–18× above even clinical oncology steady-state `Cmax,u,ss` (40.5–67.5 nM)** — and already at `40.5–67.5 nM`, CDK4 (`IC50 = 0.35 nM`), CDK6 (`0.49 nM`), CDK2 (`2.4 nM`), CDK9 (`12.5 nM`), and CDK5 (`35.3 nM`) are **potently suppressed**, driving cell-cycle arrest and host cytotoxicity.

---

## 5. Clinical Safety & Regimen-Fit Evaluation

**Pivotal Phase 3 Safety — `NCT05375461` (culmerciclib 180 mg QD + fulvestrant `n=194` vs. placebo + fulvestrant `n=99`, `PMID:41413016`, median treatment 10.6 mo):**

| Toxicity Domain / Event | Any Grade (Culm. vs. Pbo) | Grade ≥3 (Culm. vs. Pbo) | Translational Impact |
| :--- | :---: | :---: | :--- |
| **Any TEAE / Serious AE** | **98.5%** vs. 96.0% / **18.6%** vs. 10.1% | **61.3%** vs. 20.2% / **16.5%** vs. 7.1% | Unacceptable for healthy aging |
| **Dose Interruptions / Reductions** | **59.8%** vs. 18.2% / **34.0%** vs. 1.0% | 41.8% / 26.3% | Poor chronic tolerability |
| **Diarrhea / Vomiting / Nausea** | **87.1%** / **60.3%** / **42.3%** (vs. 7–9%) | **7.2%** / 2.1% / 1.0% | Severe GI mucosal injury |
| **Hypokalemia** | **33.5%** vs. 5.1% | **14.4%** vs. 1.0% | Arrhythmia risk secondary to diarrhea |
| **Neutropenia / Leukopenia** | **80.4%** / **79.9%** (vs. 17–22%) | **24.7%*** / **15.0%** | On-target CDK4/6 myelosuppression |
| **Anemia / Thrombocytopenia / Lymphopenia** | **63.9%** / **35.6%** / **28.4%** | **10.8%** / 3.1% / 7.2% | Broad hematopoietic suppression |
| **ALT / AST / GGT / ALP Increased** | **38.1%** / **38.1%** / **25.8%** / **16.5%** | 2.6% / **4.6%** / **5.7%** / 2.1% | Clinically meaningful DILI signal |
| **Metabolic / Cardiac / Renal** | HyperTG **38.1%**, Sinus tachy **11.3%**, Cr↑ **17.5%** | HyperTG **7.2%**, Cr↑ 1.0% | Monitor lipids, ECG, renal function |
| **Single-Dose Healthy Volunteers (`n=16`)** | 77 drug-related AEs; 2× Gr 2 bilirubin↑ | 0% (no SAEs) | GI AEs occurred even after **1 dose** (`PMID:40520159`) |

*\*`PMID:43189393` cites ~22.15% Gr ≥3 neutropenia (likely alternate label/cut); 2 deaths (1.0%: cerebral infarction, PD) in `NCT05375461` were judged unrelated.* **Class-level CDK4/6 liabilities (openFDA comparator labels):** No FDA boxed warnings for palbociclib, ribociclib, or abemaciclib, **but** all carry **ILD/pneumonitis** warnings; **abemaciclib** (closest structural/clinical analog, `CHEMBL3301610`) carries **diarrhea, neutropenia, hepatotoxicity, VTE, and embryofetal toxicity** warnings; **ribociclib** carries **QT prolongation and hepatotoxicity** warnings. Acute **hERG risk** for culmerciclib appears modest (`IC50 = 5.3 µM`, ~79–131× above `Cmax,u,ss`), but formal human thorough-QT results are not published.

### Regimen Classification: **`REJECTED_CLINICAL_SAFETY`**
- **Not a `CHRONIC_DAILY_CANDIDATE`:** Daily 180 mg dosing induces 61.3% Gr ≥3 toxicity, myelosuppression, GI injury, and liver-enzyme elevations.
- **Not an `INTERMITTENT_PULSE_ONLY` candidate:** Long elimination (`t1/2 ≈ 69–71 h`) precludes clean short pulsing; even a *single* 180 mg dose triggered diarrhea/vomiting and Grade 2 hyperbilirubinemia in healthy volunteers (`PMID:40520159`). Crucially, **CDK2/4/6/9 blockade directly counteracts pro-regenerative 15-PGDH inhibition**, which depends on expanding aged MuSCs and HSCs. Only non-cytotoxic, CDK-sparing chemical scaffolds (e.g., `SW033291` / `CHEMBL6151495` analogs) warrant 15-PGDH translational pursuit.