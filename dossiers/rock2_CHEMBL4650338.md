# OpenAgingLab Tier-1 Primary Audit: Edralbrutinib (`CHEMBL4650338`) vs. ROCK2 (`CHEMBL2973`)

**Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)  
**Candidate:** Edralbrutinib (`CHEMBL4650338`, `SHR1459` / `SHR-1459` / `TG-1701` / `EBI-1459`, DrugBank `DB18095`, KEGG `D12383`, UNII `SG5I5QTR4E`, WHO INN `11426`)  
**CAS / PubChem:** `1858206-58-2` / CID `118649391` | **InChIKey:** `DNPOFZXZJJDQLB-MRXNPFEDSA-N`  
**Development Status:** Unapproved investigational Phase 2 covalent BTK inhibitor (Jiangsu HengRui Medicine; licensed to TG Therapeutics / Reistone Biopharma). Zero FDA labels (`openFDA`: 0 records).  
**Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`**

---

## 1. Executive Summary

Edralbrutinib is a second-generation, irreversible covalent **Bruton's tyrosine kinase (BTK)** inhibitor bearing an electrophilic 2-butynamide warhead designed to alkylate BTK `Cys481`. Despite a favorable consensus docking score (`-10.001 kcal/mol`; `conf1 = -10.332`, `conf2 = -9.670 kcal/mol`) and zero prior literature linking it to ROCK2, **four converging lines of evidence reject this candidate for aging/longevity repurposing against ROCK2**:

1. **Probable docking false positive (structural mismatch + class negative SAR):** ROCK2 (`O75116`) lacks a hinge-region cysteine homologous to BTK `Cys481` (aligned residue is `Asp176`). Docking contacts miss the canonical hinge triad (`Glu170–Tyr171–Met172`) and `Cys236`, while ligand efficiency is mediocre (`0.278 kcal/mol/HA`). Approved BTK inhibitors are empirically inactive on ROCK2 (ibrutinib `Kd > 30,000 nM`; acalabrutinib `100%` remaining activity at `1 µM`).
2. **ChEMBL potency curation artifact:** The sole ChEMBL quantitative record (`BTK IC50 = 505.0 nM`, `pChEMBL = 6.30`) is a **binned patent midpoint** from `US-9951077-B2`, not an exact biochemical `IC50`.
3. **Unfavorable free-concentration margin & missing PK disclosures:** Human oral `%F`, `fu`, exact `Cmax`, `[14C]` mass balance, and hERG/reproductive/carcinogenicity data remain unpublished; zero of 12 ClinicalTrials.gov studies have posted results. Model-derived `Cmax,u` from disclosed `CL/F = 55.4 L/h` and `t1/2 = 2.24 h` at `200–300 mg QD` (`~12–90 nM`, assuming class `fu = 0.01–0.05`) is orders of magnitude below class-expected ROCK2 `Kd` (`>1,000–30,000 nM`).
4. **Unacceptable clinical & class safety for preventive aging use:** Phase 1 monotherapy (`NCT03671590`, CLL `n=40`, `200–300 mg QD`) showed **Grade ≥3 neutropenia in 13%**, **ALT/AST elevation in 18% all-grade (3% Grade ≥3)**, plus bruising and Grade 3 respiratory infection. Covalent BTK inhibitors carry class FDA warnings for fatal hemorrhage, serious/opportunistic infections, cytopenias, cardiac arrhythmias, second primary malignancies, and DILI—incompatible with chronic healthspan dosing in healthy older adults, especially given unapproved IP-encumbered status (`NCT03671590` terminated).

---

## 2. Chemical Identity, Docking Critique & Literature Novelty

### 2.1 Structure Verification & Physicochemical Profile
- **Formula / MW:** `C26H21F2N5O3` / `489.48 Da` (ChEMBL; PubChem `489.5 Da`) | **Heavy atoms:** `36` | **Aromatic rings:** `4`
- **Descriptors:** `ALogP = 3.84` (ChEMBL) / `XLogP = 3.1` (PubChem) | `TPSA = 106.24 Å²` (ChEMBL) / `102 Å²` (PubChem) | `HBD = 2`, `HBA = 6`, `RotB = 4`, `Ro5 violations = 0`, `QED = 0.4239`, `NP-likeness = -0.71`
- **Stereochemistry check:** Task SMILES `CC#CC(=O)N1CC[C@@H](n2cc(-c3ccc(Oc4c(F)cccc4F)cc3)c3c(N)n[nH]c(=O)c32)C1` and PubChem isomeric SMILES `CC#CC(=O)N1CC[C@H](C1)N2C=C(C3=C2C(=O)NN=C3N)C4=CC=C(C=C4)OC5=C(C=CC=C5F)F` encode the identical `(3R)`-pyrrolidin-3-yl stereoisomer (`DNPOFZXZJJDQLB-MRXNPFEDSA-N`; `@`/`@@` inversion reflects atom-ordering permutation).
- **Reactive warhead liability:** The terminal `2-butynamide` (`CC#CC(=O)N...`) is an irreversible **Michael acceptor** tuned for covalent cysteine adduction. While less promiscuous than acrylamides, chronic daily exposure risks off-target covalent haptenization (hepatic/immune protein adducts).

### 2.2 PubMed / EuropePMC / ChEMBL Novelty Check
- **ROCK2 / ROCK1 literature:** Searching PubMed/EuropePMC (`edralbrutinib`, `SHR1459`, `SHR-1459`, `TG-1701`, `TG1701`, `EBI-1459`, `1858206-58-2`) yielded **0 studies** linking edralbrutinib directly or indirectly to **ROCK2**, **ROCK1**, or Rho-kinase pathway modulation, and **0 studies** on aging, cellular senescence, autophagy, or longevity (`n=34` EuropePMC hits total, mostly BTKi reviews/oncology/NMOSD).
- **Established target pharmacology:** KEGG `D12383` and ChEMBL annotate only **BTK** (`CHEMBL5251`, pathways `hsa04064` NF-κB, `hsa04380` osteoclast differentiation, `hsa04611` platelet activation, `hsa04662` BCR signaling). Preclinical profiling describes high BTK selectivity sparing ITK-dependent anti-CD20 ADCC/ADCP (AACR 2020, `DOI:10.1158/1538-7445.am2020-2205`) and Ikaros-pSer442/445 signaling disruption in CLL (`PMID:34551904`, `PMC9401565`, `DOI:10.1158/1078-0432.ccr-21-1067`), though a comparative review notes limited public whole-kinome numeric data for TG-1701/SHR1459 (`PMID:33777941`, `PMC7991787`, `DOI:10.3389/fcell.2021.630942`).
- **Tanimoto novelty:** `max_tanimoto = 0.2019` vs. known ROCK2 actives reflects scaffold divergence from established ROCK2 chemotypes (e.g., isoquinoline-sulfonamides like fasudil, indazole-pyridines like belumosudil).

### 2.3 Structural Analysis of Docking Pose vs. BTK Target Site

| Structural Motif | BTK (`Q06187`) Sequence | ROCK2 (`O75116`) Sequence | Docking Contact Reported? | Medicinal Chemistry Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **Gly-rich P-loop** | `405–418`: `LKELGTGQFGVVKY` | `97–107`: `VIGRGAFGEVQ` | **Yes** (`I98, R100, G101, A102, G104, E105`) | Electrostatic/steric packing against flexible loop |
| **Catalytic Lys / adjacent** | `Lys430` | `119–125`: `MKLLSKF` (`Lys121`) | **Partial** (`L122` only) | Non-specific hydrophobic proximity |
| **Canonical hinge triad** | `475–477`: `E475-Y476-M477` | `170–172`: `E170-Y171-M172` | **No** (0 hinge residues) | **Major red flag** — ATP-competitive kinase inhibitors anchor at the hinge |
| **Covalent cysteine site** | **`481`: `MANG[C481]LLNY`** | **`176`: `MPGG[D176]LVNL`** | **No** (`Asp176` present) | **No homologous thiol** (`M+4` is acidic `Asp`, not `Cys`) |
| **Catalytic loop (HRD)** | `Asp521` (base) | `210–222`: `LIHRDVKPDNMLL` | **Distal** (`D218`, `D214+4`) | No catalytic base contact |
| **DFG motif / Cys236** | `536–545`: `KVSDFGLSRY` | `229–240`: `KLADFGTCMKMD` | `A231, D232` only (**no `C236`**) | Activation-loop `C236` (`DFG+4`) unengaged; other kinase Cysteines at `247, 275, 314, 330` |

**Pose interpretation:** Because docking lacked hinge H-bonding, lacked covalent-bond formation, and packed a rigid 4-ring `2,6-difluorophenoxy-phenyl` scaffold (`36 HA`, `ALogP 3.84`) across the P-loop and DFG-1/Asp region, `-10.001 kcal/mol` (`LE = 0.278 kcal/mol/HA`, below the `≥0.30` kinase lead benchmark) is strongly consistent with **non-specific hydrophobic/shape-complementarity over-scoring**.

---

## 3. ChEMBL Pharmacology, Patent Artifact Audit & Class SAR

**Critical Curation Finding (`CHEMBL5726977` / `US-9951077-B2`):**  
The pre-fetched ChEMBL record (`activity_id 27609857`, `activity_comment 779491`) reports `BTK IC50 = 505.0 nM` (`pChEMBL = 6.30`, plus null `kon`/`koff` rows). Inspection of all **354 activities** in source patent `CHEMBL5726977` (**`US-9951077-B2`**, 2018, *"Aminopyridazinone compounds as protein kinase inhibitors"*) reveals **only three discrete IC50 values**: **`<10.0 nM`**, **`=505.0 nM`** (midpoint of `10–1,000 nM` bin), and **`=50,500.0 nM`** (midpoint of `1,000–100,000 nM` bin). Close structural analogs in ChEMBL (`CHEMBL5824120`, `CHEMBL5956483`, `CHEMBL5854256`, `CHEMBL5876744`; 76–92% similarity, also in companion patent **`US-10323037-B2` / `CHEMBL5727356`**, 2019) carry identical binned `505.0 nM` BTK entries and **zero ROCK2 data**. Thus, `505.0 nM` must **not** be treated as an exact enzymatic IC50.

| Compound (`ChEMBL ID`, Phase) | Primary Target / BTK `IC50` (nM, median) | Measured ROCK2 (`CHEMBL2973`) Activity | Source / Citation |
| :--- | :--- | :--- | :--- |
| **Edralbrutinib** (`CHEMBL4650338`, Ph 2) | BTK: `505.0 nM`* (binned patent range `10–1,000 nM`) | **None tested/reported** | `CHEMBL5726977` (`US-9951077-B2`) |
| **Ibrutinib** (`CHEMBL1873475`, Ph 4) | BTK: `0.64 nM` (`n=16`, `0.3–14.0 nM`) | **`Kd > 30,000 nM`** (Kinobeads MS) | `CHEMBL3991601` (`PMID:29191878`, *Science* 2017) |
| **Acalabrutinib** (`CHEMBL3707348`, Ph 4) | BTK: `5.1 nM` (`n=20`, `3.0–747.0 nM`) | **`100.0%` remaining activity @ `1 µM`** (0% inh.) | `CHEMBL5678815` (`PMID:27903679`, *CCR* 2017) |
| **Zanubrutinib** (`CHEMBL3936761`, Ph 4) | BTK: `1.8 nM` (`n=17`) | No ROCK2 activity reported | ChEMBL query |
| **Orelabrutinib** (`CHEMBL4650321`, Ph 3) | BTK: `4.4 nM` (`n=4`) | No ROCK2 activity reported | ChEMBL query |
| **8 other clinical BTKi**† | BTK-selective covalent/non-covalent | Zero ROCK2 entries in ChEMBL | ChEMBL query |
| **Belumosudil** (`CHEMBL2005186`, Ph 4) | Ref. ROCK2 (*Rezurock*, cGVHD) | **`Ki = 100–105 nM`**, **`IC50 = 60–105 nM`** (FDA: `~100 nM`; ROCK1 `~3 µM`) | ChEMBL / FDA label |
| **Fasudil** (`CHEMBL38380`, Ph 3) | Ref. ROCK2 (vasospasm, JP/CN) | **`IC50 = 400–1,900 nM`** | ChEMBL |
| **Ripasudil** (`CHEMBL3426621`, Ph 3) | Ref. ROCK2 (glaucoma, JP) | **`IC50 = 3.8–197 nM`**, `Kd = 83 nM` | ChEMBL |
| **Netarsudil** (`CHEMBL4594250`, Ph 4) | Ref. ROCK2 (glaucoma, FDA) | **`Ki = 1.0–4.2 nM`**, `IC50 = 11.2 nM` | ChEMBL |

*Patent-binned midpoint, not exact IC50. †`tirabrutinib` (`CHEMBL4071161`), `evobrutinib` (`CHEMBL4072833`), `tolebrutinib` (`CHEMBL4650323`), `remibrutinib` (`CHEMBL4483575`), `rilzabrutinib` (`CHEMBL3702854`), `fenebrutinib` (`CHEMBL4065122`), `pirtobrutinib` (`CHEMBL4650485`), `spebrutinib` (`CHEMBL3301625`).

**Takeaway:** Even ibrutinib—notoriously promiscuous across TEC/EGFR/SRC/BLK/BMX kinases—is dead on ROCK2 (`Kd > 30 µM`). A more selective pyrrolopyridazinone/covalent BTKi has *lower* expected off-target affinity for AGC kinase ROCK2.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Free-Concentration Math

### 4.1 Disclosed Human PK & Clinical DDI Landscape
From Phase 1 oncology dose-escalation (`NCT03671590`, `100–300 mg QD` PO; Cheah et al., *Blood* 2019;134[Suppl 1]:4001, `DOI:10.1182/blood-2019-126951`):
- **Regimen & Linearity:** Oral QD dosing (`100, 200, 300 mg QD`); linear, dose-proportional AUC on C1D1 and C1D8.
- **Clearance, Half-life & Absorption:** **High `CL/F = 55.4 L/h`**, short **`t1/2 = 2.24 h`** (derived apparent **`Vz/F = 179.0 L`**, `ke = 0.309 h⁻¹`), **`Tmax = 1–4 h`**. Near-complete **BTK occupancy** achieved across all doses (`100–300 mg QD`) due to irreversible covalent binding persisting beyond plasma clearance.
- **Critical PK Data Gaps:** Human absolute **`%F`**, plasma protein binding (**`fu`**), food-effect ratios, exact measured **`Cmax`**, and `[14C]` human mass-balance/UGT/SULT/CYP metabolite profiles are **not publicly disclosed**, even though dedicated HengRui Phase 1 studies were registered: food effect (`NCT04291846`, completed), tablet bioavailability (`NCT04395053`, completed), strong CYP3A inhibitor **itraconazole** (`NCT04455100`, completed), strong CYP3A inducer **rifampicin** (`NCT04649723`, completed), moderate CYP3A inducer **efavirenz** (`NCT05560360`, completed), and `[14C]SHR1459` mass balance (`NCT05095337`, status `UNKNOWN`). The execution of three CYP3A DDI studies strongly signals **major CYP3A-mediated first-pass gut/hepatic metabolism**, mirroring approved covalent BTKi class liabilities.
- **CNS/BBB penetration:** `TPSA = 102–106 Å²`, `MW = 489.5 Da`, `HBD = 2` sit near the upper edge of passive BBB permeability; **no CSF/brain-to-plasma `Kp,uu` data** are published, though Reistone ran a Phase 2 NMOSD study (`NCT04670770`, `n=10`, completed, no results).
- **Delivery note:** Because covalent BTK occupancy succeeds clinically via oral QD tablets at `100–300 mg`, oral absorption is sufficient for *irreversible BTK*, whereas *reversible ROCK2* engagement requires sustained unbound plasma concentration (`Cmin,u`/`Cavg,24h,u`), severely penalized by the **2.24 h `t1/2`** and high `CL/F`. Sublingual/liposomal/phytosome formulation cannot overcome high hepatic/CYP3A systemic clearance or off-target BTK toxicity; a non-electrophilic structural redesign would be required.

### 4.2 Quantitative Free-Concentration (`Cmax,u`) Comparison Table

For edralbrutinib, `AUC = Dose / (CL/F)` is exact from reported `CL/F = 55.4 L/h`, while 1-compartment Bateman oral `Cmax` spans the reported `Tmax = 1–4 h` (`ka = 0.31–1.5 h⁻¹`; midpoint `Tmax = 2.1 h`). Since edralbrutinib `fu` is unpublished, sensitivity bounds reflect the FDA-verified BTKi class (`94–97.5%` bound; `fu = 0.01–0.05`).

| Drug & Oral Regimen | `%F` | `t1/2` (h) | `CL/F` (L/h) | `Cmax,total` (`ng/mL` / `nM`) | `AUC` (`ng·h/mL`) | `fu` (PPB) | **`Cmax,u` (`nM`)** | `Cavg,24h,u` (`nM`) | CYP3A DDI (FDA / Trial) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Edralbrutinib `100 mg QD`** | NR | **2.24** | **55.4** | `206–371` / `420–757` (mid `598`) | `1,805` | NR (est. `0.01–0.05`) | **`6.0–29.9`** | `1.5–7.7` | `NCT04455100` (itra), `NCT04649723` (rif), `NCT05560360` (efv) |
| **Edralbrutinib `200 mg QD`** | NR | **2.24** | **55.4** | `411–741` / `840–1,514` (mid `1,195`) | `3,610` | NR (est. `0.01–0.05`) | **`12.0–59.8`** | `3.1–15.4` | Same (results unpublished) |
| **Edralbrutinib `300 mg QD`** | NR | **2.24** | **55.4** | `617–1,112` / `1,261–2,271` (mid `1,793`) | `5,415` | NR (est. `0.01–0.05`) | **`17.9–89.6`** | `4.6–23.1` | Same (results unpublished) |
| **Ibrutinib `420 mg QD`** (FDA) | **2.9%** | 4–6 | 2,000 (fasted) | NR in CLL snippet (fed +2–4×) | `708` (CLL) | `0.027` (97.3%) | — | — | Keto: Cmax **29×**, AUC **24×**; Rif: AUC **↓>10×** |
| **Acalabrutinib `100 mg BID`** (FDA) | **25%** | 1.4 (met. 6.4) | NR | `563` / `1,209` | `1,843` (`24h`) | `0.025` (97.5%) | **`30.2`** | `~4.1` | Itra: Cmax **3.9×**, AUC **5.1×**; Rif: AUC **↓77%** |
| **Zanubrutinib `320 mg QD`** (FDA) | NR | 2–4 | 128 | `537` / `1,139` | `1,917` (`24h`) | `0.060` (94%) | **`68.3`** | `~10.2` | Itra: Cmax **+157%**, AUC **+278%**; Rif: AUC **↓93%** |
| **Belumosudil `200 mg QD`** (FDA, **ROCK2**) | **64%** | **19** | **9.83** | **`2,390` / `5,282`** | `22,700` | `0.001` HSA (`0.014` AGP) | **`5.3` (`73.9` AGP)** | — | Rif: Cmax **↓59%**, AUC **↓72%** |

*Translational target-coverage math:* At `200–300 mg QD`, edralbrutinib modeled `Cmax,u` (`12.0–89.6 nM`) and especially `Cavg,24h,u` (`3.1–23.1 nM`) would **only** engage ROCK2 if edralbrutinib were an extraordinarily potent reversible ROCK2 inhibitor (`IC50 ≲ 50 nM`). Using even the most promiscuous BTKi class ceiling (`ibrutinib Kd > 30,000 nM` on ROCK2), **`Cmax,u / Kd < 0.0004–0.0030`** (≥330× to >2,500× below threshold; even assuming a hypothetical `IC50 = 1,000 nM`, `Cmax,u / IC50 = 0.01–0.09` and `Cavg,24h,u / IC50 = 0.003–0.023`). Conversely, **100% irreversible BTK depletion** occurs at all tested doses (`100–300 mg QD`), ensuring severe on-target B-cell/immune toxicity long before any putative ROCK2 modulation.

---

## 5. Clinical Trials, Safety Profile & Translational Risk Assessment

### 5.1 Registered Clinical Trials (ClinicalTrials.gov, `n=12`, **0 with posted results**)

| NCT ID | Sponsor | Phase / Status | Indication (`n`) | Key Note |
| :--- | :--- | :--- | :--- | :--- |
| `NCT03671590` | TG Therapeutics | Ph 1 / **TERMINATED** | R/R B-cell malignancies (`172`) | Stopped: **Strategic/Business Decision** (`2024-07-19`) |
| `NCT03664297` | HengRui | Ph 1 / `UNKNOWN` | R/R mature B-cell neoplasms (`86`) | QD, 28-day cycles; no results |
| `NCT04948788` | HengRui | Ph 1/2 / `UNKNOWN` | R/R B-NHL + YY-20394 (`102` est.) | Combination vs. GemOx |
| `NCT04670770` | Reistone | Ph 2 / `COMPLETED` | NMOSD (`10`) | Open-label; no results (`2023-03-23`) |
| `NCT05136456` | Reistone | Ph 2 / `UNKNOWN` | Primary membranous nephropathy (`61`) | 24-week placebo-controlled; no results |
| `NCT03668509` | HengRui | Ph 1 / `UNKNOWN` | Healthy volunteers (`30` est.) | SAD safety/PK/PD |
| `NCT04291846` | HengRui | Ph 1 / `COMPLETED` | Food effect, Chinese HV (`28`) | High-fat meal crossover |
| `NCT04395053` | HengRui | Ph 1 / `COMPLETED` | Formulation BA, Chinese HV (`28`) | Old vs. new tablet |
| `NCT04455100` | HengRui | Ph 1 / `COMPLETED` | Itraconazole DDI (`20`) | Strong CYP3A inhibitor |
| `NCT04649723` | HengRui | Ph 1 / `COMPLETED` | Rifampicin DDI (`20`) | Strong CYP3A inducer |
| `NCT05560360` | HengRui | Ph 1 / `COMPLETED` | Efavirenz DDI (`20`) | Moderate CYP3A inducer |
| `NCT05095337` | HengRui | Ph 1 / `UNKNOWN` | `[14C]SHR1459` mass balance (`6`) | Biotransformation / excretion |

### 5.2 Safety & Toxicity Matrix

| Safety Domain | Edralbrutinib Observed Clinical Data (`NCT03671590`) | Approved Covalent BTKi Class (FDA Labels: Ibrutinib / Acalabrutinib / Zanubrutinib) | Anti-Aging Risk |
| :--- | :--- | :--- | :--- |
| **Cytopenias / Neutropenia** | **Neutropenia: 21% all-grade** (`n=19`, ASH 2019); **13% Grade ≥3** (`n=40` CLL mono, ASH 2021) | Class Warning (all 3): serious cytopenias requiring CBC monitoring | **HIGH (Reject)** |
| **Hepatotoxicity / DILI** | **ALT/AST ↑: 18% all-grade, 3% Grade ≥3** (CLL mono `n=40`); 11% early `n=19`; 32% / 21% Gr 3/4 in U2 triplet* | Ibrutinib `5.7`: severe/fatal **DILI**; reversible ROCK2 ref. belumosudil lacks hepatotox boxed warning | **HIGH (Reject)** |
| **Infections / Immunosuppression** | Infections `16%`, incl. **Grade 3 acute RTI** (`n=19`, ASH 2019); chronic BTK ablation impairs humoral immunity | Class Warning (all 3): **fatal & opportunistic infections** | **HIGH (Reject)** |
| **Bleeding / Hemorrhage** | Bruising `16%` (mono `n=19`), contusion `42%` (U2 triplet); `0` major bleeds in `n=40` at `12.8 mo` | Class Warning (all 3): **fatal & major hemorrhage** (GPVI/platelet BTK blockade, `hsa04611`) | **MOD–HIGH** |
| **Cardiovascular / hERG / QT** | `0` AF/VT in `n=40` CLL at `12.8 mo` (underpowered); **no public hERG/QTc data**; HTN `32%` in U2 triplet* | Class Warning (all 3): **atrial fibrillation, ventricular arrhythmias** (`PMID:41567642`) | **MODERATE / DATA GAP** |
| **GI / Dermatologic / Other** | Diarrhea `15–16%`, nausea `16%` (1 Gr 3), rash `11%` (1 Gr 3), lipase ↑ (1 Gr 3), fatigue `11%` | Diarrhea, rash, arthralgia, hypertension (ibrutinib) | **MODERATE** |
| **Carcinogenicity / Second Malignancies** | Not publicly reported (short follow-up) | Class Warning (all 3): **second primary malignancies** (skin & solid tumors) | **HIGH / DATA GAP** |
| **Reproductive / Embryo-Fetal** | Not publicly reported | ROCK2 ref. belumosudil `5.1`: **embryo-fetal toxicity**; covalent kinase inhibitors contraindicated in pregnancy | **HIGH / DATA GAP** |
| **CYP3A / DDI Liability** | 3 dedicated CYP3A DDI studies (`NCT04455100`, `NCT04649723`, `NCT05560360`) | Severe CYP3A4 victim (e.g., ibrutinib 24× AUC w/ keto; zanubrutinib ↓93% AUC w/ rifampin) | **HIGH** |

*Triplet U2 arm co-administered umbralisib (PI3Kδ/CK1ε inhibitor) + ublituximab (anti-CD20 mAb), confounding attribution of GI/hepatic/HTN rates; however, monotherapy rates independently establish clinically meaningful neutropenia and transaminitis. Source citations: `DOI:10.1182/blood-2019-126951` (ASH 2019) and `DOI:10.1182/blood-2021-145911` (ASH 2021).

**Regimen Fit Evaluation:**
- **`CHRONIC_DAILY_CANDIDATE`?** **NO.** Irreversible daily BTK ablation causes B-cell immunosuppression, Grade ≥3 neutropenia (13%), transaminitis (18%), bleeding/arrhythmia class risks, and cumulative covalent adduct exposure.
- **`INTERMITTENT_PULSE_ONLY`?** **NO.** No senolytic mechanism is plausible for ROCK2, pulse dosing cannot bypass irreversible BTK covalent re-synthesis lag (~24–72 h B-cell recovery) or acute transaminitis/neutropenia, and there is no evidence of ROCK2 inhibition.
- **`REJECTED_CLINICAL_SAFETY`?** **YES.**

---

## 6. Regulatory, Patent, Lab & OTC Access

- **CAS Number:** `1858206-58-2` (confirmed via PubChem CID `118649391`, KEGG `D12383`, ChemIDplus).
- **Patents / FTO:** Composition-of-matter & kinase-inhibitor patents include **`US-9951077-B2`** (2018, `CHEMBL5726977`) and **`US-10323037-B2`** (2019, `CHEMBL5727356`).
- **Regulatory / Generic / OTC Status:** **Investigational only** — **NOT FDA/EMA approved**, **NO cheap generic**, **NO OTC supplement**.
- **Research Vendor Availability:** **41 PubChem SIDs** (`38` distinct depositor records, carrying catalog identifiers including `HY-137438`, `CS-0138639`, `GLXC-26869`, `EBC-252056`, `DA-73011`, `TS-09295`, `A34403`, `T63272`, `orb1686770`, `MCULE-5379886419`, `EN300-1722157`), confirming commercial **preclinical/research-grade** synthesis access only.

---

## 7. Final Recommendation & Alternative Benchmark

**Recommendation:** **Deprioritize / reject edralbrutinib (`CHEMBL4650338`) from the ROCK2 aging pipeline.** Do **not** spend wet-lab budget validating an unapproved, patent-encumbered covalent BTK inhibitor with direct clinical neutropenia/transaminitis and virtually no structural or class-SAR rationale for ROCK2. Only if an exhaustive internal BTKi counter-screen is independently desired should a single-point biochemical ROCK2 kinase assay (`1–10 µM`) be run—expected outcome is **inactive (`IC50 > 10 µM`)**. For validated translational ROCK2 benchmarking in aging/fibrosis models, use approved reversible ROCK2-selective inhibitors such as **belumosudil (`CHEMBL2005186`, `IC50 ~100 nM`, `F = 64%`, `t1/2 = 19 h`)** rather than covalent BTK inhibitors.