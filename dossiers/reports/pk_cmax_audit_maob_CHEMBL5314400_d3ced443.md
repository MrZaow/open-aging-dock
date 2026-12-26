<!-- task_key=pk_cmax_audit:maob_CHEMBL5314400 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# OpenAgingLab `pk_cmax_audit`: DWP05195 (`maob_CHEMBL5314400`)

**Target:** MAO-B (`P27338`, `CHEMBL2039`) | **Candidate:** DWP05195 (`DWP-05195`, `CHEMBL5314400`, CID `56948407`, CAS `904309-12-2`, UNII `7AH7G4DT2X`) | **Phase:** 2 (completed, stalled) | **Docking:** `-11.431 kcal/mol` (`STABLE_BINDER`) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Executive Verdict
**`PK_LOW_EXPOSURE`** (secondary risks: chronic TRPV1 thermoregulatory/hyperthermia liability; off-target ROS/ER-stress cytotoxicity). Oral DWP05195 achieves micromolar **total** plasma exposure at Phase 2 doses (`Cmax,ss = 2.24–5.51 uM`, `100–300 mg QD`) with `t1/2,ss = 36.4–49.1 h`, but **`%F`, human PPB (`fu`), food effect, CYP/UGT pathways, and `Kp,uu` are all undisclosed**. Given high lipophilicity (`ALogP 5.47`, `XLogP 4.3`, 4 aryl rings, `Br`/`CF3`), plausible `fu = 0.001–0.01` (99.0–99.9% bound) gives **`Cmax,u = 5.5–55.1 nM` at `300 mg QD`** (`0.055–0.55x` of `100 nM`; `0.006–0.055x` of `1 uM`; `0.0006–0.0055x` of `10 uM`). After CNS `Kp,uu`, unbound brain exposure likely falls below `100 nM` unless `fu >= 0.02` AND `Kp,uu ~ 1.0`. Exposure plateaus above `200 mg QD`.

## 2. Identity, Regulatory Status & Target Evidence
| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| IUPAC | `6-bromo-2-[5-[3-(trifluoromethyl)pyridin-2-yl]pyridin-2-yl]-1H-benzimidazole` | PubChem `56948407` |
| SMILES / Key | `FC(F)(F)c1cccnc1-c1ccc(-c2nc3ccc(Br)cc3[nH]2)nc1` / `WGAVAOCYBMNWID-UHFFFAOYSA-N` | ChEMBL `5314400` |
| Physchem | `C18H10BrF3N4`, `MW 419.20 Da` (26 HA), `ALogP 5.47` (1 Ro5 viol.), `XLogP 4.3`, `TPSA 54.46 A^2`, `HBD 1`, `HBA 3` (`6` w/ F), `RotB 2`, `QED 0.47` | ChEMBL / PubChem |
| FDA / EMA | **No label/approval** (OpenFDA = 0, DailyMed = 0; GSRS `"approved"` is chemical-UNII curation only) | OpenFDA, DailyMed, GSRS |
| Known MoA | Competitive **TRPV1 antagonist** (`CHEMBL4794`, Daewoong) | ChEMBL, `PMID:28479852` |
| Patents | `WO-2006080821-A1`, `KR-101099303-B1`, `US-9199965-B2`, `EP-1861387-B1` (comp.); `WO-2012044043-A2`, `US-9040572-B2` (process) | PubChem Xrefs, `PMID:36677895` |

**MAO-B evidence gap:** ChEMBL has **0 bioactivities** for `CHEMBL5314400`, and PubMed/EuropePMC have **0 hits** linking DWP05195 to MAO-B. The docking score (`-11.431 kcal/mol`; `LE = 0.440 kcal/mol/HA`; naive `exp(dG/RT) = 4.18 nM` is **not** an experimental `Ki`) is unvalidated and vulnerable to hydrophobic inflation (`ALogP 5.47`). Approved `CHEMBL2039` MAO-B inhibitors show experimental low-nM potency: **rasagiline** (`CHEMBL887`, `IC50 4.4–46.0 nM`, `Ki 700 nM`), **selegiline** (`CHEMBL972`, `IC50 7.0–20.0 nM`, `Ki 970 nM`), **safinamide** (`CHEMBL396778`, `IC50 7.67–80.0 nM`, `Ki 450 nM`).

## 3. Human Oral Dosing & Clinical PK Parameters
Primary source: randomized, double-blind, placebo-controlled SAD (`NCT00969787`, n=80) and MAD (`NCT01094834`, n=40 completed/41 enrolled, QD x 8 d) in healthy Korean males (20–45 y, mean 68.8 kg, LLOQ 5 ug/L; `PMID:28479852`, `PMC5411174`, Table 2). Conversion: `1 ug/L = 2.3855 nM` (`MW 419.20`).

| PK/ADME Parameter | Value / Status |
| :--- | :--- |
| Oral Regimens | SAD `10–600 mg`; MAD `100–400 mg QD x 8 d`; Ph2 `100, 200, 300 mg` tab (`NCT01557010`, 8 wk) |
| Bioavailability (`%F`) | **Not disclosed** (no human IV or published animal `%F`) |
| Food Effect | **Not disclosed** (no fed/fasted study) |
| `Tmax` / Profile | Median `1.0–3.0 h` (SD), `1.5–3.5 h` (SS); double peaks `<24 h` (suggests enterohepatic cycling) |
| Renal Excretion (`fe`) | **`<0.1%`** unchanged in urine (SD/MD) -> predominantly hepatic/non-renal clearance |
| CYP / UGT / Transporters | **Not disclosed** (no HLM, CYP, DDI, or P-gp/BCRP data published) |
| `CL/F,ss` / `Vz/F,ss` | `10.0–16.6 L/h` (`0.145–0.241 L/h/kg`) / `636–872 L` (`100–400 mg QD`; calc. from Table 2) |
| PPB (`fu`) | **Not disclosed**; predicted `0.001–0.01` (99.0–99.9% bound) for `ALogP 5.47` 4-aryl scaffold |
| `t1/2` / `Rac` | SD `31.1–62.8 h`; SS **`36.4–49.1 h`** (Results text typo: `35.3–49.1 h`). Observed `Rac 1.2–1.5` vs 1-comp predicted `2.73–3.48` (`tau=24 h`) -> multi-phase kinetics, cycling, or mild auto-induction |
| Linearity / Plateau | SD `AUClast` slope 95% CI `0.81–0.95` (sub-proportional); SS CI `0.54–1.25`, **mean `Cmax,ss` plateaus** at `200–400 mg QD` |

| Regimen (n) | `Tmax` (h) | Total `Cmax` (ug/L) | `Cmax` (nM / uM) | `AUC` (ug*h/L)* | `AUC` (uM*h) | `t1/2` (h) | `CL/F` (L/h) | `Rac` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `10 mg` SD (8) | 1.5 | 142.1±42.4 | 339 / 0.34 | 1,428±715 | 3.41 | 31.1±13.5 | 7.00 | — |
| `50 mg` SD (8) | 2.3 | 449.0±63.8 | 1,071 / 1.07 | 5,961±2,726 | 14.22 | 31.5±12.2 | 8.39 | — |
| `100 mg` SD (8) | 1.5 | 743.9±201.5 | 1,775 / 1.77 | 10,741±4,301 | 25.62 | 42.2±19.6 | 9.31 | — |
| `250 mg` SD (8) | 2.3 | 1,329.0±177.0 | 3,170 / 3.17 | 17,094±4,145 | 40.78 | 31.3±22.1 | 14.63 | — |
| `400 mg` SD (8) | 2.0 | 2,106.7±340.8 | 5,026 / 5.03 | 43,867±22,980 | 104.65 | 45.3±7.7 | 9.12 | — |
| `600 mg` SD (8) | 3.0 | 3,012.4±823.0 | 7,186 / 7.19 | 83,942±50,324 | 200.24 | 62.8±30.1 | 7.15 | — |
| **`100 mg QD`** (7) | 3.0 | 939.1±423.9 | **2,240 / 2.24** | 8,327±2,680 | 19.86 | 36.7±16.5 | 12.01 | 1.3±0.3 |
| **`200 mg QD`** (8) | 1.5 | 1,975.1±602.4 | **4,712 / 4.71** | 20,041±5,872 | 47.81 | 49.1±35.8 | 9.98 | 1.5±0.4 |
| **`300 mg QD`** (8) | 3.5 | 2,311.7±856.9 | **5,515 / 5.51** | 20,941±10,412 | 49.95 | 37.6±44.9 | 14.33 | 1.2±0.4 |
| `400 mg QD` (8) | 2.5 | 2,348.2±615.0 | 5,602 / 5.60 | 24,082±9,393 | 57.45 | 36.4±13.3 | 16.61 | 1.4±0.3 |

*\*`AUCinf` for SD; `AUCtau,ss` for QD SS. Note `20 mg SD` (`245.8 ug/L`) and `150 mg SD` (`1,202.4 ug/L`) omitted for brevity. `AUCtau,ss/AUCinf,SD` = `0.78` (`100 mg`) and `0.55` (`400 mg`), indicating absorption saturation, auto-induction, or inter-cohort variability.*

## 4. Unbound Concentration Math (`Cmax,u = Cmax,total * fu`) & Engagement Ratios
At the top Phase 2 dose (**`300 mg QD` SS: `Cmax,total = 2,311.7 / 419.20 = 5,514.6 nM`; `Cavg,ss = 2,081.5 nM`**):

| `fu` (PPB %) | `Cmax,u` `300 mg QD` | `Cavg,u` | `/100 nM` | `/1 uM` | `/10 uM` | `Cmax,u` `100 mg QD` | `Cmax,u` `600 mg SD` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0.001` (99.9%) | **5.51 nM** | 2.08 nM | 0.055x | 0.0055x | 0.00055x | 2.24 nM | 7.19 nM |
| `0.005` (99.5%) | **27.57 nM** | 10.41 nM | 0.276x | 0.0276x | 0.00276x | 11.20 nM | 35.93 nM |
| `0.010` (99.0%) | **55.15 nM** | 20.81 nM | 0.551x | 0.0551x | 0.00551x | 22.40 nM | 71.86 nM |
| `0.020` (98.0%) | 110.29 nM | 41.63 nM | 1.103x | 0.1103x | 0.01103x | 44.80 nM | 143.72 nM |
| `0.050` (95.0%) | 275.73 nM | 104.07 nM | 2.757x | 0.2757x | 0.02757x | 112.01 nM | 359.30 nM |
| `0.100` (90.0%) | 551.46 nM | 208.15 nM | 5.515x | 0.5515x | 0.05515x | 224.02 nM | 718.61 nM |

For plausible `fu = 0.001–0.01`, `Cmax,u` misses `100 nM` by `1.8–18x`, `1 uM` by `18–180x`, and `10 uM` by `180–1,800x` (even `600 mg SD` gives only `7.2–71.9 nM`).

## 5. BBB / CNS Exposure
No experimental `Kp`, `Kp,uu`, CSF, or P-gp/BCRP efflux data exist. Calculated CNS MPO (`PMID:22778837`, `PMID:26991242`, weak base `pKa ~5.5`) is **`3.41/6.0`** (`ALogP 5.47`) or **`3.76/6.0`** (`XLogP 4.3`)—below the `>=4.0` CNS desirability threshold despite favorable `TPSA` (`54.46 A^2`) and `HBD` (`1`). Computing `Cmax,u,brain = Cmax,total * fu,p * Kp,uu` at `300 mg QD` (`5,514.6 nM`):
- `fu = 0.001`, `Kp,uu = 0.1–1.0`: **`0.55–5.51 nM`** (`0.006–0.055x` of `100 nM`).
- `fu = 0.005`, `Kp,uu = 0.1–1.0`: **`2.76–27.57 nM`** (`0.028–0.276x` of `100 nM`).
- `fu = 0.010`, `Kp,uu = 0.1–1.0`: **`5.51–55.15 nM`** (`0.055–0.551x` of `100 nM`).
- Reaching `>=100 nM` free in brain requires both `fu >= 0.02` AND passive equilibrium `Kp,uu = 1.0` (`110.3 nM`).

## 6. Safety, Thermoregulation & Off-Target Cytotoxicity
- **Human thermoregulation (`PMID:28479852`, Table S1):** No SAEs, ECG, or lab abnormalities; all AEs resolved spontaneously. However, **hyperthermia (`>38.0 C`, max `38.3 C`)** hit **2/8** at `400 mg SD` (`25%`), **3/8** at `600 mg SD` (`37.5%`), and **1/8** at `400 mg QD`. `"Feeling cold"` occurred in **`100%`** of subjects at `600 mg SD` and `200–400 mg QD` (`305` total ADRs in `36/41` MAD subjects; `277` common ADRs in active arms vs `16` placebo).
- **TRPV1 class risk:** Polymodal TRPV1 antagonists elevate body temperature via tonic proton/heat blockade (`PMID:31926897`), as seen with AMG-517 (`PMID:18337008`, `PMID:18805596`) and AZD1386 (`PMID:21410733`, `PMID:23320520`), unlike mode-selective NEO6860 (`PMID:30706039`). DWP05195's pyrexia (`38.3 C`) is milder than AMG-517 (`39.9 C`; note `PMID:28479852` ref 31 mis-cites SB-705498, `PMID:17659837`), yet poses real chronic risk in older/frail adults.
- **TRPV1-independent cytotoxicity (`PMID:32604833`, `PMC7352786`):** Induces NOX/`p47phox`–ROS–p38–CHOP ER-stress apoptosis in ovarian cancer cells (48 h MTT, 5% FBS): `A2780 IC50 = 17.61±1.12 uM`, `TOV-21G 35.92±7.34`, `Hey8A 40.83±4.02`, `SKOV3 43.87±5.59`, `OVCAR3 78.86±27.05 uM`. Total `Cmax` at `300 mg QD` (`5.51 uM`) and `600 mg SD` (`7.19 uM`) sits only **`3.19x` and `2.45x`** below A2780 `IC50` (unbound margin is wider, though 5% FBS also binds lipophilic drug).

## 7. ClinicalTrials.gov & Aging Relevance
| NCT ID | Phase / N | Population (Age) | Doses | Status / Results |
| :--- | :--- | :--- | :--- | :--- |
| `NCT00969787` | Ph1 SAD (80 est.) | Healthy males (20–45 y) | `10–600 mg` oral | COMPLETED (2009); `PMID:28479852` |
| `NCT01094834` | Ph1 MAD (40 est.) | Healthy males (20–45 y) | `100–400 mg QD x 8 d` | COMPLETED (2010); `PMID:28479852` |
| `NCT01557010` | Ph2 RCT (140 act.) | Postherpetic neuralgia (20–80 y) | `100, 200, 300 mg` vs PBO (8 wk) | COMPLETED (Dec 2013); **unpublished** |

No longevity, Alzheimer's, or Parkinson's trials exist. `NCT01557010` addresses PHN (age-associated neuropathic pain; derived review `PMID:36729473`), but results were never posted and development stalled post-Phase 2 (`PMC10749524`, `PMC12834142`, `PMC12989024`). *(Literature audit note: `PMC7999963` Table 2 mislabels `NCT01557010` as postoperative dental pain.)*

## 8. Go / No-Go Gates
Retain **`PK_LOW_EXPOSURE`** pending four mandatory experiments: (1) recombinant hMAO-B/hMAO-A `IC50`/`Ki` and reversibility assay; (2) human equilibrium-dialysis `fu,p`/`fu,brain`, HLM/CYP phenotyping, `%F`, and food effect (explaining the `Rac` mismatch and `>=200 mg` plateau); (3) MDCK-MDR1/BCRP efflux and rodent `Kp,uu`; (4) confirm `MAO-B IC50 <= 10–30 nM` so doses `<=50–100 mg QD` avoid the `>=200–400 mg` TRPV1 pyrexia/cold and ROS liabilities.