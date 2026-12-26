<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03767 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Safety Audit: Ritanserin (`BROAD_03767`) for NLRP3

## 1. Executive Summary & Verdict

| Field | Value |
| :--- | :--- |
| **Candidate / Target** | Ritanserin (`BROAD_03767`, R-55667) vs. NLRP3 (`UniProt: Q96P20`) |
| **Chemical Identifiers** | PubChem `CID:5074` \| `CAS:87051-43-2` \| `CHEMBL267777` \| DrugBank `DB12693` |
| **Physicochemical Profile** | MW `477.58 g/mol` (PubChem `477.6`) \| `XLogP = 5.2` (`ALogP = 5.48`) \| `TPSA = 37.61 Å²` \| `HBD = 0`, `HBA = 5` \| `RotB = 5` \| Ro5 violations: `1` (lipophilicity) |
| **In Silico Docking / MD** | Consensus score `-9.346 kcal/mol` \| MD verdict: `STABLE_BINDER` |
| **Regulatory / Clinical Status** | **Never approved or marketed** (OpenFDA `/drug/label.json` & `/drug/drugsfda.json` = HTTP 404). Task metadata notes historical Phase 3 (MDD, discontinued); ChEMBL `CHEMBL267777` & PubChem `CID:5074` list `max_phase = 2` (`withdrawn_flag = False`). |
| **PK/Safety Verdict** | **`PK_SAFETY_BLOCK`** *(also fails unbound exposure thresholds consistent with `PK_LOW_EXPOSURE`)* |

**Core Conclusion:** Ritanserin fails translational PK/safety gating for chronic NLRP3 geroprotection on **two independent grounds**, with **cardiac repolarization toxicity constituting an absolute safety block**:
1. **Hard Safety Block (`PK_SAFETY_BLOCK`):** Multiple randomized, double-blind, placebo-controlled human trials demonstrate **clinically significant, dose-related QTc prolongation**—including **`+41 ± 11 ms` (SEM)** at 10 mg BID (`PMID:3142775`) and significant prolongation even at **2.5–5 mg/day** (`PMID:8956382`) and **10 mg/day** (`PMID:9359980`). This aligns with **3 independent active sub-micromolar human hERG (`KCNH2`) bioassays** (`70.8–213.1 nM`; `AID:588834`, `AID:2284432`, `AID:1671200`) and severe in vivo guinea pig cardiotoxicity (`Emax = +106.8 ms` QTc, fatal bradyarrhythmia at 10 mg/kg IV; `PMID:18262683`, `CHEMBL1154445`).
2. **Severe Free-Exposure Deficit:** At the typical 10 mg oral dose (`Cmax,total = 125.0 ng/mL = 261.7 nM`; `PMID:8473547`), modeled unbound plasma peak concentration (`fu = 0.002–0.010`, sensitivity range because human `fu` is unpublished) is **`Cmax,u = 0.52–2.62 nM`** single-dose and **`1.57–7.85 nM`** at steady-state QD (~3× accumulation; `PMID:8290859`). Achieving `≥100 nM–10 μM` free NLRP3 engagement would require **13×–1,274× higher exposure** than steady-state `Cmax,u` (at `fu = 0.01`), which is clinically unreachable due to hERG/QTc lethality. Furthermore, PubChem inflammasome primary screening (`AID:743279`, IL-1β AlphaLISA) returned **Inconclusive** (not confirmed active).

---

## 2. Verified Human Pharmacokinetic Parameter Table

> **Data Availability Note:** Because ritanserin was never approved by FDA or EMA, no FDA/EMA prescribing label or DailyMed monograph exists. Parameters below are extracted from peer-reviewed human PK papers, ChEMBL, and PubChem; unverified parameters (`%F`, `fu`, human `fm,CYP`, `Kp,uu`) are explicitly flagged rather than fabricated.

| PK Parameter | Observed / Derived Value | Regimen / Population | Source |
| :--- | :--- | :--- | :--- |
| **Typical Oral Dose** | `2.5–20 mg/day` (modal `10 mg QD` or `10 mg BID`; single-dose sleep `1–30 mg`) | MDD, dysthymia, sleep, alcohol/cocaine dependence, schizophrenia, HTN | `PMID:1904750`, `PMID:8956382`, `PMID:9359980`, `PMID:18801405`, `PMID:3142775` |
| **Absolute Oral Bioavailability (`%F`)** | **NR (not reported)**; *indirect cross-study est.* `~65%` (`Vdss / [Vd/F] = 98.7 / 153 L`; treat as rough lower-precision approximation only) | Healthy adults (IV `5 mg` `Vdss` vs. oral `10 mg` `CL/F, t1/2`) | `PMID:19603833` (`CHEMBL1158480`); `PMID:1910052` |
| **Food / Gastric pH Effect** | No dedicated fed/fasted RCT retrieved. Standard PK dosed **immediately after breakfast**. Cimetidine 800 mg QD ↓ `Cmax` (`125.0 → 105.0 ng/mL`, `p = 0.0039`); ranitidine showed trend; `AUC` & `t1/2` unchanged. Antacids/uremia ↓ `Cmax` 39%, ↓ `AUC` 47%, +2.5 h `Tmax`. | Healthy (`n = 9`) & hemodialysis (`n = 5`) | `PMID:8473547`, `PMID:1910052` |
| **`Tmax`** | `1.7 ± 0.06 h` (25 mg prelim, `n = 3`); `~1.9 h` (healthy 10 mg ref, `2.5 h` earlier than uremic `4.4 ± 2.2 h`) | Healthy adults vs. uremic (range `2–8 h`) | `PMID:3095082`, `PMID:1910052` |
| **`Cmax,total` (SD 10 mg)** | **`125.0 ± 13.8 ng/mL`** (`261.7 nM`, `0.262 μM`); ref healthy `~120.7 ng/mL` (`252.6 nM`); +alcohol 0.5 g/kg (1 h) **`143 ng/mL`** (`299.4 nM`); uremic **`73.6 ± 26.9 ng/mL`** (`154.1 nM`) | Single oral 10 mg tablet | `PMID:8473547`, `PMID:1910052`, `PMID:8590616` |
| **`Cmax,total` (Chronic SS)** | ~3× peak rise (`~375 ng/mL`, **`~785.2 nM`**) at `10 mg QD × 28 d`; trough cumulation factor `R = 6.9 ± 8.3` (CV `52–65%`) | Abstinent chronic alcoholics | `PMID:8290859`, `PMID:7565034` |
| **`AUC0-∞` (SD 10 mg)** | **`3,867 ± 1,413 ng·h/mL`** (`8,097 nM·h`) healthy ref; **`2,031 ± 636 ng·h/mL`** (`4,253 nM·h`) uremic | Single oral 10 mg tablet | `PMID:1910052` |
| **Apparent Oral Clearance (`CL/F`)** | **`2.59 L/h`** (`43.1 mL/min`; `0.62 mL/min/kg` at 70 kg) healthy; `4.92 L/h` uremic | Derived: `10,000 μg / AUC` | Calculated from `PMID:1910052` |
| **Volume of Distribution** | IV `Vdss = 1.41 L/kg` (`98.7 L` / 70 kg) at `5 mg IV`; implied oral `Vd/F ≈ 153 L` (`2.19 L/kg`) | Human (`Obach 2008` dataset curated in `Berellini 2009`) | `PMID:19603833` (`CHEMBL1158480`) |
| **Terminal Half-Life (`t1/2`)** | **`41 ± 14 h`** (healthy 10 mg); **`39 ± 23 h`** (hemodialysis); **`54 ± 11 h`** (healthy 25 mg); **outliers `279 h` & `433 h`** (chronic alcoholics, expanded `Vd` + ↓ `CL`) | Single- & repeat-dose oral | `PMID:1910052`, `PMID:3095082`, `PMID:7565034` |
| **Plasma Protein Binding (`fu`)** | **NR experimentally in indexed labels/abstracts**. Sensitivity bracket **`fu = 0.002–0.010`** (`99.0%–99.8%` bound; extreme bounds `0.001–0.020`) due to `XLogP = 5.2`, `ALogP = 5.48`. | Modeled assumption (flagged) | PubChem `CID:5074`; ChEMBL `CHEMBL267777` |
| **Metabolism & Excretion** | **Extensive hepatic metabolism**; negligible renal clearance (unchanged `t1/2` on hemodialysis). Specific human `fm,CYP/UGT` NR. In vitro **CYP2D6 inhibitor** (`3.09–17.84 μM`), weak CYP3A4 (`11.6–20.0 μM`) & CYP2C9 (`25.1–34.9 μM`); **OATP1B1 (`96.7%`) / OATP1B3 (`101.7%`) inhibition** at `10 μM`. | Human clinical + in vitro qHTS/transporter assays | `PMID:7565034`, `PMID:1910052`, `PMID:23571415` (`CHEMBL3039007`); `AID:1645840`, `AID:1671196`, `AID:2284394`, `AID:2284391`, `AID:2284096` |
| **BBB / CNS Penetration** | **High qualitative CNS penetration** (passive diffusion favored: `XLogP 5.2`, `TPSA 37.6 Å²`, `HBD 0`). Rat/GP brain 5-HT2 `ED50 = 0.02–0.1 mg/kg s.c.` (`>70%` occupancy at 48 h after `2.5 mg/kg`). Human CNS PD confirmed (2× slow-wave sleep; blocks IV mCPP at 50 min post-10 mg; 75–82% somnolence/fatigue). Human `Kp,uu` & PET curves **NR**. | Rodent ex vivo autoradiography + human sleep/challenge PD | `PMID:2481562`, `PMID:2860558`, `PMID:3091188`, `PMID:1904750`, `PMID:12107618`, `PMID:3095082` |

*Note on bioanalysis:* GC-MS assay using `(2H4)`-ritanserin achieves `0.1 ng/mL` LOD without isotope effect (`PMID:2505878`); HPLC clinical PK assays achieved `2 ng/mL` sensitivity (`PMID:1910052`). Dose proportionality was demonstrated between 10 mg and 20 mg single oral doses (`PMID:3095082`).

---

## 3. Unbound `Cmax` Arithmetic & Target-Engagement Ratio Analysis

Formula:
$$C_{\text{max,total}}\;(\text{nM}) = \frac{C_{\text{max,total}}\;(\text{ng/mL})}{477.58\;\text{g/mol}} \times 1000, \qquad C_{\text{max,u}} = C_{\text{max,total}} \times f_u$$

*(Exact sensitivity sweep across `fu = 0.002` [99.8% bound], `0.005` [99.5%], and `0.010` [99.0%]; outer bounds `0.001` and `0.020` noted in text. Primary anchor: `10 mg SD` = `125.0 ng/mL` = `261.7 nM`, `PMID:8473547`.)*

| Scenario (`Cmax,total`) | Assumed `fu` (PPB) | `Cmax,u` (nM / μM) | `Cmax,u / 100 nM` | `Cmax,u / 1 μM` | `Cmax,u / 10 μM` | `Cmax,u / 5-HT2A` (`Ki 0.45 nM`) | `hERG 70.8 nM / Cmax,u` *(Redfern ≥30×)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **10 mg SD** (`125.0 ng/mL` = `261.7 nM`) | `0.002` (99.8%) | `0.52 nM` (`0.00052 μM`) | `0.0052` | `0.00052` | `0.000052` | `1.16×` | `135.3×` |
| **10 mg SD** (`261.7 nM`) | `0.005` (99.5%) | `1.31 nM` (`0.00131 μM`) | `0.0131` | `0.00131` | `0.000131` | `2.91×` | `54.1×` |
| **10 mg SD** (`261.7 nM`) | `0.010` (99.0%) | `2.62 nM` (`0.00262 μM`) | `0.0262` | `0.00262` | `0.000262` | `5.82×` | **`27.1×` (borderline)** |
| **10 mg QD SS (~3×)** (`375 ng/mL` = `785.2 nM`) | `0.002` (99.8%) | `1.57 nM` (`0.00157 μM`) | `0.0157` | `0.00157` | `0.000157` | `3.49×` | `45.1×` |
| **10 mg QD SS (~3×)** (`785.2 nM`) | `0.005` (99.5%) | `3.93 nM` (`0.00393 μM`) | `0.0393` | `0.00393` | `0.000393` | `8.72×` | **`18.0×` (fail)** |
| **10 mg QD SS (~3×)** (`785.2 nM`) | `0.010` (99.0%) | `7.85 nM` (`0.00785 μM`) | `0.0785` | `0.00785` | `0.000785` | `17.45×` | **`9.0×` (fail)** |
| **10 mg BID SS (~6×)** (`750 ng/mL` = `1,570.4 nM`) | `0.005` (99.5%) | `7.85 nM` (`0.00785 μM`) | `0.0785` | `0.00785` | `0.000785` | `17.45×` | **`9.0×` (fail)** |
| **10 mg BID SS (~6×)** (`1,570.4 nM`) | `0.010` (99.0%) | `15.70 nM` (`0.01570 μM`) | `0.1570` | `0.01570` | `0.001570` | `34.90×` | **`4.5×` (severe fail)** |

*Extreme bound sanity check:* Even at `fu = 0.020` (98.0% bound), `10 mg SD` yields `Cmax,u = 5.23 nM` (`0.052×` of 100 nM) and `10 mg QD SS` yields `15.70 nM` (`0.157×` of 100 nM; hERG margin `4.5×`). At `fu = 0.001` (99.9% bound), `10 mg SD` yields `0.26 nM` (still `0.58×` of `5-HT2A Ki = 0.45 nM`, rising to `1.74×` at SS—matching clinical 5-HT2A occupancy and slow dissociation `t1/2 = 160 min`, `RT = 68 min`; `PMID:2860558`, `PMID:42108579`). **Note:** Relative to **total** `Cmax`, hERG `70.8 nM / Cmax,total` is **`0.27×` (SD 10 mg)**, **`0.09×` (SS 10 mg QD)**, and **`0.05×` (SS 10 mg BID)**—consistent with observed human QTc prolongation even accounting for high PPB (and tissue/myocardial partitioning driven by `XLogP = 5.2`).

**Interpretation for NLRP3 (`UniProt: Q96P20`):** Unless ritanserin binds NLRP3 with sub-nanomolar potency (`IC50 ≤ 1–8 nM`, which is unsupported by any literature and contradicted by `AID:743279` IL-1β inflammasome screen = **Inconclusive**), clinically dosed ritanserin achieves **<16% of `100 nM`, <1.6% of `1 μM`, and <0.16% of `10 μM`**.

---

## 4. Safety, Off-Target Polypharmacology & Red-Team Findings

| Liability Domain | Quantitative / Clinical Evidence | Translational Impact | Source |
| :--- | :--- | :--- | :--- |
| **Human QTc Prolongation** | **`+41 ± 11 ms` (SEM)** vs. placebo (`p < 0.05`, no QRS change) at `10 mg BID × 4 wk` (`n = 18`). **Dose-related QTc prolongation** at `2.5–5 mg/day × 12 wk` (`n = 423`). Significant QTc prolongation at `10 mg/day × 10 wk` (`n = 65`). | **Hard clinical block** (ICH E14 threshold = 5 ms mean / 10 ms upper CI). No dose window free of repolarization risk during chronic therapy. | `PMID:3142775`, `PMID:8956382`, `PMID:9359980` |
| **hERG (`KCNH2`) Blockade** | Active across 3 independent human assays: **`70.8 nM`** (qHTS U2OS), **`196.3 nM`** (Tox21 U2OS), **`213.1 nM`** (fluorescence). *Note nuance:* guinea pig papillary APD assay showed no ↑APD90 at 10 μM (`PMID:8637196`), whereas in vivo guinea pig IV produced **`Emax = +106.8 ms` QTc** (`EC50 = 0.19 μmol/kg` for +50 ms) & **bradyarrhythmia/death at 10 mg/kg IV**. | Consistent with severe **arrhythmic/TdP hazard** and possible metabolite/channel-state contribution (canine Purkinje `Na+/Ca2+` block at 10–40 mg/L, `PMID:1728042`). | `AID:588834` (`CHEMBL1794573`), `AID:2284432`, `AID:1671200`, `PMID:18262683` (`CHEMBL1154445`) |
| **Serotonin / CNS Polypharmacology** | 5-HT2A `Ki = 0.45 nM` (range `0.26–4.22 nM`), 5-HT2C `Ki = 0.71–1.9 nM` (up to `4.09 nM`), 5-HT2B inverse agonist (`89.4%` inhib. at 10 μM; cryo-EM `PMID:42313494`), H1 `Ki = 6.0–12.2 nM`, D2 `Ki = 3.0–184 nM` (`IC50 12 nM`), D3 `Ki = 35.5 nM`, α1 `Ki = 29–49.5 nM` (`ADRA1A 172.4 nM`), SERT `Ki = 567.7 nM`. | Potent **H1-driven somnolence/fatigue** (`75%` at 10 mg, `81.8%` at 20 mg vs. `25%` placebo, `PMID:3095082`); endocrine/sleep remodeling. *(5-HT2B antagonism/inverse agonism does not typically drive valvulopathy like agonism, though chronic off-target risk warrants caution.)* | `CHEMBL267777` (`CHEMBL5108009`, `CHEMBL5442175`, `CHEMBL5442219`, `CHEMBL1125181`), `PMID:2860558`, `PMID:35381208` |
| **Vascular / Kinase / Transporter Off-Targets** | `CaV1.2` block (`Kr = 3.61 μM`, `Ki = 1.58 μM`); `DGKα` inhibition (`IC50 = 9.0–15.1 μM`; also `c-RAF`, `PI4Kβ`, `eEF2K`, `TLK2`); **OATP1B1 (`96.7%`) / OATP1B3 (`101.7%`)** at `10 μM`; **CYP2D6** (`3.09–17.84 μM`). | DDI risk with statins/OATP substrates and CYP2D6 drugs (especially in polypharmacy elderly cohorts); oncology-only repurposing rationale (`PMID:29048560`, `PMID:30158316`). | `PMID:32132658`, `PMID:27974147`, `PMID:37465293` (`CHEMBL5360601`), `PMID:23571415` |
| **Extreme Accumulation Outliers** | Chronic alcoholics (`10 mg QD × 28 d`): `R = 6.9 ± 8.3`, **`t1/2 = 279–433 h`** (11.6–18 days!) in 2/10 patients. | High inter-individual exposure unpredictability in chronic/older/frail populations. | `PMID:7565034` |
| **FAERS** | 1 legacy report (non-specific: renal cyst, abdominal pain, dry mouth, headache, nausea, palpitations, rash, pain); unmarketed so under-reported. | Confirms absence of widespread post-marketing safety surveillance. | OpenFDA FAERS API |

---

## 5. ClinicalTrials.gov & Aging/Inflammation Landscape

- **ClinicalTrials.gov v2 API (`ritanserin`, `R 55667`, `R-55667`, `R55667`):** Only **1 registered study**:
  - **`NCT00000187`** — *Ritanserin in Treatment of Cocaine Dependence - 1* | **Phase 2** | `COMPLETED` (1992–1994) | `n = 80` adult males (28–47 yr); published negative efficacy outcome (`PMID:11137283`, 10 mg/day × 4 wk).
- **Aging / Longevity / NLRP3 / Inflammasome Trials:** **0 registered trials.**
- **Historical (Pre-Registry) Clinical Trials:** Evaluated orally in sleep/dysthymia (`PMID:3146774`, `PMID:1904750`), alcohol dependence (`PMID:8956382`, `n = 423`, negative + dose-related QTc), cocaine dependence (`PMID:9359980`, `n = 65`, negative + QTc), schizophrenia (`PMID:18801405`, `n = 40`, 12 mg/day adjunctive), acute mania (`PMID:12816549`, `n = 45`), migraine/headache (`PMID:2119355`), and essential hypertension (`PMID:3142775`, `+41 ms` QTc). Preclinical Parkinson's motor benefit (`PMID:20361986`) and oncology DGKα/c-RAF studies (`PMID:29048560`, `PMID:30158316`, `PMID:34999054`, `PMID:37392305`) do not support repurposing the parent molecule for chronic anti-aging NLRP3 inhibition (see `PMID:29487083`).

---

## 6. Key References

1. Stott DJ et al. *Eur J Clin Pharmacol* 1988;35:123–129. `PMID:3142775` (`DOI:10.1007/bf00609240`)
2. Johnson BA et al. *Psychopharmacology (Berl)* 1996;128:206–215. `PMID:8956382` (`DOI:10.1007/s002130050126`)
3. Johnson BA et al. *Biol Psychiatry* 1997;42:932–940. `PMID:9359980` (`DOI:10.1016/s0006-3223(96)00490-8`)
4. Trenk D et al. *J Clin Pharmacol* 1993;33:330–334. `PMID:8473547` (`DOI:10.1002/j.1552-4604.1993.tb04665.x`)
5. Zazgornik J et al. *J Clin Pharmacol* 1991;31:657–661. `PMID:1910052` (`DOI:10.1002/j.1552-4604.1991.tb03752.x`)
6. Estévez F et al. *Medicina (B Aires)* 1995;55:39–44. `PMID:7565034`
7. Estevez F et al. *Alcohol* 1995;12:541–545. `PMID:8590616` (`DOI:10.1016/0741-8329(95)00041-0`)
8. Monti JM et al. *Sleep* 1993;16:647–654. `PMID:8290859` (`DOI:10.1093/sleep/16.7.647`)
9. Barone JA et al. *Drug Intell Clin Pharm* 1986;20:770–775. `PMID:3095082` (`DOI:10.1177/106002808602001006`)
10. Coi A et al. *Eur J Med Chem* 2008;43:2479–2488. `PMID:18262683` (`CHEMBL1154445`)
11. Berellini G et al. *J Med Chem* 2009;52:4488–4495. `PMID:19603833` (`CHEMBL1158480`)
12. De Bruyn T et al. *Mol Pharmacol* 2013;83:1257–1267. `PMID:23571415` (`CHEMBL3039007`)
13. Leysen JE et al. *Mol Pharmacol* 1985;27:600–611. `PMID:2860558`
14. Schotte A et al. *Brain Res* 1989;500:295–301. `PMID:2481562`
15. Fusi F et al. *Acta Pharmacol Sin* 2020;41:1158–1166. `PMID:32132658`
16. Boroda S et al. *Biochem Pharmacol* 2017;123:29–39. `PMID:27974147`; Granade ME et al. 2022 `PMID:34999054`; Chupak L et al. 2023 `PMID:37465293` (`CHEMBL5360601`)
17. Campbell ST et al. *Mol Pharmacol* 2018;94:1246–1255. `PMID:30158316`; Olmez I et al. 2018 `PMID:29048560`
18. Cornish JW et al. *Drug Alcohol Depend* 2001;61:183–189. `PMID:11137283` (`NCT00000187`)
19. Kordylewski SK et al. *J Chem Inf Model* 2026;66:6141–6158. `PMID:42108579`; Yang G et al. *FASEB J* 2026;40:e71994. `PMID:42313494`
20. Atkin T et al. *Pharmacol Rev* 2018;70:197–245. `PMID:29487083`; Casey AB et al. *Biochem Pharmacol* 2022;200:115028. `PMID:35381208`