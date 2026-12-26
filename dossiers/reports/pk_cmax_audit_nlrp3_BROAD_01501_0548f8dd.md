<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01501 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 10 PK / Cmax Audit — Domperidone vs. NLRP3 (`nlrp3_BROAD_01501`)

**Verdict: `PK_SAFETY_BLOCK`**  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, 1,036 aa, EC `3.6.4.-`)  
**Candidate:** Domperidone (`BROAD_01501` | `CHEMBL219916` | `DB01184` | `CAS 57808-66-9`)  
**Structure:** `O=c1[nH]c2ccccc2n1CCCN1CCC(n2c(=O)[nH]c3cc(Cl)ccc32)CC1` (MW `425.92 Da`, ALogP `3.35`, TPSA `78.82 Å²`, HBA `5`, HBD `2`, RTB `5`, Ro5 violations `0`; ChEMBL Max Phase `4`)  
**Virtual Screening Context:** Consensus docking `-9.277 kcal/mol` (`md_verdict`: pending)

---

## 1. Executive Summary

Domperidone fails clinical translational feasibility for chronic NLRP3 inflammasome inhibition in aging/longevity on **three independent grounds**, with cardiac/regulatory safety establishing a hard **`PK_SAFETY_BLOCK`**:

1. **Insurmountable hERG / Cardiac Safety Ceiling:** Domperidone is a potent voltage-dependent hERG (`KCNH2`, `CHEMBL240`) channel blocker (`IC50 = 57.0 nM`, Hill `0.99`, `PMID:15640612`; ChEMBL `57.54 nM`, `pChEMBL = 7.24`) with trapped/slow open-state dissociation (`PMID:17592502`). At standard 10 mg oral dosing, the `hERG IC50 / Cmax,u` margin is already **17.2-fold** (single dose) and **5.7–8.6-fold** (modeled steady-state), falling **below the 30-fold Redfern/ICH S7B threshold** (`Cmax,u ≤ 1.90 nM`). Consequently, **US FDA never approved domperidone** (Import Alert 66-40; Expanded Access IND only, `NCT02494687`), and **EMA PRAC (2014, `EMA/152501/2014`) restricted use to ≤30 mg/day, ≤7 days**, flagging elevated risk in adults **>60 years old**.
2. **Severe Free-Exposure & BBB Deficit:** Low oral bioavailability (`%F = 13–17%`, PBPK-decomposed `fa·Fg·Fh ≈ 12.4%`, `PMID:26356245`), high plasma protein binding (`91–93%`, `fu = 0.07–0.09`), and extensive CYP3A4 first-pass clearance restrict unbound peak plasma levels to **`Cmax,u = 3.19–3.32 nM`** (10 mg fasting single dose) and **`6.64–9.96 nM`** (modeled 2–3× steady-state). Achieving `Cmax,u = 100 nM` requires **~30×** the 10 mg dose (**~1.75× above hERG `IC50`**, risking fatal Torsades de Pointes). Active ABCB1/P-gp efflux (`PMID:8647944`, `PMID:12673668`, `PMID:24084745`) further prevents CNS microglial/astrocytic NLRP3 exposure.
3. **Directional Mechanistic Conflict:** Zero published experimental evidence supports direct NLRP3 binding (`0` PubMed hits; `0` ChEMBL bioassays; `0` CT.gov trials). Conversely, domperidone is a sub-nanomolar **DRD2 antagonist** (`Ki = 0.88–1.3 nM`, `CHEMBL217`). Because endogenous dopamine/DRD1 (`PMID:25594175`) and **DRD2 biased *agonism*** (`PMID:32861720`) *suppress* NLRP3 inflammasome assembly, domperidone's ~72–92% peripheral DRD2 blockade at therapeutic `Cmax,u` acts in the **opposite (pro-inflammatory)** direction (consistent with `PMID:40128405`) and causes marked hyperprolactinemia (`+336.8%`, `PMID:18719048`).

---

## 2. Regulatory Status & Standard Clinical Dosing

| Jurisdiction | Status | Typical / Max Oral Regimen | Key Safety Restrictions |
| :--- | :--- | :--- | :--- |
| **EU (EMA / PRAC 2014)** | Restricted (`EMA/152501/2014`) | Adults ≥35 kg: **10 mg TID** (max **30 mg/day**) | Nausea/vomiting only; **max 7 days**; caution >60 y; contraindicated in moderate/severe hepatic impairment, cardiac disease, electrolyte imbalance, QT-prolonging drugs, and potent CYP3A4 inhibitors. |
| **US (FDA)** | **Not Approved** | Expanded Access IND only (refractory gastroparesis, `NCT02494687`) | Import Alert 66-40 (DWPE); physician IND with baseline/serial ECG monitoring required (`PMID:17488253`). |
| **Canada / UK / Asia** | Approved (restricted) | **10 mg TID** (max **30 mg/day**; historically up to 20 mg QID in clinical studies) | Aligned with PRAC-style cardiac warnings; chronic off-label PD use persists (`PMID:40062736`: 95% non-compliant with EMA limits among 109 treated French PD patients — >7 d in 84%, age >60 y in 79%). |

---

## 3. Human Clinical Pharmacokinetic Parameter Table

| PK Parameter | Value / Range | Conditions / Study Details | Source |
| :--- | :--- | :--- | :--- |
| **Absolute Oral Bioavailability (`%F`)** | **13–17%** (~15%) | Extensive gut-wall & hepatic first-pass metabolism; oral ≈ rectal | EMA SmPC; `PMID:17488253`; `PMID:7250152` |
| **PBPK Mechanistic Decomposition** | `fa = 0.89 ± 0.11`, `Fg = 0.45 ± 0.14`, `Fh = 0.31 ± 0.10` | Simcyp V13.1 (`fa × Fg × Fh ≈ 0.124`, i.e., **12.4%**) | `PMID:26356245` |
| **`Cmax,total` (10 mg PO, fasted)** | **17.13 ± 9.62** / **17.67 ± 7.97 ng/mL** (`40.2–41.5 nM`) | n=36 healthy men, LC-MS/MS, 48 h sampling | `PMID:17598698` |
| **`Cmax,total` (10 mg PO, fasted vs. fed)** | Fasted: **16.97 µg/L** (`39.8 nM`); Fed: **15.11 µg/L** (`35.5 nM`, −11%) | n=36 healthy Chinese, UPLC-MS/MS, high-fat meal | `PMID:31933472` |
| **`Cmax,total` (20 mg PO, fasted)** | Base tab: **18.8**, Maleate: **15.0**, Soln: **20.7 ng/mL** (`35.2–48.6 nM`) | n=21 healthy men, RIA; linear 10–40 mg soln | `PMID:3793955` |
| **`Cmax,total,ss` (repeated dosing)** | Est. **35.3–53.0 ng/mL** (`83.0–124.5 nM`) | EMA SmPC notes **2–3× accumulation** on QID × 4 d | EMA SmPC (modeled from `PMID:17598698`) |
| **`Tmax`** | **0.6–1.2 h** (fasted); **1.66 h** (fed) | High-fat meal delays `Tmax` ~2.1× (0.79 → 1.66 h) | `PMID:17598698`; `PMID:31933472`; `PMID:35396924` |
| **`AUC0–∞` (10 mg PO, fasted)** | **87.08 ± 40.29** / **90.32 ± 48.55 ng·h/mL** (`204–212 nM·h`) | Free `AUC0–∞` ≈ `16.4–17.0 nM·h` (`fu = 0.08`) | `PMID:17598698` |
| **Food Effect on `AUC0–24h`** | Fasted: **56.76** vs. Fed: **75.71 h·µg/L** (**+33.4% vs. fasted**) | High-fat meal increases `AUC` & `t1/2` (abstract notes 25% denominator-fed) | `PMID:31933472`; `PMID:35396924` |
| **Elimination Half-Life (`t1/2`)** | **7.15–10.2 h** (LC-MS/MS / IV); **12.6–16.0 h** (RIA) | IV 3-comp `t1/2 = 7.5 h`; fed `8.72 h`; `Kel = 0.068–0.069 h⁻¹` | `PMID:7250152`; `PMID:31933472`; `PMID:17598698`; `PMID:3793955` |
| **Plasma Protein Binding / `fu`** | **91–93%** bound (**`fu = 0.07–0.09`**, mid `0.08`) | Primarily albumin-bound; extensive tissue partitioning | EMA SmPC; Heykants 1981 (`PMID:7250152`) |
| **`Vd` / `Vd/F`** | IV `Vd`: **440 L** (~5.7 L/kg); PO `Vd/F`: **6,272 ± 5,100 L** | High extravascular distribution; large inter-subject CV | Heykants 1981; `PMID:3793955` |
| **Clearance (`CL` / `CL/F`)** | IV `CL`: **~700 mL/min**; PO `CL/F`: **4,735–5,255 mL/min** | Linear over 10–40 mg PO solution | Heykants 1981; `PMID:3793955` |
| **Metabolism & Excretion** | Hepatic/gut **CYP3A4** (N-dealkylation); **CYP3A4/1A2/2E1** (hydroxylation) | Unchanged urine **0.4%**, feces **7%**; 65% biliary (rat `¹⁴C`) | `PMID:6788556`; EMA SmPC |
| **Transporters & BBB** | Potent **ABCB1 / P-gp** substrate | Minimal CNS entry; P-gp KO or CsA induces catalepsy | `PMID:8647944`; `PMID:12673668`; `PMID:24084745` |
| **Renal / Hepatic Impairment** | Severe renal: **`t1/2 = 7.4–20.8 h`**; Mod. hepatic: **`AUC ~2.9×`, `Cmax ~1.5×`** | Severe renal → reduce frequency; mod./severe hepatic → **contraindicated** | EMA SmPC; Health Canada monograph |
| **CYP3A4 / P-gp DDIs** | **Ketoconazole**: `Cmax` **2.93×**, `AUC` **3.57×** (~3× SS); **Itraconazole**: `Cmax` **2.7×**, `AUC` **3.2×**; **Rifampicin**: `Cmax` −25.1%, `AUC` −37.8% | Erythromycin also ~3×; ketoconazole raises men ΔQTcF **+4.20 → +15.90 ms** (~2 ms per 10 ng/mL) | `PMID:21883386`; `PMID:22418831`; `PMID:26353177` |

---

## 4. Free-Concentration Arithmetic & NLRP3 Target-Engagement Matrix

Using `MW = 425.92 Da` (`CHEMBL219916`), conversion factor `1 ng/mL = 2.3479 nM`:  
$$C_{\max,\text{total}}\,(\text{nM}) = \frac{C_{\max,\text{total}}\,(\text{ng/mL})}{425.92} \times 1000, \qquad C_{\max,u} = C_{\max,\text{total}} \times f_u \quad (f_u = 0.08,\ \text{range } 0.07\text{–}0.09)$$

| Dosing Scenario | `Cmax,total` (ng/mL) | `Cmax,total` (nM) | `Cmax,u` (nM, `fu=0.07–0.09`) | Ratio `Cmax,u/IC50` @ **100 nM** | Ratio @ **1 µM** | Ratio @ **10 µM** | `hERG IC50 (57 nM) / Cmax,u` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 mg PO, fasted** (`PMID:17598698` ref) | 17.67 | 41.49 | **3.32** (2.90–3.73) | **0.033×** (3.2% occ.) | **0.0033×** | **0.00033×** | **17.2×** ⚠️ |
| **10 mg PO, fed** (`PMID:31933472`) | 15.11 | 35.48 | **2.84** (2.48–3.19) | **0.028×** (2.8% occ.) | **0.0028×** | **0.00028×** | **20.1×** ⚠️ |
| **20 mg PO soln, fasted** (`PMID:3793955`) | 20.70 | 48.60 | **3.89** (3.40–4.37) | **0.039×** (3.7% occ.) | **0.0039×** | **0.00039×** | **14.7×** ⚠️ |
| **10 mg TID/QID SS (est. 2×)** | 35.34 | 82.97 | **6.64** (5.81–7.47) | **0.066×** (6.2% occ.) | **0.0066×** | **0.00066×** | **8.6×** 🚨 |
| **10 mg QID SS upper (est. 3×)** | 53.01 | 124.46 | **9.96** (8.71–11.20) | **0.100×** (9.1% occ.) | **0.0100×** | **0.00100×** | **5.7×** 🚨 |
| **10 mg + itraconazole 2.7×** (`PMID:22418831`) | 47.71 | 112.01 | **8.96** (7.84–10.08) | **0.090×** (8.2% occ.) | **0.0090×** | **0.00090×** | **6.4×** 🚨 |
| **SS (2×) + ketoconazole 2.93×** (`PMID:21883386`) | 103.55 | 243.11 | **19.45** (17.02–21.88) | **0.195×** (16.3% occ.) | **0.0195×** | **0.00195×** | **2.9×** 🚨 |

*Note: Required plasma concentration to match `IC50` (`Cmax,u = IC50` at `fu = 0.08`): **532.4 ng/mL** (`100 nM`, **30×** single 10 mg peak), **5,324 ng/mL** (`1 µM`, **301×**), **53,240 ng/mL** (`10 µM`, **3,013×**). Even at `100 nM`, `Cmax,u/hERG IC50 = 1.75×` (severe arrhythmia zone). Because P-gp efflux lowers free brain exposure (`Kp,uu,brain ≪ 1`), CNS microglial NLRP3 engagement is far lower still.*

---

## 5. Polypharmacology, Cardiac Nuance & NLRP3 Paradox

| Target (`ChEMBL ID`) | Species / Assay | Potency (`nM`) | `pChEMBL` | Translational / Safety Implication |
| :--- | :--- | :---: | :---: | :--- |
| **DRD2 (`CHEMBL217`)** | Human D2L radioligand | **`Ki = 0.882` / `1.3`** | `9.05` / `8.89` | Primary pharmacology (`ANTAGONIST`); **72–92% peripheral occupancy** at `Cmax,u = 3.3–10 nM` → hyperprolactinemia (`+336.8%`, `PMID:18719048`); **opposes DRD2-β-arrestin2 NLRP3 suppression** (`PMID:32861720`). |
| **DRD3 (`CHEMBL234`)** | Human radioligand | **`Ki = 3.5–7.5`** | `8.12–8.46` | Co-occupied at therapeutic doses (`ANTAGONIST`). |
| **hERG (`CHEMBL240`)** | Human HEK293 patch-clamp | **`IC50 = 57.0–57.5`** (`162` other) | `7.24` (`6.79`) | ~100× more potent than metoclopramide (`5.4 µM`, `PMID:15640612`); trapped/slow block (`PMID:17592502`). |
| **Alpha-1A/1B/1D (`CHEMBL319/315/223`)** | Rat 1A/1B; Human 1D | `Ki = 116 / 87 / 524` | `6.94 / 7.06 / 6.28` | Mild peripheral vascular/orthostatic off-target at elevated exposures. |
| **Alpha-2A (`CHEMBL1867`) / 5-HT3** | Human / Rat | `IC50 = 2,740` / `>1,000` | `5.56` / — | Negligible at therapeutic `Cmax,u`. |
| **CYP3A4 (`CHEMBL340`)** | Human qHTS | `15,848.9` | `4.80` | Primarily a sensitive **victim substrate**, not a strong inhibitor. |
| **NLRP3 (`Q96P20`)** | ChEMBL / PubMed | **No data** | — | Unvalidated in vitro; docking-only (`-9.277 kcal/mol`). Hsp70 inhibition noted in bacterial toxin assays (`PMID:37368685`). |

**Balanced Cardiac Safety Evaluation:** Prospective ICH-E14 thorough QT studies in healthy volunteers show modest repolarization changes at standard/high oral monotherapy — `Biewenga 2015` (`PMID:26097791`, n=44, up to 20 mg QID Day 4): max `ΔΔQTcP = 3.4 ms` (90% CI `1.0–5.9 ms`); `CIN-102` deuterated domperidone (`PMID:41797689`, n=62, 2026): `ΔΔQTcF < 10 ms` up to ~92 ng/mL (described as ~6× therapeutic SS, still only `~17.3 nM` free). Yet real-world **vulnerable/older populations** show consistent risk elevation: meta-analysis `Leelakanok 2016` (`PMID:26649742`) pooled adj. OR **`1.70`** (95% CI `1.47–1.97`, `I² = 0%`); `van Noord 2010` (`PMID:20925438`, `PMID:26117678`) reported adj. OR **`11.4`** (95% CI `1.99–65.2`; small sample, n=3 exposed SCD cases >30 mg/d); PD cohort `Renoux 2016` (`PMID:27062307`, n=214,962) showed RR **`1.22`** (95% CI `0.99–1.50`). Despite methodological critiques of EMA's 2014 referral (`PMID:30864085`), the **combination of narrow hERG margin, strong CYP3A4 DDI sensitivity (3× surge; +15.9 ms ΔQTcF in men, `PMID:21883386`), and geriatric vulnerability** strictly precludes dose escalation or chronic repurposing.

---

## 6. ClinicalTrials.gov Landscape (Aging / PD / Safety)

API v2 query returned **83 total** domperidone trials (**0** mentioning `NLRP3` or longevity; **9** matching PD/aging/inflammation/elderly). Key trials:

| NCT ID | Status | Phase | Focus / Relevance |
| :--- | :--- | :--- | :--- |
| **`NCT02494687`** | AVAILABLE | Expanded Access | Oncology gastroparesis refractory to standard therapy (US IND mechanism). |
| **`NCT03617016`** | COMPLETED | Phase 4 | Functional dyspepsia efficacy in Chinese adults. |
| **`NCT03837067`** | COMPLETED | Observational | Use/misuse of domperidone in PD in France (published: `PMID:40062736`). |
| **`NCT04653584`** | TERMINATED | Observational | French PD domperidone misuse observational follow-up. |
| **`NCT02500108`** | COMPLETED | Observational | Domperidone and risk of sudden cardiac death. |
| **`NCT07098078`** | ACTIVE_NOT_RECRUITING | Observational | Domperidone and the risk of serious adverse events. |
| **`NCT01643889` / `NCT02816853`** | COMPLETED | Phase 1 | Cardiac repolarization (QT/QTc) in healthy / Chinese healthy volunteers. |
| **`NCT03355170`** | WITHDRAWN | Phase 4 | Cardiac safety of lansoprazole + domperidone combination. |
| **`NCT00103597` / `NCT00305331`** | COMPLETED / TERMINATED | Phase 1 / Phase 2 | Orthostatic hypotension in PD / dopamine-agonist peripheral edema in PD. |
| **`NCT00238056`** | COMPLETED | Phase 2 | QT interval in premature infants. |

---

## 7. Translational Recommendation

- **Verdict: `PK_SAFETY_BLOCK`** — **Do not advance domperidone** as an NLRP3 repurposing candidate for inflammaging, neurodegenerative disease, or longevity. Chronic dosing (>7 d, age >60 y) is barred by EMA guidelines and lacks FDA approval; dose escalation to reach even `100 nM` free (30×) would cross into lethal hERG blockade; P-gp blocks CNS delivery; and DRD2 antagonism is **mechanistically antagonistic** to dopamine-mediated NLRP3 suppression (`PMID:25594175`, `PMID:32861720`).
- **If the scaffold is of purely chemical-biology interest:** Require wet-lab direct NLRP3 ATPase / IL-1β cellular confirmation *plus* elimination of both **DRD2/D3 affinity** and the **hERG basic-piperidine pharmacophore**, alongside improved CYP3A4 stability and P-gp evasion—essentially a *de novo* medicinal chemistry program rather than repurposing.

## 8. Key Verified References

- **PK/ADME:** `PMID:7250152` (Heykants 1981); `PMID:6788556` (Meuldermans 1981); `PMID:3793955` (Huang 1986); `PMID:17598698` (Hussein 2007); `PMID:17488253` (Reddymasu 2007); `PMID:31933472` (Wang 2020); `PMID:35396924` (Ye 2022); `PMID:26356245` (Templeton 2016); `PMID:18719048` (Jacobs 2010).
- **DDIs & BBB/P-gp:** `PMID:21883386` (Boyce 2012); `PMID:22418831` (`DOI:10.1007/s00228-012-1258-x`, Yoshizato 2012); `PMID:26353177` (Devandla 2015); `PMID:8647944` (Schinkel 1996); `PMID:12673668` (Tsujikawa 2003); `PMID:24084745` (Borst 2013).
- **hERG / QT / Epidemiology:** `PMID:15640612` (Claassen 2005); `PMID:17592502` (Stork 2007); `PMID:20925438` (van Noord 2010); `PMID:26097791` (Biewenga 2015); `PMID:26117678` (Buffery 2015); `PMID:26649742` (Leelakanok 2016); `PMID:27062307` (Renoux 2016); `PMID:30864085` (Yüksel 2019); `PMID:40062736` (Januel 2025); `PMID:41797689` (`DOI:10.1002/cpdd.70039`, Bond 2026).
- **Inflammasome / Mechanism:** `PMID:25594175` (Yan 2015, *Cell*); `PMID:32861720` (Zhu 2020, *Brain Behav Immun*); `PMID:40128405` (Su 2025); `PMID:37368685` (Braune-Yan 2023).
- **Databases:** ChEMBL `CHEMBL219916`, `CHEMBL217`, `CHEMBL234`, `CHEMBL240`, `CHEMBL319`, `CHEMBL315`, `CHEMBL223`, `CHEMBL1867`, `CHEMBL340`, `CHEMBL2094116`; UniProt `Q96P20`; DrugBank `DB01184`; EMA `EMA/152501/2014`.