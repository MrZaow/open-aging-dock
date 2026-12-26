<!-- task_key=red_team_audit:rock2_BROAD_03802 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Red-Team Audit — `rock2_BROAD_03802` (Rolapitant)

**Target:** Rho-associated protein kinase 2 (ROCK2; UniProt `O75116`, `CHEMBL2973`)  
**Candidate:** Rolapitant (`BROAD_03802`, `CHEMBL3707331`; HCl·H2O `CHEMBL3707330`, CAS `552292-08-7` / `914462-92-3`)  
**Prior Verdict:** `UNCERTAIN_NEEDS_DATA` → **Red-Team Verdict: `DOWNGRADE_RISK`**

---

## 1. Executive Thesis & Challenge to Prior Assessment

`prior_verdict` (`UNCERTAIN_NEEDS_DATA`) should be **downgraded to `DOWNGRADE_RISK`**, not deferred as an open repurposing option. Six concrete errors or omissions in `prior_reason` fundamentally alter the translational calculus:

1. **Regulatory phase correction:** The queue tags rolapitant as `Phase 3`. In reality, oral rolapitant (**Varubi**, `NDA 206500`) has been **FDA-approved since 2015-09-01** (`CHEMBL3707331`, `max_phase = 4.0`) for delayed CINV; however, **Varubi IV** (`NDA 208399`, approved 2017-10-25) is **Discontinued** post-2018 anaphylaxis alerts (`PMID:30348072`), and EU **Varuby** was withdrawn **2020-01-23** for commercial reasons (EMA EPAR).
2. **Oral bioavailability understated:** `prior_reason` cites `91%` oral `%F`; the pivotal human microdose study (`PMID:28139838`, `doi:10.1002/cpt.637`) and FDA review report **`~100%` absolute oral bioavailability** without food effect.
3. **Pulse-regimen fallacy refuted:** `prior_reason` assumes prolonged CYP2D6 liability merely "restricts it to intermittent pulse regimens." In fact, a **single 180 mg dose** (oral or IV) elevates dextromethorphan AUC **3.3-fold on Day 8 and 2.3-fold on Day 28** — the last timepoint measured, with **unknown persistence beyond 28 days** (FDA `NDA 206500` label `SetID: 8670c3cf-82d9-466d-be49-de33d8c8742b`, effective 2026-09-08). Even **monthly (Q4W) pulsing** maintains **continuous moderate CYP2D6 blockade** plus BCRP/P-gp DDIs in polymedicated older adults.
4. **Daily steady-state accumulation trap missed:** With `t1/2 = 169–183 h`, chronic 180 mg QD dosing produces **`R_ac = 10.7–11.5×`** steady-state accumulation (label observed `5.0–5.3×` on Day 10 at 9–45 mg QD). That pushes `C_ave,tot` to **`~15.6 µM`** (exceeding the **`8.9 µM` HepG2 cytotoxicity `IC50,rel`**, `CHEMBL5303711`) and compresses the implied hERG safety margin from `≥278×` toward **`≥25×`** (<30× Redfern threshold).
5. **Belumosudil benchmark reframes the `Cmax,u` argument:** Single-dose `Cmax,u = 3.87 nM` *by itself* does not disqualify a systemic ROCK2 inhibitor — FDA-approved belumosudil (**Rezurock**, `CHEMBL4802130`) achieves `Cmax,u,ss ≈ 5.3 nM` (HSA-limited, `99.9%` bound) vs `ROCK2 IC50 ≈ 100 nM`. What kills rolapitant is the **combination** of (a) **`0.66 nM` brain-penetrant NK1 saturation** (`>150×` inverse selectivity vs a 100 nM ROCK2 hypothesis), (b) **non-canonical kinase docking omitting hinge `MET172`** (`LLE ≈ 2.04`), and (c) **chronic PK/DDI/safety failure**.
6. **Clean organs acknowledged:** DILI (`PMID:31643534`), 2-year rodent carcinogenicity, and genotoxicity are **negative**; they are *not* the disqualifiers.

---

## 2. Compound Identity, Regulatory & IP/FTO Profile

| Property | Rolapitant (Free Base) | Verification Source |
| :--- | :--- | :--- |
| ChEMBL / CAS | `CHEMBL3707331` / `552292-08-7` (HCl·H2O: `CHEMBL3707330` / `914462-92-3`) | ChEMBL API |
| Formula / MW | `C25H26F6N2O2` / `500.48 g/mol` (HCl·H2O: `554.96 g/mol`, `N_HA = 35`) | ChEMBL API |
| `ALogP` / `TPSA` / `QED` | `5.73` / `50.36 Å²` / `0.52` (queue: `0.516`) | ChEMBL API |
| `HBD` / `HBA` / `Ro5` | `2` / `3` / **2 Ro5 violations** (MW > 500, LogP > 5) | ChEMBL API |
| Solubility / pKa | Practically insoluble in water; pH-dependent basic solubility | FDA review |
| US Regulatory | `NDA 206500` **Active** (TerSera / Luria Therapeutics, 2026-09-08); `NDA 208399` IV **Discontinued** (2018 anaphylaxis) | OpenFDA |
| EU / China Status | EU `Varuby` withdrawn `2020-01-23` (commercial); China approved IV prodrug `fosrolapitant/palonosetron` (`HR20013` / Ritanine®, `PMID:40991189`) | EMA EPAR; PubMed |
| US Orange Book Patents | `US 7,563,801` (exp. `2027-04-04`); `US 7,981,905` (exp. `2027-04-04`); `US 7,049,320` (exp. `2028-08-19`) | FDA Orange Book |

**FTO Takeaway:** Core oral composition/use patents approach expiry in 2027–2028 (favorable generic API access), yet repurposing requires new indication/method-of-use IP while **fosrolapitant** (`HR20013`, `PMID:40866861`, `PMID:42305433`) remains actively protected for IV CINV.

---

## 3. Novelty, ChEMBL Selectivity & Structural/SAR Critique

### 3.1 Experimental Target Coverage (ChEMBL + Literature)
Across **1,023 ChEMBL bioactivities (`35` unique targets)** for `CHEMBL3707331`:
- **ROCK2 / ROCK1 / Any Kinase:** **`0 / 1,023` rows** (`0` PubMed/EuropePMC experimental hits).
- **Primary on-target:** `CHEMBL249` (NK1 / Substance-P receptor) **`Ki = 0.66 nM` (`pChEMBL = 9.18`)**, doc `CHEMBL3880425`. Label reports `>1,000×` selectivity over NK2/NK3 and no significant hits across a broad receptor/transporter/enzyme/ion-channel panel (`NDA 206500` Sec. 12.1; exact ROCK2 inclusion undisclosed).
- **Other ChEMBL panels:**
  - EUbOPEN GPCR PRESTO-Tango (`CHEMBL5209801`, `CHEMBL5442687`): `GPR119` (`CHEMBL5652`) single-point `50.86%` inhibition; `C3aR` (`CHEMBL4761`), `C5aR1` (`CHEMBL2373`), `C5aR2` (`CHEMBL4523478`) all `IC50 > 10,000 nM`.
  - EUbOPEN DNA glycosylases (`CHEMBL5665443`): all 10 inactive (`-57.2%` to `+10.9%`).
  - Cytotoxicity / antiviral: **HepG2 `IC50,rel = 8,900 nM` (`8.9 µM`, `CHEMBL395`, `CHEMBL5303711`)**; Vero E6 `CC50 > 33,000 nM` & SARS-CoV-2 `IC50 = 19,630 nM` (`SI = 1.68`, `CHEMBL4495565`; repeat `>20,000 nM`, `CHEMBL4651402`); 3CL-Pro `12.4%` @ `20 µM` (`CHEMBL4495564`); B-cell viability `97.4–98.0%` (`CHEMBL5724562`, `CHEMBL5724581`).
  - Cell Painting (`CHEMBL5058564`, `CHEMBL5303300`): 932 descriptive rows (HEK-293T, U2OS, fibroblasts).
- **Repurposing literature:** Lung cancer via deubiquitinase **OTUD3** (`PMID:38539203`, `doi:10.1186/s12964-024-01519-8`, GRP78–CHOP–DR5 axis); *C. auris* amphotericin B synergy (`PMID:39387581`, ATP/ROS/Ca²⁺ disruption); NPC1 i³Neurons cholesterol clearance attributed to **on-target NK1** (`PMID:43176485`); AD blind-docking hit (`PMID:41129723`, purely computational, 3/11 targets). None implicate ROCK2.

### 3.2 Structural & Pharmacophore Critique (UniProt `O75116`)
Sequence verification of human ROCK2 (`O75116`, 1,388 aa) maps the reported docking contact set (`ALA119_A, ALA231_A, ARG100_A, ASP218_A, ASP232_A, GLU170_A, GLY101_A, GLY104_A, GLY99_A, ILE98_A`) onto:
- **P-loop (G-rich loop):** `ILE98–GLY99–ARG100–GLY101–ALA102–PHE103–GLY104`
- **Adenine pocket / hinge edge:** `ALA119`, `GLU170` (backbone CO) — **NOT `MET172`**
- **Catalytic / DFG motif:** `ASP218`, `ALA231`, `ASP232` (`DFG = 232–234`)

Reference human ROCK2 co-crystals (`PDB: 4L6Q` 2.79 Å, `4WOT` 2.93 Å, `6ED6` 2.86 Å, `7JNT` 2.21 Å) engage the **hinge backbone NH/CO at `MET172`/`GLU170`** via a planar heteroaromatic donor–acceptor motif (e.g., belumosudil's quinazoline/indazole; fasudil's isoquinoline), typically contacting catalytic **`LYS121`**. By contrast, rolapitant is a bulky, sp³-rich **1,7-diazaspiro[4.5]decan-2-one** carrying a phenyl ring and a `3,5-bis(CF3)-phenethyl` ether (`max_tanimoto = 0.1932`). Critically, **both `MET172` and `LYS121` are absent from the docked contact list**.

**Efficiency metrics (at 298.15 K):**
- Consensus docking: `-10.599 kcal/mol` → `LE = 10.599 / 35 = 0.303 kcal/mol/HA` (barely acceptable).
- Implied `ΔG = RT ln Kd` → `Kd ≈ 17.0 nM` (`pKd = 7.77`) → **`LLE = pKd − ALogP = 7.77 − 5.73 = 2.04`** (poor; canonical medicinal-chemistry target `LLE ≥ 5`). High lipophilicity/CF3 dispersion terms readily inflate docking/MM-PBSA interaction scores (`-25.57 kcal/mol`, `RMSD = 2.022 Å`) in hydrophobic P-loop clefts without authentic hinge H-bonding.

---

## 4. Quantitative PK, Steady-State Accumulation & Free-Drug Math

### 4.1 Human PK vs Approved Systemic ROCK2 Benchmark

| Parameter | Rolapitant (Varubi `180 mg` PO) | Belumosudil (Rezurock `200 mg` QD PO) |
| :--- | :--- | :--- |
| Oral `%F` / Food effect | **`~100%`** (`PMID:28139838`) / No food effect | `64%` / `2.2× Cmax`, `2× AUC` (high-fat) |
| `Cmax,tot` | `968 ng/mL` (**`1,934 nM`**, CV 28%, single) | `2,390 ng/mL` (**`5,282 nM`**, CV 44%, SS; free-base MW `452.51`) |
| `Tmax` / `t1/2` | `~4 h` / **`169–183 h` (~7.0–7.6 d)** | `1.26–2.53 h` / `19 h` |
| `CL/F` / `Vd/F` | `0.962 L/h` / `387–460 L` (`Vc=214, Vp=164 L`, `PMID:31418538`) | `9.83 L/h` / `184 L` |
| Plasma binding / `fu` | `99.8%` (**`fu = 0.002`**) | `99.9%` HSA (`fu ≈ 0.001`) / `98.6%` AAG (`0.014`) |
| **`Cmax,u`** | **`3.87 nM` (single)**; `~42.9 nM` (QD SS est.) | `~5.3 nM` (HSA) – `74 nM` (AAG) |
| Primary target potency | **`NK1 Ki = 0.66 nM`** (`CHEMBL249`); **ROCK2 unknown** | `ROCK2 IC50 ≈ 100 nM`; `ROCK1 ≈ 3 µM` |
| Major active metabolite | `M19` (`SCH 720881`): `Cmax = 183 ng/mL` (`354 nM`), `t1/2 = 158 h`, `50%` AUC ratio | CYP3A/2C8/2D6/UGT1A9 pathways |
| Excretion | `73%` feces / `14.2%` urine (6 wk; CYP3A4) | `85%` feces (`30%` unchanged) / `<5%` urine |

*Sources: `NDA 206500` & `Rezurock` FDA labels; `PMID:28139838`, `PMID:31418538`.*

### 4.2 Accumulation & Unbound Exposure vs ChEMBL `ROCK2` Benchmarks

Assuming linear PK (`CL/F = 0.962 L/h`, `t1/2 = 176 h`, `fu = 0.002`; label 10-day QD `R_ac = 5.0–5.3×` vs model-predicted Day-10 `6.78×`, indicating modest sub-linearity or sampling truncation):

| Regimen (`180 mg`) | `R_ac` (169–183 h) | `C_ave,tot` (nM) | `C_ave,u` (nM) | `Cmax,u,ss` (nM) | vs `NK1 Ki` (`0.66 nM`) | vs `Netarsudil` (`Ki 1.0 nM`) | vs `Ripasudil` (`IC50 19 nM`) | vs `Belumosudil` (`IC50 100 nM`) | vs `Fasudil` (`IC50 509 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Single (`D1`) | `1.0×` | — | — | **`3.87`** | **`5.86×`** | `3.87×` | `0.20×` | `0.039×` | `0.008×` |
| `Q2W` (`q336 h`) | `1.34–1.39×` | `1,113` | `2.23` | `5.27` | `3.38×` (`C_ave,u`) | `2.23×` | `0.12×` | `0.022×` | `0.004×` |
| `QW` (`q168 h`) | `2.01–2.12×` | `2,225` | `4.45` | `7.99` | `6.74×` (`C_ave,u`) | `4.45×` | `0.23×` | `0.045×` | `0.009×` |
| `Q2D` (`q48 h`) | `5.60–6.02×` | `7,789` | `15.58` | `22.46` | `23.6×` (`C_ave,u`) | `15.6×` | `0.82×` | `0.156×` | `0.031×` |
| **`QD` (`q24 h`)** | **`10.7–11.5×`** | **`15,578`** | **`31.16`** | **`42.89`** | **`47.2×` (`C_ave,u`)** | `31.2×` | `1.64×` | `0.312×` | `0.061×` |

*ChEMBL `CHEMBL2973` benchmarks: `netarsudil` (`CHEMBL4594250`, `Ki 1.0–4.2 nM`), `ripasudil` (`CHEMBL3426621`, `IC50 3.8–197 nM`), `Y-27632` (`CHEMBL1994526`, `Ki 79.4 nM`), `fasudil` (`CHEMBL541388`, `IC50 508.8 nM`).*

**Critical nuance:** Even **180 mg single-dose** yields `>348 ng/mL` (`695 nM` tot / `1.39 nM` free), hitting **`>90%` cortical NK1 occupancy at 120 h** (`PMID:28139838`: **`94% ± 9%`** vs FDA label Sec. 12.2 **`73%` striatal** — an unresolved cross-document discrepancy likely reflecting ROI/modeling differences). Conversely, achieving `C_ave,u ≈ 100 nM` for a hypothetical belumosudil-potency ROCK2 hit (and ATP competition shifts intracellular `IC50` even higher unless slow-off-rate or tissue-concentrated!) would require **`>500 mg/day` (`C_ave,tot > 50 µM`)** — **>5× above HepG2 `IC50,rel` (`8.9 µM`)** and saturating NK1 `>150×`.

---

## 5. Safety, DDI, BBB & Chronic-Regimen Audit

- **CYP2D6 DDI (critical):** Moderate inhibition persisting **≥28 days post-single dose** — oral 180 mg: DXM `AUC +160%` D1, **`+230% (3.3×)` D8**; IV 166.5 mg: `+220%` D8/D15, `+180%` D22, **`+130% (2.3×)` D29** (`NDA 206500`; `PMID:30084103`). **Contraindicated** with thioridazine/pimozide (QT/TdP). Crucially, **`PMID:30952677` (*DMD* 2019)** refutes mechanism-based inactivation (`Ks = 1.2 µM`, `Kd = 6.2 µM`, `IC50 = 24 µM`, reversible mixed `Ki = 20–34 µM`), meaning persistent DDI likely stems from ultra-long tissue residence and/or uncharacterized metabolites — **making rapid washout impossible**.
- **Transporters & CYP3A4 victim:** Oral 180 mg inhibits **BCRP** (`sulfasalazine Cmax +140%, AUC +130%` D1; `+17%/+32%` D8) and **P-gp** (`digoxin Cmax +70%, AUC +30%`); monitor rosuvastatin, methotrexate, topotecan, irinotecan, warfarin INR. Not a CYP3A4 inhibitor/inducer (dexamethasone/midazolam spared), but strong CYP3A4 inducers crush exposure (**rifampin: `AUC -85%`, `t1/2 176→41 h`**); ketoconazole `+21% AUC`.
- **hERG / QT:** FDA pharmacology review states `hERG IC50 ≥ 278×` free `Cmax` (**implied lower bound `≥1.08 µM`**; M19 weaker). Clinical `720 mg` single-dose TQT was negative — **caveat:** `720 mg` achieved only **`3.1× Cmax`**, NOT `11×`! Chronic QD steady-state (`42.9 nM` free) compresses that implied margin to **`≥25×`** (<30× Redfern threshold).
- **Hepatic / DILI:** Clean (`PMID:31643534` LiverTox). Mild/moderate hepatic impairment shows minimal AUC shift (`PMID:29329482`, `PMID:42305433`, `fu` unchanged); **avoid Child-Pugh C** (unstudied).
- **Genotox / Carcinogenicity:** Negative Ames, human lymphocyte aberration, mouse micronucleus; negative 2-year studies in CD-1 mice (`135 mg/kg/d`, `3.6×` BSA) and SD rats (`90 mg/kg/d`, `4.9×` BSA).
- **Reproductive / Juvenile / Teratology:** **Contraindicated `<2 yr`** — juvenile rats developed **irreversible** ovarian/uterine hypoplasia and impaired fertility (`1.2–2.7×` BSA). Adult female rat fertility impaired at **`0.2–0.5×` BSA** (reversible); female pup maze memory decreased at **`0.5×` BSA** maternal dose. Chick embryos showed skeletal anomalies (`PMID:36127969`).
- **Clinical repeat-dose gap:** Pivotal CINV trials (`NCT01499849`, `NCT01500213`, `NCT01500226`) dosed q2–3w (median 4 cycles, max 6; `25%` ≥65 yr, `5%` ≥75 yr). Chronic cough Phase 2 (`NCT00506545`, P04888: `50 mg QD × 7 d`) posted no efficacy/safety results. Glioma cRINV (`NCT02991456`, `PMID:40814434`) was short-term.
- **Formulation workarounds:** Lipid nanovesicles (`PMID:34998905`, lung), PEGylated nanocapsules (`PMID:35753435`, breast), and `fosrolapitant` (`HR20013`, `PMID:40866861`) address solubility or IV anaphylaxis/local targeting, **not** systemic `t1/2`, CYP2D6 persistence, or `NK1` saturation.

---

## 6. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target Validation (ROCK2)** | Zero experimental ROCK2/kinase data across ChEMBL (`0/1,023`) and literature | **CRITICAL** | `CHEMBL3707331`; EuropePMC |
| **Binding Mode & SAR** | Non-canonical pose omits hinge `MET172`/`LYS121`; `LE = 0.303`, `LLE ≈ 2.04`, 2 Ro5 violations | **HIGH** | `O75116`; `PDB: 4WOT, 6ED6, 7JNT` |
| **On-Target Selectivity** | `NK1 Ki = 0.66 nM` saturates CNS (`73–94%` RO @ 120 h); `>150×` inverse selectivity vs typical ROCK2 | **CRITICAL** | `CHEMBL249`; `PMID:28139838`; FDA label |
| **DDI & Pulse Feasibility** | CYP2D6 `3.3×` D8 / **`2.3×` D28** (non-MBI, unknown end); BCRP (`2.3×`), P-gp (`1.7×`); defeats Q4W pulsing | **CRITICAL** | `NDA 206500`; `PMID:30952677`, `30084103` |
| **Chronic Accumulation & Tox** | `t1/2 169–183 h` → QD `R_ac 11.1×`; `C_ave,tot 15.6 µM` > HepG2 `8.9 µM`; hERG margin → `≥25×` | **HIGH** | `CHEMBL5303711`; FDA review; PK math |
| **Reproductive / Dev Tox** | Contraindicated `<2 yr` (irreversible rat uterine/ovarian); `0.2–0.5×` BSA adult fertility/pup memory | **MODERATE** | `NDA 206500` Sec. 4, 8.1, 8.4; `PMID:36127969` |
| **DILI / Genotox / Carc** | No DILI signal; negative genotox & 2-yr rodent carcinogenicity | **LOW** | `PMID:31643534`; `NDA 206500` Sec. 13.1 |
| **Regulatory / Commercial** | Oral US active; IV discontinued (2018 anaphylaxis); EU withdrawn (2020); patents exp. 2027–2028 | **MODERATE** | OpenFDA; EMA EPAR; Orange Book |

---

## 7. Falsification Criteria & Decision Gate

Direct repurposing of **rolapitant** for chronic or pulse systemic ROCK2 aging indications is **not recommended (`DOWNGRADE_RISK`)**. Only a low-cost orthogonal biochemical screen (`ROCK2`/`ROCK1` ATP-competition `IC50` at `Km` and `1 mM` ATP + `Kd` vs `CHEMBL2973`) finding an **unexpected `ROCK2 Ki ≤ 1 nM`** (matching `NK1 Ki = 0.66 nM` so `Cmax,u / Ki > 3×` on single dose) could reopen scientific interest — and even then, **medicinal-chemistry re-scaffolding** would be mandatory to eliminate `NK1`, lower `ALogP` (`<3.5`), shorten `t1/2`, and clear `CYP2D6/BCRP/P-gp` liability. Priority should shift to validated ROCK2-selective chemotypes without multi-week CYP2D6 persistence.