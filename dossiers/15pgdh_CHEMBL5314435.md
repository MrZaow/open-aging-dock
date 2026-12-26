# Primary Scientific Audit — Pelecopan (`BCX9930`, `CHEMBL5314435`) vs. 15-PGDH (`CHEMBL1293255`)

## Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / INN** | **Pelecopan** (development code **`BCX9930`**; BioCryst Pharmaceuticals) |
| **Identifiers** | `CHEMBL5314435` · PubChem `CID 139560984` · CAS `2378380-49-3` · UNII `JD988C0G6J` · `DB21573` · `CHEBI:759146` · InChIKey `AUARNXJEAZFQCQ-UHFFFAOYSA-N` |
| **Target** | 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`; `CHEMBL1293255`; UniProt `P15428`) |
| **Primary / Known Target** | Complement Factor D (`CFD`, `CHEMBL2176771`, UniProt `P00746`) — discontinued Phase 2 oral inhibitor |
| **Docking Metrics** | Consensus **−10.164 kcal/mol** (`conf1`: −9.695; `conf2`: −10.633) · `max_tanimoto`: **0.2317** · `QED`: **0.4748** · 14 contacts (5 polar) · MD: not performed |
| **Clinical Repurposing Status** | **Discontinued** (all 5 Phase 2 trials terminated; prior partial clinical hold for elevated serum creatinine / crystalline nephropathy) |
| **Regimen Classification** | **`REJECTED_CLINICAL_SAFETY`** (unsuitable for chronic daily or intermittent pulse human repurposing) |
| **Audit Verdict** | **`REJECTED_CLINICAL_SAFETY`** |

**Core conclusion:** Although pelecopan (`BCX9930`) is a **novel scaffold** against 15-PGDH (zero published link to `15-PGDH`/`HPGD`, `max_tanimoto = 0.2317`) and docks convincingly into the authentic `SW209415` inhibitor pocket (`PDB 8CVN`, 9/10 residue overlap), it **fails translational safety unconditionally**. In humans, its clinical program was placed on a partial clinical hold for elevated serum creatinine (`PMID:36217774`; `PMID:42281853`), attributed in peer-reviewed nephrology/hematology literature to **crystalline nephropathy** (`PMID:37604793`; `PMID:38084255`), and **all five Phase 2 trials were terminated** (`NCT04702568`, `NCT05116774`, `NCT05116787`, `NCT05162066`, `NCT05741346`), with **acute kidney injury (AKI) SAEs in 5/28 (17.9%)** plus **tubulointerstitial nephritis SAE in 1/28 (3.6%)** in the 400 mg BID long-term safety trial (`NCT05741346`). Moreover, its potent primary activity against Complement Factor D (`IC50 = 21.7–40.7 nM`) eliminates any selectivity window versus the predicted 15-PGDH affinity (`Kd` ≈ 35.5 nM at 298 K; 68.9 nM at 310 K), adding chronic complement-suppression infection liability. Pelecopan is therefore rejected for human repurposing and retained only as a hypothetical *structural chemistry template* if both Factor D affinity and renal crystallization liabilities were engineered out.

---

## 1. Novelty & Structural / Target-Engagement Analysis

### 1.1 Literature & Database Novelty
- **PubMed / EuropePMC (`15-PGDH`/`HPGD` × `pelecopan`/`BCX9930`):** **0 hits** across PubMed and EuropePMC (`0` direct inhibition, pathway modulation, or geroscience publications). Only a single unrelated abstract-book hit appeared for `BCX9930 AND prostaglandin` (`PMC9429973`, EHA 2022 abstract book).
- **Biological context (15-PGDH in aging):** Inhibition of 15-PGDH elevates local `PGE2` and rejuvenates aged muscle mass/strength (`PMID:33303683`, Palla et al., *Science* 2021), potentiates tissue regeneration (`PMID:26068857`, Zhang et al., *Science* 2015), and promotes cartilage regeneration (`PMID:41308124`, Singla et al., *Science* 2026). High-potency known inhibitors in `CHEMBL1293255` (26,086 activities) reach **`IC50 = 0.05 nM`** (`CHEMBL6151495`, `CHEMBL6170291`, `pChEMBL = 10.30`). The canonical tool compound `SW033291` (`CHEMBL4061483`) shows **`Ki = 0.1 nM`** and **`IC50 = 2.2 nM`** (`pChEMBL = 8.66`).
- **Tanimoto novelty:** `max_tanimoto = 0.2317` confirms pelecopan is chemically distant from indexed 15-PGDH chemotypes (low scaffold overlap).

### 1.2 Active-Site Overlap & Physicochemical / SAR Critique
- **Co-crystal comparison (`PDB 8CVN`, 2.4 Å, human 15-PGDH–`SW209415`):** Comparing ligand-proximal residues (<4.5 Å, chain A, n=18) in `8CVN` against pelecopan's docking contact list reveals **9/10 (90%) direct overlap**: `ALA140_A`, `GLN148_A` (annotated substrate-binding residue in UniProt `P15428`), `GLY184_A`, `ILE210_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `PHE185_A`, `PRO144_A`. Only `GLN147_A` (immediately adjacent to `GLN148_A`) sits outside the 4.5 Å `8CVN` shell. In `PDB 2GDZ` (1.65 Å, `NAD+` complex), `GLY184_A` and `PHE185_A` directly line the cofactor pocket, while catalytic `SER138_A` and proton acceptor `TYR151_A` (UniProt `P15428`) are not listed among pelecopan's 10 contact residues.
- **Physicochemical & crystallization-risk profile:**

| Property | Pelecopan (`CHEMBL5314435`) | `SW033291` (`CHEMBL4061483`, ref) | Audit Note |
| :--- | :--- | :--- | :--- |
| Formula / MW | `C23H19FN2O4` / **406.41 Da** | `C21H20N2OS3` / 412.61 Da | Ro5 compliant (0 violations vs. 1) |
| Lipophilicity | PubChem `XLogP = 0.5`; ChEMBL `ALogP = 4.30` | ChEMBL `ALogP = 6.18` | **3.8 log-unit gap**: classic zwitterion (acid + basic amine) |
| `TPSA` / `HBD` / `HBA` | **98.58 Å²** / 2 / 5 (ChEMBL; 7 in PubChem) | 61.97 Å² / 1 / 5 | Zwitterion reduces passive permeability & BBB penetration |
| `RotB` / `HA` / Ar. rings | 7 / 30 / **4** | 6 / 27 / 4 | High aromaticity; `Fsp3 = 3/23 (0.130)` → poor solubility/crystal packing risk |
| `LE` (docking) | **0.339 kcal/mol/HA** (at −10.164 kcal/mol) | — | Moderate predicted efficiency; MD validation absent |
| `QED` | 0.4748 (ChEMBL 0.47) | 0.38 | Below ideal lead-like optimum |

**SAR/Liability insight:** Pelecopan combines a phenylacetic acid (`pKa` ≈ 4–4.5) with a 2-(aminomethyl)-3-fluoropyridine (basic primary benzylamine motif) mounted on a flat 4-aromatic-ring benzofuran–pyridine scaffold (`Fsp3 = 0.130`). Zwitterionic molecules with high aromatic planarity exhibit sharp U-shaped pH-dependent solubility minima in acidic renal tubular fluid (pH 5–6), providing a direct mechanistic explanation for the clinically suspected **renal crystal formation / crystalline nephropathy** (`PMID:37604793`; `PMID:38084255`).

---

## 2. ChEMBL Pharmacology & Off-Target Selectivity

- **Primary target (`CHEMBL2176771`, Complement Factor D):**
  - ChEMBL/patent records: `CHEMBL5729174` (`US-11370774-B2`, 2022, Compound 80e; 1,629 patent activities): Factor D esterolytic `IC50 < 1,000 nM` (`AID 1806623`, BindingDB); `US-11708347-B2` (`AID 1919587`, `10 uM` cutoff). Also reports `kon`/`koff` placeholders (values blank in API).
  - Peer-reviewed quantitative potency (`PMID:36217774`, citing `DOI:10.1182/blood-2020-133921` and `DOI:10.1182/blood-2020-138475`):
    - Biochemical Factor D assay: **`IC50 = 28.1 nM`**
    - Cellular assay (C3 fragment deposition on PNH erythrocytes): **`IC50 = 39.3 nM`**
    - Phase 1 human PK/PD modeling (alternative pathway inhibition): **`IC50 = 21.7 nM` and `40.7 nM`**
  - Class benchmarks: **danicopan** (`CHEMBL4250860`) Factor D `IC50 = 4.0 nM` (`Kd < 1.0 nM`); **vemircopan** (`CHEMBL4650325`) `IC50 < 1,000 nM`.
- **ChEMBL secondary / off-target panels:** **No** non-Factor D bioactivity records exist in ChEMBL/PubChem (including zero SDR/dehydrogenase, hERG, or CYP assays disclosed publicly).
- **Selectivity problem:** Predicted 15-PGDH docking `Kd` ≈ **35.5 nM** (298 K) / **68.9 nM** (310 K) gives a **Factor D / 15-PGDH selectivity ratio of ~0.3–1.1** (i.e., **zero selectivity**, and likely **more potent on Factor D** experimentally).

---

## 3. Quantitative Human Oral PK & Free-Concentration Exposure Math

| PK / PD Parameter | Value (Verified Source) | Notes / Audit Gaps |
| :--- | :--- | :--- |
| **Clinical dose regimens** | SAD: 10–2,000 mg; MAD: 50–500 mg Q12h & 1,000–2,000 mg Q24h; Phase 2: **400 mg BID** (initially up to **500 mg BID**; `RENEW`: 200→400 mg BID) | `PMID:40292729`; `PMC9430168`; `NCT05162066`; `NCT05741346` |
| **Oral bioavailability (`%F`)** | **Not publicly disclosed** in abstract/open-access APIs | Human PK exposure approximately dose-proportional across 10–2,000 mg (`PMID:40292729`) |
| **First-pass / metabolism (UGT/SULT/CYP)** | **Not publicly disclosed** | No dose- or time-dependent clearance change (`PMID:40292729`); carboxylic acid may undergo acyl glucuronidation (unverified experimentally) |
| **Effective half-life (`t1/2`)** | **6.45–7.75 h** at steady state (Q12h) | Requires BID dosing (`PMID:40292729`) |
| **Total & unbound `Cmax` / `fu`** | **Not publicly reported** in `PMID:40292729` abstract or open-access sources | Paywalled article; absolute `Cmax`/`fu` cannot be cited directly |
| **PD-inferred unbound exposure** | At ≥200 mg Q12h (≥400 mg/day), AP suppression **>98%** over full 12 h interval (`PMID:40292729`). Using `IC50 = 21.7–40.7 nM` (`PMID:36217774`) and Hill `n=1`: `Ctrough,u` ≈ **`IC50 × 0.98/0.02 = 1.06–1.99 µM`** | **Inferred estimate** (exact `Cmax,u`/`fu`/Hill slope unavailable; assumes reversible competitive equilibrium) |
| **CNS / BBB penetration** | **Not reported**; predicted **very low** | Zwitterionic scaffold + `TPSA 98.58 Å²` + 2 HBD strongly disfavor passive BBB diffusion |

### Free-Concentration Target Engagement Check (`Cmax,u` vs. Predicted `15-PGDH` `Kd`)
Derived from docking free energies ($\Delta G = RT \ln K_d$, $R = 1.987 \times 10^{-3}$ kcal/(mol·K)):

| Pose | $\Delta G$ (kcal/mol) | Implied `Kd` (298.15 K) | Implied `Kd` (310.15 K) | `C_u` for 90% occ. (`9 × Kd`, 310 K) | Ratio vs. PD-inferred `Ctrough,u` (`1.06–1.99 µM` at ≥200 mg Q12h) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `conf1` | −9.695 | 78.3 nM | 147.4 nM | **1,327 nM** | **0.8–1.5×** |
| **Consensus** | **−10.164** | **35.5 nM** | **68.9 nM** | **620 nM** | **1.7–3.2×** |
| `conf2` | −10.633 | 16.1 nM | 32.2 nM | **290 nM** | **3.7–6.9×** |

**Interpretation:** Although unbound exposures *sufficient* to engage a hypothetical ~35–70 nM 15-PGDH site are plausibly achieved at ≥200–400 mg BID (inferred ~1.1–2.0 µM), **docking affinity is unvalidated** and typically overestimates binding by 1–3 orders of magnitude for rigid-receptor poses (no MD). Crucially, reaching `~0.6–1.3 µM` unbound in human plasma **guarantees >98% systemic Complement Factor D blockade** and directly enters the exposure regime associated with **severe clinical nephrotoxicity** at 400–500 mg BID. Lowering the dose would fail to prevent near-complete Factor D suppression (`IC50` ~22–41 nM) before meaningfully engaging a realistic sub-micromolar/micromolar 15-PGDH off-target.

---

## 4. Clinical Trial Record & Safety Audit

### 4.1 Complete ClinicalTrials.gov Portfolio (`BCX9930`; 0 hits under INN `pelecopan`)

| NCT ID (Acronym) | Phase / Status | Dates / Enrollment | Dose Regimen | BCX9930 SAE Rate & Key Safety Findings |
| :--- | :--- | :--- | :--- | :--- |
| `NCT04330534` | Phase 1/2 · **COMPLETED** | 2020-03 → 2021-01 · n=168 | SAD 10–2,000 mg; MAD up to 500 mg BID | No CT.gov results posted; FIH HV arm (`PMID:40292729`, n=152) well tolerated short-term; PNH n=16 (`PMC9430168`/`PMC9430448`): headache 38%, rash 25%, abdominal pain 19% |
| `NCT04702568` (LTS) | Phase 2 · **TERMINATED** (Sponsor) | 2020-12 → 2023-10 · n=19 | 400–500 mg BID oral | **9/19 (47.4%) SAEs** (0 deaths): **AKI SAE 1/12**, **blood creatinine ↑ (non-SAE) 5/12 (41.7%)**, **UACR ↑ 3/12 (25.0%)**, febrile neutropenia 1/12, sepsis 1/7, EBV lymphoma 1/7 |
| `NCT05116774` (`REDEEM-1`) | Phase 2 · **TERMINATED** (Sponsor) | 2021-12 → 2023-09 · n=12 | Oral BID (vs. C5i) | **3/11 (27.3%) SAEs** BCX9930-exposed (0/4 C5i): **blood creatinine ↑ SAE 1/8**, **AKI SAE 1/8**, rash erythematous SAE 1/3; non-SAE hepatic cytolysis 1/3, rash 4/8 |
| `NCT05116787` (`REDEEM-2`) | Phase 2 · **TERMINATED** (Sponsor) | 2021-10 → 2023-09 · n=12 | Oral BID (vs. placebo) | **6/11 (54.5%) SAEs** BCX9930-exposed (1/2 placebo): **renal failure SAE 1/10**, tuberculosis SAE 1/10, fungal pneumonia SAE 1/10; non-SAE AKI 1/10, nephropathy 1/10, pruritus 6/10 |
| `NCT05162066` (`RENEW`) | Phase 2 · **TERMINATED** (Sponsor) | 2022-02 → 2022-09 · n=2 | 200 mg BID → 400 mg BID | 0/2 SAEs; 2/2 non-SAE incl. **hypertransaminasaemia (1/2)**, rash (1/2), oedema, hypotension |
| `NCT05741346` (LTS) | Phase 2 · **TERMINATED** (Sponsor) | 2023-01 → 2025-01 · n=28 | **400 mg BID** oral | **16/28 (57.1%) SAEs** (0 deaths): **AKI SAE 5/28 (17.9%)** (+4/28 non-SAE AKI), **tubulointerstitial nephritis SAE 1/28 (3.6%)**, CKD 1/28, haemolysis 10/28, PE 1/28, cutaneous SCC 1/28 (non-SAE) |

*Rollover overlap caution:* Participants transitioned from `NCT04330534`/`NCT04702568`/REDEEM into `NCT05741346`; therefore cohort totals are **not summed as independent patients**.

### 4.2 Structured Safety Risk Matrix

| Safety Domain | Evidence Level & Assessment |
| :--- | :--- |
| **Renal / Nephrotoxicity** | **CRITICAL / DISQUALIFYING.** Partial clinical hold for elevated serum creatinine (`PMID:36217774`; `PMID:42281853`), peer-reviewed attribution to **crystalline nephropathy** (`PMID:37604793`; `PMID:38084255`). Recurrent **AKI, tubulointerstitial nephritis, renal failure, creatinine ↑, and albuminuria** across 4 independent PNH trials even after dose cap at 400 mg BID (`NCT05741346`). |
| **Infections / Immunosuppression** | **HIGH (Mechanistic + Trial Signal).** Complete alternative pathway blockade impairs complement opsonization; SAEs included tuberculosis, fungal pneumonia, sepsis, pyelonephritis, pneumonia, UTIs (partially confounded by underlying PNH). |
| **Hepatic / DILI** | **UNCERTAIN / SIGNAL.** Non-SAE hypertransaminasaemia (1/2 in `NCT05162066`), hepatic cytolysis (1/3 in `NCT05116774`), jaundice (2/19 in `NCT04702568`, 1/11 in `REDEEM-2`; hemolysis confounder in PNH). No FDA DILI label exists. |
| **Cardiac / hERG / QT** | **NOT DISCLOSED.** FIH HV study reported no clinically significant dose-related ECG trends (`PMID:40292729`). No quantitative hERG `IC50` published. |
| **Skin / Hypersensitivity** | **FREQUENT.** Rash 25% in pooled Phase 1/2 (`PMC9430168`), maculo-papular/macular/erythematous rash SAEs (`REDEEM-1`), pruritus 6/10 (`REDEEM-2`). |
| **Carcinogenicity / Repro / DDI** | **UNKNOWN.** Unapproved agent; isolated EBV lymphoma (1/7, `NCT04702568`) and cutaneous SCC (1/28, `NCT05741346`) are unattributable in small cohorts. No public CYP inhibition/DDI, genotoxicity, or repro-tox package. |
| **Regulatory / Black-Box** | **Unapproved, Discontinued.** No FDA/EMA label or black-box warning (never approved). BioCryst terminated program in Dec 2022 (`PMID:42281853`; `PMID:37763731`) in favor of `BCX10013`. |

---

## 5. Commercial Access, IP & Regimen Fit

- **CAS Number:** **`2378380-49-3`** (confirmed via PubChem `CID 139560984`).
- **Regulatory / OTC / Generic status:** **NOT approved, NOT OTC, NOT a generic.** Registered in FDA GSRS only as chemical substance `JD988C0G6J`; `first_approval = null` in ChEMBL.
- **Patent / IP status:** BioCryst composition/dosing patents include **`US-11370774-B2`** (`CHEMBL5729174`, 2022, Compound 80e) and **`US-11708347-B2`** (`AID 1919587`).
- **Research vendor availability:** 35 PubChem Substance depositors including commercial reagent suppliers (`MedChemExpress MCE` `HY-147297`, `TargetMol` `T62020`, `AbMole Bioscience`, `Adooq BioScience`, `BLD Pharm`, `Molport`, `Mcule`, `AbaChemScene`, `Angene Chemical`). Research-grade only — **prohibited for human self-administration**.
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** — Neither chronic daily nor intermittent pulse dosing mitigates the zwitterionic crystalline nephropathy risk, systemic Factor D suppression, or lack of human safety data on `15-PGDH` selectivity.

---

## 6. Key Verified Citations
- `PMID:40292729` — Davidson M et al., *J Clin Pharmacol* (2025), `DOI:10.1002/jcph.70032` (FIH PK/PD, `t1/2` 6.45–7.75 h, >98% AP suppression ≥200 mg Q12h).
- `PMID:36217774` / `PMC10092480` — Schubart A et al., *Immunol Rev* (2023), `DOI:10.1111/imr.13143` (Factor D `IC50` 28.1/39.3/21.7–40.7 nM; partial clinical hold for creatinine).
- `PMID:37604793` / `PMC10828209` — Noris M et al., *Nephrol Dial Transplant* (2024), `DOI:10.1093/ndt/gfad182` (renal toxicity / likely crystal formation, discontinuation).
- `PMID:42281853` / `PMC13250795` — Chutani A et al., *World J Transplant* (2026), `DOI:10.5500/wjt.v16.i2.117138` (partial hold; Dec 2022 termination).
- `PMID:38084255` / `PMC10710797` — *J Blood Med* (2023), `DOI:10.2147/jbm.s431493` (crystalline nephropathy; shift to `BCX10013`).
- `PMID:37763731` / `PMC10535188` — Bravo-Perez C et al., *Medicina* (2023), `DOI:10.3390/medicina59091612`.
- `PMID:42453533` / `PMC13367317` — Griffin M et al., *HemaSphere* (2026), `DOI:10.1002/hem3.70427`.
- `PMC9430168` (`DOI:10.1097/01.hs9.0000846188.51290.75`) & `PMC9430448` (`DOI:10.1097/01.hs9.0000846184.35066.7a`) — HemaSphere 2022 P825/P826.
- `PMID:33303683` — Palla AR et al., *Science* (2021), `DOI:10.1126/science.abc8059`; `PMID:26068857` — Zhang Y et al., *Science* (2015), `DOI:10.1126/science.aaa2340`; `PMID:41308124` — Singla M et al., *Science* (2026), `DOI:10.1126/science.adx6649`.
- ClinicalTrials.gov: `NCT04330534`, `NCT04702568`, `NCT05116774`, `NCT05116787`, `NCT05162066`, `NCT05741346`.