# Tier 1 Primary Audit: Zoliflodacin (`BROAD_04783` / `CHEMBL3544978`) vs. Human NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY` *(for direct clinical/chronic repurposing as an aging therapeutic; note acute single-dose human safety is acceptable and novelty as an unvalidated in vitro chemical scaffold/MCC950-pocket probe is high)*  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (neither `CHRONIC_DAILY_CANDIDATE` nor validated `INTERMITTENT_PULSE_ONLY`; zero repeat-dose human clinical data)  
**Target:** Human NACHT, LRR and PYD domains-containing protein 3 — NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`)  
**Compound:** Zoliflodacin (`AZD0914`, `ETX0914`, **Nuzolvence®**) | **CAS:** `1620458-09-4` | **UNII:** `FWL2263R77` | **PubChem CID:** `76685216` | **InChIKey:** `ZSWMIFNWDQEXDT-ZESJGQACSA-N`  
**Regulatory Status Update:** **FDA-approved** (not merely Phase 3 as listed in the library snapshot). U.S. FDA approved **NDA 219491** (Type 1 NME, Priority Review; Entasis Therapeutics / La Jolla Pharmaceutical Company / Innoviva Specialty Therapeutics) on **2025-12-12** as a **single 3 g oral suspension dose** for uncomplicated urogenital gonorrhea (ages ≥12 y, ≥35 kg; label effective `2026-10-13`, v4; `PMID:42002647`, DOI:`10.1007/s40265-026-02308-y`).

---

## 1. Executive Summary

Zoliflodacin is a first-in-class spiropyrimidinetrione bacterial type II topoisomerase inhibitor whose docking pose (`-9.632 kcal/mol`; MD `STABLE_BINDER`, RMSD `2.391 Å`, interaction energy `-34.67 kcal/mol`) maps directly onto the canonical MCC950/CRID3 allosteric pocket of the NLRP3 NACHT domain with very low fingerprint similarity to known NLRP3 ligands (`max_tanimoto = 0.1504`). **No published experimental or ChEMBL data link zoliflodacin to NLRP3 inhibition or aging pathways.** Although acute single-dose human safety is clean (negative TQT study, no boxed warning, HepG2 IC50 > 50 µM, low DILI signal), **direct repurposing of zoliflodacin for aging/inflammaging fails clinical safety and stewardship gating**: (1) **narrow-margin teratogenicity** (mouse exencephaly at `1.6×` MRHD AUC; NOAEL `0.6×`), (2) **testicular toxicity / impaired male fertility** in rats and dogs (`2.3–8.1×` MRHD, only partially reversible; ongoing FDA Phase 4 PMR `NCT07640477`), (3) **Ames TA102 mutagenicity**, **zero carcinogenicity studies**, and **zero repeat-dose human trials**, (4) **poor predicted CNS/BBB penetration** (TPSA `143.31 Å²`, P-gp/BCRP substrate), (5) **multiple transporter inhibitions** (P-gp, BCRP, OAT1/3, OATP1B1/3), and (6) **severe antimicrobial resistance (AMR) stewardship conflict** for a newly approved last-line oral gonorrhea antibiotic (*C. difficile* risk, commensal resistance transfer).

---

## 2. Target Novelty, Structural Pose & ChEMBL Pharmacology

### 2.1 PubMed / EuropePMC & ChEMBL Novelty Audit
- **ChEMBL (`CHEMBL3544978` vs. `CHEMBL1741208`):** **`0` bioactivity records** against human NLRP3 (47 total ChEMBL records across bacterial gyrase, MICs, ADMET, HepG2, and mouse L5178Y).
- **EuropePMC strict query** `("zoliflodacin" OR "AZD0914" OR "ETX0914" OR "Nuzolvence") AND ("NLRP3" OR "inflammasome")`: **7 co-occurrence hits**, all broad infectious-disease, STI, atypical-pneumonia, sepsis/MODS, or AMR reviews mentioning antibiotics and NLRP3 independently (`PMID:42443151`, `PMID:35408911`, `PMID:39301259`, `PMID:28159161`, `PMID:41179705`, `PMID:28539503`). **Zero studies** report direct NLRP3 binding, inflammasome blockade, pyroptosis suppression, IL-1β inhibition, or geroprotection by zoliflodacin or spiropyrimidinetrione analogs.
- **Structural novelty & binding-site fidelity:** Contacting residues `ALA227_A, ALA228_A, PRO352_A, ILE574_A, PHE575_A, ARG578_A, GLU629_A` match the **canonical MCC950/CRID3 allosteric NACHT pocket** adjacent to the Walker A motif (structural references: PDB `7ALV` [2.835 Å], `7PZC` [3.9 Å], `8WSM` [2.7 Å]; `PMID:36669831`, `PMID:40033437`, `PMID:42515785`). In principle, the acidic spiropyrimidinetrione (barbiturate-like triketo) core may mimic the sulfonylurea H-bond acceptor/donor network engaging Ala227–Ala228 and Arg578; however, docking protonation/tautomer assumptions are unverified and scoring energy alone cannot establish potency or functional stabilization of the inactive NACHT conformation.

### 2.2 Reference Comparison & Known Pharmacology (ChEMBL / Literature)

| Compound / Target | Identifier / Organism | Formula / MW (g/mol) | TPSA (Å²) / ALogP | Potency / Value | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Zoliflodacin** (query) | `CHEMBL3544978` | `C22H22FN5O7` / `487.44` | `143.31` / `1.20` (`LogD7.4 1.7–2.0`) | NLRP3: **ND** (docking `-9.632 kcal/mol`, QED `0.57`) | ChEMBL / Task |
| **MCC950 / CRID3** (ref.) | `CHEMBL3183703` | `C20H24N2O5S` / `404.49` | `108.64` / `2.99` | Human NLRP3 IC50 = **`5.0–8.1 nM`** (MDM/THP-1) | ChEMBL |
| *E. coli* K-12 DNA gyrase A/AB | `CHEMBL1858` | — | — | IC50 = **`169–170 nM`** | ChEMBL |
| *S. aureus* ATCC 25923 gyrase | `CHEMBL3038482` | — | — | IC50 = **`4,300 nM`** (`4.3 µM`) | ChEMBL |
| *M. tuberculosis* H37Rv gyrase | `CHEMBL3430898` | — | — | IC50 = **`32,000 nM`** (`32 µM`) | `PMID:35500229` |
| *N. gonorrhoeae* (isolates/ATCC) | `CHEMBL614430` | — | — | MIC90 = **`0.063–0.125 µg/mL`** (`0.13–0.26 µM`) | ChEMBL / `PMID:37150058` |
| *S. aureus* / MRSA / *E. coli* | Bacterial panel | — | — | MIC = `200–780 nM` / `1,400–6,200 nM` | ChEMBL |
| *M. genitalium* / *C. trachomatis* | STI panel | — | — | MIC `<1.0 µg/mL` / `0.5 µg/mL` | `PMID:37150058` |
| Human topo IIα / IIβ | *H. sapiens* | — | — | Qualitatively **low potency** (exact IC50 not in abstract) | `PMID:26149691` |
| Human HepG2 viability (MTT) | `CHEMBL395` | — | — | IC50 **`>50,000 nM`** (`>50 µM`) | `PMID:35500229` |
| Mouse L5178Y micronucleus | `CHEMBL614720` | — | — | NOAEL **`>400 µM`** | ChEMBL |

*SMILES verification:* Task SMILES matches canonical `CHEMBL3544978` exactly (`HBD = 2`, `HBA = 9`, `RotB = 1`, `Ro5 violations = 0`).

---

## 3. Human Oral Pharmacokinetics, ADME & Free-Concentration Math

> **Data Integrity Correction:** Secondary web summaries (e.g., Wikipedia) conflate `97.8%` with oral bioavailability (`%F`). Per the Phase 1 `[14C]`-ADME study (`NCT02298920`, `PMID:30373802`) and FDA Label Table 4 (`NDA219491`), **`97.8%` is total radiolabel mass-balance recovery in excreta** (`79.6%` feces + `18.2%` urine). **Absolute human oral `%F` has not been measured via IV crossover.**

| PK / ADME Parameter | Value (Verified) | Details & Source |
| :--- | :--- | :--- |
| **Approved human dose** | `3 g` single oral dose | Oral suspension granules (≥50 kg: with food; 35–<50 kg: fasted); FDA `NDA219491` |
| **Dose proportionality** | Linear up to `800 mg` | Slightly sub-proportional `800–4,000 mg`; FDA 12.3, `PMID:30373802` |
| **Oral bioavailability (`%F`)** | Human: **Not measured** | Preclinical PO (10 mg/kg): **43.5% mouse, 31.0% rat** (ChEMBL). Human urine (`18.2%`) + fecal metabolites (`56%`) imply absorbed fraction ≥`18%` (up to ~`74%` if fecal metabolites are hepatobiliary) |
| **Food effect (3 g)** | Mod-fat: `Cmax 1.49×`, `AUC 1.53×`; High-fat: `Cmax 1.52×`, `AUC 2.01×` | `Tmax` delayed from `2.5 h` (range `1–4 h`) to `4.0 h` (`3–5.5 h`); FDA 12.3, `PMID:36824016` (`AUC0-24 +94%` high-fat) |
| **Solubility & permeability** | `66.0–66.3 µM` (JP1/JP2); HT `390 µM` | PAMPA `Peff = 0.039 × 10⁻⁶ cm/s` (ChEMBL; low passive permeability, consistent with food effect) |
| **Total `Cmax` (3 g fed, Trial 1)** | **`28.5 µg/mL` (`58.47 µM`)** | GeoMean (%GCV 21.6%), N=24 patients, 48.2–112.3 kg; FDA Table 5 (`fasted est. ~19.1 µg/mL = 39.24 µM`) |
| **Plasma protein binding / `fu`** | **`83%` bound (`fu = 0.17`)** | Blood:plasma ratio `0.69` (FDA Table 4); ChEMBL human `fu = 0.18` (10 µM), mouse `0.17`, rat `0.13` |
| **Unbound `Cmax,u` (3 g fed)** | **`9.94 µM` (`9,940 nM`)** | `58.47 µM × 0.17` (`10.52 µM` if `fu = 0.18`); fasted est. `~6.67 µM` (`6,670 nM`) |
| **`AUC0-inf` / `AUC0-inf,u` (3 g fed)** | **`353 µg·h/mL` (`724.2 µM·h`)** / **`123.1 µM·h`** | Implies 24-h **`Cavg,u = 5.13 µM`** (Trial 1); healthy-volunteer `CL/F` = `12.5 L/h` fed (`19.1 L/h` fasted) |
| **`Vz/F` & `t1/2`** | `Vz/F`: `177 L` fasted / `98.7 L` fed; `t1/2`: **`6.4 h` / `5.5 h`** | Minimal theoretical QD accumulation (`R_ac ≈ 1.05–1.08`); FDA Table 4 |
| **Metabolism (Phase I / non-CYP)** | CYP + uncharacterized non-CYP | Of CYP fraction: **CYP3A4 (68%)**, 1A2 (14%), 2C9 (10%), 2C8 (5%), 2C19 (2.7%). Major circulating metabolite **M3 = `16.4%`** (parent `72.3%`, `PMID:30373802`) |
| **Excretion** | Fecal **`79.6%`** (`1.5%` unchanged; `56%` metab.); Urine **`18.2%`** (`2.5%` unchanged) | Total `97.8%` recovery; negligible renal clearance of unchanged drug |
| **BBB / CNS penetration** | **Predicted VERY POOR** | `TPSA = 143.31 Å²` (≫ `90 Å²` cutoff), `HBA = 9`, `MW = 487.44`, **P-gp & BCRP substrate** (FDA 12.3); no human CSF/brain data published |

### Free-Concentration vs. Hypothetical NLRP3 Affinity (`Cmax,u / IC50`)
Because experimental NLRP3 `IC50`/`Ki` is **unknown**, theoretical affinity scaling is illustrative only (naive Vina `-9.632 kcal/mol` converts to `87 nM` at 298 K / `163 nM` at 310 K, **not calibrated** to experimental binding):
- **At approved single 3 g fed dose** (`Cmax,u = 9.94 µM`, 24-h `Cavg,u = 5.13 µM`): `Cmax,u/IC50` = **`99×`** (`0.1 µM`), **`9.9×`** (`1 µM`), **`0.99×`** (`10 µM`), **`0.20×`** (`50 µM`). Even potent low-µM engagement would drop below `IC50` within ~12–24 h (`t1/2 = 5.5 h`).
- **At hypothetical linear low-dose QD** (healthy-volunteer `CL/F = 12.5 L/h` fed / `19.1 L/h` fasted): `100 mg` → 24-h `Cavg,u ≈ 0.12 µM` fed (`0.08 µM` fasted); `400 mg` → `0.47 µM` fed (`0.30 µM` fasted); `800 mg` → `0.93 µM` fed (`0.61 µM` fasted). Sub-gram chronic dosing would require **sub-micromolar true NLRP3 potency** and still fail CNS exposure.

---

## 4. Clinical Safety, Toxicology, DDI & Stewardship Assessment

| Safety Domain | Finding / Exposure Margin | Severity & Chronic Repurposing Impact |
| :--- | :--- | :--- |
| **FDA Boxed Warning** | **None** (`NDA219491`) | Clean acutely |
| **Phase 3 clinical AEs** (`NCT03959527`, N=619; `PMID:41391465`) | Headache `10%`, dizziness `3%`, nausea `3%`, diarrhea `2%`; 0 SAEs/discontinuations. Labs: neutropenia `<1500/µL` `12%` (vs `14%` ceftriaxone+azithromycin; 1 case `<500/µL`), leukopenia `9%` (vs `11%`); ALT/bilirubin `<2%` | Acceptable for **1 single dose**; repeat-dose hematologic/hepatic risk **untested** |
| **Cardiac / hERG / TQT** | **Negative E14 TQT** (`NCT03613649`, 2 g & 4 g fasted; upper 1-sided 95% CI `ΔΔQTcF < 10 ms`; `PMID:34606332`). FDA 12.2 notes mild concentration-dependent QTc trend not clinically significant at 3 g | Low acute proarrhythmic risk; unassessed in elderly/polypharmacy chronic settings |
| **DILI / Cytotoxicity** | HepG2 IC50 **`>50 µM`**; no DILI warning on label (transient ALT/bilirubin `<2%`) | Low acute signal; no chronic liver data |
| **Embryo-fetal toxicity** (FDA 5.1, 5.2, 8.1) | **Mouse exencephaly & embryo-fetal loss at ≥`1.6×` MRHD AUC** (NOAEL `0.6×` MRHD); rat reduced fetal weight/delayed ossification at all doses (`≤3.2×` MRHD), loss at `8.5×`; male-mediated early pregnancy loss at `3.9×` MRHD | **HIGH** — requires pregnancy test & 3-month male contraception |
| **Testicular toxicity & male fertility** (FDA 5.3, 13.1) | **Rat (4 wk):** complete infertility (`8×` MRHD), `-31%` fertility (`4×`), degeneration (`≥7.2×`, NOAEL `2.4–3.3×`). **Rat (2 d):** epididymal exfoliation (`4×`). **Dog (4 wk):** degeneration (`≥7.5×`, NOAEL `2.3×`), persistent decreased spermatogenesis (`8.1×`) after 3-mo recovery | **CRITICAL** — FDA Phase 4 PMR **`NCT07640477`** (N=200 men) |
| **Mutagenicity & carcinogenicity** (FDA 13.1) | MLA negative; rat in vivo micronucleus negative; **Ames TA102 positive** (attributed to bacterial topo II mechanism); **NO carcinogenicity studies conducted** | **HIGH** — blocks chronic daily preventive aging use |
| **Geriatric & repeat-dose data** (FDA 8.5) | Insufficient subjects ≥65 y; **zero human multiple-dose trials** (all 8 completed trials dosed a single oral administration; `NCT07926997` lactation PK pending) | Major translational blind spot |
| **CYP / Transporter DDIs** (FDA 4, 7.1, 12.3) | **Contraindicated with mod/strong CYP3A4 inducers** (rifampin `-56%` AUC, efavirenz `-41%`). Itraconazole: `Cmax 1.03×`, `AUC 1.38–1.39×` (`PMID:41757749`). CYP2C8/9/19 inhibition IC50s `14–28×` unbound `Cmax`. **Inhibits P-gp, BCRP, OAT1, OAT3, OATP1B1, OATP1B3**; non-inducer in HepaRG | Moderate–high polypharmacy DDI risk in older adults (e.g., statins, DOACs, methotrexate) |
| **AMR stewardship & *C. difficile*** (FDA 1.2, 5.5) | Last-line oral antibiotic for MDR *N. gonorrhoeae* (Phase 3 cure `90.9%` vs `96.2%`, diff `-5.3%`; Phase 2 `PMID:30403954`). Resistance transfers from commensal *Neisseria* (`PMID:38216602`). CDI risk | **DISQUALIFYING** for chronic/intermittent non-infectious aging repurposing |

---

## 5. Commercial / Lab Access & Recommended Path Forward

- **Clinical availability:** **Rx-only** brand-name kit (**Nuzolvence®**, 3 g packet, NDC `68547-915-10`; newly approved Dec 2025). **No generic, no OTC formulation**, restricted antibiotic stewardship distribution.
- **Research access:** Synthetically tractable single-isomer small molecule indexed under **CAS `1620458-09-4`** (UNII `FWL2263R77`; verify live stock/pricing with specialty chemical vendors such as MedChemExpress/Selleckchem before ordering).
- **Recommended next step (chemical biology only, NOT human repurposing):** Do **not** pursue clinical repurposing of zoliflodacin itself. If resources allow a low-cost orthogonal probe test, assay zoliflodacin (`0.01–100 µM`) in a cell-free NLRP3 NACHT binding/ATPase assay (DSF/SPR) and LPS+nigericin human THP-1/PBMC IL-1β release alongside MCC950 (`CHEMBL3183703`, IC50 `5–8 nM`). Only if confirmed sub-micromolar, initiate de novo medicinal chemistry replacing the DNA-gyrase-binding oxazolidinone/fluoro-isoxazoloquinoline motif to eliminate antibacterial, reprotoxic, and P-gp/BCRP efflux liabilities while lowering TPSA below `90 Å²`.

---

## 6. Key Verified Clinical Trials (`ClinicalTrials.gov`, Total = 10)
- **Completed:** `NCT01929629` (Ph1 SAD, N=100), `NCT02298920` (Ph1 ADME, N=6), `NCT02257918` (Ph2 gonorrhea, N=180), `NCT03404167` (Ph1 PK, N=8), `NCT03613649` (Ph1 TQT, N=72), `NCT03718806` (Ph1 food effect, N=48), `NCT03959527` (Ph3 gonorrhea, N=1011), `NCT05635305` (Ph1 BE/DDI, N=50).
- **FDA Post-Marketing / Upcoming (Not Yet Recruiting):** `NCT07640477` (Ph4 testicular function, N=200 men), `NCT07926997` (Ph4 lactation PK, N=10).