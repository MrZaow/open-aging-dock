<!-- task_key=deep_red_team:15pgdh_CHEMBL4541964:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier — ZATOLMILAST (BPN14770, `CHEMBL4541964`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `PATENT_BLOCK`** (hard commercial/clinical FTO block through Oct 2033 core CoM / Apr 2040 polymorphs; plus significant unflagged PK, DDI, GI AE, and docking/structural-alert risks).  
**Review Round:** 3 (`tier_c_promising_followup`, prior verdict `PROMISING_NOVEL`).  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`HPGD`, `CHEMBL1293255`, `UniProt P15428`, PDB `2GDZ`, 1.65 Å).  
**Identity:** `O=C(O)Cc1ccc(Cc2cc(-c3cccc(Cl)c3)nc(C(F)(F)F)c2)cc1` | CAS `1606974-33-7` | `C21H15ClF3NO2` | MW `405.80` g/mol | `ALogP 5.64` (1 Ro5 violation) | `TPSA 50.19 Å²` | `HBD 1`, `HBA 2`, `RotB 5`, 3 aromatic rings | `QED 0.5974` (`0.60` ChEMBL).

---

## 1. Executive Summary & Prior-Round Correction

Zatolmilast (`BPN14770`) is a **genuinely novel computational hit** against 15-PGDH (`0` ChEMBL `CHEMBL1293255` records; `0` EuropePMC hits for `("BPN14770" OR "zatolmilast") AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin")`; max Tanimoto `0.2027` vs. known 15-PGDH ligands). **However, the prior `PROMISING_NOVEL` assessment missed four material liabilities:**

1. **Hard Patent / FTO Block (`PATENT_BLOCK`):** Zatolmilast is **not** an off-patent repurposed drug. It is a proprietary Phase 3 NCE controlled by **Shionogi & Co., Ltd.** (acquired **Tetra Discovery Partners LLC** in 2020) under active composition-of-matter (`US9221843B2`, `EP2912019B1`, `US10093686B2`, `US11401286B2`), salt/polymorph (`US11028050B2`, baseline expiry **2040-04-17**), and formulation (`EP4640219A4`) estates, reinforced by FDA/EMA Orphan designations. Commercial repurposing for 15-PGDH/sarcopenia/aging has **zero FTO** without a Shionogi license.
2. **Phase 3 Primary Misses (May 2026) & Unflagged Elderly GI Safety Signal:** Both pivotal FXS Phase 3 studies—`EXPERIENCE-301` (`NCT05358886`) and `EXPERIENCE-204` (`NCT05163808`)—missed their primary cognitive endpoint (`NIH-TCB CCC`, May 2026), and adolescents (≤17 yr) were discontinued from OLE `EXPERIENCE-302` (`NCT05367960`) in Oct 2026. Worse, in older adults in `PICASSO AD` (`NCT03817684`, posted results), active arms showed **3.2–3.7× higher non-serious AE rates (≥5% threshold)** driven by dose-dependent **nausea (`0% → 5.0% → 5.9%`) and diarrhea (`3.5% → 6.3% → 7.1%`)**, plus 1 SAE of **rhabdomyolysis** (10 mg BID).
3. **Human PK Gap + Anionic Transporter DDI & Acyl-Glucuronide Class Risk:** Quantitative human `Cmax`/`AUC` remain **undisclosed**. Mouse `Cmax,u` (`57–141 nM`) rests on extreme plasma protein binding (`PPB 99.5%–99.8%`, `ALogP 5.64`). Shionogi just completed a Phase 1 **rosuvastatin (BCRP/OATP1B1) DDI study (`NCT07011992`, Aug 2025)** plus hepatic/renal impairment trials (`NCT07018492`, `NCT07012005`, late 2025; results pending). Furthermore, its **α-unsubstituted phenylacetic acid (`-CH2-COOH`)** carries a classic **reactive 1-*O*-acyl-β-D-glucuronide / DILI class alert**.
4. **Weak Catalytic Anchoring & Unavoidable PDE4D Confounding:** Docking (`-10.36 kcal/mol`, MD `-31.91 kcal/mol`, RMSD `1.787 Å`) engages substrate residue `GLN148` and hydrophobic tunnel residues, **but misses catalytic `TYR151` (proton acceptor) and `SER138`** (`UniProt P15428`). Any viable 15-PGDH engagement at clinical exposure would simultaneously saturate **PDE4D7/PDE4D3 (`IC50 = 7.4–7.8 nM`)**, confounding aging/muscle biology.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

| Patent / Filing | Assignee / Applicant | Scope & Title | Filing / Priority Date | Grant Date | Baseline Expiry (Pre-PTE/PTA) | FTO Impact on 15-PGDH Repurposing |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`WO2014066659`** (`PCT/US2013/066645`) | Tetra Discovery Partners LLC | *Heteroaryl inhibitors of PDE4* (core PCT family) | Filed `2013-10-24` (Prio `2012-10-25`) | PCT pub | National phases | Establishes global priority blocking third-party CoM claims |
| **`US9221843B2`** | Tetra Discovery Partners LLC | *Heteroaryl inhibitors of PDE4* (core US CoM) | Eff. filing `2013-10-24` | `2015-12-29` | **`2033-10-24`** *(up to ~2038 w/ PTE)* | **HARD BLOCK:** Dominates zatolmilast API & any 15-PGDH method-of-use |
| **`US10093686B2`** | Tetra Discovery Partners LLC | *Heteroaryl inhibitors of PDE4* (US cont.; incl. Ex. 142) | Filed `2017-08-18` (Prio chain `2012-10-25`) | `2018-10-09` | **~`2033-10`** *(check TD/PTA)* | **HARD BLOCK:** Active US continuation coverage |
| **`EP2912019B1`** (`EP13848739.2`) | Tetra Discovery Partners LLC | *Heteroaryl inhibitors of PDE4* (EU grant from `WO2014066659`) | Filed `2013-10-24` | Granted EP | **`2033-10-24`** *(+SPC if approved)* | **HARD BLOCK:** EU CoM barrier across validated states |
| **`US11028050B2`** | Tetra Discovery Partners, Inc. | *Salts and polymorphs of a PDE4 inhibitor* | Filed `2020-04-17` (Prio Apr 2019) | `2021-06-08` | **`2040-04-17`** | **HARD BLOCK:** Extends solid-state/salt protection through 2040 |
| **`US11401286B2`** (`CHEMBL5729229`) | Tetra Discovery Partners LLC | *Heteroaryl inhibitors of PDE4* | Filed `2020-02-04` (Prio Sep 2013) | `2022-08-02` | **~`2034`** *(check TD/PTA)* | Active continuation/analog claim family (incl. close analogs) |
| **`EP4640219A4` / `A1`** | Shionogi & Co., Ltd. | *Capsule or granules containing PDE4 inhibitor* | Shionogi filing (pub 2026) | Pending EP | **~2040s** (if granted) | Secondary oral-formulation evergreening barrier |
| **Regulatory Exclusivities** | Shionogi / Tetra | FXS: **FDA Orphan, Fast Track, Rare Pediatric Disease; EMA Orphan** | Active (unapproved) | — | **7 yr US ODE / 10 yr EU OMP** post-FXS approval | Blocks generic entry post-approval; adds PTE leverage |

* **15-PGDH Prior Art:** No patent or peer-reviewed paper linking zatolmilast to `15-PGDH`/`HPGD` was found (distinct from **Epirium Bio / Stanford / Case Western** scaffolds such as `SW033291` [`CHEMBL4061483`] and `MF-300`). Generic/solid-state process interest by Assia Chemical Industries (late 2026) confirms commercial tracking of zatolmilast IP.
* **Commercial vs. Research Reality:** Despite FXS Phase 3 primary misses (`EXPERIENCE-301/204`), Shionogi has **not** shelved the asset (`EXPERIENCE-302` adults active; Jordan's Syndrome Phase 2 `NCT06717438` active; 3 Phase 1 pharmacology studies finished in 2025). Any 15-PGDH method-of-use claim would be **dominated by Shionogi's CoM estate** until at least 2033–2040. Note: in vitro biochemical screening in academic/research settings may proceed under research exemption, but clinical/commercial translation requires **either a Shionogi license or scaffold design-around**.

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto) & SAR Flags

Querying ChEMBL v36 (`similarity >= 0.70`, confirmed down to `0.60`) returned **only 3 close analogs**—all from patent **`CHEMBL5729229` (`US11401286B2`)**, **zero** with 15-PGDH data:

| ChEMBL ID | Tanimoto | Modification vs. Zatolmilast (`-CH2COOH`) | `PDE4D7` (`CHEMBL288`) | `PDE4B1` (`CHEMBL275`) | Key Medicinal Chemistry / Assay Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL4541964`** | `1.00` | Parent phenylacetic acid (`-CH2COOH`) | **`7.8 nM`** (`PMID: 31013090`); `>1,000 nM`* | **`2,013 nM`** (`PMID: 31013090`); `>1,000 nM`* | *Discrepancy in `US11401286B2` patent row vs. 4 peer-reviewed docs (`7.4–8.0 nM`) |
| **`CHEMBL5845675`** | **`0.82`** | Primary amide (`-CH2CONH2`) | `>1,000 nM`* | **`<1,000 nM`**\* | Apparent **selectivity flip toward PDE4B** (emetic/inflammatory isoform!) |
| **`CHEMBL5776627`** | **`0.77`** | Methyl ester (`-CH2COOCH3`) | `>1,000 nM`* | `>1,000 nM`* | Loss of potency on both PDE4D/4B in patent assay |
| **`CHEMBL5912453`** | **`0.73`** | Primary alcohol (`-CH2CH2OH`) | `>1,000 nM`* | **`<1,000 nM`**\* | Apparent **selectivity flip toward PDE4B** upon acid neutralization |

*\*Coupled NADH/myokinase/PK/LDH fluorescence assay (Ex 355 / Em 460 nm) in `CHEMBL5729229`; treat binned `<1,000 / >1,000 nM` values cautiously because parent zatolmilast itself displays `>1,000 nM` there vs. `7.4–7.8 nM` in `PMID: 31013090` (`CHEMBL4396869`) / `PMID: 34042442` / `PMID: 36809706`.*

**Critical Design-Around Trap:** Attempting to eliminate the carboxylic acid's **acyl-glucuronide/OATP1B1** risk via neutral amide/alcohol bioisosteres risks **re-engaging PDE4B**, reversing the allosteric selectivity (`225×` PDE4D vs. PDE4B in `CHEMBL4397196`) responsible for zatolmilast's improved emetic window.

**Off-Target ChEMBL Screen (`CHEMBL4541964`, 104 records):**
* **Primary target (`PMID: 31013090`):** Activated dimeric human `PDE4D7 S129D IC50 = 7.8 nM` (`Imax 90.2%`), `PDE4D3 S54D = 7.4 nM` (`Imax 89.0%`), monomeric `PDE4D2 = 127 nM`, basal WT `PDE4D7 = 1,018 nM`, `ΔUCR2 = 6,561 nM`. Species gap: WT mouse `PDE4D7 S129D = 133 nM` vs. humanized mouse `S129D/Y271F = 2.9 nM` (`PMID: 30131563`, `PMID: 35144038`).
* **EUbOPEN DSF Thermal Shift (`CHEMBL5724796`, 2024):** **`BRD4 ΔTm = -4.37 °C`** (`CHEMBL1163125`), `Aurora A = -2.1 °C` (`CHEMBL4722`), `GSK-3β = -1.53 °C` (`CHEMBL262`), `CDK2 = +1.64 °C` (`CHEMBL301`). Large negative `ΔTm` is **not** validated inhibition, but signals **protein destabilization / nonspecific lipophilic binding risk** (`ALogP 5.64`).

---

## 4. Quantitative PK, Free-Concentration Math & Clinical Safety Audit

### A. Preclinical-to-Human Exposure & Free-Concentration (`Cmax,u`) Math
* **Preclinical PK (`PMID: 31013090`):** Oral `%F` = `82%` (mouse), `80%` (rat, dog); C57Bl6 mouse `t1/2 = 10.0 h`, `BPR = 0.45`; microsome stability `88%` parent remaining (`1 µM`, H/D/M/R); `MDCK-MDR1` A→B `53 × 10⁻⁶ cm/s` (efflux ratio reported `1.3`; note B→A row `1.0 × 10⁻⁶ cm/s` implies a ChEMBL transcription inconsistency); pH 7.4 kinetic solubility `95 µM` (`CHEMBL4397248`).
* **Plasma Protein Binding:** `99.5%` (`fu = 0.005`) in ChEMBL across H/D/M/R; Gurney et al. (ACS) reports **`>99.5%–99.8%`** (`fu = 0.002–0.005`).
* **Human Clinical Dose:** `25 mg BID` (`50 mg/day`; `0.417 mg/kg` single dose in 60 kg adult). FDA BSA scaling (`Km` human 37 / mouse 3 = `12.33×`) gives mouse-equivalent single dose **`~5.1 mg/kg`**, spanning the ICR mouse `3–10 mg/kg po` bracket (`HED = 14.6–48.6 mg`). Human `t1/2` is ~`8–10 h`, **but exact human `Cmax`/`AUC` remain unpublished** (even `PMID: 39488698`, *Mol Autism* 2024, reports only serum-concentration/N1-ERP correlation `ρ = 0.396, p = 0.055`, no absolute `ng/mL` table).

| Parameter / Target | Potency (`IC50` / `Ki`, nM) | Mouse `Cmax,u` @ `0.3 mg/kg` (`1.89 nM`†) | Mouse `Cmax,u` @ `3–10 mg/kg` (`141.3 nM`†; `56.5 nM`‡) | Ratio (`Cmax,u / IC50`, @ `141.3 nM`) | Fractional Engagement at `Cmax,u = 141.3 nM` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Human `PDE4D7` S129D** | `7.8 nM` (`Imax 90.2%`) | `0.24×` | `18.1×` (`7.2×`‡) | **`18.1×`** | **`94.8%` occ.** (~`85.5%` inhib.) |
| **Human `PDE4D3` S54D** | `7.4 nM` (`Imax 89.0%`) | `0.26×` | `19.1×` (`7.6×`‡) | **`19.1×`** | **`95.0%` occ.** |
| **Human `PDE4D2` (monomer)** | `127 nM` | `0.015×` | `1.11×` (`0.45×`‡) | `1.11×` | `52.7%` occ. |
| **Human `PDE4B1` S133D** | `2,013 nM` | `0.0009×` | `0.07×` (`0.03×`‡) | `0.07×` | `6.6%` occ. |
| **`hERG` (`CHEMBL240`)** | `>10,000 nM` | `<0.0002×` | `<0.014×` (`<0.006×`‡) | **`>70.8×` margin** (`>177×`‡) | Passes Redfern `>30×` (pending human `Cmax`) |
| **`CYP3A4` (`CHEMBL340`)** | `15,000 nM` | `0.00013×` | `0.0094×` | `106×` margin (`fu`)* | *Total `Cmax 28.3 µM` = **`1.88× IC50`**! |
| **`CYP2C19` / `2C9` / `2D6`** | `43k / >51k / >100k` | `<0.00005×` | `<0.0033×` | `304× / >361× / >708×` | Low unbound DDI risk |
| **15-PGDH (Required!)** | **Unknown (untested)** | Needs **`≤1.9 nM`** | Needs **`≤141 nM`** (`≤57 nM`‡) | For ≥50% peak engagement | For ≥80%: **`≤35 nM`** (`≤14 nM`‡) |

*† `fu = 0.005` (`PPB 99.5%`); `0.3 mg/kg` total `Cmax = 377.03 nM` (`CHEMBL4397254`); `3–10 mg/kg` total `Cmax = 28,265.16 nM` (`CHEMBL4397255`). ‡ Sensitivity at `fu = 0.002` (`PPB 99.8%`). Benchmark 15-PGDH inhibitor `SW033291` (`CHEMBL4061483`): `Ki = 0.1 nM`, `IC50 = 1.23–2.53 nM`.*

* **Chronic vs. Pulse Feasibility:** `t1/2 ~8–10 h` supports BID chronic dosing, **but** prolonged `PDE4D` blockade (`18×` over `IC50` at peak) prevents decoupling any 15-PGDH muscle/aging benefit from CNS/peripheral cAMP modulation (`PMID: 39125619`).

### B. Clinical Safety, DDI & Structural Toxicity Audit
* **ClinicalTrials.gov (14 trials; 2 with posted AE tables):**
  * **`NCT03569631` (FXS Ph2 crossover, `25 mg BID × 12 wk`, n=30, `PMID: 33927413`):** Clean separation—SAE `1/30` (infective bursitis) vs. `0/30` placebo; other AEs ≥5%: `5/30` (vomiting `3/30`, URTI `2/30`) vs. `6/30` placebo (vomiting `2/30`, URTI `3/30`, diarrhea `2/30`).
  * **`NCT03817684` (`PICASSO AD`, elderly early AD, `13 wk`, n=255; safety n=251):** **Dose-dependent GI excess NOT flagged in prior round**—other AEs (≥5% threshold): **`9/80` (`11.3%`)** at `10 mg BID` (diarrhea `5`, nausea `4`), **`11/85` (`12.9%`)** at `25 mg BID` (diarrhea `6`, nausea `5`) vs. **`3/86` (`3.5%`)** placebo (diarrhea `3`, nausea **`0`**). SAEs: `10 mg BID` (`2/80`: **cholecystitis `1`, rhabdomyolysis `1`** [CT.gov spelling: *"Rhabdomyolsis"*]), `25 mg BID` (`2/85`: presyncope `1`, femoral neck fracture `1`), placebo (`2/86`: diverticulitis `1`, influenza `1`). Single rhabdomyolysis case is *not* causal proof, **but warrants statin-DDI vigilance** given `NCT07011992`.
  * **`NCT05358886` (`EXPERIENCE-301`, n=171) & `NCT05163808` (`EXPERIENCE-204`, n=163):** Completed Jul–Sep 2025; May 2026 topline missed primary `NIH-TCB CCC` (adult secondary caregiver NRS hit); reported generally safe/well tolerated (no posted CT.gov AE tables yet). Oct 2026: adolescents discontinued from `NCT05367960` OLE (lack of efficacy signal), adults continue.
  * **Pending Late-2025 Phase 1 Risk-Signal Trials (no posted results):** **`NCT07011992`** (rosuvastatin **BCRP/OATP1B1** DDI, n=12, comp. `2025-08-07`), **`NCT07018492`** (hepatic impairment, n=32, comp. `2025-11-26`), **`NCT07012005`** (severe renal impairment, n=14, comp. `2025-12-15`).
* **AMES / hERG / DILI / QT / Vascular:** Ames bacterial mutagenicity: **`Non-Toxic`** (`CHEMBL4397250`); `hERG IC50 > 10 µM` (`CHEMBL4397249`); ferret (`≤30 mg/kg`) and cynomolgus (`≤50 mg/kg`) emesis: **`Non-Toxic`** (mouse ketamine/xylazine surrogate annotated `Toxic` at high dose, low potency per `PMID: 30131563`). **Missing public data:** formal TQTc study outcome, human DILI/ALT-AST tables, covalent binding, and human **acyl-glucuronide stability**.
* **Assay Interference & Structural Alerts:** `0` ChEMBL structural alerts, `0` drug warnings, **no PAINS motif** (diarylmethylpyridine carboxylic acid). However, **two non-PAINS alerts apply:** (1) **α-unsubstituted phenylacetic acid** → UGT2B7 **1-*O*-acyl-β-D-glucuronide** formation, acyl migration, and idiosyncratic DILI class risk (cf. ibufenac/diclofenac, *untested publicly* for zatolmilast); (2) **High lipophilicity (`ALogP 5.64`) + `99.5%–99.8%` PPB** → colloidal aggregation, plastic/serum shift, and potential false positives in coupled fluorescence assays (cf. BRD4 `ΔTm -4.37 °C`).

---

## 5. Comprehensive FTO & Liability Matrix

| Risk Dimension | Rating | Evidence & Quantitative Anchor | Required Mitigation / Counter-Screen |
| :--- | :--- | :--- | :--- |
| **Patent / FTO (CoM & Polymorphs)** | **BLOCK** | `US9221843B2` / `EP2912019B1` (`2033-10-24` + PTE); `US11028050B2` (`2040-04-17`); `EP4640219A4`; FDA/EMA Orphan (FXS) | License from Shionogi or scaffold design-around (non-dominated core) |
| **15-PGDH Target Novelty & Pose** | **MEDIUM-HIGH** | `0` ChEMBL/EuropePMC hits; contacts `GLN148` + tunnel (`PDB 2GDZ`), **misses `TYR151`/`SER138`** (`UniProt P15428`) | Direct human 15-PGDH **LC-MS/MS** assay (`PGE2 → 15-keto-PGE2`) + `SW033291` control |
| **Primary-Target Confounding (PDE4D)** | **HIGH** | `PDE4D7/4D3 IC50 = 7.4–7.8 nM` → `18–19×` over `IC50` at mouse `Cmax,u 141 nM` | Parallel PDE4D7/PDE4B1 counter-screen; `Fmr1`/`PDE4D`-null or cAMP-independent readout |
| **Human PK / `Cmax,u` Uncertainty** | **HIGH** | No published human `Cmax`/`AUC`; `PPB 99.5%–99.8%`; 15-PGDH needs `IC50 ≤ 57–141 nM` | Obtain human SAD/MAD PK (`NCT02648672`/`NCT02840279`) & free-fraction-adjusted potency |
| **Transporter DDI (Elderly Statins)** | **MEDIUM-HIGH** | Active Shionogi rosuvastatin DDI study (`NCT07011992`, BCRP/OATP1B1); 1 rhabdomyolysis SAE (`NCT03817684`) | Review `NCT07011992` readout; in vitro OATP1B1/1B3/BCRP `IC50` panel |
| **GI Tolerability (Elderly)** | **MEDIUM** | `PICASSO AD` (`NCT03817684`): nausea `5.0%–5.9%` vs. `0%` placebo; diarrhea `6.3%–7.1%` vs. `3.5%` | Monitor elderly GI dropout / weight loss; test dose-sparing regimens |
| **Reactive Metabolite / DILI** | **MEDIUM** | α-unsubstituted `-CH2COOH` (acyl-glucuronide class alert); hepatic trial `NCT07018492` pending | Quantify UGT2B7 acyl-glucuronide `t1/2` (pH 7.4 buffer) & hepatocyte covalent binding |
| **Cardiovascular / QT / hERG** | **LOW-MED** | `hERG IC50 > 10 µM` (`>71×` mouse `Cmax,u`); no TQTc data posted | Confirm human TQTc / `Cmax,u` safety margin (`>30×` Redfern) |
| **Genotoxicity (AMES)** | **LOW** | Bacterial mutagenicity `Non-Toxic` (`CHEMBL4397250`, `PMID: 31013090`) | Confirm ICH S2(R1) micronucleus data before chronic aging use |
| **Assay Interference / Aggregation** | **MEDIUM** | No PAINS, but `ALogP 5.64`, `95 µM` solubility, BRD4 `ΔTm -4.37 °C` | Include **0.01% Triton X-100**, avoid NADH fluorescence alone; confirm by SPR/ITC |
| **Clinical Program Momentum** | **HIGH RISK** | FXS Ph3 `EXPERIENCE-301/204` missed primary (May 2026); `PICASSO AD` missed primary | Monitor Shionogi regulatory decision (licensing leverage, but commercial risk) |

---

## 6. Recommended Next Action

**Do NOT advance zatolmilast as a direct clinical repurposing candidate (`PATENT_BLOCK`).** Restrict any investment to (1) **a low-cost, research-exempt, detergent-controlled LC-MS/MS human 15-PGDH enzymatic assay** (benchmark `SW033291`, `CHEMBL4061483`) **solely to test whether this diarylmethylpyridine scaffold inhibits 15-PGDH with `IC50 ≤ 150 nM`**; (2) if active, pursue **scaffold-hopping / bioisostere design-around** outside `US9221843B2`/`US11028050B2` that *replaces* the α-unsubstituted phenylacetic acid *and* dials **out** PDE4D/4B binding (avoiding the amide/alcohol PDE4B-flip seen in `CHEMBL5845675`/`CHEMBL5912453`)—or monitor Shionogi post-FXS strategic decisions for out-licensing after `NCT07011992`/`NCT07018492`/`NCT07012005` results post.