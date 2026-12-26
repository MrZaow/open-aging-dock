# Tier 1 Primary Audit — Pleconaril (`BROAD_03500`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent pulse use in aging cohorts)*
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD`, UniProt `P15428`, `CHEMBL1293255`, 266 aa)
**Candidate:** Pleconaril (`VP-63843` / `WIN 63843`, Picovir) — Phase 3 investigational antiviral; FDA NDA rejected 2002 (**unapproved**)
**SMILES Verified:** `Cc1cc(CCCOc2c(C)cc(-c3noc(C(F)(F)F)n3)cc2C)on1` (exact match to `CHEMBL29609`)

## 1. Executive Summary

Pleconaril is a lipophilic, unapproved picornavirus VP1 capsid binder (`ALogP 4.68`, `fu 0.0013`) docked at `consensus_kcal = -9.827` (`conf1 -9.761`, `conf2 -9.893`; no MD). It is **rejected** on four independent grounds:

1. **Clinically Proven hPXR / CYP3A4 Induction (Polypharmacy DDI):** Potent human PXR (`NR1I2`) agonist (`EC50 = 251.19 nM`, `Emax = 88%`; `PMID:21907579`) causing sustained intestinal and hepatic CYP3A4 induction in healthy adults (oral midazolam `CL/F` +53% / ~34.6% AUC drop; IV midazolam AUC -28%; persisting 6–13 d post-dose; `PMID:16467135`, `PMID:16397289`). CYP3A4/ethinyl estradiol interference underpinned FDA non-approval in 2002 (`PMID:12802751`, `PMID:18381747`, `PMID:39702696`) and poses severe risk in polypharmacy older adults.
2. **Free-Concentration Deficit:** Extreme PPB (`99.87%`, `fu = 0.0013`) collapses unbound `Cmax,u` at 200 mg oral solution to **1.57 nM (fasted)** and **3.89 nM (fed)** (`PMID:9756781`, `PMID:21907579`) — **16–40× below** the illustrative docked ceiling (`exp(ΔG/RT) = 62.6 nM`, 298 K) and **>160× below** 10× target coverage.
3. **Zero 15-PGDH Evidence & Missing Key Contacts:** Zero PubMed/EuropePMC hits and zero ChEMBL records link pleconaril to 15-PGDH. Its 10 docked residues match the `SW209415` pocket (`10/10` in cryo-EM `PDB: 8CVN`; `9/10` in X-ray `PDB: 9PFM`), but **omit catalytic `SER138`/`TYR151` and lid-hinge `PHE185`/`TYR217`** (`PMID:36774348`).
4. **Accumulation & Safety Gaps:** Multi-day accumulation (`3.5×` median Days 2→7 in infants; `PMID:12690273`), poor tolerability of 9-mo pleconaril+ribavirin in elderly AD patients (`PMID:34189413`, ribavirin-confounded), no published `hERG`/QTc or chronic GLP DILI/carcinogenicity data, and mechanism-based PGE2 carcinogenic caution (`PMID:27864128`, `PMID:23542179`).

## 2. Novelty, ChEMBL Pharmacology & Structural Audit

- **Novelty:** 0 EuropePMC/PubMed hits for pleconaril + `15-PGDH`/`HPGD`/`SW033291`; 0 ChEMBL rows on `CHEMBL1293255` (of 305 total). High scaffold novelty (`max_tanimoto = 0.1687` vs. known inhibitors such as `SW033291`, `Ki = 0.1 nM`, `PMID:28398755`, and `SW209415`, `PMID:29472361`).
- **Pocket Check (`≤4.5 Å` vs. PDB):** `PDB: 8CVN` (cryo-EM + `SWL` [`SW209415`] + `NAI`, 2.4 Å; `PMID:36774348`): **10/10** task residues overlap (`ALA140, ASN95, GLN148, GLY184, ILE190, ILE210, LEU139, LEU191, MET143, MET213`; 18 total). `PDB: 9PFM` (X-ray + `SWL` + `NAD+`, 1.88 Å; `PMID:40864846`): **9/10** overlap (excludes `ILE210`; 20 total). **Critical omission:** no contacts to catalytic `SER138`/`TYR151` or lid-hinge `PHE185`/`TYR217` that stabilize closed-lid sub-nM binding (`PMID:36774348`). With `HBD = 0`, 3 polar/17 total contacts, and no MD, `-9.827 kcal/mol` resembles a hydrophobic decoy shaped for the apolar VP1 fatty-acid pocket (`PMID:25554786`).

| Target / Assay | ChEMBL ID | Potency / Result | Source |
| :--- | :--- | :--- | :--- |
| **15-PGDH (Human `HPGD`)** | `CHEMBL1293255` | **0 records (untested)** | ChEMBL |
| EV clinical isolates (215) | `CHEMBL613749` | `IC50 ≤ 30 nM` (50%), `≤ 180 nM` (90%) | `PMID:10471549` |
| HRV-B14/A2; EV-D68 | `CHEMBL613759` / `612678` | `EC50 = 15–200 nM` (HRV); `430 nM` (EV-D68) | `PMID:25554786` |
| **hPXR (`NR1I2`, CV-1)** | `CHEMBL3401` | **`EC50 = 251.19 nM` (`pChEMBL 6.60`), `Emax 88%`** | `PMID:21907579` |
| **Human CYP3A4 induction** | `CHEMBL4523986` | Midazolam AUC ↓ ~35% (`CL/F` +53%) | `PMID:34003642`, `16467135` |
| CYP2D6 / CYP3A4 (direct; TDI) | `CHEMBL289` / `340` | `IC50 = 1.26 µM` / `6.31 µM`; TDI `>50.1 µM` | `PMID:21907579` |
| CYP1A2 / 2C9 / 2C19 (direct; TDI) | `CHEMBL3356` / `3397` / `3622` | `IC50 > 10 µM`; TDI `>50.1 µM` | `PMID:21907579` |
| PI4KIIIα / β; HDAC6 | `CHEMBL3667`/`3268`/`1865` | `IC50 > 10 µM`; HDAC6 inactive (`-15.6%`/`-3.4%`) | `PMID:38389877`, `CHEMBL4808148` |
| Cytotoxicity (HeLa/H1-HeLa/HEK293/Vero) | `CHEMBL399`/`4296418`/`614818`/`391` | `CC50 = 25.9–131` / `19.7–53.5` / `>20` / `15.4–83 µM`* | ChEMBL |
| Human RBC hemolysis | `CHEMBL4296518` | `HC10 > 20 µM` | `CHEMBL4513161` |

*Curation note:* `CHEMBL4359828` (`PMID:31226653`) records `HeLa IC50 ≤ 180 nM` MTT cytotoxicity — likely misannotated enterovirus `IC90` (`≤0.18 µM`, `PMID:10471549`), contradicted by 9+ viability assays (`CC50 ≥ 15.4 µM`).

- **Target Biology:** 15-PGDH inhibition elevates PGE2 and rejuvenates aged muscle (`PMID:33303683`), neuromuscular synapses (`PMID:37820010`), fibrotic lung/heart (`PMID:31812575`, `PMID:36475698`), and musculoskeletal aging (`PMID:43176735`), but chronic PGE2/15-keto-PGE2 perturbation carries oncogenic caveats (colon YAP loop `PMID:27864128`; HCC suppression `PMID:23542179`).

## 3. Physicochemistry, Human Oral PK & Free-Concentration Math

- **Properties (`CHEMBL29609`, `1833869`, `3301361`):** `C18H18F3N3O3`; `MW 381.35 Da` (exact `381.13`); `ALogP 4.68`; `LogD > 4.5` (`LogD7.4 = 3.63`); `TPSA 74.18 Å²`; `HBA 6`, `HBD 0`, `RotB 6`, `QED 0.58`; Ro5 violations `0`; **aqueous solubility `< 2,000 nM` (`< 0.76 µg/mL`)**.
- **Absorption & Food Effect:** Formal human `%F` is unpublished in indexed primary papers (~70% cited in secondary compendia). In healthy adults (200 mg oral solution crossover, *n* = 12; `PMID:9756781`), a fat-containing breakfast increased **`AUC` 2.2×** (`9.08 ± 3.23` vs. `4.08 ± 2.74 mg·h/L`) and **`Cmax` 2.5×** (`1.14 ± 0.58` vs. `0.46 ± 0.30 mg/L`) vs. fasting. Capsules (50–1,000 mg) were dose-proportional (`r² > 0.97` `Cmax`, `> 0.90` `AUC`; `PMID:10354965`).
- **Metabolism, PPB & Clearance:** Lacks `-OH/-NH/-COOH` (`HBD = 0`), so no direct glucuronidation/sulfation. The `5-(CF3)-1,2,4-oxadiazole` blocks CYP oxidation (only 2 minor products ~4% in monkey microsomes vs. 18 for WIN 54954; `PMID:7731021`). HLM `CLint = 22.0` (`PMID:21907579`) / `14.45 mL/min/g` (`CHEMBL3301361`); rat hepatocyte `20.0` / `13.49 µL/min/10⁶ cells`. **Human PPB = 99.87% (`fu = 0.0013`)**; rat `fu < 0.002`. **~80% fecal excretion within 48 h**, remainder urinary (`PMID:11178348`).
- **Distribution & BBB:** `Vss/F = 4.68 ± 2.02 L/kg` (children, 24 h apparent `t1/2 = 5.7 h`; `PMID:10049279`), `9.3–17.1 L/kg` (neonates, `t1/2 = 4.6–6.6 h`; `PMID:11001105`); dog IV `t1/2 = 27.0 h`, `CL = 12.83 mL/min/kg` (`PMID:7731021`). Multi-day dosing accumulates (**3.5× median** Days 2→7, infants `PMID:12690273`; rising adult levels `PMID:16397289`). Qualitative CSF/CNS levels exceed serum (`PMID:11178348`), but unbound human `Kp,uu,brain` is unpublished and high non-specific lipid binding confounds total-tissue metrics.
- **Delivery Check:** Lipid/fed dosing improves total absorption, yet **no formulation (lipid/SEDDS/LNP/sublingual) fixes `fu = 0.0013` or hepatic PXR/CYP3A4 induction**; intranasal spray (`NCT00394914`) is airway-local only.

| Regimen / Cohort | Total `Cmax` (`ng/mL`) | Total (`nM`) | Free `Cmax,u` (`nM`) | `Cmax,u / Kd_est` (`62.6 nM`)* | `Cmax,u / 251 nM` (hPXR)† | Source |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Adult 200 mg soln, **fasted** | 460 (`C12`: 110) | 1,206 (`288`) | **1.57** (`0.37`) | **0.025×** (40× short) | 0.0062× | `PMID:9756781` |
| Adult 200 mg soln, **fed** | 1,140 (`C12`: 250) | 2,989 (`656`) | **3.89** (`0.85`) | **0.062×** (16× short) | 0.0155× | `PMID:9756781` |
| Adult ~400 mg **fed** (2× lin.) | ~2,280 | ~5,979 | **~7.77** | **0.124×** (8× short) | 0.0309× | Extrap. `PMID:10354965` |
| Pediatric 5 mg/kg, **fed** | 1,272.5 | 3,337 | **4.34** | **0.069×** (14× short) | 0.0173× | `PMID:10049279` |
| Neonate 5 mg/kg | 686.7 | 1,801 | **2.34** | **0.037×** (27× short) | 0.0093× | `PMID:11001105` |

*Illustrative:* `exp(ΔG/RT)` for `-9.827 kcal/mol` = `62.6 nM` (298 K) / `119 nM` (310 K); ±2 kcal/mol error = `2.1 nM–1.83 µM`. Reaching `Cmax,u ≥ IC50` at 200 mg fed requires `IC50 ≤ 3.9 nM` (`≤ 0.4 nM` for >90% inhibition). †Although plasma `Cmax,u < 251 nM`, **portal/hepatic intracellular exposure** (`Cmax,total = 1.2–6.0 µM`) robustly induces human CYP3A4 in vivo, blocking dose escalation.

## 4. Clinical Safety, Trials & Regimen Classification

| Parameter | Verified Evidence | Risk |
| :--- | :--- | :--- |
| **Regulatory Status** | **Unapproved** (FDA NDA rejected 2002; ChEMBL `max_phase = 2.0`, `withdrawn_flag = false`) | **HIGH** |
| **PXR / CYP3A4 DDI** | hPXR `EC50 251 nM` (`Emax 88%`); oral midazolam `CL/F` +53% (`AUC` -34.6%), `Cmax` -24%; IV midazolam `AUC` -28%, `CL` +39%; persists **6–13 d post-dose** (`PMID:16467135`, `16397289`) | **CRITICAL** — elderly polypharmacy + oral contraceptive failure (`PMID:12802751`) |
| **Direct CYP / TDI** | CYP2D6 `1.26 µM`, CYP3A4 `6.31 µM`; 1A2/2C9/2C19 `>10 µM`; TDI `>50.1 µM` | **LOW–MOD** |
| **hERG / QTc / DILI** | No published `hERG IC50`, QTc, or chronic GLP DILI/carcinogenicity study | **UNKNOWN GAP** |
| **Cytotoxicity** | `CC50 = 15.4–131 µM` (HeLa/HEK293/Vero); `HC10 > 20 µM` | **LOW** in vitro |
| **Phase 3 RCTs (Cold)** | 2 RCTs (*n* = 1,363 infected adults; `PMID:12802751`): nausea `6% vs 4%`, diarrhea `9% vs 7%`, **small cholesterol & platelet increases**; 6-wk study flagged CYP3A induction | **MODERATE** |
| **Long-Term Trials** | `NCT04838145` (DiViD, *n* = 96, 6–15 yr, ≤300 mg BID + ribavirin × 26 wk): *"well tolerated"* (`PMID:37789144`); Apovir AD (*n* = 69, 60–85 yr, 9 mo, +ribavirin): **high dropout/AEs** (`PMID:34189413`); infant EV (*n* = 21): 3.5× accum., **2× AEs/subject** (`PMID:12690273`) | **HIGH** in elderly (ribavirin-confounded) |
| **Other Trials / FAERS** | `NCT00394914` (nasal 24 mg/d × 7 d, *n* = 311): 0 SAEs, headache `3.9% vs 5.7%`; `NCT00031512` (neonates, *n* = 61): 1° endpoint neg. (`PMID:26407253`); FAERS: 3 anecdotal serious reports (neurological/nerve degeneration, limb venous thrombosis, ineffective) | **LIMITED** |

*(FDA NDA briefing-level menstrual-bleeding/pregnancy rates are cited secondarily but absent from the `PMID:12802751` abstract, so only the verified CYP3A/ethinyl estradiol mechanism is asserted here.)*

**Regimen Fit: `REJECTED_CLINICAL_SAFETY`.** Neither chronic daily nor intermittent pulsing is viable: even short courses trigger **6–13 d of CYP3A4 induction** (`PMID:16467135`), lipophilic tissue accumulation slows washout, and `Cmax,u` cannot cover likely 15-PGDH potency.

## 5. CAS, Commercial Access & Next Steps

- **IDs:** `CAS 153168-05-9` | `CHEMBL29609` | `PubChem CID 1684` | `DrugBank DB05105` | `UNII 9H4570Q89D` | `DTXSID8057649` | `InChIKey KQOXLKOJHVFTRN-UHFFFAOYSA-N` | `ATC J05AX06` | PDB `W11`.
- **Access:** **Not marketed** OTC, generic, or Rx (OpenFDA `drugsfda` 404). Available **only as a specialty research chemical**.
- **Recommendation:** Deprioritize from repurposing and in vivo aging studies. Do not pursue lipid/formulation rescue. If empirical falsification is mandated, run only a single cell-free human 15-PGDH enzymatic assay (`1–10 µM` vs. `SW033291`). Antiviral-stage PXR-sparing analogs (`10g`, `PMID:31881489`) do not mitigate unvalidated target affinity.