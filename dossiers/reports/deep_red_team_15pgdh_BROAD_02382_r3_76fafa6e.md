<!-- task_key=deep_red_team:15pgdh_BROAD_02382:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Review: KD025 (Belumosudil) — `15pgdh_BROAD_02382`

**Verdict: `PATENT_BLOCK`** (dual blocker: active Orange Book composition-of-matter IP through **2034** + severe translational PK, DDI, reproductive, and hepatotoxicity liabilities)  
**Target:** Human 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (15-PGDH / HPGD; `CHEMBL1293255`; UniProt `P15428`)  
**Candidate:** KD025 / SLx-2119 / belumosudil (`CHEMBL2005186`; mesylate salt `CHEMBL4802130`; InChIKey `GKHIVNAUVKXIIY-UHFFFAOYSA-N`; prior metadata CAS `911417-87-3`; FDA `NDA214783`, REZUROCK, label eff. `2026-04-07`)  
**Computational Baseline:** Consensus `-10.977 kcal/mol`, MD `STABLE_BINDER` (mean RMSD `1.603 A`, interaction `-46.79 kcal/mol`), `max_tanimoto = 0.2022`, `QED = 0.327` (`MW 452.52 Da`, `cLogP/ALogP 4.82`, `TPSA 104.82 A2`, `HBD 3`, `HBA 6`, `RotB 7`, `5` aromatic rings, `Ro5 violations = 0`, `C26H24N6O2`).

---

## 1. Executive Summary

Prior round (`PROMISING_NOVEL`) flagged strong docking, zero literature overlap with 15-PGDH, and a tight unbound exposure ceiling (`fu <= 0.002`, requiring `IC50 < 50 nM`). Deep Red-Team audit overturns advancement to commercial repurposing on **three grounds**:

1. **Direct Composition-of-Matter Patent Block (`PATENT_BLOCK`):** `US8357693B2` (FDA Orange Book `NDA214783`, Surface Logix -> Kadmon -> Sanofi) explicitly claims belumosudil (`2-(3-(4-(1H-indazol-5-ylamino)quinazolin-2-yl)phenoxy)-N-isopropylacetamide`) with PTE-adjusted expiry in **2034** (`June 20, 2034` per Orange Book listings; `October 30, 2034` adjusted expiry per Google Patents). Additional method/genus patents extend through **2033–2042**. Separately, `WO2020252146A1` (15-PGDH inhibition for aged/sarcopenic muscle) creates secondary target-indication FTO friction.
2. **8-Fold Stricter Unbound Potency Hurdle:** Combining exact `NDA214783` steady-state PK (`Cmax = 2,390 ng/mL = 5,282 nM`; `AUC0-24 = 22,700 h*ng/mL`) with EMA EPAR plasma protein binding (`99.88–99.89%`, `fu = 0.0011–0.0012`) yields **`Cmax,u = 5.8–6.3 nM`** (EMA EPAR cites `2.5 ng/mL = 5.5 nM`) and **`Cavg,u = 2.3–2.5 nM`**. Achieving `Cmax,u/IC50 >= 1` requires **`IC50 <= 6 nM`** (not `<50 nM`), and `5x` engagement requires `IC50 <= 1.2 nM`—an extreme bar for an unverified docking hit.
3. **Chronic Aging-Use Toxicity & Polypharmacy Liability:** Although Ames/genotoxicity are negative and clinical QTc is clean (saved solely by extreme PPB masking parent hERG `IC50 = 600 nM`!), REZUROCK causes `53%` infections (`16%` G3–4), `29%` G2–4 lymphopenia (`13%` G3–4), `21%` G2–4 GGT elevation (`11%` G3–4), `21%` hypertension (`7%` G3–4), `23%` hemorrhage (`5%` G3–4), `16x` free AUC spike in Child-Pugh C, partial/irreversible male rat sperm degeneration at ~`1x` clinical AUC, embryo-fetal malformations `<1x` AUC, and severe PPI/statin/CYP/transporter DDIs unsuitable for chronic elderly dosing.

---

## 2. Patent / Freedom-to-Operate (FTO) & Competitive Landscape

### 2.1 Asset & Target IP Matrix

| Patent / Exclusivity | Assignee / Source | Scope / Relevance | Status / Expiry | FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| **`US8357693B2`** | Surface Logix -> Kadmon / Sanofi (Orange Book `NDA214783`) | Composition-of-matter / DS & DP: *"Pharmacokinetically improved compounds"* claiming `2-(3-(4-(1H-indazol-5-ylamino)quinazolin-2-yl)phenoxy)-N-isopropylacetamide` | Granted `2013-01-22`; PTE/adj. exp. **`2034-06-20`** (Orange Book) / **`2034-10-30`** (Google Patents) | **CRITICAL BLOCK** (blocks all commercial use of KD025) |
| **`WO2006105081`** | Surface Logix (PCT, priority `2005-03-25`) | Parent family covering ROCK-inhibiting quinazoline/indazole structures | Filed `2006-03-27`; base 20-yr term expired **`2026-03-27`** (US PTE extends `US8357693B2`) | Base expired ex-US; verify national SPCs |
| **`US10183931B2`**, **`US10696660B2`** | Kadmon / Sanofi (Orange Book) | *"Rho kinase inhibitors"* — Markush genus & close analogs (`CHEMBL5751696`, `CHEMBL5828705`, `CHEMBL5936293`, `CHEMBL6021969`) | Exp. **`2033-10-07`** | **HIGH** (blocks close scaffold-hops!) |
| **`US11311541B2`** | Kadmon / Sanofi (Orange Book) | *"Treatment of GVHD"* (method-of-use) | Exp. **`2035-04-09`** | Low for aging (blocks cGVHD only) |
| **`US12097202B2`** | Sanofi / Kadmon (Orange Book) | Methods of administering belumosudil for cGVHD | Exp. **`2042-07-14`** | Low for aging (blocks cGVHD dosing) |
| **`US8916576B2`**, **`US10570123B2`**, **`US10729691B2`** | Surface Logix / Kadmon (`CHEMBL3639077`, `CHEMBL5727603`, `CHEMBL5727836`) | Close analogs + *"glucose uptake inhibitors"* (infectious disease) | Active patent cluster (2014–2020 grants) | **HIGH** (fences analog space & GLUT1 use) |
| **US NCE / ODE (`NDA214783`)** | FDA Orange Book | NCE (5-yr) expired; Orphan Drug Exclusivity (7-yr, cGVHD) | NCE exp. `2026-07-16`; ODE exp. **`2028-07-16`** | Blocks cGVHD generics until 2028 |
| **`WO2020252146A1`** (`KR20220019760A`) | Stanford (Blau group) | *"Methods of rejuvenating aged tissue by inhibiting 15-PGDH"* (sarcopenia, aged/dystrophic muscle; exemplified by `SW033291`) | PCT pub. `2020-12`; pending/national phase risk | **MODERATE–HIGH** (method-of-use overlay) |
| **`WO2020160151A1`** | Kyorin Pharmaceutical | *"15-PGDH Inhibitors"* (heterocyclic scaffolds) | PCT pub. `2020-08` | **MODERATE** (verify Markush overlap) |

### 2.2 Novelty & Clinical Competitive Benchmark

- **Literature Novelty Confirmed:** EuropePMC search `("belumosudil" OR "KD025" OR "SLx-2119") AND ("15-PGDH" OR "HPGD" OR "15-hydroxyprostaglandin")` returned **`0` hits**; ChEMBL `CHEMBL1293255` (`786` IC50/Ki/Kd records) has **`0` hits** for `CHEMBL2005186` or any `>=0.70` analog.
- **Clinical Trials (`46` total on ClinicalTrials.gov):** Active/completed trials span cGVHD (`NCT05996627`), PK/bioavailability/hAME (`NCT02557139`, `NCT04735822`, `NCT03907540`, `NCT05918627`), hepatic impairment (`NCT04166942`), psoriasis (`NCT02106195`, `NCT02317627`, `NCT02852967`), kidney transplant fibrosis (`NCT05806749`, `NCT06751602`), and IPF (`NCT02688647`). Notably, **two Phase 2 diffuse cutaneous systemic sclerosis (dcSSc) trials were terminated** (`NCT03919799`, `NCT04680975`). **Zero** trials target sarcopenia or aging.
- **15-PGDH Clinical Benchmark:** **MF-300** (Epirium Bio) is already in **Phase 2b** (`NCT07921420`, age-related sarcopenia, 75 mg / 200 mg, 24 weeks), and **Amgen** acquired Rodeo Therapeutics' 15-PGDH inhibitor platform ($55M upfront, 2021). Classic tool inhibitors (`SW033291`, `Ki ~0.1 nM`; aminothienopyridine sulfoxides `CHEMBL4070824` `1.4 nM`, `CHEMBL4097930` `1.4 nM`, `CHEMBL4091103` `1.5 nM`, `CHEMBL4061483` `2.2 nM`; thiazolidinedione `CHEMBL3403240` `4.0 nM`) are structurally unrelated to KD025 (`max_tanimoto = 0.2022`).

---

## 3. ChEMBL Close-Analog Selectivity (`>= 0.70` Tanimoto), SAR & Structural Alerts

### 3.1 `CHEMBL2005186` Polypharmacology (211 ChEMBL Records; 0 Structural Alerts)

- **ChEMBL Structural Alerts:** `[]` (no catalogued ChEMBL alerts on parent). *RDKit not installed in local env; manual medicinal-chemistry audit performed below.*
- **Primary & Off-Target Potencies:**
  - **ROCK2 (`CHEMBL2973`):** `IC50 = 60–119.5 nM` (FDA label `~100 nM`; outlier patent assay `1,020 nM` in `CHEMBL5726180`/`5726591`); `Ki = 40–105 nM` (`CHEMBL1201862`, `CHEMBL4665758`, `CHEMBL5726591`).
  - **ROCK1 (`CHEMBL3231`):** Typical `IC50 = 3,260–24,000 nM` (FDA label `~3 uM`; `Ki = 500–24,000 nM`). *Data-integrity flag:* `CHEMBL4270539` lists `ROCK1 Ki = 40 nM` (probable ROCK1/ROCK2 swap relative to all orthogonal assays).
  - **Other Kinases (`CHEMBL1201862` Kinome panel):** `BLK` (`CHEMBL2250`) `Ki = 1,000 nM`; `DYRK1A` (`CHEMBL2292`) `Ki = 2,512 nM`; `STK3` (`CHEMBL4708`) `Ki = 2,512 nM`; `STK17A` (`CHEMBL4525`) `Ki = 3,162 nM`; `CLK4` (`CHEMBL4203`) `Ki = 3,162 nM`.
  - **Non-Kinase Off-Target Flag — `GLUT1` (`CHEMBL2535`):** `>90%` inhibition at `10 uM` in human HT1080 cells (`[3H]2-deoxy-D-glucose` uptake, `CHEMBL3992488`, `PMID:28042452`), corroborated by Kadmon glucose-uptake patent `US10729691B2` (`CHEMBL5727836`). **Relevance:** GLUT1 inhibition at high local/gut concentrations could impair skeletal-muscle/erythroid glucose handling.

### 3.2 Close Analogs (`>= 0.70` Tanimoto, ChEMBL API; `n = 12` excl. parent/salt)

All `12` analogs originate from **Surface Logix / Kadmon ROCK2 patents** (`US8916576B2`, `US10183931B2`, `US10570123B2`, `US10696660B2`, `US10729691B2`, `US11311541B2`); **`0/12` were assayed on `15-PGDH` (`CHEMBL1293255`)**.

| Analog ID | Sim. | Modification vs KD025 | ROCK2 IC50 (nM) | ROCK1 IC50 (nM) | Selectivity / Patent Note |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL3666717` | `0.821` | *N*-deisopropyl = **KD025m1** metabolite | `520` (lit. `Ki ~55 nM`) | `2,600` | `5x` ROCK2/1; **hERG `1.5 uM`** (`US8916576B2`) |
| `CHEMBL5828705` | `0.771` | 5,6-dimethylpyrimidine core | `120` | `>10,000` | `>83x` (`US10183931B2` / `US10696660B2`) |
| `CHEMBL3666715` | `0.767` | 2-methoxyethyl amide | `150` | `>10,000` | `>67x` (`US8916576B2` / `US10570123B2`) |
| `CHEMBL5985037` | `0.767` | Thieno[3,2-d]pyrimidine core | Not listed (`GLUT1`?) | Not listed | `CHEMBL612545`: `55 nM`; `CHEMBL4697`: `175 nM` (`US10729691B2`) |
| `CHEMBL3666743` | `0.761` | `-NH-` replaces `-O-` linker | `>0.003` (censored) | — | Incomplete patent extraction (`US8916576B2`) |
| `CHEMBL6021969` | `0.757` | Methylpyrimidine core | `60` | `5,000` | `83x` (`US10183931B2` / `US10696660B2`) |
| `CHEMBL3666745` | `0.746` | *ortho*-substituted phenyl ring | `>0.1` / `>0.003` | — | Incomplete patent extraction (`US8916576B2`) |
| `CHEMBL3666716` | `0.743` | Pyridin-3-yl amide | `90` | `>10,000` | `>111x` (`US8916576B2` / `US10570123B2`) |
| `CHEMBL3666762` | `0.725` | *m*-acetoxy phenyl ester | `570` | `>10,000` | Hydrolyzable ester (`US8916576B2`) |
| `CHEMBL5936293` | `0.716` | 5-CF3-pyrimidine core | `30` | `>10,000` | `>333x` (`US10183931B2` / `US10696660B2`) |
| `CHEMBL3666729` | `0.708` | *m*-butyryloxy ester | `0.000129`* | — | *Probable 10^3–10^6x unit error in `US8916576B2` |
| `CHEMBL5751696` | `0.704` | Des-benzo pyrimidine core | `70` | `>3,000` | `>43x` (`US10183931B2` / `US10696660B2`) |

### 3.3 Reactive Metabolites, Physicochemistry & Assay Interference

- **Reactive Metabolite & Biotransformation Liabilities:** The `4-(1H-indazol-5-ylamino)quinazoline` motif is a **diaryl/anilino-heteroaromatic amine**—a classic CYP-mediated *p*-oxidation / quinone-imine-adjacent risk alert consistent with hepatic enzyme signals (though Ames-negative). Documented human metabolism proceeds primarily via `CYP3A` (minor `CYP2C8`, `CYP2D6`, `UGT1A9`) yielding **`KD025m1`** (*N*-deisopropyl amide, `MW 410.44 Da`, `ROCK2 Ki ~55 nM`, active minor) and **`KD025m2`** (carboxylic acid, `ROCK2 Ki ~338 nM`, major circulating metabolite), plus monohydroxy/diol and Phase II sulfate/glucuronide conjugates.
- **Assay Interference / Aggregation / Quenching:** `ALogP = 4.82` and **`5` aromatic rings** drive high lipophilicity, poor aqueous solubility (pH-dependent, explaining `-80%` AUC with rabeprazole!), and **elevated risk of colloidal aggregation / non-specific SDR adsorption** in NAD+-coupled biochemical assays unless run with `0.01–0.05%` Triton X-100/Tween-20. Extended polyaromatic conjugation (5-aminoindazole–quinazoline) also causes **UV/blue-fluorescence interference (`340–450 nm`)**, directly overlapping **NADH absorbance (`340 nm`) / fluorescence (`460 nm`)** used in standard 15-PGDH kinetic readouts—requiring orthogonal LC-MS (PGE2/15-keto-PGE2) confirmation!

---

## 4. Clinical PK, Free-Concentration Math & Safety Liabilities

### 4.1 Verified PK & Free-Concentration Engagement Math (`NDA214783` `2026-04-07` + EMA EPAR)

**Approved Regimen:** `200 mg` orally QD **with food** (`F = 64%`, CV `17%`; high-fat meal increases `Cmax` `2.2x`, `AUC` `2.0x`; `Tmax = 1.26–2.53 h`; `V = 184 L`; `t1/2 = 19 h` in cGVHD vs `5–9 h` healthy; `CL = 9.83 L/h`; accumulation `1.4x`; `85%` fecal excretion [`30%` unchanged], `<5%` urine).  
**Protein Binding:** FDA label: `99.9%` HSA (`fu = 0.0010`), `98.6%` AAG (`fu = 0.014`); EMA EPAR mean plasma: **`99.88–99.89%`** (**`fu = 0.0011–0.0012`**); `KD025m1`/`m2` also `>99%` bound.

| Exposure Scenario | Total Cmax (ng/mL / nM) | Unbound `Cmax,u` (nM) | Unbound `Cavg,u` (nM) | Req. 15-PGDH `IC50` for `Cmax,u/IC50 >= 1` | Parent hERG Margin (`600 nM / Cmax,u`) | `Cmax,u / ROCK2 IC50` (`100 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **200 mg QD fed (mean)** | `2,390` / `5,282` | **`5.8–6.3`** (EPAR: `5.5`) | **`2.3–2.5`** | **`<= 6.1 nM`** (5x: `<= 1.2 nM`) | **`95–109x`** | `0.058–0.063` |
| **200 mg QD fed (+1 SD, CV 44%)** | `3,442` / `7,606` | `8.4–9.1` | `3.4–3.7` | `<= 8.8 nM` | `66–71x` | `0.084–0.091` |
| **200 mg BID (400 mg/d, ~2x)** | `4,780` / `10,563` | `11.6–12.7` | `4.6–5.0` | `<= 12.1 nM` | `47–52x` | `0.116–0.127` |
| **TQT supra-therap. max** | `12,080` / `26,695` | `29.4–32.0` | — | — | **`19–20x`** (`ddQTcF <10 ms`) | `0.294–0.320` |
| **Child-Pugh C (`5.4x` free Cmax)** | `~3,107` / `6,866` | **`31.4–34.2`** | **`36.8–40.1`** (`16x` free AUC) | — | **`18–19x`** | `0.314–0.342` |

> **Critical Med-Chem Red Flag (PPB–hERG Trap):** Parent belumosudil (`hERG IC50 = 0.6 uM = 600 nM`, `~272 ng/mL`) and **`KD025m1` (`IC50 = 1.5 uM`, `~616 ng/mL`)** are **sub-micromolar hERG blockers** (`KD025m2 > 10 uM`). Clinical QT safety (`ddQTcF <10 ms` at `2.4x` exposure) depends **entirely** on `99.88–99.89%` PPB. Any analog optimization lowering `cLogP`/PPB to raise `Cmax,u` for 15-PGDH will **rapidly collapse the hERG safety margin (<30x)**!

### 4.2 Consolidated FTO, Safety & DDI Liability Table

| Domain | Verified Quantitative Evidence & Citations | Risk Level | Implication for Aging / 15-PGDH |
| :--- | :--- | :--- | :--- |
| **Composition-of-Matter IP** | `US8357693B2` (`NDA214783` Orange Book, **2034**); analog genus `US10183931B2`/`US10696660B2` (**2033**); `WO2020252146A1` (15-PGDH muscle) | **CRITICAL** | **Hard `PATENT_BLOCK`**; requires licensing or full scaffold hop |
| **Genotoxicity / Carc.** | **Negative**: Ames, HPBL chrom. aberration, rat micronucleus, 6-mo Tg.rasH2 mouse (15/30 mg/kg/d) (`NDA214783` Sec 13.1) | **Low** | Clean standard genetic tox |
| **hERG / Cardiac / QTc** | Parent hERG **`0.6 uM`**, `KD025m1` **`1.5 uM`**, `KD025m2 >10 uM`; dog in vivo & human TQT clean at `12,080 ng/mL` (EPAR, `NDA214783`) | **Moderate** | Clinically buffered by `fu ~0.0011`; acute analog liability |
| **Hepatotoxicity / DILI** | cGVHD (`N=83`, med `9.2 mo`): **GGT↑ `21%` G2–4 (`11%` G3–4)**, **ALT↑ `7%` G2–4 (`2%` G3–4)**; monthly LFT mandate; FAERS `PMID:43104938` (`ROR ~5.64`); Child-Pugh C **`16x` free AUC** (`PMID:40614122`) | **HIGH** | Unacceptable for unmonitored healthy aging; pulse only if pursued |
| **Immunosuppression / Infection** | Infections **`53%` (`16%` G3–4)**; viral `19%` (`4%` G3–4); bacterial `16%` (`4%` G3–4); **lymphocytes↓ `29%` G2–4 (`13%` G3–4)**; neutropenia `8%` G2–4 (`4%` G3–4) (`NDA214783`) | **HIGH** | On-target ROCK2/STAT3 Th17 shift hazardous in frail elderly |
| **Vascular / Systemic AEs** | **Hypertension `21%` (`7%` G3–4)**; **hemorrhage `23%` (`5%` G3–4)**; asthenia `46%`; nausea `42%`; diarrhea `35%`; edema `27%`; `18%` disc., `29%` interruption (`NDA214783`); FAERS neuro signals `PMID:42919262` | **HIGH** | Contradicts risk-benefit of preventive sarcopenia therapy |
| **Reproductive / Fertility** | Rat/dog sperm degeneration at `50/35 mg/kg/d` (**`~1x` clinical AUC**, **not fully reversible in rats**); embryo-fetal malformations **`<1x` AUC** (`NDA214783` Sec 5.1, 13.1) | **HIGH** | Strict contraception mandate; chronic reproductive hazard |
| **DDI & Solubility (Elderly)** | Rabeprazole **`-87%` Cmax / `-80%` AUC**; omeprazole **`-68%/-47%`**; rifampin **`-59%/-72%`**; **rosuvastatin (BCRP/OATP1B1) `+3.6x/+4.6x`**; dabigatran (P-gp) **`+2.0x`**; midazolam `+1.7x` AUC; CYP1A2/UGT1A1/UGT1A9 inh. (`NDA214783`) | **HIGH** | Severe polypharmacy hazard (PPIs, statins, DOACs ubiquitous in >65 yr) |
| **Off-Target Confounding** | **ROCK2 `Ki 40–105 nM`** (vs 15-PGDH unverified); **GLUT1 `>90%` inh. @ `10 uM`** (`PMID:28042452`) | **HIGH** | In vivo phenotypes cannot isolate 15-PGDH from ROCK2/GLUT1 |

---

## 5. Actionable Recommendation & Counter-Screen Protocol

1. **Do NOT advance KD025 (belumosudil) into translational development or commercial repurposing** due to the active **`US8357693B2`** composition-of-matter block through **2034** and unfavorable elderly safety/DDI profile.
2. **Optional Probe-Only Gate (minimal cost):** Before any scaffold-hopping investment, run a **detergent-buffered (`0.01%` Triton X-100) LC-MS biochemical 15-PGDH (`P15428`) assay** (avoiding NADH UV/fluorescence artifacts!) measuring `PGE2 -> 15-keto-PGE2` with `SW033291` positive control and **Kd/jump-dilution aggregation check**.
   - **Stop immediately** if `15-PGDH IC50 > 20 nM` (far above `Cmax,u = 5.8–6.3 nM`).
   - **If `IC50 <= 6 nM` (unexpectedly potent):** treat KD025 solely as an academic tool compound, run **ROCK2/ROCK1/GLUT1/hERG counter-screens** and **non-quinazoline/non-indazole scaffold-hop** (to exit `US8357693B2`, `US10183931B2`, `US10696660B2`, reduce `ALogP < 3.5` to break the PPB/hERG trap, and eliminate ROCK2 immunosuppression and DILI risks). Consult IP counsel regarding `WO2020252146A1` claims before targeting sarcopenia/muscle aging.