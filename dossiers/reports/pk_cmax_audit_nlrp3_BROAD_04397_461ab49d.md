<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04397 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit Dossier — Tivozanib vs. NLRP3

**Candidate ID:** `nlrp3_BROAD_04397` (`BROAD_04397`) | **Target:** NLRP3 (`UniProt: Q96P20`, `NLRP3_HUMAN`, 1036 aa) | **Compound:** Tivozanib (FOTIVDA, AV-951, KRN951; `CHEMBL1289494` freebase / `CHEMBL2105756` HCl·H₂O) | **Regulatory Status:** Launched (`NDA212904`, FDA effective `2026-11-11`; EMA `Fotivda`; UNII `8A9H4VK35Z`; RxCUI `2534238`) | **Consensus Docking:** `-9.399 kcal/mol` | **MD Verdict:** `null`

**Final Verdict:** **`PK_SAFETY_BLOCK`** *(concurrently fails **`PK_LOW_EXPOSURE`**)*

---

## 1. Executive Summary

Tivozanib is an approved, orally administered, sub-nanomolar **VEGFR1/2/3 tyrosine kinase inhibitor** for relapsed/refractory advanced renal cell carcinoma (aRCC) after ≥2 prior systemic therapies. At the maximum labeled oncology regimen (**1.34 mg PO QD, 21 days on / 7 days off**), steady-state total plasma `Cmax` is **86.9 ng/mL (`191.0 nM`)**. Because plasma protein binding (PPB) is **≥99%** (`fu ≤ 0.01`, albumin-bound, concentration-independent), upper-bound unbound peak concentration is **`Cmax,u ≤ 1.91 nM` (`0.00191 µM`)** and unbound average concentration is **`Cavg,u ≤ 1.38 nM`**.

This creates a **double translational failure** for NLRP3-targeted geroprotection:
1. **Severe On-Target Safety Block (`PK_SAFETY_BLOCK`):** `Cmax,u ≤ 1.91 nM` already achieves **8.0–11.9×** cellular IC₅₀ coverage over VEGFR1/2/3 (`0.16–0.24 nM`), driving **45% hypertension (22% >Grade 3)**, hypertensive crisis (`0.8%`), cardiac failure (`1.6%`, `0.6%` fatal), cardiac ischemia (`3.2%`, `0.4%` fatal), arterial (`2%`) and venous (`2.4%`) thromboembolism, hemorrhage (`11%`), proteinuria (`8%`), GI perforation, impaired wound healing, thyroid dysfunction, RPLS, embryo-fetal lethality, and rat infertility (`0.2×` clinical dose). Even in oncology, therapy requires a **7-day drug holiday every 28 days**; chronic healthy-aging dosing or dose escalation is categorically untenable.
2. **Severe Free-Exposure Deficit (`PK_LOW_EXPOSURE`):** Assuming realistic unvalidated NLRP3 potency (`100 nM`–`10 µM`), `Cmax,u / IC50` spans **`0.0191` to `0.000191`** (**52× to 5,236× below IC₅₀**; `<2%` peak occupancy). Reaching `Cmax,u = 100 nM` would require **~70 mg/day** (`52×` oncology MTD).

---

## 2. Compound & Physicochemical Identity

| Property | Value | Verified Source |
| :--- | :--- | :--- |
| Chemical Name | 1-{2-chloro-4-[(6,7-dimethoxyquinolin-4-yl)oxy]phenyl}-3-(5-methylisoxazol-3-yl)urea | FDA `NDA212904` Sec. 11 |
| Canonical SMILES | `COc1cc2nccc(Oc3ccc(NC(=O)Nc4cc(C)on4)c(Cl)c3)c2cc1OC` | Task JSON & `CHEMBL1289494` |
| Molecular Formula / MW (freebase) | `C22H19ClN4O5` / **454.87 g/mol** | `CHEMBL1289494` |
| Salt Form / MW (API in capsules) | Tivozanib HCl·H₂O (`C22H22Cl2N4O6`) / **509.34 g/mol** | `CHEMBL2105756`, FDA Sec. 11 |
| Freebase / Salt Stoichiometry | `454.87 / 509.34 = 0.8931` (`1.34 mg / 1.50 mg = 0.8933`) | Verified arithmetic |
| ALogP / TPSA / HBD / HBA | **5.64** / **107.74 Å²** / **2** / **7** | `CHEMBL1289494` |
| Aqueous Solubility | **0.09 mg/mL** (practically insoluble in water) | FDA `NDA212904` Sec. 11 |
| Capsule Strengths | `1.34 mg` (= 1.5 mg HCl) & `0.89 mg` (= 1.0 mg HCl, contains tartrazine) | FDA `NDA212904` Sec. 5.12, 11 |

*Note:* High lipophilicity (`ALogP 5.64`) and elevated TPSA (`107.74 Å²`) explain both extensive albumin binding, poor aqueous solubility, and susceptibility to blood-brain barrier (BBB) efflux and hepatic clearance. PubChem CID/CAS omitted (PubChem REST returned HTTP 429 during audit).

---

## 3. Clinical Dosing & Human Pharmacokinetic Parameters

| Parameter | Value / Observation | Notes & Primary Source |
| :--- | :--- | :--- |
| Standard Oral Regimen | **1.34 mg PO QD**, 21 days on / 7 days off (28-day cycle) | FDA `NDA212904` Sec. 2.1; EMA `Fotivda` |
| Reduced / Hepatic Mod. Dose | **0.89 mg PO QD** (21/7d cycle) | AE modification or mod. hepatic impairment (Sec. 2.2–2.3) |
| Absolute Bioavailability (`%F`) | **Not determined in humans** (preclinical rat: **71.8–82.4%**) | FDA Sec. 12.3; no IV human study; rat PK literature |
| Food Effect (`NCT01316848`) | High-fat meal: **no clinically significant difference** (`Cmax` GMR ~0.78, `AUC` GMR ~1.05–1.07); take with or without food | FDA `NDA212904` Sec. 2.1, 12.3 |
| `Tmax` (median, range) | **10 h** (3–24 h); slow absorption | FDA `NDA212904` Sec. 12.3 |
| Single-Dose `Cmax,total` | **12.1 ± 5.67 ng/mL** (`26.60 nM`) after 1.5 mg [¹⁴C]-HCl (= 1.34 mg freebase) | `PMID:27121337` (Cotreau 2012) |
| Steady-State `Cmax,total` | **86.9 ng/mL** (CV **44.7%**) = **191.04 nM** (`0.191 µM`) | FDA `NDA212904` Sec. 12.3 (Day 14 SS) |
| Steady-State `AUC0-24h` | **1,510 ng·h/mL** (CV **46.1%**); `Cavg,total` = **62.92 ng/mL** (`138.32 nM`) | FDA `NDA212904` Sec. 12.3 |
| Accumulation / Linearity | **6- to 7-fold** accumulation; SS by **Day 14**; dose-proportional `0.89–1.78 mg` | FDA Sec. 12.3; `PMID:21976547` |
| Volume of Distribution (`V/F`) | **123 L** (blood:plasma ratio **0.495–0.615**) | FDA `NDA212904` Sec. 12.3 |
| Plasma Protein Binding / `fu` | **≥99%** (primarily albumin, conc.-independent) → **`fu ≤ 0.01`** | FDA `NDA212904` Sec. 12.3 |
| Apparent Clearance (`CL/F`) | **0.75 L/h** | FDA `NDA212904` Sec. 12.3 |
| Elimination Half-Life (`t1/2`) | **111 h** (~4.6 days, label; check: `0.693×123/0.75 = 113.7 h`); **89.3 ± 23.5 h** (single-dose [¹⁴C]) | FDA Sec. 12.3; `PMID:27121337` |
| Circulating Parent Fraction | **~90%** unchanged tivozanib in serum (no major circulating metabolite ≥10%) | FDA Sec. 12.3; `PMID:27121337` |
| Primary Metabolism | Oxidative via **CYP3A4** (minor extrahepatic CYP1A1 in vitro); secondary **UGT1A1/1A3/1A7–10** glucuronidation of downstream desmethyl metabolites (e.g., M14), not major parent route | FDA Sec. 12.3; EMA EPAR |
| Mass Balance / Excretion | **91%** recovered: **79%** feces (**26%** unchanged parent + metabolites), **12%** urine (**0% unchanged**) | FDA Sec. 12.3; `PMID:27121337` |
| Clinical DDIs | **Rifampin** (`NCT01363804`): `AUC0-inf` **↓52%**, `Cmax` unchanged (**avoid**); **Ketoconazole** (`NCT01363778`): **no clinically significant effect**; no CYP/UGT inhibition at clinical levels | FDA Sec. 7.1, 12.3 |
| Hepatic / Renal Impairment | Mild–severe renal (CLcr 15–89 mL/min): **no change**; Mild hepatic: `AUCtau` **+1%**; Moderate hepatic (bilirubin >1.5–3× ULN): `AUCtau` **+62%** (reduce to 0.89 mg); Severe hepatic: **not studied** | FDA Sec. 8.6, 8.7, 12.3 (`NCT01631097`) |
| Age / Sex / Weight / Race | **No clinically significant PK difference** across ages **18–88 yr** (`29% ≥65 yr`, `4% ≥75 yr` in pooled RCC safety, n=1,008), sex, or weight (39–158 kg) | FDA Sec. 8.5, 12.3 |

---

## 4. Blood-Brain Barrier (BBB) & Tissue Distribution

- **No human CSF or free brain-to-plasma (`Kp,uu,brain`) data** exist in FDA/EMA labels or EuropePMC.
- **Preclinical efflux & regulatory discrepancy:**
  - *Academic in vivo data (`PMID:32234426`, `DOI:10.1016/j.ijpharm.2020.119277`, Wang et al. 2020):* Tivozanib is actively transported by human **ABCB1 (P-gp)** and mouse **Abcg2 (BCRP)** in polarized MDCK-II cells. Brain-to-plasma ratios rose **2.2-fold** in *Abcb1a/1b*⁻/⁻ and **2.6-fold** in *Abcb1a/1b;Abcg2*⁻/⁻ mice vs. wild-type, demonstrating modest active BBB efflux restricting parenchymal accumulation.
  - *FDA Label discrepancy (Sec. 12.3):* States tivozanib *inhibits* BCRP but *is not a substrate* for P-gp, MRP2, BCRP, OCT1, OATP1B1/1B3, or BSEP in standard in vitro assays. This discrepancy likely reflects poor passive solubility/high nonspecific adsorption in Transwell assays vs. sensitive knockout-mouse flux.
- **Translational implication:** Even under an optimistic, non-efflux-limited unbound CNS assumption (`Kp,uu ≈ 0.38`, inverting the 2.6× knockout ratio purely as an illustrative sensitivity check—*not* a measured human value), free brain peak concentration would be **`~0.73 nM`** at `fu = 0.01`, **137×–13,700× below `100 nM–10 µM`**. Moreover, CNS clinical activity against **recurrent glioblastoma** (`NCT01846871`, Phase 2, n=10, `PMID:27853960`) relies on sub-nanomolar **endothelial VEGFR2** blockade on the luminal vascular side (with compromised BBB), not parenchymal NLRP3 engagement.
- **Ocular local delivery:** Topical nanocrystal eye drops (**KHK4951**) deliver tivozanib locally to ocular VEGFR without systemic exposure (`PMID:42506959`; `PMID:41638110`), irrelevant to systemic NLRP3 targeting.

---

## 5. Free-Concentration Math & Target Engagement Ratios

Using verified freebase **`MW = 454.87 g/mol`**, steady-state **`Cmax,total = 86.9 ng/mL`**, **`AUC0-24h = 1,510 ng·h/mL`**, and label **`PPB ≥ 99%`** (`fu ≤ 0.01`):

- `Cmax,total,ss = (86.9 ng/mL / 454.87 g/mol) × 1000 = 191.04 nM (0.191 µM)`
- `Cavg,total,ss = (1510 / 24) / 454.87 × 1000 = 138.32 nM (0.138 µM)`
- `Cmax,u,ss (upper bound, fu = 0.01) = 191.04 × 0.01 = 1.91 nM (0.00191 µM)`
- `Cavg,u,ss (upper bound, fu = 0.01) = 138.32 × 0.01 = 1.38 nM (0.00138 µM)`
- `Sensitivity (fu = 0.003, 99.7% PPB): Cmax,u,ss = 0.573 nM` | `(fu = 0.001, 99.9% PPB): Cmax,u,ss = 0.191 nM`
- `Unadjusted mod. hepatic (+62% AUC): Cmax,u,ss ≈ 3.09 nM` (reduced 0.89 mg dose: `~2.06 nM`)

| Target / Benchmark Assumed `IC50` | Source | `Cmax,u,ss / IC50` (`fu=0.01`) | `Cmax,u,ss / IC50` (`fu=0.003`) | Est. Peak Occupancy (`fu=0.01`) | Fold Dose Needed (`Cmax,u = IC50`) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **VEGFR2 (`0.16 nM`, cell)** | `CHEMBL279`, `PMID:16982756` | **11.94×** | **3.58×** | **92.3%** (`Cavg`: 89.6%) | **0.08×** (already saturated) |
| **VEGFR1 (`0.21 nM`, cell)** | `CHEMBL1868` | **9.10×** | **2.73×** | **90.1%** | **0.11×** |
| **VEGFR3 (`0.24 nM`, cell)** | `CHEMBL1955` | **7.96×** | **2.39×** | **88.8%** | **0.13×** |
| **c-Kit (`1.63 nM`, cell)** | `CHEMBL1936` | **1.17×** | **0.35×** | **54.0%** | **0.85×** |
| **PDGFRβ (`1.72 nM`, cell)** | `CHEMBL1913` | **1.11×** | **0.33×** | **52.6%** | **0.90×** |
| **NLRP3 — Assumed `100 nM`** | Hypothetical* | **0.0191×** | **0.00573×** | **1.87%** | **52.4×** (~70 mg/d) |
| **NLRP3 — Assumed `1 µM`** | Hypothetical* | **0.00191×** | **0.000573×** | **0.19%** | **523.6×** (~702 mg/d) |
| **NLRP3 — Assumed `10 µM`** | Hypothetical* | **0.000191×** | **0.000057×** | **0.02%** | **5,235.6×** (~7,016 mg/d) |

*\*ChEMBL search across `CHEMBL4630757`, `CHEMBL5482982`, and `CHEMBL6195757` confirms **zero experimental NLRP3 bioactivity records** for tivozanib; EuropePMC also shows no direct NLRP3 inhibition paper (note: literature reports NLRP3 repurposing hits for structurally unrelated tivantinib, not tivozanib). Even invalidly using total `Cmax` (`191 nM`) yields only `1.91×` (100 nM), `0.19×` (1 µM), and `0.019×` (10 µM).*

---

## 6. ClinicalTrials.gov Landscape (Aging, Inflammation, CNS & Oncology)

Total registered studies: **47 tivozanib** + **3 KHK4951** eye-drop studies. **Zero systemic aging, longevity, senolytic, Alzheimer's/neurodegeneration, or NLRP3/inflammasome trials exist.**

| NCT ID | Indication / Focus | Phase / N | Status | Relevance |
| :--- | :--- | :---: | :--- | :--- |
| `NCT02627963` | TIVO-3: Relapsed/refractory aRCC vs. sorafenib | Phase 3 (n=350) | Completed | Pivotal FDA NDA trial (`PMID:31810797`) |
| `NCT01030783` | TIVO-1: Advanced RCC vs. sorafenib | Phase 3 (n=517) | Completed | Pivotal EMA/frontline RCC trial |
| `NCT01363778` | Ketoconazole CYP3A4 DDI (healthy) | Phase 1 (n=30) | Completed | No clinically significant DDI |
| `NCT01363804` | Rifampin CYP3A4 inducer DDI (healthy) | Phase 1 (n=30) | Completed | `AUC0-inf` ↓52% |
| `NCT01316848` | High-fat food effect (healthy) | Phase 1 (n=30) | Completed | No clinically relevant food effect |
| `NCT01631097` | Hepatic impairment single-dose PK | Phase 1 (n=44 est.) | Completed | Dosing basis for 0.89 mg in mod. hepatic |
| `NCT01210846` | Cardiac QT / PK-ECG dynamics | Phase 1 | Completed | No mean QTc increase >20 ms |
| `NCT01846871` | Recurrent glioblastoma (CNS) | Phase 2 (n=10) | Completed | Vascular anti-VEGF (`PMID:27853960`) |
| `NCT06116890` | **KHK4951** eye drops in **nAMD** (wet AMD) | Phase 2 (n=170) | Completed | Age-related ocular VEGFR; topical (not systemic); missed primary high- vs low-dose endpoint |
| `NCT06116916` | **KHK4951** eye drops in **DME** | Phase 2 (n=185) | Active, not rec. | Ocular VEGFR topical maintenance |
| `NCT04594681` | **KHK4951** safety in wet AMD / healthy | Early | Terminated | Early ophthalmic formulation study |
| `NCT01673386`, `NCT01807156`, `NCT00660153` | RCC preference / HCC / GI + FOLFOX6 | Ph 1–2 | Term./Compl. | Pre-fetched oncology trials |

---

## 7. Safety Block & Nonclinical Liabilities (FDA `NDA212904`)

Although FOTIVDA carries **no FDA Boxed Warning** (`boxed_warning: null`), its pooled RCC **Warnings & Precautions (Sec. 5.1–5.12)** are prohibitive for chronic geroprotection (long `t1/2` of **111 h** prolongs toxicity):
- **Hypertension / crisis (5.1):** **45%** all grades, **22% >Grade 3**, **0.8%** hypertensive crisis, **0.1%** fatal overdose emergency (median onset 2 wk, range 0–192 wk).
- **Cardiac failure (5.2):** **1.6%** all grades, **1% ≥Grade 3**, **0.6% fatal**.
- **Cardiac ischemia / ATE (5.3):** **3.2%** ischemia (`1.5% >Grade 3`, **0.4% fatal**); **2%** ATE (**0.1% fatal ischemic stroke**).
- **VTE (5.4):** **2.4%** (**0.3% fatal**). **Hemorrhage (5.5):** **11%** (**0.2% fatal**).
- **Proteinuria (5.6):** **8%** (`2%` Grade 3; `3.7%` concurrent/later AKI).
- **Other class hazards:** GI perforation/fistula (5.7), hypothyroidism (`≥20%`, 5.8/6.1), **impaired wound healing** (5.9 — hold ≥24 days pre-surgery due to 111 h `t1/2`), **RPLS** (`5.10`; FAERS class review `PMID:42494530`), embryo-fetal toxicity (5.11).
- **Nonclinical (Sec. 8.4, 13.1):** Carcinogenicity **not conducted**; Ames/CHO/micronucleus negative. Rat **infertility** at `≥0.3 mg/kg/d` (`2×` clinical; testis/epididymis weight changes at **`≥0.03 mg/kg/d`, `0.2×`**) and **embryo lethality** at **`≥0.1 mg/kg/d` (`0.7×`)**. Growth plate hypertrophy/tooth defects in rats at `0.7×` clinical dose.

*(Pre-fetched `PMID:42026237` examines chemotherapy/MDR1 modulation in hepatoblastoma and does not mitigate systemic VEGFR toxicity or low NLRP3 exposure.)*

---

## 8. Final PK Audit Verdict & Recommendations

**Verdict: `PK_SAFETY_BLOCK`** *(with concurrent **`PK_LOW_EXPOSURE`**)*

1. **Disqualify oral tivozanib** from NLRP3-targeted aging/longevity repurposing pipelines: no achievable safety window exists between sub-nanomolar VEGFR1/2/3 blockade (`0.16–0.24 nM`) and hypothetical NLRP3 engagement (`≥100 nM`). Even if docking (`-9.399 kcal/mol`) translated to a `1 nM` biochemical NLRP3 hit, **every molecule engaging NLRP3 would simultaneously enforce >85–90% systemic VEGFR blockade**, producing unacceptable chronic cardiovascular, renal, and hemorrhagic risk.
2. **Do not advance to in vivo systemic longevity testing.** Only if an *in vitro* NLRP3 ATPase/ASC-speck counter-screen independently validated direct inhibition at `<10 nM` would a medicinal-chemistry campaign be warranted to **strip the VEGFR-hinge quinoline–urea pharmacophore** — effectively creating a new chemical entity rather than repurposing tivozanib.

---

## Key References
- FDA Prescribing Information, FOTIVDA (tivozanib), `NDA212904` (effective `2026-11-11`, openFDA API).
- EMA EPAR, *Fotivda* (tivozanib); `CHEMBL1289494` / `CHEMBL2105756`; `UniProt: Q96P20`.
- `PMID:16982756` (`DOI:10.1158/0008-5472.can-05-4290`) — Nakamura et al., *Cancer Res* 2006 (KRN951).
- `PMID:21976547` (`DOI:10.1158/1078-0432.ccr-11-0411`) — Eskens et al., *Clin Cancer Res* 2011;17:7156–7163.
- `PMID:27121337` (`DOI:10.1177/2160763x12447303`) — Cotreau et al., *Clin Pharmacol Drug Dev* 2012;1:102–109.
- `PMID:27853960` (`DOI:10.1007/s11060-016-2332-5`) — Kalpathy-Cramer et al., *J Neurooncol* 2017;131:603–610.
- `PMID:31810797` (`DOI:10.1016/s1470-2045(19)30735-1`) — Rini et al., *Lancet Oncol* 2020;21:95–104 (TIVO-3).
- `PMID:32234426` (`DOI:10.1016/j.ijpharm.2020.119277`) — Wang et al., *Int J Pharm* 2020;581:119277 (BBB).
- `PMID:41638110` (`DOI:10.1016/j.jpet.2026.103803`), `PMID:42506959` (`DOI:10.1167/iovs.67.8.55`), `PMID:42494530` (`DOI:10.3389/fphar.2026.1887454`), `PMID:42026237` (*Acta Pharmacol Sin* 2026).