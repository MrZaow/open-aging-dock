<!-- task_key=pk_cmax_audit:rock2_BROAD_00742 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-pro) -->

# Clinical PK & Free-Exposure Audit: BMS-626529 (Temsavir / Fostemsavir) vs. ROCK2 (`CHEMBL2973`)

**Task:** `pk_cmax_audit:rock2_BROAD_00742` | **Candidate:** `BROAD_00742` (BMS-626529, **temsavir**) | **Verdict:** **`PK_REACHABLE_CHRONIC`** *(conditional on peripheral target, experimental biochemical potency `IC50 ≤ 100–250 nM`)*

---

## 1. Executive Summary & Chemical/Regulatory Identity Reconciliation

**BMS-626529** (**temsavir**, `CHEMBL3301620`, InChIKey `QRPZBKAMSFHVRW-UHFFFAOYSA-N`, CAS `701213-36-7`) is a first-in-class HIV-1 gp120 attachment inhibitor whose clinical phase is **Marketed (Phase 4)** when delivered as its oral phosphate-ester prodrug **fostemsavir tromethamine** (BMS-663068 / GSK3684394; free acid `CHEMBL3301594`, MW `583.50 g/mol`, CAS `864953-29-9`; tromethamine salt `CHEMBL3301598`, MW `704.63 g/mol`, CAS `1173097-76-1`; brand **Rukobia**). The input JSON lists `Phase 3` (and ChEMBL tags temsavir itself as `max_phase: 2.0`), reflecting active moiety vs. prodrug database indexing: **Rukobia** received **US FDA approval on July 2, 2020** (NDA 212950; openFDA label `effective_time` `2024-02-13`) and **EMA authorization on February 4, 2021** for heavily treatment-experienced (HTE) adults with multidrug-resistant HIV-1, supported by the Phase 3 **BRIGHTE** trial (`NCT02362503`; `PMID:32212519`, `PMID:33128903`).

**Key Translational Finding:** At the approved chronic oral regimen (**600 mg ER tablet PO BID**, equivalent to **486.9 mg temsavir BID** / `973.8 mg/day`), temsavir achieves steady-state **total `Cmax = 1,770 ng/mL` (`3.74 µM`)** and **unbound `Cmax,u = 205.3 ng/mL` (`433.6 nM`, `fu = 0.116`)**, with **`Cavg,u = 263.4 nM`** and **`C12,u = 117.1 nM`**. Free exposure exceeds `100 nM` continuously across the 12 h dosing interval (`54–81%` fractional occupancy) with proven multi-year tolerability and a **`50.5×` hERG safety margin** (`hERG IC50 = 21.9 µM`, `CHEMBL4715822`). However, repurposing for **ROCK2** carries **three critical gates**: (1) **zero experimental ROCK2 bioactivity exists** in ChEMBL (`CHEMBL3301620`, 171 records) or literature; (2) docking potency must validate at **`≤100–250 nM`** (`1 µM` gives only `0.43×` peak coverage; `10 µM` gives `0.043×`); and (3) **BBB/CNS penetration is poor** due to P-gp/BCRP efflux and high polarity (`TPSA = 126.3 Å²`), restricting any application strictly to **peripheral** ROCK2 indications.

| Property | BMS-626529 (Temsavir, Active Moiety) | Fostemsavir Tromethamine (Prodrug, Rukobia) | Source |
| :--- | :--- | :--- | :--- |
| ChEMBL ID | `CHEMBL3301620` | `CHEMBL3301598` (salt) / `CHEMBL3301594` (free acid) | ChEMBL API |
| Exact Input SMILES Match | Exact match (canonical verified) | Phosphonooxymethyl N-prodrug of temsavir | ChEMBL API |
| Molecular Weight | `473.49 g/mol` | `704.63 g/mol` (salt) / `583.50 g/mol` (free acid) | ChEMBL / FDA Label |
| Physicochemical (ALogP / PSA / HBD / HBA) | `1.63` / `126.31 Å²` / `1` / `8` | `1.17` / `182.21 Å²` / `2` / `11` | ChEMBL API |
| Aqueous Solubility | `22 µg/mL` (pH 4–8); `20 µg/mL` (pH 2–9) | `>250 mg/mL` (pH >3.7) | ChEMBL / FDA Label |
| Known On-Target Potency | HIV-1 gp120 ELISA `IC50 = 14 nM`; `Kd = 0.83 nM` (`t1/2,diss = 7.63 h`); CCR5 B `EC50 = 0.4–1.7 nM` | Inactive prodrug (converted by gut alkaline phosphatase) | FDA Label; `CHEMBL1293311`; `PMID:22547625` |
| ROCK2 (`CHEMBL2973`) Wet-Lab Data | None (`0/171` ChEMBL records); docking `-10.004 kcal/mol`, MD RMSD `1.388 Å`, `-20.59 kcal/mol`, `QED = 0.3448`, `max_tanimoto = 0.2247` | None | ChEMBL API / Task JSON |

---

## 2. Human Clinical Pharmacokinetic Profile (`600 mg ER PO BID`)

All primary human PK values derive from FDA NDA 212950 prescribing information (Tables 4 & 5; openFDA `effective_time 2024-02-13`), EMA EPAR (Feb 2021), and peer-reviewed clinical pharmacology studies (`PMID:26902761`, `PMID:32027457`, `PMID:33368327`, `PMID:40320754`, `PMID:38690782`).

| PK Parameter | Value (CV% or 90% CI) | Conditions / Clinical Notes | Verified Source |
| :--- | :--- | :--- | :--- |
| Standard Oral Dose | `600 mg` fostemsavir ER PO **BID** (`1,200 mg/day`) | `725 mg` tromethamine salt BID = **`486.9 mg` temsavir eq. BID** (`1.028 mmol`); swallow whole | FDA NDA 212950 §2, §11 |
| Dose Proportionality | Proportional to slightly > proportional | Evaluated `600–1,800 mg`; prodrug generally undetectable in plasma | FDA NDA 212950 §12.3 |
| Absolute Bioavailability (`%F`) | **`26.9%`** | `600 mg` ER PO + `100 µg` IV `[13C]`-temsavir (`NCT02805556`); matches `CL / (CL/F) = 17.9 / 66.4 = 27.0%` | FDA Label Table 4; `NCT02805556` |
| `Tmax` (median) | `2.0 h` | Oral ER tablet (fasted); delayed by `2–4.5 h` with high-fat meal | FDA Label Table 4; EMA EPAR |
| Food Effect (`AUC` GMR, fed/fasted) | Standard: **`1.10`** (`0.95–1.26`); High-fat: **`1.81`** (`1.54–2.12`) | Standard ~423 kcal/36% fat; high-fat ~985 kcal/60% fat; label permits with/without food | FDA Label Table 4; `NCT02164045` |
| Gastric pH Effect | Famotidine `40 mg`: `Cmax` `1.01`, `AUC` `1.04`, `Ctau` `0.90` | No clinically meaningful acid-suppression effect | FDA Label Table 7; `NCT02666053` |
| Steady-State `Cmax,total` | **`1,770 ng/mL`** (`39.9%` CV) = **`3,738.2 nM` (`3.738 µM`)** | PopPK in HTE HIV-1 adults, `600 mg` BID | FDA Label Table 5; `PMID:32027457` |
| Steady-State `AUC_tau,total` | **`12,900 ng·h/mL`** (`46.4%` CV) = **`27.24 µM·h`** | `12 h` dosing interval (`AUC_0-24 ≈ 25,800 ng·h/mL`) | FDA Label Table 5 |
| Steady-State `Cavg,total` | **`1,075 ng/mL`** = **`2,270.4 nM` (`2.270 µM`)** | Derived: `AUC_tau / 12 h` | Calculated from FDA Table 5 |
| Steady-State `C12 / Ctrough,total` | **`478 ng/mL`** (`81.5%` CV) = **`1,009.5 nM` (`1.010 µM`)** | Peak-to-trough ratio `= 3.70×` | FDA Label Table 5 |
| Plasma Protein Binding (`%PPB` / `fu`) | **`88.4%`** bound (**`fu = 0.116`**), mainly **HSA** | In vitro sensitivity: `fu = 0.131` (`PMID:29860061`), `fu = 0.185` (`PMID:28266845`) | FDA Label Table 4; ChEMBL |
| Blood-to-Plasma Ratio (`Rb/p`) | **`0.74`** | Partitioning favors plasma over erythrocytes | FDA Label Table 4 |
| Volume of Distribution (`Vss`) | **`29.5 L`** (IV) | Moderate distribution (~0.42 L/kg for 70 kg adult) | FDA Label Table 4 |
| Clearance (`CL` / `CL/F`) | **`17.9 L/h`** (IV) / **`66.4 L/h`** (PO) | `CL_blood = 17.9 / 0.74 = 24.2 L/h`; `E_H ≈ 26.9%` (`Q_H = 90 L/h`); implied `Fa·Fg ≈ 36.8%` | FDA Label Table 4; Derived |
| Elimination Half-Life (`t1/2`) | **`11 h`** (PO ER) vs. `MRT_iv = 1.65 h` (`t1/2,eff ≈ 1.14 h`) | **Flip-flop PK**: apparent oral `t1/2` is ER absorption-rate controlled, not intrinsically slow clearance | FDA Label Table 4; Derived |
| Major Metabolic Pathways | Esterase hydrolysis **`36.1%`**; CYP3A4 oxidation **`21.2%`**; UGT `<1%` | Two predominant circulating **inactive** metabolites: **BMS-646915** (hydrolysis), **BMS-930644** (N-dealkylation) | FDA Label Table 4; EMA EPAR |
| Mass Balance / Excretion (`[14C]` 300 mg) | Urine **`51%`** (`<2%` unchanged); Feces **`33%`** (`1.1%` unchanged) | `84%` total recovery; metabolism-dominated clearance (`<3.1%` intact parent excreted); ~5–6% biliary | FDA Label Table 4; EMA EPAR |
| Efflux / Uptake Transporters | **Substrate:** P-gp, BCRP; **Inhibitor:** OATP1B1/3, BCRP | Caco-2 ER `4.91` (`Papp A→B = 7.62`, `B→A = 37.4×10⁻⁶ cm/s`); ER `3.46 → 1.69` w/ verapamil | FDA §12.3; `PMID:28266845`; `PMID:29860061` |
| BBB / CNS Penetration | **Minimal / Poor** (qualitative; no human CSF ratio published) | P-gp + BCRP substrate + `TPSA 126.3 Å²`; preclinical rat data indicate minimal adult BBB entry (placental transfer positive) | EMA EPAR; FDA §8.1; ChEMBL |

**Absorption & Flip-Flop Insight:** Because `Vss/CL = 1.65 h` yet oral ER `t1/2 = 11 h`, the sustained trough (`478 ng/mL`) depends entirely on the intact extended-release matrix (do **not** crush/chew). Low `E_H (~27%)` combined with `%F = 26.9%` indicates pre-systemic gut-wall loss (`Fa·Fg ≈ 37%`), consistent with apical P-gp/BCRP efflux (`ER = 3.5–4.9`) and intestinal esterase/CYP3A4 extraction. Note that `BMS-626529` contains a **7-azaindole** (`1H-pyrrolo[2,3-c]pyridine`) plus an **α-ketoamide** piperazine benzamide — a kinase hinge-binding-like motif that explains the strong in silico ROCK2 docking score (`-10.004 kcal/mol`) despite low global similarity (`max_tanimoto = 0.2247`).

---

## 3. Explicit Free-Concentration Arithmetic & ROCK2 Target-Engagement Audit

Using **MW = `473.49 g/mol`** (`CHEMBL3301620`), primary conversion factor `nM = (ng/mL ÷ 473.49) × 1,000`:

- **`Cmax,total`:** `1,770 / 473.49 × 1,000 = 3,738.2 nM` (`3.738 µM`)
- **`Cmax,u` (FDA/EMA `fu = 0.116`):** `1,770 × 0.116 = 205.3 ng/mL` → `205.3 / 473.49 × 1,000 =` **`433.6 nM` (`0.434 µM`)**
  *(Sensitivity check: `fu = 0.12` → `448.6 nM`; `fu = 0.131` [`PMID:29860061`] → `489.7 nM`; `fu = 0.185` [`PMID:28266845`] → `691.6 nM`.)*
- **`Cavg,u` (`fu = 0.116`):** `1,075 × 0.116 = 124.7 ng/mL` → **`263.4 nM` (`0.263 µM`)**
- **`C12,u` (`fu = 0.116`):** `478 × 0.116 = 55.4 ng/mL` → **`117.1 nM` (`0.117 µM`)**

### Target-Engagement Ratios (`C_u / IC50`) & Equilibrium Occupancy (`RO = C_u / [C_u + IC50]`)

| Assumed ROCK2 `IC50` | `Cmax,u / IC50` (`RO@peak`) | `Cavg,u / IC50` (`RO@avg`) | `C12,u / IC50` (`RO@trough`) | `Cmax,tot / IC50` *(uncorrected ref.)* | Peripheral Feasibility Assessment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`100 nM` (`0.1 µM`)** | **`4.34×`** (`81.3%`) | **`2.63×`** (`72.5%`) | **`1.17×`** (`53.9%`) | `37.38×` | **Full 24 h coverage above `IC50`** (`600 mg` BID) |
| **`1,000 nM` (`1.0 µM`)** | **`0.434×`** (`30.2%`) | **`0.263×`** (`20.8%`) | **`0.117×`** (`10.5%`) | `3.74×` | **Sub-`IC50` throughout** (weak/partial engagement only) |
| **`10,000 nM` (`10 µM`)** | **`0.043×`** (`4.2%`) | **`0.026×`** (`2.6%`) | **`0.012×`** (`1.2%`) | `0.37×` | **Negligible** (non-viable pharmacologically) |

**Pharmacokinetic Boosting Sensitivity (FDA Label Table 7):** Coadministration with **cobicistat** `150 mg QD` elevates temsavir `Cmax` `1.71×` (`3,027 ng/mL`, **`Cmax,u = 741.5 nM`**), `AUC` `1.93×`, and `Ctau` `2.36×` (**`C12,u = 276.4 nM`**); **DRV/c** gives `Cmax` `1.79×` (**`Cmax,u = 776.2 nM`**) and `Ctau` `2.24×` (**`C12,u = 262.3 nM`**). Even boosted, `IC50 = 1 µM` remains sub-`IC50` at steady-state peak (`0.74–0.78×`). Conversely, **rifampin** reduces `Cmax` to `0.24×` (**`Cmax,u = 104.1 nM`**) and `AUC` to `0.18×` (**contraindicated**).

---

## 4. Safety, Special Populations, Aging Trials & DDI Constraints

- **Cardiac Electrophysiology / hERG Margin:** Thorough QT study (`PMID:32027457`): therapeutic `1,200 mg` BID produced no clinically meaningful `QTcF` shift; supratherapeutic **`2,400 mg` BID** (`4×` MRHD) produced mean **`ddQTcF = 11.2 ms`** (upper 90% CI **`13.2–13.3 ms`**). Exposure-response modeling sets **`7,500 ng/mL` (`15.84 µM` total; `1.84 µM` unbound)** as the threshold keeping upper 90% CI `≤10 ms` (**`4.2×` above `Cmax`**). Whole-cell patch clamp `hERG IC50 = 21,900 nM` (`CHEMBL4715822`, `PMID:29860061`; `17.4%` block in CHO, `CHEMBL4007461`, `PMID:28266845`), giving **`hERG IC50 / Cmax,u = 50.5×`** at `600 mg` BID (`29.5×` with cobicistat; `11.9×` at the `7,500 ng/mL` QTc ceiling). **Label Warning (§5.2, §8.5):** older adults may be more susceptible to drug-induced QT prolongation; avoid combining with Torsade-risk drugs.
- **General / Hepatic / Renal Tolerability & Organ Impairment:** Most common ADR in BRIGHTE (`≥5%`) was **nausea**; elevated transaminases occurred more frequently in **HBV/HCV co-infection** (§5.3). No carcinogenicity in 2-yr rat (`5–16×` MRHD) or 26-wk mouse studies; non-genotoxic (§13.1). Phase 1 **renal impairment / ESRD (`NCT02674581`, n=30)** and **hepatic impairment Child-Pugh A–C (`NCT02467335`, n=52)** (`PMID:33368327`) showed **no clinically relevant change in total or unbound PK**; **no dose adjustment needed** (hemodialysis clears `12.3%` in 4 h). PopPK up to age `73 y` showed no clinically relevant age effect (§12.3), though `≥65 y` data remain limited (§8.5).
- **Aging-Relevant DDIs:** In vitro CYP `IC50 ≥ 25 µM` (CYP1A2/2B6/2C8/2C9/2C19/2D6/3A4, ChEMBL) and PBPK confirms **no metformin/OCT/MATE dose adjustment** (`PMID:38988092`). However, temsavir **inhibits OATP1B1/3 & BCRP**: **rosuvastatin `10 mg`** `Cmax` rises **`1.78×`**, `AUC` **`1.69×`** (FDA Table 6); **ethinyl estradiol** `AUC` rises **`1.40×`** (cap `≤30 µg/day`). **Contraindicated** with strong CYP3A inducers (rifampin, carbamazepine, phenytoin, enzalutamide, mitotane, St. John's wort).
- **ClinicalTrials.gov Aging / Inflammation Landscape (26 unique records):** No trials target ROCK2, fibrosis, or primary aging/longevity directly. However, **two trials directly probe chronic inflammation / cardiovascular comorbidity (via sgp120 blockade)**:
  - **`NCT07030920`** (*Phase 2/IIb, RECRUITING, n=150, CHUM*): Rukobia **`600 mg QD`** × 24 mo added to ART in HIV with **cardiovascular risk factors**; primary endpoint: **uncalcified coronary plaque volume** by CCTA (targets inflammaging/comorbidity/frailty hypothesis).
  - **`NCT05220358`** (*Phase 4 RECOVER, ACTIVE_NOT_RECRUITING, n=25*): `600 mg` BID for CD4/CD8 immune restoration in immunologic non-responders.
  - **BRIGHTE (`NCT02362503`, n=371, Phase 3)** post-hoc Week 96 biomarker analysis (**`PMID:39233711`**) observed reductions in **sCD14 (`-738.2 µg/L`)**, **sCD163 (`-138.0 µg/L`)**, and **D-dimer (`-0.099 mg/L FEU`)**, plus CD4+ `+205 cells/mm³` and CD4+/CD8+ `+0.24`. Note low-dose ER development trials (`NCT04757974`, `NCT02859259`) and ongoing reservoir/access trials (`NCT07053384`, `NCT04648280`, `NCT07393659`).

---

## 5. Verdict & Translational Next Steps

**Verdict: `PK_REACHABLE_CHRONIC`** — At the approved, chronically tolerated **fostemsavir 600 mg ER PO BID** regimen, temsavir sustains **`Cmax,u = 433.6 nM`**, **`Cavg,u = 263.4 nM`**, and **`C12,u = 117.1 nM`** with an `11 h` ER half-life and `50.5×` hERG margin, comfortably meeting **continuous chronic exposure above `100 nM`** (`1.17–4.34×`) without safety blockage. Because of (1) absent wet-lab ROCK2 potency, (2) inadequate exposure if true `IC50 ≥ 1 µM`, and (3) minimal BBB penetration, immediate go/no-go gating requires:
1. **Biochemical kinase assay** of `BMS-626529` (not prodrug!) vs. human **ROCK2** (and **ROCK1** selectivity + kinome panel; benchmark vs. approved ROCK2 inhibitor belumosudil `CHEMBL4802130`). **Go gate: `IC50 ≤ 100–250 nM`.**
2. **Scope restriction:** Prioritize **peripheral** ROCK2 indications (vascular inflammation, fibrosis, cGVHD/Th17-Treg imbalance); **exclude CNS/neurodegenerative** indications unless P-gp/BCRP efflux is engineered out.
3. **If repurposed in older adults:** Retain intact ER tablet (`do not crush`), screen QTc-prolonging meds & HBV/HCV status, avoid strong CYP3A inducers, and reduce/monitor OATP1B/BCRP-substrate statins (e.g., rosuvastatin).

**Key Verified References:** FDA NDA 212950 (`Rukobia`, openFDA `2024-02-13`); EMA EPAR (`Rukobia`, 2021-02-04); `PMID:22547625`; `PMID:25870057`; `PMID:26902761`; `PMID:28266845` (`CHEMBL4007461`); `PMID:29860061` (`CHEMBL4715822`); `PMID:29920093` (`CHEMBL4130629`); `PMID:30980734`; `PMID:32027457`; `PMID:32212519`; `PMID:33128903`; `PMID:33368327`; `PMID:38395761`; `PMID:38690782`; `PMID:38988092`; `PMID:39233711`; `PMID:40320754`; `NCT02362503`, `NCT02805556`, `NCT02674581`, `NCT02467335`, `NCT02164045`, `NCT02666053`, `NCT07030920`, `NCT05220358`, `NCT04757974`, `NCT02859259`.