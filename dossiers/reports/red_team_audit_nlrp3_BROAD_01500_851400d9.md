<!-- task_key=red_team_audit:nlrp3_BROAD_01500 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: Dolutegravir (`BROAD_01500`) → NLRP3 (`nlrp3`)

**Verdict:** `DOWNGRADE_RISK` (downgraded from `UNCERTAIN_NEEDS_DATA`)
**Safety / Regimen Classification:** `REJECTED_CLINICAL_SAFETY` for chronic healthy-aging daily prophylaxis (acceptable only as a strictly controlled *in vitro* probe or HIV-indicated Rx therapy)
**Candidate Identity:** Dolutegravir free acid — `CHEMBL1229211` (sodium salt `CHEMBL1213165`), CAS `1051375-16-6` (Na salt `1051375-19-9`), MW `419.38 g/mol`, `C20H19F2N3O5`, InChIKey `RHWKPHLQXYSBKR-BMIGLBTASA-N`, ATC/launched HIV-1 INSTI (first approved 2013). Task SMILES matches canonical `(4R,12aS)` `CHEMBL1229211` character-for-character (not the stereoisomer `CHEMBL4303416`).
**Target:** Human NLRP3 (`UniProt: Q96P20`, `CHEMBL1741208`, 1,036 aa). **Docking Score:** `-9.665 kcal/mol` (consensus, Tanimoto `0.1942`, no MD validation).

---

## 1. Executive Challenge to `prior_verdict`

`prior_verdict` (`UNCERTAIN_NEEDS_DATA`) understates both the **biological counter-evidence** and the **translational disqualifiers** against repurposing dolutegravir (DTG) as a systemic NLRP3 inhibitor for aging:

1. **Missed human longitudinal counter-evidence (`PMID:42292407`):** A 2026 prospective cohort (*Front Immunol*, `n = 35` virologically suppressed adults switched to DTG-based 2DR) found plasma **IL-18**—a canonical caspase-1/NLRP3-cleaved cytokine—**significantly increased** at 12 months (`63.33 -> 75.10 pg/mL`, `p = 0.009`), alongside MIG (`2785 -> 2966 pg/mL`, `p = 0.017`), without compensatory IL-18BP elevation. This directly argues against systemic NLRP3 suppression at clinical 50 mg QD exposure.
2. **Misattributed BRD9/pyroptosis potency (`PMID:41943612`):** Gai et al. (2026, *Ren Fail*) do **not** show direct NLRP3 binding. They identify DTG as a **BRD9** (`UniProt: Q9H8M2`) inhibitor that destabilizes *NLRP3* mRNA downstream in high-glucose HMrSV5 mesothelial cells, reporting a cellular `IC50 = 5.277 uM` (`5,277 nM`)—**55x–120x above** achievable clinical unbound `Cmax,u`.
3. **Anti-geroprotective metabolic & mitochondrial toxicity:** Independent preclinical and human-tissue studies show DTG impairs brown/beige adipocyte **UCP1**, mitochondrial complex IV, and energy expenditure (`PMID:35512127`), and drives adipose fibrosis and insulin resistance (`PMID:32166319`), matching FDA-labeled clinical weight gain.
4. **Database synonym-collision pitfall uncovered:** Five ChEMBL/BindingDB records attached to `CHEMBL1229211` (`CHEMBL3397037`, `CHEMBL4130636`, `CHEMBL4613307`, `CHEMBL5046239`, `CHEMBL5131436`) report potent sigma-2 (`CHEMBL4105864`, `Ki = 18.0–32.0 nM`) and sigma-1 (`CHEMBL4153`, `Ki = 71.0–124.0 nM`) binding. Assay descriptions reveal radioligand displacement of **`[3H]DTG`**—**`1,3-di-o-tolylguanidine`**, *not* dolutegravir. Automated off-target panels must blacklist this collision.
5. **Metal-chelator docking artifact risk:** DTG's `5-hydroxy-4-oxo-3-carbamoyl` triad is engineered to chelate two catalytic `Mg2+` ions in HIV-1 integrase (`CHEMBL3471`, `IC50 = 0.5–2.7 nM`). NLRP3's NACHT AAA+ ATPase domain relies on a `Mg2+`-coordinating Walker B motif; empirical docking without MD frequently over-scores divalent-metal chelators in polar ATP/Mg2+ pockets.

---

## 2. Literature Novelty & Conflicting Mechanistic Evidence

| Study / Source | System & Exposure | NLRP3 / Inflammasome Finding | Audit Interpretation |
| :--- | :--- | :--- | :--- |
| `PMID:41943612` (Gai et al., 2026, *Ren Fail*; DOI `10.1080/0886022x.2026.2644768`) | Human HMrSV5 mesothelial cells, high glucose; CETSA + docking | Direct **BRD9** (`Q9H8M2`) binding; accelerates *NLRP3* mRNA degradation, reduces caspase-1/GSDMD/IL-1beta/IL-18 (`IC50 = 5.277 uM`) | **Indirect mechanism**, not direct NLRP3 binding; `IC50` is **55x–120x** above `Cmax,u` |
| `PMID:42292407` (Perez-Gonzalez et al., 2026, *Front Immunol*; DOI `10.3389/fimmu.2026.1784890`) | Prospective human cohort (`n = 35`), switch 3DR -> **DTG-based 2DR**, 12 mo | Plasma **IL-18 increased** (`63.33 -> 75.10 pg/mL`, `p = 0.009`); MIG increased (`p = 0.017`); IL-6 flat (`2.24 pg/mL`) | **Direct human counter-evidence** to systemic NLRP3 inhibition (caveat: regimen switch) |
| `PMID:37047241` (Mohan et al., 2023, *Int J Mol Sci*; DOI `10.3390/ijms24076267`) | HepG2 liver cells, TDF+3TC+DTG, 120 h | **Activated** *NLRP3* mRNA (`p = 0.0500`), caspase-1 (`p < 0.0001`), *IL-1beta* mRNA (`p = 0.0015`), JNK/p-IRS1, miR-128a | Pro-inflammatory/insulin-resistant signal; confounded by 3-drug combo |
| `PMID:37148425` (Singh et al., 2023, *J Neuroimmune Pharmacol*; DOI `10.1007/s11481-023-10063-0`) | Mouse primary microglia & iTat mice; TDF/FTC/DTG (`1 uM` ea) + Tat + cocaine | **Activated** NLRP3 via lysosomal/autophagy impairment (Beclin1-dependent) | Pro-inflammatory CNS signal; confounded by HIV Tat, cocaine, and combo |
| `PMID:39694340` (Hou et al., 2025, *BMCL*; `CHEMBL6153034`) | LPS-induced mouse BV-2 microglia (`CHEMBL614781`) | DTG NO inhibition: `95.97%` at `1 uM` vs `51.18%` at `10 uM` (viability `97.5% -> 77.6%`); triazole analog **6k** blocks **STAT1/3** | Non-monotonic DTG signal; mechanism of analogs is STAT1/3, not NLRP3 |
| ChEMBL (`CHEMBL1229211`, 251 total records) | Curated bioactivity database | Zero recorded NLRP3 (`CHEMBL1741208`) or BRD9 activities; sigma-1/2 entries are `[3H]DTG` synonym errors | Novel target hypothesis computationally, **unvalidated experimentally** |

**Novelty conclusion:** Direct physical NLRP3 inhibition by DTG is unpublished (chemically distinct, Tanimoto `0.1942`), but translational data tilt **neutral-to-pro-inflammatory** rather than NLRP3-suppressive. Notably, ClinicalTrials.gov shows **0 trials** of DTG targeting NLRP3, inflammasome, pyroptosis, or BRD9 (existing studies focus on HIV, PK in >=60 y [`NCT02509195`], neuroinflammation [`NCT04887675`], maternal/child metabolic health [`NCT04991402`], and cytokine switching [`NCT05898841`]).

---

## 3. Physicochemical Profile, Oral ADME & Quantitative Free-Concentration Math

### 3.1 ADME & Physicochemical Parameters
| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| Properties (`CHEMBL1229211`) | `ALogP = 1.35` (exp. `logP ~2.2` Na salt), `TPSA = 100.87 A^2`, `HBD = 2`, `HBA = 6`, `RTB = 3`, `0` Ro5 violations, `QED = 0.78`, `pKa ~8.2` (weak acid; 2nd ~10.1) | ChEMBL / EMA EPAR |
| BCS Class & Solubility | **BCS Class II** (low pH-dependent aqueous solubility; Na salt `~3.2 mg/mL`; high membrane permeability) | EMA EPAR / FDA |
| Absolute Oral `%F` | **Not established in humans**; rapid absorption (`Tmax 0.5 h` suspension, `1–3 h` tablet); minimal first-pass clearance | FDA Tivicay label; `PMID:23669385` |
| Food Effect | Low-/mod-/high-fat meals raise `Cmax` **+46% / +52% / +67%** and `AUC` **+33% to +66%** | FDA Tivicay label |
| Mass Balance & Metabolism | `[14C]`-DTG: `95.6%` recovered (**64.0% feces**, **31.6% urine**); primary **UGT1A1** ether glucuronide (`18.9%` urine; poor metabolizers: `-32%` CL, `+46%` AUC), minor **CYP3A4** (`7.9%`), defluorination/GSH (`1.8%`) | Castellino 2013 (`PMID:23669385`); FDA |
| Elimination `t1/2` & PPB | Terminal `t1/2 ~14 h`; PPB **`>=98.9%`** (FDA label, `fu <= 0.011`), in vitro **`99.3%–99.5%`** (`fu = 0.005–0.007`, albumin-bound) | FDA Tivicay label / EMA EPAR |
| Human CNS / CSF Exposure | Wk 2 median CSF **`18 ng/mL` (`42.9 nM`)**, Wk 16 **`13 ng/mL` (`31.0 nM`)**; CSF:total plasma `0.52% / 0.41%`, matching unbound plasma (`16.8 ng/mL = 40.1 nM`) | `ING116070` (`PMID:24944232`) |

### 3.2 Free Plasma Exposure (`Cmax,u`) vs Target Potency & Benchmarks

Thermodynamic conversion of consensus docking energy (`dG = -9.665 kcal/mol`, `dG = RT ln Kd`):
- At `25 C` (`298.15 K`): **`Kd = 82.3 nM`**
- At `37 C` (`310.15 K`): **`Kd = 154.7 nM`**
- Realistic empirical scoring uncertainty (`+/-1.5` to `+/-2.5 kcal/mol` at `25 C`): **`Kd = 1.2 nM` to `5.6 uM`** (over 3 orders of magnitude).

| Regimen (FDA Tivicay / Trial) | Total `Cmax` (`ug/mL` / `nM`) | `Cmax,u` (`fu = 0.005–0.007`) | `Cmax,u` upper (`fu = 0.011`) | `Ctau,u` (`fu = 0.011`) | `AUC0-24` (`ug*h/mL`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **50 mg QD** (adult HIV-1) | `3.67` / `8,751 nM` | `43.8–61.3 nM` | `96.3 nM` | `29.1 nM` (`1.11 ug/mL` tot) | `53.6` (27% CV) |
| **50 mg QD + high-fat meal** | `6.13` / `14,614 nM` | `73.1–102.3 nM` | `160.8 nM` | — | `89.0` (est. +66%) |
| **50 mg BID** (w/ inducers) | `4.15` / `9,896 nM` | `49.5–69.3 nM` | `108.9 nM` | `55.6 nM` (`2.12 ug/mL` tot) | `75.1` (35% CV) |
| **250 mg SD** (`ING111856` TQT, ~3x QD) | `~11.01` / `~26,253 nM` | `~131–184 nM` | `~289 nM` | — | — |

| Target / Assay Benchmark | Potency (`IC50` / `Kd`) | `Cmax,u (96.3 nM) / IC50` | `Cmax,u (52.5 nM) / IC50` | Fold Gap (`IC50 / Cmax,u 96.3 nM`) |
| :--- | :--- | :--- | :--- | :--- |
| HIV-1 integrase WT (canonical; `CHEMBL3471`) | `0.5–2.7 nM` (`0.2 ng/mL`) | `35.7x` (vs `2.7 nM`) | `19.4x` | Sufficient (primary target) |
| **NLRP3 docking `Kd` (25 C / 37 C)** | `82.3 nM` / `154.7 nM` | `1.17x` / `0.62x` | `0.64x` / `0.34x` | `0.9x–1.6x` (**`Ctau,u/Kd = 0.19–0.35x`**) |
| NLRP3 ref **MCC950** (`CHEMBL4288808`) | `7.5–8.1 nM` (`PMID:25686105`; `8.0 nM` `CHEMBL5137033`) | Benchmark only | Benchmark only | Target class potency bar |
| BRD9 / HMrSV5 pyroptosis (`PMID:41943612`) | `5,277 nM` | `0.018x` | `0.010x` | **`54.8x` below potency** |
| **OCT2** renal transporter (FDA label) | `1,930 nM` | `0.050x` | `0.027x` | `20.0x` (still inhibits clinically!) |
| **FOLR1** receptor (`PMID:31259764`) | `4,400 nM` | `0.022x` | `0.012x` | `45.7x` |
| **MC4R** binding (nonclinical low end; `PMID:32109250`) | `5,310 nM` (`5.31–56.1 uM`) | `0.018x` | `0.010x` | `55.2x` (unlikely clinical driver) |
| **MATE1** renal transporter (FDA label) | `6,340 nM` | `0.015x` | `0.008x` | `65.9x` |
| **hERG** (`16.1%` inhib @ max soluble conc.) | `>20,000 nM` | `<0.005x` | `<0.003x` | **`>208x`** (clean) |

**Delivery / Formulation Assessment:** Phytosome, liposomal, or sublingual formulations **cannot fix the true bottleneck**. DTG is BCS Class II (dissolution-limited, high permeability); lipid/fed dosing lifts total `AUC` by `+66%`, yet **`99.3%–99.5%` albumin binding** still restricts free plasma and CSF concentrations to `~40–161 nM` at approved doses. Sustained NLRP3 target coverage (typically needing `Ctau,u / IC50 >= 3x–10x`, cf. MCC950 at `8 nM`) is unachievable unless true experimental NLRP3 `IC50` is **<5–10 nM**—unlikely for an unoptimized `Mg2+` chelator.

---

## 4. Safety, Regimen Fit, Access & Patent / FTO Landscape

- **Cardiovascular (Clean):** No hERG `IC50` up to `20 uM` (`16.1%` inhib, solubility cap); TQT study (`ING111856`, 250 mg SD vs moxifloxacin 400 mg) showed max `ddQTcF = 1.99–2.4 ms` (upper CI `4.53–4.9 ms`, `<10 ms`).
- **Metabolic & Adipose (Anti-geroprotective Liability):** Clinical weight gain (FDA label); in preclinical models DTG downregulates **UCP1**, reduces brown/beige adipose complex IV respiration and energy expenditure, and blunts insulin-stimulated glucose uptake (`PMID:35512127`). Human/simian adipose tissue exhibits **pro-adipogenic, pro-fibrotic remodeling and insulin resistance** (`PMID:32166319`).
- **DILI & Hypersensitivity:** ALT `>3x ULN` in `2–5%` of phase 3 trials (similar to comparators), plus rare postmarketing FAERS acute DILI/hepatic necrosis (higher risk in HBV/HCV coinfection). Rash `<1%` in trials, with rare **severe hypersensitivity, SJS, and DRESS** requiring immediate permanent discontinuation.
- **Neuropsychiatric:** Insomnia `>=2%` in trials; real-world discontinuation for neuropsychiatric AEs reaches **`2.5–3.5%`** (up to `~7%` in vulnerable subgroups), with depression/suicidality mainly in patients with psychiatric history. Free CNS penetration confirmed (`ING116070`).
- **Embryo-Fetal:** Early Tsepamo NTD signal (`0.94%`, 2018) declined to **`~0.2–0.3%`** in later updates (WHO endorses DTG with counseling); FDA advises pregnancy testing/discussion. Mechanistically linked to noncompetitive `FOLR1` antagonism (`IC50 ~4.4 uM`, `PMID:31259764`).
- **DDIs & Polyvalent Cations:** Benign serum creatinine elevation and major DDIs via **OCT2/MATE1** (**dofetilide contraindicated**; restricts **metformin** and **dalfampridine**). Oral `Ca2+/Fe2+/Mg2+/Al3+` supplements chelate DTG in the gut (must separate **2 h before or 6 h after**)—a severe adherence burden for older adults taking routine mineral/antacid regimens.
- **HIV Resistance Risk:** Standalone chronic off-label use in undiagnosed HIV-1-positive individuals risks selecting **INSTI-resistant viral strains**.
- **Lab, OTC & Cost Access:** **Prescription-only (Rx)**—never OTC. Research reagent available (`CAS 1051375-16-6`) from **MedChemExpress (`HY-13238`)**, **Cayman Chemical**, and **Sigma-Aldrich (`SBR00080`)**. Clinically, **brand-name US Tivicay 50 mg WAC is `~USD 95.80/tablet` (`~USD 2,874/30-day supply`)** with **no AB-rated US generic**; low-cost generics exist *only* in LMICs under Medicines Patent Pool (MPP) voluntary licenses.
- **Patent / FTO:** Core PCT `WO2006116764` / `EP1874117` (base 20-year term **April 2026**). US compound patent **`US8129385`** expires **October 5, 2027** (pediatric exclusivity through **April 5, 2028**). Secondary Orange Book patents **`US9242986`** (process/intermediates, Dec 2029 + PED) and **`US10426780`** (regimen, Jan 24, 2031) further defer US generic entry. Google Patents returned **no composition/method patents claiming DTG as a direct NLRP3 or BRD9 inhibitor**.

---

## 5. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| Target Validation & Docking Artifact | Rigid docking only (`-9.665 kcal/mol`, no MD); `Mg2+`-chelating triad risks over-scoring NLRP3 Walker B; `0` ChEMBL NLRP3 entries | **Critical** | `CHEMBL1229211`; `CHEMBL1741208` |
| Human Directionality / Biomarker | Plasma **IL-18 significantly increased** 12 mo after switching to DTG-based 2DR (plus hepatic/microglial combo activation) | **Critical** | `PMID:42292407`; `PMID:37047241`; `PMID:37148425` |
| Free Exposure vs Potency | `Cmax,u = 43.8–96.3 nM`, `Ctau,u <= 29.1 nM` (CSF `31–43 nM`); `Ctau,u/Kd = 0.19–0.35x` vs unvalidated docking; `55x` below BRD9 `IC50` | **High** | FDA label; `PMID:24944232`; `PMID:41943612` |
| Chronic Metabolic / Aging Toxicity | Weight gain, **UCP1/complex IV suppression**, lower energy expenditure, adipose fibrosis, insulin resistance | **High** | `PMID:35512127`; `PMID:32166319`; FDA label |
| Public Health / Rx / Cost | Rx-only HIV-1 INSTI (resistance risk); **no US generic** until >=2028 (`~USD 2,874/mo` WAC); secondary patents to 2031 | **High** | `US8129385`; `US9242986`; `US10426780` |
| DILI / Hypersensitivity / CNS | Rare idiosyncratic DILI, SJS/DRESS; `2.5–3.5%` real-world neuropsychiatric discontinuations; `OCT2`/`MATE1` DDIs & cation chelation | **Moderate** | FDA/EMA labels; Dat'AIDS cohort |
| Embryo-Fetal (`FOLR1`) | Updated Tsepamo NTD risk `~0.2–0.3%`; noncompetitive `FOLR1` `IC50 ~4.4 uM` (`46x` above `Cmax,u`) | **Low–Mod** | `PMID:31259764`; FDA label |
| Curation Synonym Collision | ChEMBL sigma-1/2 `Ki` (`18–124 nM`) reflects **`[3H]DTG` (`1,3-di-o-tolylguanidine`)**, not dolutegravir | **Data QA** | `CHEMBL4105864`; `CHEMBL4153`; `CHEMBL5131436` |
| Cardiac / hERG / QT | `16.1%` hERG inhib at `20 uM` (`>208x` margin); TQT max `ddQTcF <= 2.4 ms` (CI `<5 ms`) | **Low (Clean)** | `ING111856`; FDA/EMA reviews |

---

## 6. Recommended De-Risking Action (Close-Out Only)

Do **not** advance parent dolutegravir toward *in vivo* aging or NLRP3 efficacy cohorts. If the discovery team wishes solely to test whether the carbamoyl-pyridone scaffold merits synthetic decoupling (cf. non-HIV triazole analog **6k** in `PMID:39694340`), execute one inexpensive biochemical falsification experiment:
- **Dose-response IL-1beta ELISA** (LPS + nigericin-primed human THP-1/PBMCs, `0.01–30 uM` ± **MCC950** positive control `CHEMBL4288808`) **plus cell-free purified NLRP3 ATPase assay** across titrated `[Mg2+]` to separate true allosteric NACHT inhibition from divalent-cation chelation or BRD9-mediated transcriptional effects (kill if `IC50 > 500 nM` or Mg2+-reversible).