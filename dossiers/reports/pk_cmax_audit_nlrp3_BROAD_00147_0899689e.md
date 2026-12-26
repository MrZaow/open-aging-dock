<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00147 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK / Free-Cmax Audit: Abemaciclib (`BROAD_00147`) vs. NLRP3

**Candidate:** `nlrp3_BROAD_00147` | **Target:** NLRP3 (`UniProt: Q96P20`, `NLRP3_HUMAN`, 1,036 aa; `CHEMBL1741208`) | **Consensus Docking:** `-9.517 kcal/mol` (`md_verdict: null`) | **Verdict:** **`PK_SAFETY_BLOCK`**

---

## 1. Executive Summary

Abemaciclib (`LY2835219`; Verzenio® / Verzenios®; `CHEMBL3301610`; CAS `1231929-97-7`; MW `506.61 g/mol`, `C27H32F2N8`) is an FDA/EMA-approved, orally bioavailable (`%F = 45%`), BBB-penetrant **CDK4/6 inhibitor** for HR+/HER2- breast cancer (`NDA208716`, openFDA label effective `2026-09-18`). At approved clinical oncology doses (`150 mg BID` combination; `200 mg BID` monotherapy MTD), high plasma protein binding (`96.3%`, `fu = 0.037`) constrains steady-state **parent unbound peak plasma concentration (`Cmax,u`) to `18.19–21.76 nM`** (`0.0182–0.0218 uM`), or an illustrative **`~55.4–66.3 nM`** when summed across equipotent circulating CYP3A4 metabolites `M2`, `M18`, and `M20`.

Abemaciclib fails as a chronic NLRP3 geroprotective repurposing candidate on **two reinforcing axes**, with **safety as the hard translational block**:
1. **Zero Therapeutic Window (Decisive `PK_SAFETY_BLOCK`):** Clinical `Cmax,u` already sits **7.6–36.3× above** primary on-target `CDK4/6` potencies (`Ki = 0.6–2.4 nM`) and off-target kinases (`CLK1 Kd = 0.851 nM`; `CAMK2D IC50 = 2.6 nM`). Approved dosing causes grade-limiting diarrhea (`81–90%` all-grade), neutropenia (`19–32%` Grade ≥3; fatal sepsis), ILD/pneumonitis (`3.0–3.2%`, fatal cases), VTE (`2–5%`, fatal cases), hepatotoxicity (Grade ≥3 ALT `2–6%`), and embryo-fetal toxicity. Dose escalation above `200 mg BID` is blocked by MTD (`PMID:27217383`).
2. **Sub-Threshold Unbound Exposure vs. Typical NLRP3 Benchmarks:** Even at the toxic oncology MTD, parent `Cmax,u` covers only **`0.22×`**, **`0.022×`**, and **`0.0022×`** of hypothetical `100 nM`, `1 uM`, and `10 uM` NLRP3 `IC50` values, with **zero ChEMBL NLRP3 bioactivity** across 2,638 entries.
3. **Mechanistic Anti-Geroprotection Paradox:** Abemaciclib explicitly induces **therapy-induced senescence** (`NDA208716` §12.1; `PMID:37695642`), and structurally related CDK4/6i **ribociclib activates NLRP3/IL-1β** (`PMID:39162654`).

---

## 2. Compound Identity & Regulatory Context

| Property | Value | Source |
| :--- | :--- | :--- |
| Name / Code / Brand | Abemaciclib / `LY2835219` / `BROAD_00147` / Verzenio® (US), Verzenios® (EU) | openFDA `NDA208716`; `PMID:27217383` |
| ChEMBL ID / CAS / Phase | `CHEMBL3301610` / `1231929-97-7` / Phase 4 (Launched) | ChEMBL API; literature |
| Formula / MW (freebase) | `C27H32F2N8` / `506.61 g/mol` (verified exact sum) | ChEMBL API |
| InChIKey | `UZWDCWONPYILKI-UHFFFAOYSA-N` | ChEMBL API |
| Canonical SMILES | `CCN1CCN(Cc2ccc(Nc3ncc(F)c(-c4cc(F)c5nc(C)n(C(C)C)c5c4)n3)nc2)CC1` | Matches Task JSON verbatim |
| Physicochemical (Calc.) | `ALogP 4.94`; `PSA 75.00 Å²`; `HBA 8`; `HBD 1`; `Ro5 violations: 1` | ChEMBL API |
| FDA Label Reference | `NDA208716`, `set_id: be4bc0de-0fdc-4d46-8d25-be43c79e6a06`, `effective_time: 20260918` | openFDA API |
| Approved Oral Dosing | `150 mg BID` (+ ET: AI, fulvestrant, tamoxifen, imlunestrant); `200 mg BID` (mono); reductions to `100` & `50 mg BID` | openFDA `NDA208716` §2.2–2.3 |
| Tablets Available | `50 mg`, `100 mg`, `150 mg` (+ `200 mg` regimen) oral film-coated tablets | openFDA `NDA208716` §3 |

*Note: PubChem REST returned HTTP 429; molecular identity was independently confirmed via ChEMBL (`CHEMBL3301610`) and exact atomic-mass summation (`506.61 g/mol`).*

---

## 3. Clinical Pharmacokinetics Parameter Table

| Parameter | Value | Condition / Assay Context | Source |
| :--- | :--- | :--- | :--- |
| Absolute Oral Bioavailability (`%F`) | **`45%`** (`19%` CV) | Single `200 mg` oral dose | openFDA `NDA208716` §12.3 |
| `Tmax` | `8.0 h` (range `4.1–24.0 h`) | Oral clinical studies (slow absorption) | openFDA `NDA208716` §12.3 |
| Food Effect (High-Fat Meal) | `AUC +9%`, `Cmax +26%` | Active species; 800–1000 kcal meal → give w/ or w/o food | openFDA `NDA208716` §12.3 |
| Dose Proportionality | Approx. proportional (`50–200 mg BID`) | Single & repeated Q12H dosing | openFDA `NDA208716` §12.3 |
| Steady State / Accumulation | **5 days**; `RAC,Cmax = 2.3` (`50%` CV), `RAC,AUC = 3.2` (`59%` CV) | Repeated Q12H dosing | openFDA `NDA208716` §12.3 |
| `Cmax,ss` — `150 mg BID` (parent) | **`249 ng/mL`** (`491.5 nM`, `0.492 uM`) | Steady-state cancer patients | `PMID:27217383` |
| `Cmax,ss` — `200 mg BID` (parent) | **`298 ng/mL`** (`588.2 nM`, `0.588 uM`) | Steady-state cancer patients (MTD) | `PMID:27217383` |
| `AUC0–24,ss` — `150 mg / 200 mg BID` | **`4,280 / 5,520 ng·h/mL`** | `Cav,ss = 352.0 / 454.0 nM`; `Cav,u,ss = 13.02 / 16.80 nM` | `PMID:27217383` + calc. |
| Plasma Protein Binding (`fu`) | Parent: **`96.3% ± 1.1%` (`fu = 0.037`)**; `M2`: `93.4%` (`0.066`); `M18`: `96.8%` (`0.032`); `M20`: `97.8%` (`0.022`) | Clinical study; conc.-independent `152–5,066 ng/mL` (albumin & AAG) | openFDA `NDA208716` §12.3 |
| Volume of Distribution (`Vd`) | `690.3 L` (`49%` CV) | Geometric mean systemic `Vd` (high tissue partitioning) | openFDA `NDA208716` §12.3 |
| Clearance (`CL`) | `26.0 L/h` (`51%` CV) | Geometric mean hepatic clearance | openFDA `NDA208716` §12.3 |
| Elimination Half-Life (`t1/2`) | **`18.3 h`** (`72%` CV; FDA) / `24.8 h` (EU SmPC) | Patients; `55 h` vs. `24 h` in severe hepatic impairment | openFDA `NDA208716`; EMA SmPC |
| Primary Metabolism | **CYP3A4** (major) → `M2` (`25%`), `M18` (`13%`), `M20` (`26%`), `M1` | Equipotent active metabolites (`%` of total circulating plasma analytes AUC) | openFDA `NDA208716` §12.3 |
| Excretion (`[14C]` Mass Balance) | **`~81%` feces** (mostly metabolites); **`~3%` urine** | Single `150 mg` radiolabeled oral dose (`NCT01913314`) | openFDA `NDA208716` §12.3 |
| Transporters | Substrate: `P-gp`, `BCRP`. Inhibitor: `OCT2`, `MATE1`, `MATE2-K`, `P-gp`, `BCRP` | Not `OATP1B1/1B3`, `OCT1`, `OAT1/3` inhibitor; metformin `AUC +37%` | openFDA `NDA208716` §12.3 |
| Hepatic / Renal / Covariates | Mild/mod hepatic `1.1–1.2×`; severe (Child-Pugh C) **`2.4×`**; mild/mod renal no effect; age/sex/BW minimal | PopPK (`n=224`, `4,012` samples); `4β-OHC` & age correlate w/ C/D (`PMID:43207541`) | openFDA; `PMID:28540640`; `PMID:43207541` |
| CYP3A4 DDI Liability | Ketoconazole `≤16×` parent AUC (label; `7.15×` active PBPK); clarithromycin `3.4×` parent / `2.5×` active; rifampin `−95%` parent / `−77%` active | Avoid ketoconazole, strong/mod inducers; halve dose w/ other strong CYP3A inhibitors | openFDA §7.1; `PMID:32080863` |

---

## 4. BBB Penetration, CSF & Brain Tissue Distribution

Abemaciclib is uniquely brain-penetrant among first-generation CDK4/6 inhibitors, though still actively effluxed by `P-gp`/`BCRP`:
- **Preclinical `Kp,uu` (`PMID:26149830`, Raub et al., 2015):** Despite `P-gp` and `BCRP` efflux (`Kp,uu` increased `2.8×` in `P-gp`-deficient mice), abemaciclib achieved `~10×` higher brain `Kp,uu` than palbociclib after IV dosing. Oral `30 mg/kg` brain `AUC0–24 Kp,uu` was `0.03` (mouse) and `0.11` (rat), with orthotopic U87MG glioma survival benefit.
- **Human CSF (FDA Label):** *"In patients with advanced cancer, including breast cancer, concentrations of abemaciclib and its active metabolites M2 and M20 in cerebrospinal fluid are comparable to unbound plasma concentrations"* (`NDA208716` §12.3).
- **Human Brain Metastases (`NCT02308020`, `PMID:32694159`, Tolaney et al., 2020):** In Cohort D surgical resection (`n=9`), unbound brain-metastasis total active analyte concentrations were **`96×` (CDK4)** and **`19×` (CDK6)** above *in vitro* `IC50` (iCBR `24%`, iORR `5.2%` in `HR+/HER2-`).
- **Human Intratumoral Microdialysis (`NCT05413304`, protocol `PMID:37682953`; 2026 non-peer-reviewed preprint `DOI:10.64898/2026.12.12.773561`, `n=4`, age 22–35):** Brain tissue total `286.0–3,387.8 nM`, **unbound `10.6–38.3 nM`** (`Kp,uu = 1.17–4.96`), dialysate `AUC = 347.29–866.0 h·nM` (`Kp,uu = 0.25–1.61`).
- **Translational Implication:** Good CNS entry **amplifies** CNS exposure relative to palbociclib, meaning both desired CNS target engagement (if potent) *and* potential CNS off-target liability (e.g., `CLK1`, `CAMK2D`, or neuroinflammatory effects) track unbound plasma exposure (`~10–38 nM`).

---

## 5. Free-Concentration Arithmetic & Target-Engagement Matrix

Using exact molecular weight `MW = 506.61 g/mol` and FDA-label parent unbound fraction **`fu = 1 − 0.963 = 0.037`**:
- Conversion: `Cmax,total (nM) = [Cmax,total (ng/mL) / 506.61] × 1,000`
- Free concentration: `Cmax,u (nM) = Cmax,total (nM) × 0.037`
- **Worked Examples:**
  - `150 mg BID`: `(249 / 506.61) × 1,000 = 491.50 nM`; `491.50 × 0.037 = 18.19 nM` (`0.0182 uM`)
  - `200 mg BID`: `(298 / 506.61) × 1,000 = 588.22 nM`; `588.22 × 0.037 = 21.76 nM` (`0.0218 uM`)

| Dosing Regimen (Steady State) | `Cmax,total` (`ng/mL`) | `Cmax,total` (`nM` / `uM`) | `Cmax,u` (`nM` / `uM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 uM` | `Cmax,u / 10 uM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `50 mg BID` (min dose red., scaled*) | `83.0` | `163.8` / `0.164` | **`6.06`** / `0.0061` | `0.061×` | `0.0061×` | `0.00061×` |
| `100 mg BID` (dose red., scaled*) | `166.0` | `327.7` / `0.328` | **`12.12`** / `0.0121` | `0.121×` | `0.0121×` | `0.00121×` |
| `150 mg BID` (combo, `PMID:27217383`) | `249.0` | `491.5` / `0.492` | **`18.19`** / `0.0182` | **`0.182×`** | **`0.0182×`** | **`0.00182×`** |
| `150 mg BID` + high-fat (`+26% Cmax`) | `313.7` | `619.3` / `0.619` | **`22.91`** / `0.0229` | `0.229×` | `0.0229×` | `0.00229×` |
| `200 mg BID` (mono MTD, `PMID:27217383`) | `298.0` | `588.2` / `0.588` | **`21.76`** / `0.0218` | **`0.218×`** | **`0.0218×`** | **`0.00218×`** |
| `200 mg BID` + high-fat (`+26% Cmax`) | `375.5` | `741.2` / `0.741` | **`27.42`** / `0.0274` | `0.274×` | `0.0274×` | `0.00274×` |
| `150 mg BID` est. active sum† (`M2+M18+M20`) | — | — | **`~55.4`** / `~0.0554` | `~0.554×` | `~0.0554×` | `~0.00554×` |
| `200 mg BID` est. active sum† (`M2+M18+M20`) | — | — | **`~66.3`** / `~0.0663` | `~0.663×` | `~0.0663×` | `~0.00663×` |

*\*Linear dose scaling from `150 mg BID` (`249 ng/mL`). †Illustrative AUC-weighted estimate assuming parent = `36%` of total circulating analytes (after `M2 25%`, `M18 13%`, `M20 26%` per FDA label), identical `Cmax/AUC` ratios, and approximate formula-derived MWs (`M2 ~478.6`, `M18 ~494.6`, `M20 ~522.6 g/mol`); metabolites are proven equipotent for CDK4/6, **not** proven active on NLRP3.*

### Comparison Against Verified ChEMBL Potencies (`CHEMBL3301610`, 2,638 Activities)

| Target (ChEMBL ID) | Potency (`nM`, `pChEMBL`) | `150 mg` `Cmax,u` Ratio | `200 mg` `Cmax,u` Ratio | Assay / Doc Source |
| :--- | :---: | :---: | :---: | :--- |
| **NLRP3** (`CHEMBL1741208` / `3779755`) | **No data (0 hits)** | N/A | N/A | ChEMBL API; 0 EuropePMC `TITLE_ABS` hits |
| **CDK4/cyclin D1** (`CHEMBL1907601`) | `Ki = 0.6` (`9.22`); `IC50 = 2.0` (`8.70`) | **`30.3×` (`Ki`) / `9.1×` (`IC50`)** | **`36.3×` / `10.9×`** | `CHEMBL3603804`; `CHEMBL5678811` |
| **CDK6/cyclin D1** (`CHEMBL2111455`) | `Ki = 2.4` (`8.62`); `IC50 = 0.43–2.4` | **`7.6×` (`Ki`)** | **`9.1×` (`Ki`)** | `CHEMBL5678811`; `CHEMBL5715958` |
| **CLK1** (`CHEMBL4224`) | `Kd = 0.851` (`9.07`) | **`21.4×`** | **`25.6×`** | TR-FRET (`CHEMBL5247649`) |
| **CAMK2D** (`CHEMBL2801`) | `IC50 = 2.6` (`8.59`) | `7.0×` | **`8.4×`** | `[33P]ATP` (`CHEMBL5715958`) |

*Key insight:* Even at the lowest approved dose (`50 mg BID`, `Cmax,u ≈ 6.1 nM`), on-target CDK4 engagement remains **3–10× above `Ki/IC50`**, leaving zero room to achieve `≥100 nM` NLRP3 engagement without severe CDK4/6 toxicity.

---

## 6. Clinical Safety Profile & Translational NLRP3 Paradox

From openFDA `NDA208716` §5 Warnings & Precautions (`N = 3,899` across `monarchE`, `MONARCH 1–3`, `EMBER-3`):
- **Diarrhea:** `81–90%` all-grade, `8–20%` Grade 3 (onset 6–8 d; `19–26%` dose interruption, `13–23%` reduction).
- **Neutropenia:** `37–51%` all-grade, `19–32%` Grade ≥3 lab decrease; `<1%` febrile; **2 fatal neutropenic sepsis deaths** (`MONARCH 2`). Requires CBC q2wk × 2 mo.
- **ILD / Pneumonitis:** `3.0%` (`monarchE`, `0.1%` fatal) and `3.2%` (metastatic pool, `0.5%` fatal).
- **Hepatotoxicity:** Grade ≥3 ALT `2–6%`, AST `2–3%` (plus fatal DILI case report, `PMID:42833841`). Requires LFT q2wk × 2 mo.
- **Venous Thromboembolism (VTE):** `2–5%`, with VTE-attributed deaths in clinical trials.
- **Other Liabilities:** Teratogenicity (contraception ≥3 wk post-dose); reversible creatinine rise (`+0.2–0.3 mg/dL`) via `OCT2/MATE1/2-K` inhibition; TDM analysis confirms higher trough C/D ratios strongly predict dose reduction (`ROC AUC = 0.88`, `PMID:43207541`).
- **Geroprotection / NLRP3 Contradictions:** (1) `NDA208716` §12.1 and `PMID:37695642` (Phase II DDLS, `200 mg BID`) prove abemaciclib drives **therapy-induced, `ANGPTL4`-regulated inflammation-provoking senescence**. (2) `PMID:39162654` (Weiss et al., *J Med Chem* 2024;67:14974–14985) shows CDK4/6i **ribociclib activates NLRP3** to release IL-1β with TLR4 agonism (abemaciclib itself was not verified in the retrieved abstract). (3) A single 2026 case report describes cerebral amyloid angiopathy-related inflammation temporally linked to abemaciclib (`PMID:42569752`; non-causal).

---

## 7. ClinicalTrials.gov Landscape (303 Total Trials)

Systematic query of ClinicalTrials.gov v2 API (`query.intr=abemaciclib`, `303` total studies) found **0 trials** in Alzheimer's disease, Parkinson's disease, fibrosis, inflammation, arthritis, autoimmune disease, lupus, or non-oncology aging/longevity:
- **Aging/Geriatric Oncology (3 hits under `senescence` synonym — all breast cancer):** `NCT06044623` (Ph3, Recruiting; geriatric assessment dose optimization), `NCT07826052` (Ph2, Not yet recruiting; elderly node+ chemo exemption), `NCT05548127` (Ph1/2, Active not recruiting; TACTIVE-U). Also `NCT04305834` (Ph2, Recruiting; older ER+ MBC) and `NCT07005557` (Ph3, ≥65 chemo-free).
- **CNS / BBB / Neuro-PK:** `NCT02308020` (Ph2, Completed; brain mets, `PMID:32694159`), `NCT05413304` (Ph1, Active not recruiting; DMG microdialysis, `PMID:37682953`), `NCT06413706` (Ph2, Active not recruiting; HGG + TMZ), `NCT02523014` (Ph2, Recruiting; meningioma), `NCT04074785` (Early Ph1, Terminated; recurrent GBM).
- **Healthy Volunteer PK / DDI / Mass Balance:** `NCT01913314` (`[14C]` mass balance, Completed), `NCT02482935` (food effect, Completed), `NCT02884089` (metformin/iohexol, Completed), `NCT02387814` (hepatic impairment, Completed), `NCT05691400` (`CYP3A4*22`, Withdrawn).
- **Other Oncology Sample Trials:** `NCT04040205` (Ph2, sarcoma), `NCT05774899` (Ph1/2, NOTCH ACC), `NCT03130439` (Ph2, TNBC, Terminated).

---

## 8. Final Verdict: **`PK_SAFETY_BLOCK`**

Despite good oral bioavailability (`45%`), long half-life (`18.3–24.8 h`), and superior CNS penetration (`Kp,uu` ~10× palbociclib), **abemaciclib is strictly disqualified as a chronic NLRP3 geroprotector (`PK_SAFETY_BLOCK`)**. Free steady-state exposure (`Cmax,u = 18.19–21.76 nM` parent; `~55–66 nM` est. active sum) is sub-threshold against `100 nM–10 uM` NLRP3 potency benchmarks (`0.18–0.22×` at `100 nM`; `0.018–0.022×` at `1 uM`) yet **already 7.6–36.3× above CDK4/6 `Ki/IC50`**, driving life-threatening oncology toxicities (diarrhea, neutropenia/sepsis, ILD, VTE, hepatotoxicity) and pro-inflammatory senescence. Do not advance `BROAD_00147` for NLRP3 aging indications; only de novo NLRP3-selective chemical scaffolds devoid of CDK4/6, CLK1, and CAMK2D hinge-binding pharmacophores warrant pursuit.

**Verified Citations:** `NDA208716` (`openFDA` 2026-09-18); `CHEMBL3301610`; `UniProt:Q96P20`; `PMID:27217383`; `PMID:28540640`; `PMID:32080863`; `PMID:26149830`; `PMID:32694159`; `PMID:37682953`; `DOI:10.64898/2026.12.12.773561` (preprint); `PMID:33369721`; `PMID:36493792`; `PMID:37695642`; `PMID:39162654`; `PMID:43207541`; `PMID:42833841`; `PMID:42569752`.