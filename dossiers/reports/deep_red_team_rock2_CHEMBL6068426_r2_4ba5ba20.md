<!-- task_key=deep_red_team:rock2_CHEMBL6068426:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: DELOCAMTEN (`CHEMBL6068426`) vs. ROCK2 (`CHEMBL2973`)

**Task Key:** `deep_red_team:rock2_CHEMBL6068426:r2` | **Review Round:** 2 | **Prior Verdict:** `PROMISING_NOVEL`  
**Final Verdict:** **`PATENT_BLOCK`** *(Compound hard block on granted BMS/MyoKardia composition-of-matter patents through ≥Oct 2039, compounded by **severe scientific & safety downgrade risks** — do NOT treat as a clean repurposing lead even post-expiry.)*

---

## 1. Executive Summary & Critical Round-2 Discrepancies

Delocamten (`MYK-224`, `BMS-986435`, CAS `2417411-02-8`) is an **active Phase 2 oral cardiac β-myosin (`MYH7`, UniProt `P12883`) inhibitor** originated by MyoKardia and advanced by Bristol Myers Squibb (BMS). This Round-2 red-team audit rejects the prior `PROMISING_NOVEL` rating on **four independent grounds**:

1. **Hard FTO / Patent Block:** Granted US (`US11034693B2`) and European (`EP3873904B1`) patents assigned to MyoKardia/BMS cover the core tetrahydropyrido[2,3-d]pyrimidine-2,4-dione scaffold with a base 20-year statutory term to **October 2039** (pre-PTA/PTE/SPC), reinforced by a pending crystalline-form filing (`US20250034129A1`). Unauthorized repurposing for ROCK2/aging is blocked regardless of method-of-use claims.
2. **Computational Metadata Contradiction:** The Round-1 `prior_reason` cites `"STABLE_BINDER 1.53 A"`, whereas the Round-2 task packet reports **`md_verdict: MARGINAL_BINDER`**, **`md_rmsd_mean_A: 3.179 Å`**, and **`md_interaction_kcal: -25.7 kcal/mol`** (`consensus_kcal: -9.955`). The `1.53 Å` claim is not supported by the current MD record. *(Similarly, ChEMBL flags `oral: false`, which is a stale database annotation; BMS doses oral tablets 2.5–50 mg QD clinically.)*
3. **Zero ROCK2 Target Evidence & Class-Defining On-Target Liability:** ChEMBL contains **0 bioactivity rows** and **0 mechanism rows** for `CHEMBL6068426` across all targets (and **0 analogs at ≥0.50 Tanimoto**), whereas ROCK2 (`CHEMBL2973`, UniProt `O75116`) has **9,045** IC50/Ki/Kd entries. Clinically, delocamten drives robust negative inotropy at `137–281 ng/mL` (`363–744 nM` total). First-in-class analog **mavacamten (`CHEMBL4297517`, FDA NDA 214998)** carries a **Boxed Warning & REMS for systolic dysfunction / heart failure (LVEF <50%)** — unacceptable for chronic aging/geroprotective deployment without massive selectivity separation.
4. **Clinical Safety & PK Signals in MERCUTIO (`NCT05556343`):** Posted Phase 2a results (n=18 Part A; n=16 Part B OLE) document **3/16 (18.8%) Part B SAEs** (epilepsy, presyncope, dyspnoea), `1/16` cardiac failure (Part B), `1/18` VT and `1/18` appropriate ICD therapy/resuscitated cardiac arrest (Part A), `2/18` end-of-treatment QTc >499 ms (3 at baseline), and hepatic enzyme elevations (`1/18` hypertransaminasaemia/ALT, `1/18` transaminases increased).

---

## 2. Compound Identity & Physicochemical Audit

| Parameter | Verified Value | Source / Audit Note |
| :--- | :--- | :--- |
| **ChEMBL ID / USAN** | `CHEMBL6068426` / `DELOCAMTEN` | Synonyms: `MYK-224`, `BMS-986435` |
| **CAS / InChIKey** | `2417411-02-8` / `NPPSFOUMKWFJKX-HOTGVXAUSA-N` | Confirmed via web chemical registries & ChEMBL |
| **IUPAC Name** | `(6S,7S)-6-fluoro-7-(2-fluoro-5-methylphenyl)-3-(oxan-4-yl)-5,6,7,8-tetrahydro-1H-pyrido[2,3-d]pyrimidine-2,4-dione` | Stereochem: cis/trans C6-F, C7-Ar `(15-, 16-)` in InChI |
| **SMILES** | `Cc1ccc(F)c([C@@H]2Nc3[nH]c(=O)n(C4CCOCC4)c(=O)c3C[C@@H]2F)c1` | Verified exact match in ChEMBL API |
| **Formula / MW** | `C19H21F2N3O3` / `377.39 Da` | Heavy atoms `27`; aromatic rings `2`; `Fsp3 = 9/19 (0.474)` |
| **ALogP / PSA / QED** | `2.38` / `76.12 Å²` / `0.8427` (ChEMBL: `0.84`) | HBA `5`, HBD `2`, RTB `2`, Ro5 violations `0`, NP-likeness `-0.82` |
| **Max Phase / Flags** | `Phase 2` (`max_phase=2.0`), `bbw=0`, `withdrawn=False` | ChEMBL `drug_warning`: 0; `oral=False` flag is **outdated** |
| **Primary Target** | Cardiac β-myosin (`MYH7`, UniProt `P12883`, 1,935 aa) | Negative allosteric modulator / ATPase inhibitor (`CHEMBL3831286` has 0 rows) |
| **Proposed Target** | ROCK2 (`CHEMBL2973`, UniProt `O75116`, 1,388 aa) | Kinase domain `92–354`; ATP motif `98–106`; hinge **`MET172`**; proton acceptor `214` |
| **Task Pocket Match** | `ILE98, GLY99, ARG100, VAL106, ALA119, MET169, TYR171, MET172, LEU221, PHE384` | All 10 residues confirmed at exact positions in `O75116` (`PHE384` is in AGC C-term `357–425`) |
| **PubMed / EPMC Hits** | `delocamten`: `0` | `MYK-224`: `12` hits; `BMS-986435`: `4` hits (EuropePMC); zero ROCK2/aging papers |

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Search

Active third-party exclusivity completely blocks independent development, compounding, or repurposing trials:

| Patent / Pub ID | Assignee | Filing / Priority / Grant | Subject Matter & FTO Impact | Base Statutory Expiry* |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2020092208A1`** (`PCT/US2019/058297`) | MyoKardia, Inc. (BMS) | Priority `29 Oct 2018` (`US62/752,278`); filed `28 Oct 2019` | *THP-substituted bicyclic-pyrimidinedione compounds* for HCM/diastolic dysfunction. Core genus/species disclosure for MYK-224/delocamten. | PCT route → national stage Oct 2039 |
| **`US11034693B2`** | MyoKardia, Inc. (BMS) | Priority `29 Oct 2018`; filed `28 Oct 2019`; **granted `15 Jun 2021`** | *Substituted 5,6,7,8-tetrahydropyrido[2,3-d]pyrimidine-2,4-diones for treating cardiac diseases*. **Primary US barrier** (verify exact claim numbering, PTA & any TD in USPTO Patent Center). | **`~28–29 Oct 2039`** (+ PTA / up to +5 yr PTE if approved) |
| **`EP3873904B1`** (`EP19817827.9`) | MyoKardia, Inc. (BMS) | Filed `28 Oct 2019`; **granted `Jul 2024`** | Granted European counterpart to `PCT/US2019/058297`. **Primary EU barrier** across validated states. | **`~27–28 Oct 2039`** (+ up to +5 yr SPC) |
| **`US20250034129A1`** | MyoKardia, Inc. (BMS) | Published `2025` (pending application) | *Crystalline forms of `(6S,7S)-6-fluoro-7-(2-fluoro-5-methylphenyl)-3-(tetrahydro-2H-pyran-4-yl)-5,6,7,8-tetrahydropyrido[2,3-d]pyrimidine-2,4(1H,3H)-dione`* (polymorphs, compositions, HCM/HFpEF). | Potential **2043–2045+** lifecycle extension |

*\*Base expiry assumes standard 20-year term from earliest non-provisional/PCT filing date; official USPTO/EPO registers must be checked for Patent Term Adjustments (PTA), Terminal Disclaimers (TD), national validations, and future PTE/SPC. Note also inventor-list divergence across secondary summaries of `WO2020092208` vs `US11034693B2` — verify exact chain of family serial numbers in USPTO Patent Center before any legal opinion.*

**Prior-Art Assessment (Aging / ROCK2):** No patent or peer-reviewed literature (`PMID:40867543`, `PMID:39347697`, `PMID:41127363`, `PMID:39690360`, `PMID:40058879`, `PMID:41935384`, `PMID:35304599`, `PMID:34491773`) links delocamten/MYK-224/BMS-986435 to ROCK2, cellular senescence, or geroprotection. Note that ROCK2 repurposing *would not* avoid dominant composition-of-matter claims in `US11034693B2` / `EP3873904B1`.

---

## 4. ChEMBL Close-Analog Selectivity, Structural Alerts & Assay Risks

### 4.1 ChEMBL Similarity Search (canonical SMILES query)
- **`≥ 0.70` Tanimoto:** **`0` analogs** (only self: `CHEMBL6068426`).
- **`≥ 0.60` and `≥ 0.50` Tanimoto:** **`0` analogs** (only self).
- **`≥ 0.40` Tanimoto:** Only **3 weak scaffolds** (none are ROCK2 inhibitors):

| ChEMBL ID | Name | Tanimoto | Max Phase | Known ChEMBL Activities (Unrelated Scaffolds) |
| :--- | :--- | :---: | :---: | :--- |
| `CHEMBL2146599` | Unnamed | `0.418` | Preclinical | `CHEMBL240` (hERG/KCNH2) `IC50 = 25,119 nM`; M2/M4 `EC50 = 631 nM`; M5 `1,259 nM`; M3 `3,981 nM` |
| `CHEMBL5193944` | `[11C]` analog | `0.406` | — | No activity rows listed |
| `CHEMBL5095238` | `GSK-1034702` | `0.406` | Phase 1 | No activity/mechanism rows in current ChEMBL endpoints |

*(Reference approved/late-stage comparators confirmed in ChEMBL: `MAVACAMTEN` [`CHEMBL4297517`, Phase 4, `bbw=1`], `AFICAMTEN` [`CHEMBL4847050`, Phase 3 in ChEMBL; 2025 approval noted in `PMID:41935384`], `BELUMOSUDIL` [`CHEMBL2005186`, Phase 4, ROCK2], `FASUDIL` [`CHEMBL38380`, Phase 3], `RIPASUDIL` [`CHEMBL3426621`, Phase 3]. All lie far below `0.40` Tanimoto; task `max_tanimoto = 0.2021` reflects scaffold novelty relative to ROCK2 chemotypes, **NOT** confirmed activity.)*

### 4.2 Medicinal-Chemistry Alert & Assay-Interference Audit
*(Note: RDKit was unavailable in the sandbox; SMILES structural inspection was performed manually.)*
- **PAINS / Covalent / Reactive Motifs:** **CLEAN.** No rhodanine, catechol, quinone, Michael acceptor, hydrazone, aldehyde, epoxide, nitroaromatic, furan, aniline, or electrophilic warhead. Not a covalent inhibitor.
- **Aggregation / Fluorescence Quenching:** **Low risk.** Low lipophilicity (`ALogP = 2.38`), `MW = 377.39`, only 2 non-fused aromatic/heteroaromatic rings (no extended π-conjugation), high saturation (`Fsp3 = 0.474`).
- **Metabolic Soft Spots / Potential Reactive Metabolites:**
  1. **`5-Methyl` aryl substituent** (`2-fluoro-5-methylphenyl`): classic CYP-mediated benzylic oxidation (`→ Ar-CH2OH → Ar-COOH`), analogous to CYP-labile motifs; `2-F` suppresses ortho-hydroxylation.
  2. **`Tetrahydropyran` (oxan-4-yl) ring**: α-C–H oxidation → hemiacetal / ring-opened hydroxy-acid/aldehyde intermediate (screen GSH trapping in human hepatocytes).
  3. **Cyclic `NH` at `N8` + `C7` benzylic methine**: potential oxidative dehydrogenation to a planar pyridopyrimidinedione or N-oxide; verify circulating metabolites from completed `[14C]` ADME study **`NCT05686096`**.
  4. **`C6-F` secondary alkyl fluoride**: generally stable, but check minor defluorination/elimination pathways.
- **Off-Target Pharmacophore Caution:** Weak similarity (`0.418`) to `CHEMBL2146599` (a `THP-piperidyl` cyclic urea) is **non-predictive**, but justifies mandatory screening against **hERG (`CHEMBL240`)** and **M1–M5 muscarinic GPCRs**, plus broad **kinome** (ROCK1/ROCK2/PKA/PKG/PKC) and **sarcomeric myosin** isoform panels (β-cardiac, fast skeletal, smooth muscle, non-muscle).

---

## 5. Clinical Trial Landscape & MERCUTIO (`NCT05556343`) Safety Audit

ClinicalTrials.gov v2 lists **9 BMS-sponsored trials** (plus Australian FIH **`ACTRN12621000423819`**, `MYK-224-001`, SAD starting at `1.5 mg` + MAD/food effect):

| NCT ID | Study / Phase / n | Status (Last Update / Primary Comp) | Key Design / PK Window |
| :--- | :--- | :--- | :--- |
| **`NCT06122779`** | `AURORA-HFpEF` / Ph 2a / n=227 | `ACTIVE_NOT_RECRUITING` (`2026-07-30` / **`2026-12-14`**) | Randomized, double-blind, placebo-controlled HFpEF; safety/E-R (no results yet) |
| **`NCT05556343`** | `MERCUTIO` / Ph 2a / n=18 | `TERMINATED` ("Business objectives") (`2026-06-02` / `2024-08-19`) | Open-label oHCM, `5 mg` QD → titrated **`2.5–50 mg` QD**; **results posted** |
| **`NCT07226817`** | Ph 1 rBA + food / n=240 | `RECRUITING` (`2026-08-12` / `2026-12-17`) | 12-arm tablet rBA/food; PK up to **28 d**; LVEF ≥60% req. |
| **`NCT07248839`** | Ph 1 hepatic impairment / n=69 | `COMPLETED` (`2026-09-21` / `2026-08-20`) | Mild/moderate hepatic vs normal; PK up to **45 d**; no results |
| **`NCT06577259`** | Ph 1 tablet rBA / n=25 | `COMPLETED` (`2025-03-14` / `2025-02-19`) | 3-way crossover; PK up to **105 d**; no results |
| **`NCT06476821`** | Ph 1 Chinese SD / n=20 | `COMPLETED` (`2024-11-19` / `2024-10-11`) | PK up to **30 d**; no results |
| **`NCT05686096`** | Ph 1 `[14C]` ADME / n=7 | `COMPLETED` (`2023-05-25` / `2023-04-08`) | Mass balance; 3-wk inpatient; PK up to **45 d**; no results |
| **`NCT05405543`** | Ph 1 Japanese SAD/MAD / n=36 | `COMPLETED` (`2023-01-13` / `2022-11-16`) | PK up to **72 d**; no results |
| **`NCT05304533`** | Ph 1 DDI (itra/verap) / n=45 | `COMPLETED` (`2023-01-13` / `2022-11-14`) | Strong/mod **CYP3A4 inhibitors**; PK up to **36 d**; no results |

**Key Posted Results — MERCUTIO (`NCT05556343`, open-label, uncontrolled; baseline mean age 59.8 ± 9.1 y, LVEF 65.4 ± 4.2%, resting LVOT 74.5 ± 35.5 mmHg, 5/18 prior AF, 5/18 ICD):**
- **Efficacy (Part A, median 17.55 wk, max 54.9 wk):** Resting LVOT `Δ = -49.1 ± 30.9 mmHg` (end `25.4 ± 23.6`); Valsalva `Δ = -51.1 ± 36.1 mmHg`; Post-exercise `Δ = -34.7 ± 43.1 mmHg`. **`61.1%`** (90% CI `42.2–80.0%`) hit resting `<30` + Valsalva `<50 mmHg`. Mean LVEF preserved (`65.0 ± 4.1%`, `Δ = +0.1 ± 4.3%`; `0/18` symptomatic LVEF `<50%`).
- **Safety Flags (Part A `n=18`; Part B OLE `n=16`, median 51.90 wk, stopped early by sponsor):**
  - **Deaths:** `0/18` (Part A), `0/16` (Part B).
  - **SAEs:** `0/18` (Part A); **`3/16` (18.8%) in Part B** — **epilepsy (`1/16`), presyncope (`1/16`), dyspnoea (`1/16`)**.
  - **Cardiac/Arrhythmia:** Part A: AF/flutter `2/18`, **ventricular tachyarrhythmia `1/18`**, **appropriate ICD therapy / resuscitated cardiac arrest `1/18`**. Part B: **cardiac failure `1/16`**, AF `1/16`, SVT `1/16`. *(Confirms class risk cannot be excluded without a placebo arm; oHCM carries baseline arrhythmic risk.)*
  - **ECG / QTc (`QTcF` or `QTcB >499 ms`):** `3/18` baseline → **`2/18` end-date** (no placebo control; **dedicated TQT/hERG margin still undisclosed**).
  - **Hepatic / DILI:** Part A chemistry AEs: **`1/18` elevated ALT / hypertransaminasaemia**, **`1/18` transaminases increased** (may represent 1 or 2 subjects; Hy's Law not posted — **hepatotoxicity cannot be cleared**).
  - **Skeletal/Other:** Muscular weakness `1/16` (Part B), muscle contracture `1/18` & myalgia `1/18` (Part A) — monitor slow-twitch skeletal `MYH7` cross-inhibition!

---

## 6. Quantitative PK, Free-Concentration Math (`Cmax,u` vs `IC50`) & Exposure Margin

Direct human **unbound fraction (`fu`)**, terminal **`t1/2`**, and **`CYP` fraction metabolized (`fm`)** remain proprietary/undisclosed. Therefore, **measured** MERCUTIO geometric-mean concentrations (`MW = 377.39`) are separated strictly from **sensitivity assumptions** anchored to mavacamten (`CHEMBL4297517`, FDA NDA 214998: `PPB 97–98%`, `fu = 0.02–0.03`, `t1/2 6–9 d` NM / up to `23 d` PM, `CYP2C19 74%` / `CYP3A4 18%` / `CYP2C9 8%`, target `350–700 ng/mL` = `1,280–2,561 nM` total). Note: commercial catalog data (MedChemExpress) report cardiac myosin `IC50 ≈ 1.11 µM` (`1,110 nM`) and rat myocyte fractional-shortening `~0.3 µM` (`300 nM`) — treat as **secondary, unverified by ChEMBL/peer-reviewed primary paper**; for comparison, mavacamten human actomyosin ATPase `IC50 = 0.71 µM` (`711 nM`), bovine `0.47–0.49 µM`, fast skeletal `5.85 µM`, smooth muscle `>50 µM`.

| MERCUTIO Cohort (`NCT05556343`, QD) | Geom. Mean (`ng/mL`) | GCV (%) | Total (`nM`) | `C_u` @ `fu=0.025` (nM)* | `C_u` @ `fu=0.05` (nM)* | `C_u` @ `fu=0.10` (nM)* | `C_u / IC50` (`1,110 nM`, `fu=0.025–0.10`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Monotherapy, Pre-dose (`Ctrough`)** | `189.1` | `65.6%` | **`501.1`** | `12.5` | `25.1` | `50.1` | `0.011–0.045×` |
| **Monotherapy, 1 h Post-dose (`C1h`)** | `280.6` | `49.9%` | **`743.6`** | `18.6` | `37.2` | `74.4` | `0.017–0.067×` |
| **+ Beta-Blockers, Pre-dose (`Ctrough`)** | `136.9` | `111.2%` | **`362.8`** | `9.1` | `18.1` | `36.3` | `0.008–0.033×` |
| **+ Beta-Blockers, 1 h Post-dose (`C1h`)** | `199.7` | `92.7%` | **`529.1`** | `13.2` | `26.5` | `52.9` | `0.012–0.048×` |
| *Ref: Mavacamten (`350–700 ng/mL`)* | `350–700` | — | `1,280–2,561` | `32.0–64.0` | — | — | `0.045–0.090×` *(vs `711 nM`)* |

*\*Scenario math because MYK-224 human `fu` is undisclosed. Note the high inter-subject variability (**GCV `50–111%`**), consistent with potential CYP polymorphism or formulation/food variability.*

**Derived Kinetic & Margin Implications:**
- **Apparent `t1/2` (Lower Bound):** Peak-to-trough ratio `C1h / Ctrough` = **`1.484×`** (monotherapy) and **`1.458×`** (+BB) under QD dosing. Assuming monoexponential decay and `C1h ≈ Cmax`, `t1/2 = ln(2) / [ln(1.484)/24 h]` = **`42.2–44.1 h` (`~1.8 days`)** — a *lower bound* (if `Tmax > 1 h`, true `t1/2` is longer). Consistent with single-dose PK sampling windows extending **`28–45 days`** (`NCT07226817`, `NCT05304533`, `NCT05686096`, `NCT07248839`) and up to `72–105 days` (`NCT05405543`, `NCT06577259`). It is **shorter than mavacamten (`6–23 d`)**, yet **NOT suitable for acute "pulse" ROCK2 dosing**.
- **Required Redfern hERG Margins (vs `C1h` mono):** To achieve **`30×` / `100×`** free-drug hERG safety margins, delocamten must show hERG `IC50 ≥`: **`0.56 / 1.86 µM`** (`fu=0.025`), **`1.12 / 3.72 µM`** (`fu=0.05`), or **`2.23 / 7.44 µM`** (`fu=0.10`) — **unverified publicly**!
- **CYP3A4 DDI Risk:** BMS ran dedicated itraconazole + verapamil DDI trial **`NCT05304533`** (unlike mavacamten, which is mainly CYP2C19-driven), strongly signaling meaningful **CYP3A4 clearance exposure risk**.
- **Repurposing Window Math:** Notice that **on-target cardiac myosin PD (`-49 mmHg` LVOT drop)** occurs at `C_u ≈ 12.5–18.6 nM` (`fu=0.025` proxy, i.e., **~1–2% of biochemical `IC50`** — classic sarcomere allosteric amplification). Therefore, any putative ROCK2 repurposing concentration `>10–20 nM` free risks **clinically significant negative inotropy** unless ROCK2 biochemical `IC50` were `<1 nM` — implausible given `MD RMSD = 3.179 Å` (`MARGINAL_BINDER`).

---

## 7. Integrated FTO & Liability Matrix

| Dimension | Rating | Key Quantitative / Verified Finding | Required Remediation / Gate |
| :--- | :---: | :--- | :--- |
| **Patent / FTO** | **CRITICAL BLOCK** | `US11034693B2` (granted 2021), `EP3873904B1` (granted 2024), `WO2020092208A1` → **base expiry Oct 2039** (+ PTE/SPC); `US20250034129A1` crystalline filing | License from BMS/MyoKardia or **drop scaffold** |
| **Target Validation (ROCK2)** | **HIGH RISK** | `0` ChEMBL rows; `0` analogs ≥0.50 Tanimoto; `MD = MARGINAL_BINDER (3.179 Å)` vs stale prior `1.53 Å` | Biochemical human `ROCK2`/`ROCK1` `IC50` + kinome panel |
| **Primary-Target Liability (`MYH7`)** | **HIGH RISK** | Active negative inotrope at `363–744 nM` total; class progenitor mavacamten carries **FDA Boxed Warning/REMS** (LVEF <50%); `1/16` HF in MERCUTIO Part B | Counter-screen β-cardiac, skeletal & smooth myosin ATPase; serial TTE |
| **hERG / QT / Arrhythmia** | **MODERATE–HIGH** | `2/18` end-date QTc >499 ms (3 baseline), `1/18` VT, `1/18` ICD therapy/arrest in MERCUTIO; no public hERG `IC50` | GLP patch-clamp hERG (`IC50` vs `Cmax,u` ≥30–100×), Nav1.5, Cav1.2, TQT |
| **DILI / Hepatic** | **MODERATE** | `1/18` elevated ALT/hypertransaminasaemia + `1/18` transaminases increased (Part A); Ph 1 hepatic study `NCT07248839` completed (unposted) | BSEP/MRP2, hepatocyte GSH trapping, repeat-dose tox; await `NCT07248839` |
| **AMES / Genotox / Alerts** | **LOW–UNVERIFIED** | Manual check: no PAINS/covalent/mutagenic alerts; low-ALogP cyclic urea; **no public AMES/MNT data** | GLP Ames (TA98/TA100/TA1535/TA1537/WP2), micronucleus, `[14C]` met-ID |
| **PK / DDI / Pulse Fit** | **HIGH RISK** | High GCV (`50–111%`); lower-bound `t1/2 ≥42–44 h` (28–105 d sampling); CYP3A4 DDI study `NCT05304533` unposted | Disclose `fu`, true `t1/2`, CYP `fm`, & `AURORA-HFpEF` readout (`Dec 2026`) |

---

## 8. Final Decision & Verified Sources

**Verdict: `PATENT_BLOCK`** — **Terminate `rock2_CHEMBL6068426` from autonomous OpenAgingLab repurposing.** It is encumbered by active granted BMS/MyoKardia composition-of-matter patents (`US11034693B2`, `EP3873904B1`) through at least **October 2039**, actively pursued in Phase 2 (`NCT06122779`), **lacks any ROCK2 evidence**, failed Round-2 MD stability verification (`3.179 Å` `MARGINAL_BINDER`), and carries an **unacceptable on-target `MYH7` negative-inotropy/heart-failure class liability** for non-HCM aging cohorts. If ROCK2 modulation is sought, pivot to **FTO-clear, kinome-selective ROCK2 scaffolds** (compare benchmarks `CHEMBL2005186` belumosudil, `CHEMBL38380` fasudil) with zero sarcomeric myosin cross-reactivity.

**Verified Identifiers & Citations:**  
ChEMBL: `CHEMBL6068426`, `CHEMBL2973`, `CHEMBL3831286`, `CHEMBL4297517`, `CHEMBL4847050`, `CHEMBL2005186`, `CHEMBL38380`, `CHEMBL3426621`, `CHEMBL2146599`, `CHEMBL5193944`, `CHEMBL5095238`, `CHEMBL240`. UniProt: `O75116` (`ROCK2`), `P12883` (`MYH7`). CAS: `2417411-02-8`. InChIKey: `NPPSFOUMKWFJKX-HOTGVXAUSA-N`. Patents: `WO2020092208A1` (`PCT/US2019/058297`), `US11034693B2`, `EP3873904B1` (`EP19817827.9`), `US20250034129A1`. Trials: `NCT05556343`, `NCT06122779`, `NCT05304533`, `NCT05405543`, `NCT05686096`, `NCT06476821`, `NCT06577259`, `NCT07226817`, `NCT07248839`, `ACTRN12621000423819`. Literature: `PMID:40867543`, `PMID:39347697`, `PMID:41127363`, `PMID:39690360`, `PMID:40058879`, `PMID:41935384`, `PMID:35304599`, `PMID:34491773`. FDA Reference: `NDA 214998` (Camzyos / mavacamten).