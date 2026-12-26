<!-- task_key=deep_red_team:rock2_CHEMBL5219660:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: JT-001 (`CHEMBL5219660`) — ROCK2 (`CHEMBL2973`) / NLRP3

**Verdict: `DOWNGRADE_RISK`** *(with concurrent **Active Composition-of-Matter Patent Block**)*  
**Candidate:** JT-001 / JT001 (`CHEMBL5219660`, CAS `2238819-65-1`, InChIKey `KWSGPJCQWZMUQM-UHFFFAOYSA-N`)  
**SMILES:** `O=C(Nc1c2c(cc3c1CCC3)CCC2)NS(=O)(=O)c1cnn2c1OCCC2` (`C19H22N4O4S`, MW 402.48 Da, alogP 2.15, TPSA 102.32 Å², HBD 2, HBA 6, RTB 3, QED 0.82)  
**Target Reviewed:** Rho-associated protein kinase 2, ROCK2 (`CHEMBL2973`, docking −10.389 kcal/mol, MD RMSD 1.802 Å)  
**Round 1 Claim Refuted:** *"Oral Phase 3 NLRP3 inflammasome inhibitor — dual anti-inflammaging candidate"*

---

## 1. Executive Summary & Fatal Thesis Collapse

Round 1 misclassified `CHEMBL5219660` as a Phase 3 drug and missed four disqualifying liabilities:

1. **Triple Synonym Collision ("Phase 3" is False):** `CHEMBL5219660` is **strictly preclinical** and has never entered human trials. ChEMBL's `max_phase = 3.0` flag erroneously merges three unrelated drugs sharing the code `JT-001`/`JT001`: (a) **deuremidevir hydrobromide / VV116** (`CHEMBL5314972`, COVID-19 RdRp inhibitor), (b) **Jeil Pharmaceutical's T2DM asset** (`NCT05101135`, `NCT06165965`), and (c) **Jecure/Genentech's unsubstituted NLRP3 lead (`CHEMBL5219660`, "Compound 17")**.
2. **Preclinical Renal Toxicity & Clinical Class DILI (Hy's Law):** `CHEMBL5219660` itself caused **renal toxicity / retrograde nephropathy via parent-drug "ghost crystal" precipitation** in cynomolgus monkeys at ≥100–300 mg/kg/day (14 days; `PMID:36279149`). Its optimized clinical successor, **GDC-2394** (`CHEMBL5219789`, Tanimoto 0.6885), eliminated renal crystallization but was **permanently terminated in Phase 1 (`ISRCTN15492429`)** after **2/9 participants (22%) in the DDI cohort developed Grade 4 Hy's Law DILI** plus 1/9 Grade 2 ALT elevation (`PMID:37350225`, `PMC10499406`).
3. **Zero Validated ROCK2 Activity:** Neither `CHEMBL5219660`, `GDC-2394`, nor benchmark `MCC950` (`CHEMBL3183703`) has any measured ROCK2 (`CHEMBL2973`) activity in ChEMBL. The putative "dual ROCK2/NLRP3" hypothesis rests solely on *in silico* docking lacking a canonical kinase hinge-binding motif.
4. **Active Composition-of-Matter Patent Block:** Owned by **Genentech, Inc.** (acquired from Jecure Therapeutics) under **`WO2018136890A1`** (`PCT/US2018/014728`) and **granted European patent `EP3571187B1`** (maximum expiry **2038-01-21**).

---

## 2. Clinical Identity Forensics (Synonym De-Confliction)

| Trial ID | Sponsor | Condition / Phase | Status | Actual Molecule | Matches `CHEMBL5219660`? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `NCT05279235`, `NCT05242042` | Vinnerna / JunTop | COVID-19 (Ph 2/3, Ph 3) | TERMINATED | VV116 (`CHEMBL5314972`) | **No** |
| `NCT05341609`, `NCT05582629` | Vigonvita / Vinnerna | COVID-19 (Ph 3) | COMPLETED | VV116 (`CHEMBL5314972`) | **No** |
| `NCT05355077`, `NCT06093230`, `NCT06093308`, `NCT06142201` | Vinnerna | PK / Hepatic / Elderly / RW | WITHDRAWN / COMPLETED / UNKNOWN | VV116 (`CHEMBL5314972`) | **No** |
| `NCT05101135`, `NCT06165965` | Jeil Pharmaceutical | T2DM / JLP-2008 (Ph 3, Ph 1) | UNKNOWN / COMPLETED | Jeil SGLT2i / FDC component | **No** |
| `ISRCTN15492429` | Genentech | Healthy volunteers FIH (Ph 1) | **HALTED (DILI)** | **GDC-2394 (`CHEMBL5219789`)** | Analog only (68.9% sim.) |

*Data curation error flagged:* ChEMBL `CHEMBL5533309` (`CHEMBL5532640`, `PMID:37639823`) erroneously labels JT-001's 63.0 nM IL-1β PBMC IC50 as **"NLRP2"** instead of **NLRP3** (same typo on GDC-2394's 5.0 nM PBMC record).

---

## 3. Patent / Freedom-to-Operate (FTO) & Competitive Landscape

| Patent / Reference | Assignee / Inventors | Filing / Priority | Status & Max Expiry | FTO Relevance to `CHEMBL5219660` |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2018136890A1`** (`PCT/US2018/014728`) | Genentech, Inc. (ex-Jecure); Stafford, Veal, Trzoss, McBride | Filed 2018-01-22; Prior. 2017-01-22 & 2017-04-30 | Published 2018-07-26; PCT family | **Core family** covering pyrazolo[5,1-*b*][1,3]oxazine sulfonylurea NLRP3/IL-1 inhibitors |
| **`EP3571187B1`** (`18704341.9`) | Genentech, Inc. | Filed 2018-01-22 | **GRANTED** 2023-11-22; Exp. **2038-01-21** | **Hard BLOCK (EU)** — ~11 yrs term remaining (before any SPC) |
| **`AU2018210525B2`**, **`UA126675C2`** | Genentech, Inc. | PCT/US2018/014728 national phases | **GRANTED** | **Hard BLOCK** in AU/UA national jurisdictions |
| US national-phase counterpart | Genentech, Inc. | Priority 2017-01-22 | *Not verified by grant # in primary snapshot* | **High risk** — counsel must pull US prosecution docket before any spend |
| `WO2016131098A1` | Inflazome / Univ. Queensland | Earlier priority (2015–2016) | Prior art / family active | Establishes hexahydro-*s*-indacene sulfonylurea prior art; crowds design-around |

*Landscape:* Even without IP barriers, safer second-generation NLRP3 inhibitors lead the clinic—e.g. **selnoflast** (RO7486967, Roche; `NCT07448038`), **VTX3232** (`NCT06771115`), **NT-0796** (Rezera), and **DFV890** (`NCT06031844`) (`PMID:40374417`, `PMID:42515785`). For ROCK2 fibrosis/inflammaging, **belumosudil** (ROCK2 IC50 ~100–105 nM vs ROCK1 ~24 µM) is already FDA-approved.

---

## 4. ChEMBL Close-Analog Selectivity & SAR (`>= 0.70` Tanimoto + Key Series Neighbors)

ChEMBL similarity search at ≥70% returns **only 2 compounds** (`CHEMBL5219660` itself and `CHEMBL5418177`). Expanding to ≥50% (30 hits) exposes the full Genentech/Jecure SAR (`CHEMBL5214989`, `PMID:36279149`):

| ChEMBL ID | Name / Structural Change | Sim. | MW / alogP | hPBMC NLRP3 IC50 | Other Key Data / LLE |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL5219660`** | **JT-001 (Cpd 17)**; unsubstituted oxazine | 100% | 402.48 / 2.15 | **63.0 nM** (`pIC50 7.20`) | hWB IC50 1,210 nM, IC90 6,490 nM; **LLE 5.05**; cyno renal ppt. |
| `CHEMBL5418177` | Cyclobutaindane (`CCC3`→`CC3` strained 4-ring) | **96.1%** | — | 200.0 nM (THP-1 IL-1β) | `CHEMBL5390258` (`PMID:37879043`); 3.2× potency drop; no PK/tox |
| `CHEMBL5219182` | Oxazine O → CH2 (pyrazolo[1,5-*a*]pyridine) | 69.6% | — | 410.0 nM | 6.5× loss; confirms oxazine O contributes to binding/polarity |
| **`CHEMBL5219789`** | **GDC-2394** (`(S)`-6-NHMe-oxazine; `NDRARVKETDZHBS-AWEZNQCLSA-N`) | 68.9% | 431.52 / 1.35 | **5.4 nM** (`pIC50 8.27`) | hWB IC50 400 nM, IC90 1,470 nM; **LLE 6.92**; **Halted Ph 1 DILI** |
| `CHEMBL5219210` | `(R)`-6-NHMe distomer of GDC-2394 | 68.9% | 431.52 / 1.35 | 1,400 nM | **259-fold** eutomer/distomer selectivity ratio |
| `CHEMBL5220779` | `(R/S)`-6-NMe2-oxazine | 67.7% | — | 13.0 nM | Retains potency; same toxicophore |
| `CHEMBL5219385` | 6-CH2NMe2 homolog | 67.2% | — | 2,400 nM | 444× loss vs GDC-2394 |
| `CHEMBL3183703` | **MCC950** (furan-2-yl sulfonylurea benchmark) | 50.0% | — | — | **CA2 IC50 11,000 nM** (`CHEMBL205`, `PMID:34003636`); Ph 2 RA liver tox |

**ROCK2 (`CHEMBL2973`) & Off-Target Selectivity:** Zero measured ROCK2 records exist for `CHEMBL5219660` (40 total activities in `CHEMBL5214989`/`CHEMBL5532640`) or `CHEMBL3183703` (MCC950). In ChEMBL, MCC950 shows negligible thermal shifts across 6 kinases (ΔTm 0.25–1.24 °C: `CHEMBL2828`, `CHEMBL301`, `CHEMBL262`, `CHEMBL4040`, `CHEMBL4722`, `CHEMBL1862`). Docking of JT-001 at ROCK2 residues (`MET169_A` hinge, `LYS121_A`, `ASP232_A`, P-loop `ILE98_A/GLY99_A/ARG100_A`) is an unvalidated anionic sulfonylurea–active-site mimic without experimental kinase counter-screening. Notably, GDC-2394 is >3,700× selective vs NLRC4 (`IC50 > 20,000 nM`, `CHEMBL4630857`), confirming NACHT-pocket specificity.

---

## 5. Structural Alerts, Reactive Metabolites & Assay Interference

*(RDKit unavailable locally; manual medicinal-chemistry SMARTS inspection performed.)*
- **PAINS / Fluorescence Quenching:** Negative. No rhodanine, catechol, quinone, Michael acceptor, or extended chromophore.
- **Colloidal Aggregation:** Low risk at nM range; anionic sulfonylurea (pKa ~5) at pH 7.4 with moderate alogP (2.15) and neutral-pH kinetic solubility 102 µM (`CHEMBL5217814`). However, **steep pH-dependent precipitation** occurs at acidic renal pH (`PMID:36279149`).
- **Brenk / Reactive Metabolite Alerts (CRITICAL):**
  1. **Cleavable Sulfonylurea → Primary Arylamine (`1,2,3,5,6,7-hexahydro-s-indacen-4-amine`, MW 173.25):** Classic **aniline mutagenicity (Ames) & idiosyncratic DILI alert** (*N*-hydroxylation → nitroso/hydroxylamine → covalent protein adducts). Directly detected in humans dosed with GDC-2394 (`PMC10499406`): long **t1/2 ~36–49 h**, **accumulation ratio 4.3× (300 mg BID) and 6.1× (900 mg BID)**, Day 7 predose **65.8–158 ng/mL (380–912 nM total)**. Uncharacterized in humans for JT-001 but structurally identical.
  2. **Benzylic C–H Oxidation:** Four benzylic methylene carbons on the hexahydro-*s*-indacene ring represent primary CYP hydroxylation/bioactivation sites.
  3. **Sulfonylurea CA2 Cross-Reactivity:** Class risk exemplified by MCC950 inhibiting carbonic anhydrase 2 (`CHEMBL205`, IC50 11 µM, `PMID:34003636`), unprofiled for `CHEMBL5219660`.

---

## 6. PK, Free-Concentration Math & Clinical Safety Margins

### A. Preclinical ADMET (`CHEMBL5219660`, `CHEMBL5214989`, `PMID:36279149`)
- **Species IV PK (1 mg/kg):** Low CL and low Vdss across species—mouse CL 1.3 mL/min/kg, Vdss 0.2 L/kg, t1/2 1.9 h, F 18%; rat CL 2.4, Vdss 0.2, t1/2 1.1 h, F 30%; dog CL 1.0, Vdss 0.2, t1/2 2.9 h, F 28%; cyno CL 1.3, Vdss 0.08 L/kg, t1/2 1.4 h, F 17%. Human hepatocyte CL `<6.2 mL/min/kg`; MDCK Papp `1.8 × 10^-6 cm/s`.
- **Binding & Potency:** Human PPB **98.6% (`fu = 0.014`)**; rat 98.6%, mouse 99.1%, dog 95.5%, cyno 96.0%. Human PBMC IC50 = **63.0 nM**; human whole blood (hWB) IC50 = **1,210 nM** (487 ng/mL), IC90 = **6,490 nM** (2,612 ng/mL). If corrected by GDC-2394's blood:plasma ratio (~0.6; `PMC10499406`), required **plasma IC90 ≈ 10,817 nM (4,353 ng/mL total; ~151 nM free)**—**4.2× higher** total exposure than GDC-2394's clinical plasma IC90 (~1,100 ng/mL, 2.55 µM)!
- **In Vitro Safety:** hERG `4.1% @ 1 µM`, `9.7% @ 10 µM` (`CHEMBL240`, Hill=1 est. IC50 ≈ 93 µM; >600× vs 151 nM free IC90). Human hepatocyte cytotoxicity `IC50 > 100 µM` (`CHEMBL613690`)—**demonstrably failed to predict human clinical DILI in this class.**

### B. Clinical Benchmark PK/PD & Free-Concentration Math — GDC-2394 (`CHEMBL5219789`, MW 431.52, Human `fu = 0.044`, `PMC10499406` Table 3)

| Cohort (`ISRCTN15492429`) | Mean Cmax,total (ng/mL / µM) | AUC (h·ng/mL) | t1/2 (h) | Cmax,u (µM) | Cmax,u / hPBMC IC50 (5.4 nM) | Cmax,total / Clin. Plasma IC90 (2.55 µM) | Observed Safety Outcome |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| SAD 150 mg (n=6) | 8,110 / 18.8 | 54,000 (inf) | 4.1 | 0.83 | 153× | 7.4× | Well tolerated; >97% IL-1β inh |
| SAD 450 mg (n=6) | 22,900 / 53.1 | 138,000 (inf) | 5.8 | 2.34 | 432× | 20.8× | Well tolerated; >97% IL-1β inh |
| SAD 900 mg (n=6) | 50,400 / 116.8 | 317,000 (inf) | 6.8 | 5.14 | 952× | 45.8× | Well tolerated; >99% IL-1β inh |
| SAD 1800 mg (n=6) | 101,000 / 234.1 | 739,000 (inf) | 8.6 | **10.30** | 1,907× | 91.8× | Well tolerated; ~1× hERG test conc (10 µM) |
| MAD 300 mg BID D7 (n=6) | 16,400 / 38.0 | 92,200 (tau) | 4.2 | 1.67 | 310× | 14.9× | AR 1.1×; indacenyl amine AR 4.3× |
| **MAD 900 mg BID D7 (n=6)** | **51,000 / 118.2** | 327,000 (tau) | 6.7 | **5.20** | 963× | 46.4× | AR 1.1×; indacenyl amine 65.8–158 ng/mL (AR 6.1×) |
| **DDI 900 mg BID + midazolam (n=9)** | ~MAD 900 mg BID | — | — | ~5.20 | ~963× | ~46.4× | **2× Grade 4 Hy's Law DILI (D18, D20); 1× Gr 2 ALT (D11) → HALTED** |

*Translational note:* No CYP3A4 induction occurred (midazolam GMR within 80–125%; 4β-HC unchanged; `PMID:38811156`). Note **chronic vs pulse feasibility**: short t1/2 (~4–9 h for GDC-2394; 1.1–2.9 h preclinical for JT-001) forces **BID dosing** for sustained IL-1β/IL-18 suppression—maximizing continuous hepatic exposure to the accumulating indacenyl amine metabolite (**t1/2 36–49 h**). Crucially, DILI occurred at **Day 18–20** despite clean 14-day rat/cyno tox—eliminating any "short pulse" safety assumption without biomarker-gated trials. Note also projected **JT-001 Cmax,u** would need to reach ~151 nM free (**~4,353 ng/mL total** plasma IC90) with 4.2× higher total burden per unit target coverage than GDC-2394, worsening crystalline renal & hepatic load.

---

## 7. Consolidated FTO & Liability Matrix

| Liability Domain | Status | Severity | Key Quantitative Evidence / Action Required |
| :--- | :--- | :---: | :--- |
| Phase / Synonym Integrity | **FALSE "Phase 3"** | **CRITICAL** | Preclinical only; collided with VV116 (`CHEMBL5314972`) & Jeil T2DM `JT-001` |
| Patent / FTO | **BLOCKED (EU/AU/UA)** | **CRITICAL** | Genentech `EP3571187B1` (exp. 2038-01-21), `WO2018136890A1`, `AU2018210525B2` |
| Preclinical Renal Tox | **FAIL (Direct)** | **CRITICAL** | Cyno retrograde nephropathy, parent-drug crystals, ↑BUN @ ≥100–300 mg/kg/d (`PMID:36279149`) |
| Clinical DILI (Class) | **FAIL (GDC-2394)** | **CRITICAL** | 2/9 Grade 4 Hy's Law DILI + 1/9 Gr 2 ALT (`PMC10499406`); MCC950 Ph 2 liver tox |
| Reactive Metabolite / AMES | **HIGH RISK (Unproven)** | **HIGH** | Indacenyl amine (MW 173.25) aniline alert; 6.1× accum., 380–912 nM D7 trough; **requires Ames/MNT + BSEP/reactive-adduct assay** |
| hERG / QT | **LOW–MOD RISK** | LOW | 4.1% @ 1 µM, 9.7% @ 10 µM (`CHEMBL240`); GDC-2394 free Cmax @ 1800 mg hits 10.3 µM (~1× tested) |
| Primary Target (ROCK2) | **UNVALIDATED** | **HIGH** | 0 wet-lab ROCK2 records (`CHEMBL2973`); **must counter-screen ROCK1/ROCK2 + kinome + CA2** |

## 8. Required De-Risking Path (Do Not Advance As-Is)

`CHEMBL5219660` should **not** be advanced for aging/inflammaging repurposing due to (i) active Genentech IP (`EP3571187B1`), (ii) direct monkey renal crystal precipitation, (iii) class-terminating Hy's Law DILI in GDC-2394 (and MCC950) linked to the shared hexahydro-*s*-indacene sulfonylurea core, and (iv) absence of ROCK2 activity. **Only if a de novo non-sulfonylurea / non-indacene-aniline scaffold replacement is pursued** would the following package be justified: (1) enzymatic ROCK2/ROCK1 IC50 (`CHEMBL2973`) + 100-kinase panel + CA2 (`CHEMBL205`) counter-screen; (2) Ames + in vitro micronucleus testing on both parent and cleaved amine; (3) hepatocyte reactive-metabolite trapping (GSH/KCN), BSEP/MRP2/mitochondrial tox, and 3D human liver spheroid DILI profiling; (4) pH 1.5–7.5 solubility profiling to rule out renal precipitation; and (5) full US/EP freedom-to-operate clearance from patent counsel.