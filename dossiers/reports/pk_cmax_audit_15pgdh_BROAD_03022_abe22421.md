<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03022 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit — Nilotinib (`BROAD_03022`) vs. 15-PGDH (`HPGD`)

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** `15pgdh_BROAD_03022` | **Name:** Nilotinib (AMN107; Tasigna®, Danziten®) | **Phase:** Launched (`max_phase = 4.0`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH / *HPGD*; `CHEMBL1293255`, UniProt `P15428`)  
**Consensus Docking Score:** `-10.037 kcal/mol` *(computational only; 0 verified wet-lab assays vs. 15-PGDH)*  

---

## 1. Executive Summary

Nilotinib is a launched second-generation Type II BCR::ABL1 tyrosine kinase inhibitor (`CHEMBL255863`, CAS `641571-10-0`) approved for Ph+ chronic myeloid leukemia (CML). Despite a strong consensus docking score (`-10.037 kcal/mol`), **nilotinib fails translational viability for chronic 15-PGDH-targeted geroprotection on both safety and exposure grounds**—warranting a hard **`PK_SAFETY_BLOCK`**:

1. **Disqualifying Safety Profile (Hard Block):** Both **Tasigna®** (FDA `set_id: 6093952a-5248-45cb-ad17-33716a411146`, eff. `20261203`) and **Danziten®** (FDA `set_id: d288d165-3505-49bb-9b2e-124490d65f49`, eff. `20250728`) carry a **Boxed Warning for QT prolongation and sudden deaths** (`0.3%` in 5,661 CML clinical trial patients). Unbound `Cmax,u` (`58.2–85.4 nM` at approved CML doses) sits within **`1.5×–2.2×`** of the potent ChEMBL hERG (`CHEMBL240`) `IC50` (`125.9 nM`), massively below the 30× Redfern margin. In the 10-year **ENESTnd** trial (`PMID:33414482`), cumulative cardiovascular events reached **`16.5%`** (300 mg BID) and **`23.5%`** (400 mg BID) vs. **`3.6%`** on imatinib—including in Framingham low-risk patients.
2. **Inadequate Free Exposure & BBB Exclusion:** Due to **`~98%` serum protein binding** (`fu ≈ 0.02`), steady-state unbound peak concentrations reach only **`58.2–85.4 nM`** (`0.058–0.085 µM`). That is sub-`IC50` even for a `100 nM` target (`0.58×–0.85×`) and `12×–172×` below `1–10 µM` potency. Central penetration is severely restricted by P-gp/BCRP efflux, with a clinical **CSF/serum ratio of `0.2%–0.3%`** (`PMID:33315105`).
3. **Zero Target Validation & Severe Kinase Off-Target Liability:** ChEMBL records **0 bioactivity entries** for `CHEMBL255863` against human 15-PGDH (`CHEMBL1293255`). At `58–85 nM` free drug, nilotinib saturates **DDR1 (`3.7 nM`)**, **BCR::ABL1 (`20–60 nM`)**, and **PDGFR (`69 nM`)**, driving unacceptable on-/off-target toxicity with zero therapeutic window.

---

## 2. Physicochemical & Regulatory Identity

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **ChEMBL ID / Phase** | `CHEMBL255863` (`max_phase = 4.0`, oral) | ChEMBL API |
| **Formula / MW** | `C28H22F3N7O` / **`529.53 g/mol`** (free base) | ChEMBL API |
| **SMILES (exact match)** | `Cc1cn(-c2cc(NC(=O)c3ccc(C)c(Nc4nccc(-c5cccnc5)n4)c3)cc(C(F)(F)F)c2)cn1` | Task JSON = `CHEMBL255863` |
| **InChIKey** | `HHZIURLSWUIHRB-UHFFFAOYSA-N` | ChEMBL API |
| **AlogP / TPSA** | `6.36` / `97.62 Å²` | ChEMBL API |
| **HBD / HBA / Ro5 viol.** | `2` / `7` / **`2` violations** (`MW > 500`, `AlogP > 5`) | ChEMBL API |
| **Salt Forms (US FDA)** | **Tasigna®** (HCl capsule) · **Danziten®** (tartrate tablet, approved Nov 2024) | openFDA Labels |

High lipophilicity (`AlogP 6.36`) and two Ro5 violations predict poor aqueous solubility, pH-dependent dissolution, high plasma protein binding, P-gp/BCRP efflux, and promiscuous hydrophobic cavity docking—consistent with a non-validated `-10.037 kcal/mol` virtual hit.

---

## 3. Human Clinical Pharmacokinetics (FDA / EMA / PubMed)

| PK Parameter | Tasigna® (HCl capsule) | Danziten® (tartrate tablet) | Source |
| :--- | :--- | :--- | :--- |
| **Adult Regimen (1L CML-CP)** | **`300 mg` PO BID** (~12 h apart, fasted) | **`142 mg` PO BID** (no food restriction) | FDA Sec. 2.1/2.2 |
| **Adult Regimen (R/I CML-CP/AP)** | **`400 mg` PO BID** (~12 h apart, fasted) | **`190 mg` PO BID** (no food restriction) | FDA Sec. 2.1/2.2 |
| **Absolute Oral `%F`** | **Not determined**; oral absorption `~30%`; PBPK-predicted **`<25%`** | Not determined; higher/consistent BA (~50% lower nominal mg dose) | EMA EPAR; `PMID:23097199` |
| **Relative Oral `%F`** | **`~50%`** vs. acidic drink solution (pH 1.2–1.3) | Bioequivalent exposure at `142/190 mg` vs. `300/400 mg` | FDA Sec. 12.3; EMA EPAR |
| **Food Effect** | **Severe:** **`+82%` AUC** (30 min post high-fat, FDA); **`+112%` `Cmax`** & **`+82%` AUC** with food (EMA). Avoid food 2 h pre / 1 h post | **None clinically significant** (low- or high-fat meal) | FDA Sec. 12.3; EMA EPAR |
| **`Tmax`** | `~3 h` | Median `2.7 h` (range `1.0–4.7 h`, 190 mg SD fasted) | FDA Sec. 12.3 |
| **`Cmax,ss` Total (1L / R/I)** | **`1,540 ng/mL`** (48% CV) / **`2,260 ng/mL`** (35% CV) | **`2,071 ± 761 ng/mL`** / **`2,229 ± 790 ng/mL`** *(pred.)* | FDA Sec. 12.3 |
| **`AUC0–12,ss` (1L / R/I)** | **`13,337 ng·h/mL`** (46% CV) / **`18,000 ng·h/mL`** (33% CV) | **`14,525 ± 5,690`** / **`15,662 ± 5,738 ng·h/mL`** *(pred.)* | FDA Sec. 12.3 |
| **Steady State / Accum.** | Day 8; `~2×` (QD) / **`~3.8×`** (BID) | Comparable BID accumulation | FDA Sec. 12.3 |
| **Plasma Protein Binding (`fu`)** | **`~98%`** bound (**`fu ≈ 0.02`**); upper lit. `99.1%` (`fu = 0.009`); blood/serum = `0.68` | **`~98%`** bound (`fu ≈ 0.02`); blood/serum = `0.68` | FDA Sec. 12.3; `PMID:23097199` |
| **Elimination `t1/2`** | **`~17 h`** (69% CV) | **`~14 h`** | FDA Sec. 12.3 |
| **Clearance (`CL/F`) & `Vz/F`** | **`CL/F ≈ 29 L/h`** (61% CV); derived **`Vz/F ≈ 711 L`** (`CL/F·t1/2 / ln2`); intrinsic `Vss ≈ 2.0 L/kg` | Consistent with parent molecule | FDA Sec. 12.3; `PMID:23097199` |
| **Metabolism** | Major: **CYP3A4** oxidation; minor: **CYP2C8**. No active major metabolites | Same | FDA Sec. 12.3 |
| **Excretion** | `>90%` in 7 d; **`93%` fecal** (**`69%` unchanged parent**) | Same | FDA Sec. 12.3 |
| **Transporters / UGT1A1** | **P-gp (ABCB1) & BCRP (ABCG2) substrate**; inhibits **UGT1A1**, **P-gp**, CYP2C8, CYP2D6; induces CYP2B6/2C8 (*in vitro*) | Same | FDA Sec. 12.3; Lit. |
| **Key DDIs & Special Pop.** | Ketoconazole `↑3×` AUC; grapefruit `↑1.3×`; rifampicin `↓80%`; esomeprazole `↓34%`; gastrectomy `↓53%` `Cmin`; midazolam `↑2.6×` (Tasigna); Child-Pugh A/B/C **`↑1.4× / 1.4× / 1.6×` AUC**; renal effect unknown | Same (CYP3A4/PPI interactions retained) | FDA Sec. 12.3 |
| **BBB / CSF Penetration** | **Very low:** CSF/serum ratio = **`0.2%–0.3%`** (`NCT03205488`, 150/300 mg QD) due to ABCB1/ABCG2 efflux | Not separately reported; same active moiety | `PMID:33315105` |

> **Formula check:** At `CL/F = 29 L/h` and `t1/2 = 17 h`, `Vz/F = (29 × 17) / 0.69315 = 711.2 L` (~`10 L/kg` for a 70 kg adult). With PBPK-predicted intrinsic `Vss ≈ 2.0 L/kg` (`140 L`, `PMID:23097199`), the implied absolute `%F ≈ 140 / 711 ≈ 20%`, fully concordant with `<25%`.

---

## 4. Free-Concentration Math & Target-Engagement Analysis

Unit conversion uses `MW = 529.53 g/mol`:  
$$C_{\text{total}}\,(\text{nM}) = \frac{C_{\text{total}}\,(\text{ng/mL})}{529.53} \times 1000, \qquad C_{\max,u} = C_{\max,\text{total}} \times f_u\quad (f_u = 0.02)$$
$$C_{\text{av,ss},u} = \frac{\text{AUC}_{0\text{–}12,\text{ss}}}{12 \times 529.53} \times 1000 \times f_u$$

| Regimen | `Cmax,tot` (ng/mL) | `Cmax,tot` (nM / µM) | **`Cmax,u`** (nM / µM) | `Cav,ss,u` (nM) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | hERG Margin (`125.9 nM / Cmax,u`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tasigna 300 mg BID** *(1L)* | `1,540` | `2,908` / `2.91` | **`58.2` / `0.058`** | `42.0` | **`0.58×`** *(37% occ.)* | **`0.058×`** *(5.5%)* | **`0.0058×`** | **`2.16×`** |
| **Tasigna 400 mg BID** *(R/I)* | `2,260` | `4,268` / `4.27` | **`85.4` / `0.085`** | `56.7` | **`0.85×`** *(46% occ.)* | **`0.085×`** *(7.9%)* | **`0.0085×`** | **`1.47×`** |
| **Danziten 142 mg BID** *(pred.)* | `2,071` | `3,911` / `3.91` | **`78.2` / `0.078`** | `45.7` | **`0.78×`** | **`0.078×`** | **`0.0078×`** | **`1.61×`** |
| **Danziten 190 mg BID** *(pred.)* | `2,229` | `4,209` / `4.21` | **`84.2` / `0.084`** | `49.3` | **`0.84×`** | **`0.084×`** | **`0.0084×`** | **`1.50×`** |
| **Tasigna 400 mg BID + high-fat** *(extrap. ×2.12)* | `4,791` | `9,048` / `9.05` | **`181.0` / `0.181`** | `103.1` | `1.81×` | `0.181×` | `0.0181×` | **`0.70×`** *(>hERG IC50!)* |

- **Sensitivity (`fu = 0.009`, 99.1% bound):** `Cmax,u` drops to **`26.2 nM`** (300 mg BID) and **`38.4 nM`** (400 mg BID) → `0.26×–0.38×` at `100 nM`, `0.026×–0.038×` at `1 µM`, `0.0026×–0.0038×` at `10 µM`.
- **CNS / CSF exposure projection (from `0.2%–0.3%` ratio, `PMID:33315105`):** Even at maximal `300–400 mg BID` CML dosing, CSF levels would reach only **`5.8–12.8 nM`** (`3.1–6.8 ng/mL`)—meaning **`0.06×–0.13×`** at `100 nM` and **`0.006×–0.013×`** at `1 µM`.
- **15-PGDH context:** Canonical preclinical 15-PGDH inhibitors such as **SW033291** (`PMID:26068857`, `PMID:33303683`) are potent, selective nanomolar probes designed to elevate PGE2 and rejuvenate aged muscle (sarcopenia). In contrast, **nilotinib has 0 experimental `15-PGDH` (`CHEMBL1293255`) bioactivities**; its lone PubMed co-mention (`PMID:35617355`) is an *in silico* breast cancer bioinformatics screen. At `58–85 nM` free drug, nilotinib's *validated* targets are massively engaged:

| Verified Target | `IC50` / `Kd` | Source | `Cmax,u / IC50` (300 → 400 mg BID) | Translational Implication |
| :--- | :---: | :--- | :---: | :--- |
| **DDR1** (`CHEMBL5319`) | **`3.7 nM`** | FDA Sec. 12.1 / ChEMBL | **`15.7× → 23.1×`** | Saturated; tissue/fibrosis & endothelial effects |
| **DDR2** (`CHEMBL5122`) | **`2.0 nM`** | ChEMBL | **`29.1× → 42.7×`** | Saturated |
| **BCR::ABL1** (`CHEMBL1862`) | **`20–60 nM`** (`Kd 12–56 nM`) | FDA Sec. 12.1 / ChEMBL | **`0.97–2.9× → 1.4–4.3×`** | Full c-Abl suppression (cardiac/vascular risk) |
| **PDGFR** | **`69 nM`** | FDA Sec. 12.1 | **`0.84× → 1.24×`** | Vascular remodeling / metabolic perturbation |
| **CSF-1R / c-KIT** (`CHEMBL1936`) | **`125–250 nM` / `210 nM`** | FDA Sec. 12.1 / ChEMBL | **`0.23–0.68×`** | Myelosuppression / innate immune perturbation |
| **hERG / KCNH2** (`CHEMBL240`) | **`125.9 nM`** (`450 nM` 2nd assay) | ChEMBL (`CHEMBL3430320`, `CHEMBL4602709`) | **Margin `2.16× → 1.47×`** *(5.3–7.7×)* | **Critical QT/TdP block** (vs. ≥30× norm) |
| **15-PGDH** (`CHEMBL1293255`) | **No data (0 assays)** | ChEMBL / PubMed | N/A *(unproven)* | Hypothetical hit only |

---

## 5. Safety & Translational Blockers for Chronic Geroprotection

- **QT Prolongation & Sudden Death (FDA Boxed Warning):** Mean placebo-adjusted ΔQTcF = **`+10.4 ms`** (90% CI: `2.85–18.0 ms`) at 400 mg BID fasted and **`+18.0 ms`** (90% CI: `9.65–25.8 ms`) after 800 mg with a high-fat meal (FDA Sec. 12.2). Sudden deaths occurred in **`0.3%`** of `5,661` CML patients (FDA Sec. 5.3). Mandatory baseline, Day 7, and periodic ECGs plus K⁺/Mg²⁺ monitoring preclude unsupervised aging use.
- **Accelerated Cardiovascular & Arterial Occlusive Events:**
  - **ENESTnd 60-month (FDA Sec. 5.4):** CV events **`9%`** (300 mg BID) and **`15%`** (400 mg BID) vs. **`3.2%`** imatinib — ischemic heart disease `5% / 9%` vs. `2.5%`, PAOD **`3.6% / 2.9%` vs. `0%`**, ischemic cerebrovascular **`1.4% / 3.2%` vs. `0.7%`**.
  - **ENESTnd 10-year (`PMID:33414482`):** **`16.5%`** (300 mg BID) and **`23.5%`** (400 mg BID) vs. **`3.6%`** imatinib (**4.6×–6.5× excess CV risk**, even in Framingham low-risk patients).
- **Non-Cardiac Organ Toxicities (FDA Sec. 5.1, 5.5–5.8):** Myelosuppression, **pancreatitis / elevated lipase & amylase** (the leading cause of suspension even at `150–300 mg QD` in PD, `PMID:33315105`), hepatotoxicity + *UGT1A1* hyperbilirubinemia, electrolyte disturbances, and hemorrhage.
- **Low-Dose Repurposing Paradox:** Lowering the dose to `150–200 mg QD` (neurodegeneration trials) reduces QT risk but does not eliminate lipase elevations and collapses free systemic exposure further below any putative `≥100 nM` 15-PGDH threshold.

---

## 6. ClinicalTrials.gov Landscape (`232` total nilotinib studies)

Zero trials target **aging, frailty, sarcopenia, or longevity** (`total = 0`). Relevant non-oncology / age-related trials:

| NCT ID | Condition / Phase | Status (`n`) | Regimen | Key Outcome / Citation |
| :--- | :--- | :--- | :--- | :--- |
| `NCT03205488` | Parkinson's Disease (Ph 2, NILO-PD) | COMPLETED (`76`) | `150 / 300 mg QD × 6 mo` | **CSF/serum `0.2–0.3%`**; no DA change; worse UPDRS-3 ON at 300 mg; advised against further PD trials (`PMID:33315105`) |
| `NCT02954978` | Parkinson's Disease (Ph 2, Georgetown) | COMPLETED (`75`) | `150 / 300 mg QD` | PK/biomarker exploratory (`PMID:31841599`, `PMID:30906562`; prior pilot `PMID:27434297`) |
| `NCT02947893` | Alzheimer's Disease (Ph 2, Georgetown) | COMPLETED (`37`) | `150 → 300 mg QD × 12 mo` | Lower frontal amyloid, p-tau181 & `-27%` hippocampal loss; more mood swings at 300 mg (`PMID:32468646`) |
| `NCT05143528` | Early Alzheimer's Disease (Ph 3, KeifeRx) | UNKNOWN (`1,275`) | Nilotinib BE `84 / 112 mg` | No results posted |
| `NCT04002674` | Dementia w/ Lewy Bodies (Ph 2) | COMPLETED (`43`) | `200 mg QD × 6 mo` | Falls `6 vs 21` (*p*=`0.006`), HVA↑, ADAS-Cog14 +2.8 pts (`PMID:40565990`) |
| `NCT03764215` | Huntington's Disease (Ph 1) | UNKNOWN | Oral QD | Autophagy/glial biomarker report (`PMID:36557263`) |
| `NCT01166139` | Systemic Sclerosis / Fibrosis (Ph 2) | COMPLETED (`10`) | `400 mg BID × 6 mo` | Small open-label anti-fibrotic signal (PDGFR/c-Abl driven) |
| `NCT07138352` | Healthy volunteers — XS003 (Ph 1) | COMPLETED (`48`) | Fed vs. fasted BA | Reformulation bioequivalence (like Danziten) |

*(Note: Pre-fetched CML oncology trials `NCT01744665`, `NCT01274351`, `NCT00769327`, and `NCT03228303` offer no direct aging-indication evidence.)*

---

## 7. Final Recommendation & Verdict

**Verdict: `PK_SAFETY_BLOCK`**  
Nilotinib must be **deprioritized and blocked** for chronic 15-PGDH inhibition in aging indications. No oral regimen separates putative 15-PGDH activity from **FDA Boxed-Warning QT/sudden-death risk** (`1.5×–2.2×` hERG margin), **16.5%–23.5% 10-year arterial occlusive/CV events**, pancreatitis/myelosuppression, and saturating `DDR1`/`BCR::ABL1`/`PDGFR` inhibition—while `Cmax,u` (`58–85 nM`, CSF `0.2%–0.3%`) simultaneously fails to cover `≥1 µM` target potency. If pursuing 15-PGDH inhibition for sarcopenia or regeneration, advance selective non-kinase chemotypes (e.g., SW033291-class scaffolds, `PMID:26068857`, `PMID:33303683`) rather than repurposing nilotinib.