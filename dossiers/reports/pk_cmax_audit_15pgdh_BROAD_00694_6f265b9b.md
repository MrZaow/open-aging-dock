<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00694 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Safety Audit: Bicalutamide for 15-PGDH

**Candidate ID:** `15pgdh_BROAD_00694` | **Mol ID:** `BROAD_00694` | **Phase:** Launched (FDA `NDA020498`, effective 2026-02-27)
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
**Consensus Docking Score:** `-9.872 kcal/mol` (in silico only; **0** experimental `15-PGDH` records in ChEMBL)
**Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Executive Summary

Bicalutamide (`CHEMBL409`, DrugBank `DB01128`, racemate CAS `90357-06-5`; active `(R)-` enantiomer `CHEMBL63560`, CAS `113299-40-4`) is a launched, peripherally biased, non-steroidal pure androgen receptor (AR) antagonist (`CHEMBL1871`). Although chronic oral dosing achieves substantial total plasma accumulation (`8.94 ug/mL` at 50 mg QD; `~22.0 ug/mL` at 150 mg QD), two critical translational liabilities govern this audit:

1. **Stereoselective protein binding compresses unbound exposure 10-fold below racemic label assumptions.** While the US FDA label cites **96%** protein binding for the racemate (`fu = 0.04`), EU SmPC data report **99.6%** binding (`fu = 0.004`) for the circulating **`(R)`-enantiomer** (>99% of steady-state plasma drug). Thus, steady-state unbound `(R)`-bicalutamide is **83.1 nM** (50 mg QD) to **204.5 nM** (150 mg QD) using enantiospecific `fu = 0.004`—meaning sub-micromolar exposure insufficient for a hypothetical `1 uM` or `10 uM` hit (`0.08x–0.20x` and `0.008x–0.020x`), versus `0.83–2.04 uM` under the upper-bound racemic `fu = 0.04` sensitivity check.
2. **Hard `PK_SAFETY_BLOCK` for chronic aging/15-PGDH repurposing.** At every steady-state exposure sufficient to even approach `100 nM` unbound (`83.1–204.5 nM`), bicalutamide matches or exceeds its **primary AR target potency** (`Ki = 82 nM`, `IC50 = 157 nM`, `PMID:9871534`; rat `Ki = 125 nM`, `PMID:2803943`), forcing unavoidable systemic AR blockade. Combined with **severe/fatal hepatotoxicity** (FDA §5.1; ~1% discontinuation; LiverTox score **B**, `PMID:31643176`), **interstitial lung disease (ILD) with fatal outcomes** (EU/UK SmPC, uncommon `>=1/1,000 to <1/100`), **strict contraindication in women and pregnancy** (FDA §4), and **lack of FDA approval for 150 mg monotherapy**, bicalutamide is non-viable for chronic 15-PGDH geroprotective repurposing.

---

## 2. Physicochemical & Regulatory Identity

| Property | Value | Verified Source |
| :--- | :--- | :--- |
| **Formula / MW** | `C18H14F4N2O4S` / `430.37 g/mol` (label); `430.374` (IUPAC); `430.38` (ChEMBL) | FDA `NDA020498`, `CHEMBL409` |
| **SMILES** | `CC(O)(CS(=O)(=O)c1ccc(F)cc1)C(=O)Nc1ccc(C#N)c(C(F)(F)F)c1` | `CHEMBL409` (racemate) |
| **Descriptors** | ALogP `2.88`, TPSA `107.26 A^2`, HBD `2`, HBA `5`, RTB `5`, Ro5 viol. `0`, QED `0.56` | `CHEMBL409` |
| **Solubility / pKa** | Practically insoluble at 37°C (`5 mg/1,000 mL` = `5 ug/mL`); pKa `~12` | FDA `NDA020498` §11 |
| **Identifiers** | UNII `A0Z3NAU9DP`; `DB01128`; CAS `90357-06-5` (rac), `113299-40-4` (`R`) | OpenFDA, DrugBank |
| **Primary Target** | AR antagonist (`CHEMBL1871`); 134 ChEMBL records (`Ki 82 nM`, `IC50 157 nM`) | `PMID:9871534`, `CHEMBL1130772` |
| **Enantiomer SAR** | `(R)`-enantiomer has ~30-fold higher AR affinity than `(S)`-enantiomer | `PMID:8867996` |
| **15-PGDH Data** | **0** ChEMBL bioactivities vs `CHEMBL1293255`; reference `SW033291` `Ki ~0.1 nM` | ChEMBL API, `PMID:26068857` |

---

## 3. Clinical Dosing, ADME & Pharmacokinetic Parameters

| Parameter | Value / Details | Source |
| :--- | :--- | :--- |
| **FDA-Approved Dose** | **50 mg PO QD** + LHRH analog (Stage D2 metastatic prostate cancer). **150 mg QD is NOT FDA-approved.** | FDA `NDA020498` §1, §2.1 |
| **EU/UK Monotherapy Dose** | **150 mg PO QD** (locally advanced non-metastatic prostate cancer); off-label FPHL `<=50 mg/d` (no OTC) | UK SmPC, `PMID:15509184`, `PMID:42565959` |
| **Oral Bioavailability (`%F`)** | **Unknown** (no IV human formulation). Well absorbed; 9-day `[14C]` recovery **~80%** (`35.8±1.7%` urine, `42.6±2.9%` feces). | FDA §12.3, `PMID:8310708` |
| **Food Effect** | **No clinically relevant food effect** on rate or extent of absorption; take with or without food. | FDA §12.3, `PMID:15509184` |
| **Linearity** | `(R)`-`Css` linear up to **50 mg QD**, saturable/nonlinear at higher doses, plateauing **>300 mg QD**. | `PMID:15509184` |
| **Single-Dose 50 mg (`R`)** | `Cmax = 0.768 ± 0.178 ug/mL` (`1.78 uM`), `Tmax = 31.3 ± 14.6 h` (healthy males, `n=30`) | FDA Table 3 |
| **Single-Dose 50 mg (`S`)** | `Cmax = 32–66 ng/mL` (`0.07–0.15 uM`), `Tmax = 2–5 h`, `t1/2 = 19 h` (`n=5`, `[14C]` study) | `PMID:8310708` |
| **Steady-State 50 mg QD (`R`)** | `Css = 8.939 ± 3.504 ug/mL` (**20.77 uM**); est. `AUC0-24,ss = 214.5 ug·h/mL` (prostate cancer, `n=40`) | FDA Table 3 |
| **Steady-State 150 mg QD (`R`)** | `Css ~ 22.0 ug/mL` (**51.12 uM**; lit. `21.6 ug/mL`); est. `AUC0-24,ss = 528.0 ug·h/mL` | UK SmPC |
| **Elimination `t1/2` (`R`)** | **5.8 ± 2.29 days** (FDA healthy males; `~1 week` review; `4.2 d` `n=5`); severe hepatic imp. **10.4 d (+76%)** | FDA §2.3 & Table 3, `PMID:8310708` |
| **Accumulation / Time to SS** | Calc. `Rac = 8.9x` (`~10-fold` reported); 90% SS in **~19.3 d** (~2.8 wk); 5 `t1/2` **~29 d**. `(R)` = **99%** of plasma drug (~100x `(S)`). | FDA §12.3, `PMID:15509184` |
| **Clearance / Volume** | `CL/F = 0.320 ± 0.103 L/h` (`n=30`, FDA); implied `Vz/F = 64.3 L` (racemate dose) or `32.1 L` (`R`-dose) | FDA Table 3, calc. |
| **Protein Binding (`fu`)** | **96%** racemate (`fu = 0.04`, FDA; `96.1%` lit.); **99.6%** active `(R)`-enantiomer (**`fu = 0.004`**, albumin) | FDA §12.3, CBG/NL SmPC |
| **Metabolism (CYP / UGT)** | Stereoselective: **`(S)`** direct glucuronidation; **`(R)`** oxidation (**CYP3A4** -> hydroxybicalutamide) then glucuronidation. **UGT1A9** is major hepatic/renal isoform (secondary: UGT1A8, UGT2B7). Little unchanged drug in urine; biliary glucuronides hydrolyzed in gut. | FDA §12.3, `PMID:15509184`, `PMID:23527766` |
| **Enzyme Inhibition / DDI** | In vitro inhibits CYP3A4 (>2C9, 2C19, 2D6). **Discrepancy:** FDA §7 notes midazolam `Cmax` **1.5x** & `AUC` **1.9x** (caution); `PMID:15509184` states no clinically relevant in vivo inhibition at 150 mg. No human induction `<=150 mg/d`. Displaces coumarins (warfarin). | FDA §5.2 & §7, `PMID:15509184` |
| **Special Populations** | Higher `Css` in Japanese vs Caucasians; no clinically relevant effect of age, weight, renal, or mild–moderate hepatic impairment. Severe hepatic impairment prolongs `(R)`-`t1/2` by **76%**. | FDA §2.2–2.3, `PMID:15509184` |
| **Tissue / BBB Distribution** | **Low CNS penetration in rodents** (IV `[3H]` excluded from hypothalamus/cerebral cortex, sparing LH/T; `PMID:2803943`). **Active efflux** by P-gp (`ABCB1`) & BCRP (`ABCG2`) in prostate cells (`PMID:18992739`). **Human caveat:** monotherapy raises LH, T (up to +80%), & E2 (`PMID:15509184`), indicating incomplete HPG sparing vs rodent. **Data gap:** human CSF `Kp,uu` unmeasured. Semen (`150 mg QD`): `4.9 ug/mL` (`11.39 uM`, semen/plasma `0.22`). | `PMID:2803943`, `PMID:18992739`, `PMID:15509184`, UK SmPC |

---

## 4. Free-Concentration Arithmetic & Target-Engagement Audit

Conversion basis: `C_total (uM) = [C (ug/mL) x 1,000] / 430.37 g/mol`; `C_u = C_total x fu`. Fractional occupancy assumes standard hyperbolic equilibrium `occ = C_u / (C_u + IC50)`. Both the **enantiospecific `(R)`-bicalutamide `fu = 0.004`** (primary PK estimate) and **FDA label racemic `fu = 0.04`** (upper-bound sensitivity check) are presented:

| Regimen (`(R)`-bic) | `C_total` (`ug/mL` / `uM`) | `fu` Basis | `Cmax,u` or `Css,u` | vs `100 nM` (`occ`) | vs `1 uM` (`occ`) | vs `10 uM` (`occ`) | vs `AR Ki 82 nM` (`occ`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **50 mg Single Dose** | `0.768` / `1.78 uM` | `0.004` (`R`) | **7.1 nM** (`0.0071 uM`) | `0.071x` (6.7%) | `0.0071x` (0.7%) | `0.0007x` (0.1%) | `0.09x` (8.0%) |
| **50 mg Single Dose** | `0.768` / `1.78 uM` | `0.04` (label) | **71.4 nM** (`0.0714 uM`) | `0.71x` (41.7%) | `0.071x` (6.7%) | `0.0071x` (0.7%) | `0.87x` (46.5%) |
| **10 mg QD** *(scaled, FPHL)* | `1.79` / `4.15 uM` | `0.004` (`R`) | **16.6 nM** (`0.0166 uM`) | `0.17x` (14.2%) | `0.017x` (1.6%) | `0.0017x` (0.2%) | `0.20x` (16.8%) |
| **25 mg QD** *(scaled, FPHL)* | `4.47` / `10.39 uM` | `0.004` (`R`) | **41.5 nM** (`0.0415 uM`) | `0.42x` (29.3%) | `0.042x` (4.0%) | `0.0042x` (0.4%) | `0.51x` (33.6%) |
| **50 mg QD `Css`** *(FDA)* | `8.939` / `20.77 uM` | **`0.004` (`R`)** | **83.1 nM** (`0.0831 uM`) | **`0.83x` (45.4%)** | **`0.083x` (7.7%)** | **`0.0083x` (0.8%)** | **`1.01x` (50.3%)** |
| **50 mg QD `Css`** *(FDA)* | `8.939` / `20.77 uM` | `0.04` (label) | **830.8 nM** (`0.831 uM`) | `8.31x` (89.3%) | `0.83x` (45.4%) | `0.083x` (7.7%) | `10.1x` (91.0%) |
| **150 mg QD `Css`** *(EU/UK)* | `22.0` / `51.12 uM` | **`0.004` (`R`)** | **204.5 nM** (`0.204 uM`) | **`2.04x` (67.2%)** | **`0.20x` (17.0%)** | **`0.020x` (2.0%)** | **`2.49x` (71.4%)** |
| **150 mg QD `Css`** *(EU/UK)* | `22.0` / `51.12 uM` | `0.04` (label) | **2,045 nM** (`2.045 uM`) | `20.4x` (95.3%) | `2.04x` (67.2%) | `0.20x` (17.0%) | `24.9x` (96.1%) |

*(Note: For `S`-bicalutamide single dose mid-peak `0.049 ug/mL` = `114 nM`, approx. `Cmax,u = 4.6 nM` at `fu=0.04`, negligible at steady state.)*

**Key Quantitative Interpretation:**
- **Zero therapeutic window over AR.** Even under the tighter enantiospecific `fu = 0.004`, achieving `C_u / IC50 >= 1` for a hypothetical `100 nM` `15-PGDH` hit requires `~50–150 mg QD`, which simultaneously delivers **50–71% AR occupancy** (`Ki 82 nM`; `35–57%` vs `IC50 157 nM`, `40–62%` vs rat `Ki 125 nM`). Under the `fu = 0.04` upper bound, AR occupancy is **91–96%**.
- **Unverified `15-PGDH` potency gap.** Bona fide `15-PGDH` tool inhibitors like `SW033291` act at `Ki ~0.1 nM` (`PMID:26068857`, ChEMBL `CHEMBL1293255` top hits `0.05–0.22 nM`). An unvalidated docking hit (`-9.872 kcal/mol`) would typically show `uM` potency if active at all; at `IC50 >= 1 uM`, `50 mg QD` covers only **7.7%** occupancy (`fu=0.004`).
- **Biologic pathway caveat:** *HPGD* (`15-PGDH`) is itself an **androgen-regulated gene** in prostatic tissue; blocking AR alters *HPGD* transcription indirectly, confounding any purported direct `15-PGDH` enzymatic repurposing hypothesis in vivo. Because 15-PGDH aging biology operates predominantly in peripheral tissues (skeletal muscle, bone marrow, colon, liver, kidney; `PMID:33303683`, `PMID:26068857`, `PMID:33135478`), low BBB penetration would not block peripheral access—**the barrier is systemic safety, not BBB**.

---

## 5. Safety Blockers & Aging-Population Contraindications

1. **Fatal/Severe Hepatotoxicity (DILI):** FDA §5.1 documents hospitalization and **fatal hepatic failure** (typically within the first 3–4 months); hepatitis or marked enzyme rises leading to discontinuation occurred in **~1%** of patients in controlled trials. LiverToxLikelihood Score **B** (`PMID:31643176`). Requires baseline and serial ALT monitoring for >=4 months and immediate cessation if `ALT >2x ULN` or jaundice. Slow `(R)`-`t1/2` (`5.8–10.4 d`) prolongs exposure during injury. In 2026 FPHL data (`n=187`, `PMID:42565959`), bicalutamide (`<=50 mg/d`) caused more lab abnormalities and required closer monitoring than spironolactone.
2. **Interstitial Lung Disease (ILD):** EU/UK SmPC flags ILD/interstitial pneumonia (**uncommon, >=1/1,000 to <1/100**) with **fatal outcomes reported** (see also `PMID:21537882`, `PMID:11550504`, `PMID:32528682`). Unacceptable risk for preventive/chronic aging therapy.
3. **Endocrine / Musculoskeletal Impact in Sarcopenia & Aging:** In older adults targeted for 15-PGDH inhibition (sarcopenia/frailty, `PMID:33303683`), systemic AR antagonism is fundamentally misaligned. While bicalutamide 150 mg monotherapy preserves BMD better than leuprolide via aromatized estradiol (`PMID:15126801`), it drives frequent gynecomastia/breast pain (FDA §5.3), hot flashes, and HPG-axis perturbation—whereas androgen blockade combined with LHRH suppression promotes **sarcopenic obesity/myosteatosis** (`PMID:42073599`) and reduced glucose tolerance (FDA §5.4).
4. **Regulatory & Sex Exclusion:** FDA **contraindicates bicalutamide in women and pregnancy** (embryo-fetal feminization at `0.7–2x` human exposure, FDA §4 & §8.1), excluding ~50% of any geroprotective cohort. FDA also declined approval of **150 mg monotherapy** due to unfavorable risk-benefit in localized Early Prostate Cancer subgroups.

---

## 6. ClinicalTrials.gov Landscape (`n = 239` Total Bicalutamide Trials)

No trials evaluate bicalutamide for **aging, longevity, sarcopenia, frailty, neurodegeneration, fibrosis, or 15-PGDH inhibition** (`totalCount = 0` for SBMA/Alzheimer/dementia/osteoarthritis/fibrosis).

| NCT ID | Status / Phase (`N`) | Indication / Relevance |
| :--- | :--- | :--- |
| `NCT00973050` | Completed / Ph1 (`60`) | Healthy fasting PK (`1 x 50 mg` tablet) |
| `NCT00960310`, `NCT00959335` | Completed / Ph1 (`36` each) | Relative bioavailability `50 mg` vs Casodex (prostate cancer/hirsutism) |
| `NCT01415791` | Completed / Ph1 (`8`) | Oral mucosal absorption (`ICI176,334-1`) |
| `NCT00233610` | Completed / Ph3 (`180`) | Tamoxifen prophylaxis for Casodex `150 mg`-induced gynecomastia |
| `NCT05647356` | Unknown / NA (`16`) | Androgen excess in **muscle energy metabolism** (PCOS women) |
| `NCT05979389` | Recruiting / Ph1 (`50`) | Young women with **NAFLD and PCOS** |
| `NCT04652765` / `NCT04374279` | Terminated (`6`) / Withdrawn (`0`) | COVID-19 host-directed/anti-inflammatory repurposing attempts |
| `NCT07783282` | Recruiting / Ph1 (`56`) | Clinical DDI study (AR inhibitors incl. bicalutamide on fezolinetant PK) |

---

## 7. Verdict & Recommendation

**Verdict: `PK_SAFETY_BLOCK`**

Do **not** advance bicalutamide (`BROAD_00694`) as an oral repurposing candidate for `15-PGDH` aging indications. Although chronic `50–150 mg QD` dosing hits `83–205 nM` unbound `(R)`-bicalutamide (potentially reaching a `100 nM` target under `fu = 0.004`, or `1 uM` under the conservative racemic `fu = 0.04` bound), **there is zero biochemical evidence of `15-PGDH` inhibition, zero selectivity margin over potent AR antagonism (`Ki 82 nM`), fatal idiosyncratic DILI/ILD liabilities, and complete contraindication in women**. If pursued purely as a chemical-biology scaffold, testing should be restricted to biochemical enzyme assay triage (`15-PGDH` vs `AR` counter-screen) to confirm whether the `-9.872 kcal/mol` pose is a docking false positive; any genuine hit would require de novo medicinal chemistry elimination of AR binding, hepatotoxicophore/anilide liabilities, and high plasma protein binding—making established `15-PGDH` chemotypes (`SW033291` series, `PMID:26068857`) vastly superior starting points.

**Key Verified References:** `PMID:15509184`, `PMID:8310708`, `PMID:23527766`, `PMID:2803943`, `PMID:8560673`, `PMID:8867996`, `PMID:9871534`, `PMID:18992739`, `PMID:15126801`, `PMID:21537882`, `PMID:11550504`, `PMID:32528682`, `PMID:31643176`, `PMID:43157026`, `PMID:42565959`, `PMID:42564029`, `PMID:42073599`, `PMID:33303683`, `PMID:26068857`, `PMID:33135478`; FDA `NDA020498` (Casodex, 2026-02-27); UK/NL SmPC; ChEMBL `CHEMBL409`/`CHEMBL63560`/`CHEMBL1293255`/`CHEMBL1871`; UniProt `P15428`.