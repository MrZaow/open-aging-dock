# OpenAgingLab Tier 1 Primary Audit: AFN-1252 (`BROAD_00227`) vs. 15-PGDH

## Verdict: `REJECTED_CLINICAL_SAFETY`

**Compound Identity:** **AFN-1252** (synonyms: **Debio 1452**, **afabicin desphosphono**, **API-1252**) — `CAS 620175-39-5` | `PubChem CID 10407120` | `CHEMBL1652621` | `DrugBank DB12658` | `UNII T3O718IKKM` | `InChIKey QXTWSUQCXCWEHF-JXMROGBWSA-N`. AFN-1252 is the active moiety of the phosphate-ester prodrug **afabicin** (`Debio 1450`, `AFN-1720`; `CAS 1518800-35-5`, `CID 72696796`, `CHEMBL4297501`), a Phase 2, *Staphylococcus*-selective enoyl-ACP reductase (FabI) inhibitor developed by Debiopharm.

**Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** for both chronic daily and intermittent pulse clinical repurposing against **15-hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH, `HPGD`, `UniProt P15428`, `CHEMBL1293255`)**. Despite a clean computational novelty signal (`0` published 15-PGDH links) and 9/10 residue overlap with the validated `SW209415` pocket (`PDB: 8CVN`), AFN-1252 fails clinical repurposing triage due to: (1) **zero experimental 15-PGDH activity**; (2) **repeated drug-related QT prolongation signals across 3 clinical trials** with no public hERG/TQT package; (3) **emergent Grade 4 ALT/AST/GGT hepatotoxicity shifts** during 2–6 week dosing (`NCT03723551`); (4) **antimicrobial resistance (AMR) stewardship hazard** (single-step *Sa*FabI `M99T` mutation shifts `Ki(app)` 17×); (5) **CYP3A4 DDI liability and an uncharacterized α,β-unsaturated acrylamide structural alert**; and (6) **unapproved Phase 2 status** with heavy patent encumbrance.

---

## 1. Physicochemical Profile, Docking Pose & Structural Novelty

| Parameter | Value | Source |
| :--- | :--- | :--- |
| Formula / MW / Exact Mass | `C22H21N3O3` / `375.43 Da` / `375.1583 Da` | `CID 10407120` / `CHEMBL1652621` |
| XLogP3 / ALogP / Exp. LogD7.4 | `2.5` / `3.69` / **`2.36`** (shake-flask, AZ) | `CID 10407120` / `CHEMBL3301361` |
| TPSA / HBD / HBA / RotB / HA | `75.44 Å²` / `1` / `4` / `4` / `28` | `CHEMBL1652621` |
| QED / Ro5 Violations / Charge | `0.7058` / `0` / `0` (neutral) | Task / `CHEMBL1652621` |
| Structural Alert | *(E)*-α,β-unsaturated tertiary acrylamide | SMILES inspection |
| Prodrug (`afabicin`) | `C23H24N3O7P`, `485.43 Da`, TPSA `133.4 Å²`, QED `0.39` | `CHEMBL4297501` |

* **Docking Pocket Audit:** AFN-1252 scored `consensus_kcal = -9.779` (`conf1 = -9.895`, `conf2 = -9.664`; `16` contacts, `2` polar). Contacting residues (`LEU139, ALA140, MET143, GLN148, GLY184, ILE190, LEU191, ILE194, ILE210, MET213`) overlap **9 of 10 residues** within 4.5 Å of validated inhibitor `SW209415` (`SWL`) in human 15-PGDH cryo-EM **`PDB: 8CVN`** (`2.4 Å`, chain A: `ASN95, SER138, LEU139, ALA140, MET143, PRO144, VAL145, GLN148, TYR151, GLY184, PHE185, ILE190, LEU191, SER193, ILE210, MET213, TYR217, THR246`; `ILE194` sits adjacent to `SER193`). Reference `NAD+` structure: `PDB: 2GDZ` (`1.65 Å`, `PMID: 21072165`). However, AFN-1252 shows **no reported contacts with the catalytic triad (`SER138`, `TYR151`, `LYS155`) or the lid-closing hinge residues (`PHE185`, `TYR217`)** that drive sub-nanomolar affinity for `SW209415` (`PMID: 36774348`).
* **Nominal Energetics (Uncalibrated):** Treating `-9.779 kcal/mol` formally at 298 K gives nominal `Kd = 67.9 nM` (`55.8–82.5 nM`), `LE = 0.349 kcal/mol/HA`, and `LLE = 4.81` (vs. `LogD7.4 = 2.36`). Docking scores are *not* calibrated free energies and routinely overpredict weak/off-target binding by 1–3 orders of magnitude.
* **Chemical Novelty vs. Known 15-PGDH Inhibitors:** `max_tanimoto = 0.1685`. Validated benchmarks on `CHEMBL1293255` are **10–1,000× more potent** than realistic repurposing expectations: **`SW033291`** (`CHEMBL4061483`: `Ki = 0.1 nM`, `IC50 = 1.23–2.53 nM`), **`SW209415`** (`CHEMBL5794676`: `IC50 = 1.3–2.6 nM`), and bicyclic patent-highlight modulators (`CHEMBL6170291`, `CHEMBL6151495`: `IC50 = 0.05–0.30 nM`, `CHEMBL6115043` / `PMID: 40104792`; also `PDB: 9PFL`/`9PFM`, `PMID: 40864846`).
* **Acrylamide Alert:** The *(E)*-3-(7-oxo-5,6,7,8-tetrahydro-1,8-naphthyridin-3-yl)acrylamide linker acts as a formal Michael acceptor motif (electronically tempered by the tertiary N-methyl amide and pyridyl ring), yet no published human glutathione-trapping or covalent-adduct data were found in PubMed/ChEMBL.

---

## 2. Literature Novelty & ChEMBL Pharmacology

* **PubMed / EuropePMC Novelty:** **`0 / 46` PubMed hits** and **`0` EuropePMC full-text hits** link `AFN-1252`, `Debio 1452`, `afabicin`, or `Debio 1450` to `15-PGDH`, `HPGD`, `PGE2`, or short-chain dehydrogenases (`SDR`). A broad scaffold query (`benzofuran`/`naphthyridinone`/`acrylamide` + `15-PGDH`) returned 1 unrelated paper (`PMID: 29307841`, ROS-mediated Cys44 oxidation of 15-PGDH during NAD+ depletion).
* **ChEMBL & PubChem Screening Audit:** `CHEMBL1652621` has **152 bioactivities**, **0 targeting `CHEMBL1293255`**. A ChEMBL similarity search (`Tanimoto >= 0.40`, `50` analogs) yielded **0 analogs tested on `CHEMBL1293255`**. PubChem `CID 10407120` has **172 BioAssays**, **0 targeting 15-PGDH**; all 6 active entries (`AID 1184273, 1184280, 1928121, 1928160, 1964042, 2064899`) reflect FabI inhibition or mouse PK.

| Target / Assay | Organism | Potency / Value | Source |
| :--- | :--- | :--- | :--- |
| FabI (`CHEMBL3994`) WT | *S. aureus* | `Ki(app) = 4 nM`; `IC50 = 14.0–42.3 nM` | `PMID: 24189061`; `CHEMBL5230110/3352330/5500393` |
| FabI (`M99T` mutant) | *S. aureus* | `Ki(app) = 69 nM` (**17.3× shift**) | `PMID: 24189061` |
| FabI (crotonyl-CoA) | *S. aureus* | `IC50 = 9.6 µM` (NADH assay) | `CHEMBL5230110` (`PMID: 32883635`) |
| MIC50 / MIC90 | *S. aureus* (MSSA/MRSA) | `0.004` / `0.008–0.03 µg/mL` (`21–80 nM`) | `PMID: 25691627`, `PMID: 22948878` |
| FabI orthologs | *B. pseudomallei* / *A. baumannii* | `IC50 = 9.6 nM` / `216 nM` | `PMID: 25644789`, `PMID: 32227402` |
| HDAC6 (`CHEMBL1865`) | Human | `77.1%` (comm.) vs **`-11.1%` (custom)** — *unconfirmed artifact* | `CHEMBL4808148` |
| SARS-CoV-2 3CLpro | SARS-CoV-2 | `2.7–16.2%` inh. at `20 µM` (inactive) | `CHEMBL4495564` |
| 15-PGDH / hERG / CYP / HepG2 | Human | **No data reported** | PubMed / ChEMBL / PubChem |

*Data note:* `CHEMBL5500393` (`PMID: 38845361`) lists rat `Cmax` values of `1.89–4.81 mM` (likely a database unit-conversion error) and is excluded from exposure math.

---

## 3. Human Oral Bioavailability, ADME & Free-Concentration Math

AFN-1252 is a **BCS Class II** molecule (high passive Caco-2 permeability, minimal efflux, low aqueous solubility) exhibiting **nonlinear oral exposure** and a major **negative food effect**: a high-fat meal lowers `AUC0-t` by **62%** and `Cmax` by **48%**, delaying `Tmax` by `2.5 h` (`PMID: 23988847`, `PMID: 26431470`). The phosphate prodrug **afabicin** (`240 mg` prodrug = **`185.6 mg`** AFN-1252 freebase equiv.) solves aqueous solubility for IV/oral dosing and rapidly cleaves in vivo (prodrug BLQ <5 ng/mL by 1 h postdose, `PMID: 30559136`).

| PK / ADME Metric | Verified Value | Context / Source |
| :--- | :--- | :--- |
| Oral bioavailability (`%F`) | **`83%`** (microdose, low first-pass) | `[14C]-AFN-1252` solution (`PMID: 23988847`); rat PO `F = 40.7%` (`CHEMBL5500393`) |
| `Tmax` / `t1/2` (human) | `2–4 h` / **`7–11.8 h`** (mean `11.8 h`, CV `70%`) | `PMID: 23988847`, `26357940`, `26431470`, `30559136` |
| Steady-state plasma (`240 mg` PO afabicin q12h) | `Cmax = 2,360 ng/mL` (**`6.29 µM`**); `C12h = 1,120 ng/mL` (`2.98 µM`); `AUC0-12 = 20,400 ng·h/mL` (`Cavg = 4.53 µM`) | `n=14` hip-replacement patients, 3rd dose (`PMID: 30559136`, `NCT02726438`) |
| Plasma protein binding / `fu` | **`98%` (`fu = 0.02`)** clinical; `94.6–95.0%` (`fu = 0.050–0.0544`) in vitro | `PMID: 30559136`; `CHEMBL3301361`, `CHEMBL4177701` |
| Metabolism & clearance | **Mainly CYP3A4**; HLM `t1/2 = 0.575 h`, `CLint = 50.4 mL/min/kg`; urine + fecal excretion | `NCT03209648` (itraconazole DDI); `CHEMBL5500393`; `PMID: 23988847` |
| Tissue / intracellular dist. | Total AUC ratios: cortical bone `0.21`, cancellous `0.40`, marrow `0.32`, soft tissue `0.35`, synovial `0.61` (**`2.88` unbound**; synovial `fu = 0.094`). Macrophage cell:ext `~30×` | `PMID: 30559136`; `PMID: 31770623` |
| CNS / BBB penetration | **No human CSF/brain data** (`TPSA 75.4 Å²`, `HBD 1` permissive, but `98%` PPB limits `fu,brain`) | PhysChem + PubMed gap |

### Free-Concentration Exposure Margins (`240 mg` PO Afabicin q12h = `185.6 mg` AFN-1252 equiv.)

| Reference Potency (`Ki`/`IC50`) | `Cmax,u / Potency` (`fu = 0.02`, **`125.7 nM`**) | `Cavg,u / Potency` (`fu = 0.02`, **`90.6 nM`**) | Sensitivity (`fu = 0.05`, **`314.3 nM`**) | Interpretation |
| :--- | :---: | :---: | :---: | :--- |
| *Sa*FabI `Ki(app) = 4 nM` | **`31.4×`** | **`22.6×`** | `78.6×` | Robust primary bacterial coverage (`fAUC/MIC90 = 54.4`) |
| *Sa*FabI `IC50 = 14–42.3 nM` | `3.0–9.0×` | `2.1–6.5×` | `7.4–22.5×` | Confirmed clinical antibacterial dose |
| Nominal docking `Kd = 67.9 nM` | `1.85×` | `1.33×` | `4.63×` | *Uncalibrated*; true affinity unknown |
| Weak off-target `IC50 = 500 nM` | `0.25×` | `0.18×` | `0.63×` | Sub-therapeutic (`<20%` occupancy) |
| Weak off-target `IC50 = 1 µM` | `0.13×` | `0.09×` | `0.31×` | Sub-therapeutic; fails target engagement |
| Weak off-target `IC50 = 10 µM` | `0.013×` | `0.009×` | `0.031×` | Negligible occupancy |

*(Synovial unbound exposure is higher: `0.61 × Cavg,total × 0.094 = 260 nM`, still `<0.3×` for a `1 µM` IC50.)* Direct oral AFN-1252 dosing without the prodrug would additionally require fasted administration and faces solubility-limited nonlinear absorption (`PMID: 26431470`).

---

## 4. Clinical Trials & Safety / Regimen Evaluation

Nine trials appear on ClinicalTrials.gov (`openFDA`: **0 exact substance/product approvals**; naive text searches returned only numeric collisions with unrelated NDAs/ANDAs):
* **Phase 1:** `NCT02162199` (SD, `n=48`), `NCT02214433` (MD IV/PO, `n=70`), `NCT02595203` (`14C` mass balance, `n=18`), `NCT02726438` (bone PK, `n=17`, `PMID: 30559136`), `NCT03209648` (itraconazole CYP3A4 DDI, `n=20`), `NCT07758608` (renal impairment PK, `n=60`, **recruiting** 2026–2027).
* **Phase 2:** `NCT01519492` (AFN-1252 `200 mg` PO BID, ABSSSI, `n=103`, `PMID: 26711777`), `NCT02426918` (afabicin LD `80 IV/120 PO` vs HD `160 IV/240 PO` BID vs vancomycin/linezolid, ABSSSI, `n=330`, `PMID: 32747361`), `NCT03723551` (afabicin `160 IV -> 240 PO` BID for **2–3 wk** [Cohort 1] or **3–6 wk** [Cohort 2] vs SoC, bone/joint infection, `n=67`, **TERMINATED** for "strategic reasons", results posted).

### Clinical Safety & Translational Risk Matrix

| Safety Domain | Clinical / Preclinical Evidence | Severity for Chronic/Pulse Repurposing |
| :--- | :--- | :--- |
| **QT / Cardiac** | Drug-related mild QT prolongation in **`2/5` patients with postdose ECGs** (`NCT02726438`, `PMID: 30559136`); drug-related mild QT prolongation + **`3/107` HD `QTcF 480–500 ms`** (`0 >500 ms`; comparator `2/107 >500 ms`, `NCT02426918`, `PMID: 32747361`); `1/53` QT prolonged & `1/53` ventricular extrasystoles (`NCT03723551`). **No public hERG IC50 or TQT study.** | **HIGH** (unquantified arrhythmia risk) |
| **Hepatotoxicity / DILI** | **`NCT03723551` (2–6 wk, `n=53` vs `12` SoC):** NCI-CTCAE **Grade 0→4 ALT in `2/53` (3.8%)**, **Grade 0→4 AST in `2/53` (3.8%)**, **Grade 0→4 GGT in `1/53`** (`OG001`), **Grade 0→3 bilirubin (`1/53`, `OG004`)**, **Grade 0→2 bilirubin (`1/53`, `OG004`)**, **SAE `Hepatic enzyme increased` (`1/5`, `OG001`)**. *Confounder note:* `OG004` had 1 acute HCV SAE, **but `OG001` did not**. `NCT02426918`: no Hy's law; ALT `>3× ULN` in `3/110` LD, `0/107` HD, `1/107` comp. `NCT02726438`: `1/15` (6.7%) mild drug-related ALT/AST/GGT rise after just **3 doses**. | **HIGH** (dose-duration signal; unconfounded Grade 4 in `OG001`) |
| **Hematologic / Renal / Neuro** | `NCT03723551` (`n=53`): anaemia TEAEs `5/53` (all 3–6 wk `OG005`), Grade 2→3 Hb `1/53`, Grade 0→3 neutropenia `1/53`; Creatinine Grade 0→1 `6/53`, Grade 1→2 `2/53`; CK Grade 3 shifts `2/53`; `1` death + SAEs (`coma`, `haemorrhagic transformation stroke`, `somnolence`) in `OG005` (causality not posted on CT.gov). Short-course common AEs: headache (`9.1–26.2%`), nausea (`6.4–21.4%`), vomiting/presyncope (`PMID: 26711777`, `30559136`, `32747361`). | **MODERATE** (confounded by BJI comorbidities, small `n`) |
| **Microbiome & AMR** | Gut microbiota largely spared (`PMID: 27161626`, `37294305`, `43070240`), though `1/53` *C. difficile* colitis in `NCT03723551`. **Critical AMR liability:** single-step `FabI(M99T)` resistance (`17×` `Ki` loss, `PMID: 24189061`) & host fatty-acid bypass (`PMID: 31851927`). | **HIGH** (stewardship barrier for anti-MRSA reserve agent) |
| **DDI & Chronic Data Gaps** | Primary **CYP3A4** clearance (`NCT03209648`; results unpublished); **no public data** for >6-wk tox, carcinogenicity, genotoxicity, reproductive tox, or human GSH trapping. | **HIGH** |
| **On-Target 15-PGDH Risk** | Chronic systemic 15-PGDH loss elevates PGE2, raising neoplastic/EMT concerns (`HPGD` is a tumor suppressor; `PMID: 29307841`). | **MODERATE** (favors pulse repair using *selective* tools) |

---

## 5. Commercial Access, IP & Strategic Recommendation

* **Regulatory & OTC Status:** Investigational **Phase 2 only** — **NOT FDA/EMA approved, NOT OTC, NOT a cheap generic**.
* **Lab Vendor Access:** `CAS 620175-39-5` is stocked **research-use-only** by multiple PubChem-linked vendors (`CID 10407120` `SBURL` xrefs: MedChemExpress, Selleckchem, TargetMol, AdooQ, Ambeed, Biosynth, ChemScene, DC Chemicals, InvivoChem, A2B Chem, Alfa Chemistry, CymitQuimica, ChemSpace).
* **Patent / IP Landscape:** Encumbered by **`148` PubChem-linked patent IDs (`68` US, `12` WO)**, e.g., `US-10035813-B2`, `US-10933048-B2`, `WO-2013190384-A1`, `WO-2024189127-A1`, reflecting active Debiopharm clinical IP.
* **Recommendation:** **Do NOT advance AFN-1252 or afabicin as a clinical repurposing candidate (`REJECTED_CLINICAL_SAFETY`)**. Validated picomolar/low-nanomolar 15-PGDH inhibitors (`SW033291`, `SW209415`, `CHEMBL6115043`) strictly dominate on potency, mechanism, and non-antibiotic profile. The only rational follow-up would be a low-cost academic enzymatic check (`1–10 µM` on `CAS 620175-39-5`) solely to determine whether the benzofuran–naphthyridinone core warrants *de novo*, non-antibiotic, non-acrylamide scaffold-hopping medicinal chemistry.