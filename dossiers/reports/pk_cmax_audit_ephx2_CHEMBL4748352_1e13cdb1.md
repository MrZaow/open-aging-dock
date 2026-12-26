<!-- task_key=pk_cmax_audit:ephx2_CHEMBL4748352 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Free-Exposure Audit: LXE-408 (`CHEMBL4748352`) vs. Human EPHX2 (sEH)

**Task:** `pk_cmax_audit:ephx2_CHEMBL4748352` | **Verdict:** **`PK_LOW_EXPOSURE`**
**Target:** Soluble epoxide hydrolase (`EPHX2` / sEH; `UniProt:P34913`, `HYES_HUMAN`, 555 aa, `CHEMBL2409`)
**Docking Context:** `consensus_kcal = -11.637 kcal/mol`, `md_verdict = STABLE_BINDER`
**Known Primary Mechanism:** Noncompetitive kinetoplastid 20S proteasome β4/β5 inhibitor (`PDB:6TCZ`, `PDB:6TD5`; `L. donovani` proteasome `IC50 = 40 nM`, intramacrophage `EC50 = 40 nM` [`CHEMBL367`]; `PMID:32667203`).

---

## 1. Executive Summary & Regulatory Status

LXE-408 (`LXE408`; `PubChem CID 118162630`; `CAS 1799330-15-6`; `UNII:OIK6I0DA01`; `InChIKey:GNVVPYCWVLCWKV-UHFFFAOYSA-N`; `C23H18FN7O2`; `MW = 443.44 g/mol`, exact mass `443.1506`; `TPSA = 111.10 Å²`, `XLogP = 3.2`, `ALogP = 4.16`, `HBD = 1`, `HBA = 8`, `RotB = 4`, 0 Lipinski violations; patents `WO-2015095477-A1`, `WO-2020075046-A1`, `US-10085989-B2`, `US-10596175-B2`) is an **investigational Phase 2 oral drug** co-developed by Novartis and DNDi for visceral leishmaniasis (VL), cutaneous leishmaniasis (CL), and chronic Chagas disease.

- **FDA / EMA Prescribing Labels:** None. LXE-408 is **not approved** in any jurisdiction (`OpenFDA` exact match = 0; `DailyMed` = 0; `EU CTIS` = 0).
- **Public Disclosure of Human PK (Critical Data Gap):** Although Phase 1 FIH SAD/MAD (`NCT07809919`, n=88, completed Sep 2021; CSR completed Aug 2022) and two Phase 2 VL trials (`NCT05593666`, India, completed Apr 2025; `NCT05957978`, Ethiopia, completed Jun 2025) are completed, **no human PK numerical values (`%F`, `Cmax`, `AUC`, `t1/2`, `fu,human`, food-effect ratios) are publicly disclosed as of Dec 2026**. All five ClinicalTrials.gov records list `hasResults: false`, the DNDi Phase 2 CL protocol synopsis (`DNDi-LXE408-03-CL / CLXE408C12201R`, v1.0, 28 Jan 2025) redacts nonclinical and FIH PK/dose-justification sections as `CCI`, and the radiolabeled human `[14C]-ADME` study (`ISRCTN18283468`, DOI `10.1186/isrctn18283468`, Jan 2026) has no published readout.
- **EPHX2 Experimental Evidence:** **Zero** experimental potency records link LXE-408 to human `EPHX2` (`CHEMBL2409`: 0 activities) or in EuropePMC (`0` hits). By comparison, clinical-stage human sEH inhibitors show sub-nanomolar to low-nanomolar potency (`GSK2256294` [`CHEMBL3818875`, Phase 2]: `IC50 = 0.027–1.585 nM`; `EC5026` [`CHEMBL4752759`]: `Ki < 0.05 nM`; `t-AUCB` [`CHEMBL242459`]: `IC50 = 0.5–2.0 nM`; `AR9281` [`CHEMBL436774`, Phase 2]: `IC50 = 7.0–57.0 nM`).
- **Verdict Rationale (`PK_LOW_EXPOSURE`):** Cross-species linear scaling from Nagle et al. 2020 (`PMID:32667203`, Table 2) at the clinical `300 mg PO QD` dose projects `Cmax,total ≈ 3.43–4.29 µM` and **`Cmax,u ≈ 192–240 nM`** (using mouse `fu = 0.056`; sensitivity across `fu = 0.02–0.10`: `86–429 nM`). This falls **4–5× below a 1 µM target** (`0.24×`) and **42× below a 10 µM target** (`0.024×`), while brain penetration is severely restricted (`BPR = 0.03` in mice). No human safety block exists (`PK_SAFETY_BLOCK` excluded), and predicted `t1/2` (`~10–24 h`) is sustained rather than spike-only (`PK_PULSE_ONLY` excluded).

---

## 2. Dosing Regimen, Formulation, Food Effect & ADME

| Parameter | Value / Status | Evidence Tier & Source |
| :--- | :--- | :--- |
| **Phase 1 HV Dose Ceiling** | Up to **600 mg SD** and **600 mg MD QD** (safe & tolerated) | Clinical protocol (`DNDi-LXE408-01-VL`; `NCT07809919`) |
| **Phase 2 Clinical Dose (VL)** | **300 mg PO QD** (7d or 14d; film-coated tablet) | Clinical (`NCT05593666`, `NCT05957978`) |
| **Early PK-PD Human Prediction** | `85–190 mg/day` (bumped to 300 mg for 2–3× margin) | Modeling (`PMID:32667203`; `DNDi-LXE408-02-VL`) |
| **Phase 2 CL / Chagas Regimens** | CL: BID 14d/28d; Chagas: QD/14d/28d (exact mg undisclosed) | Recruiting (`NCT06997159`, `NCT06632600`) |
| **Solid Form & Solubility** | **Fumarate cocrystal** (`mp 224 °C` vs free base `139 °C`); pH 6.8 `17 µM`, FaSSIF (16 min) `73 µM` | Preclinical (`PMID:32667203`; `CHEMBL4665701`) |
| **Food Effect / Gastric pH** | Quantitative fed/fasted ratio **CCI** (`NCT07809919` Cohort 3a/b). Dosed *"preferably before the first meal"*; **PPIs prohibited** | Protocol (`DNDi-LXE408-01/-02-VL`, `DNDi-LXE408-03-CL`) |
| **Human `%F`** | **Not publicly disclosed** (preclinical range **27–67%**) | `PMID:32667203` Table 2 (human gap) |
| **Preclinical `PPB` / `fu`** | Mouse **94.4% bound (`fu = 0.056`)**; human PPB **undisclosed** (analogue GNF6702 `CHEMBL4541614` `fu = 0.127` in 50% mouse plasma) | Preclinical (`PMID:32667203`; `CHEMBL4665701`) |
| **Metabolism & CYP Enzymes** | Low microsomal ER (`<0.21` mouse, `<0.18` rat, `<0.24` dog, **`0.27` human**); >75% parent in hepatocytes (4 h, 10 µM). Human **CYP3A4 (`CHEMBL340`), CYP1A1 (`CHEMBL2231`), CYP1A2 (`CHEMBL3356`), CYP2J2 (`CHEMBL3491`)** form metabolite `8` (2-hydroxymethyloxazole). **Not a human CYP2D6 substrate** (`CHEMBL289`). Dog CYP2D15 (`CHEMBL1795137`) yields `8` = 120% parent AUC (non-predictive species). Clinical metabolite **`MAN519`** tracked in `NCT07809919` (structure undisclosed). | Preclinical & Ph1 endpoint (`PMID:32667203`; `NCT07809919`) |
| **Preclinical Metabolites (10 mg/kg PO)** | Mouse: `6` 1.5%, `7` 4.5%, `8` 0.2%; Rat: `6` 1.5%, `7` 17%, `8` 1.5%; Monkey: `6` 1.7%, `7` 11%, `8` 5.1% (no unique human metabolites; `6` EC50 = 0.5 µM; `7`/`8` >5 µM; aniline not detected *in vivo*) | Preclinical (`PMID:32667203` Tables 3–4) |
| **Human `t1/2` Estimate** | **Undisclosed**; protocol washout/contraception window = *"5 half-lives or 5 days"* (and 5-day DDI ban in CL) implies **human `t1/2 ≤ ~24 h`**, concordant with monkey IV `t1/2 = 9.7 h` (allometric human `≈ 13.1 h` at `CL = 0.44 mL/min/kg`, `Vss = 0.50 L/kg`) | Inferred (`DNDi-LXE408-01/-02-VL`, `-03-CL`) |
| **BBB / Tissue Distribution** | **Mouse brain/plasma AUC ratio (`BPR`) = `0.03`** (poor CNS penetration; high `TPSA = 111.1 Å²`). Skin efficacy in `L. major` CL model at 20 mg/kg BID confirms peripheral tissue distribution. | Preclinical (`PMID:32667203`; `CHEMBL4665701`) |

*Note on pH sensitivity:* Prohibition of proton pump inhibitors (`DNDi-LXE408-03-CL`, p. 37) aligns with low pH 6.8 solubility (`17 µM`) and may restrict clinical absorption in older adults frequently co-prescribed PPIs.

---

## 3. Preclinical IV/PO PK Table (`PMID:32667203`, Table 2; Fumarate Salt)

| Species (IV / PO dose) | CL (mL/min/kg) | Vss (L/kg) | IV t1/2 (h) | MRT IV (h) | DN AUC PO (h·µM)¹ | DN Cmax PO (µM)¹ | %F (Reported / Calc.) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Mouse** (5 IV / 20 PO mg/kg) | 2.3 | 0.63 | 3.3 | 4.6 | 7.5 | 0.8 (`355 ng/mL`) | **46%** (45.9%) |
| **Rat** (3 IV / 10 PO mg/kg) | 2.1 | 0.53 | 3.8 | 4.3 | 12.0 | 1.0 (`443 ng/mL`) | **67%** (67.0%) |
| **Dog** (0.3 IV / 1.0 PO mg/kg)² | 11.6 | 2.10 | 3.8 | 3.3 | 1.5 | 0.3 (`133 ng/mL`) | **44%** (46.3%) |
| **Cynomolgus Monkey** (0.3 IV / 10 PO mg/kg)³ | 0.9 | 0.50 | 9.7 | 9.7 | 12.0 | 1.0 (`443 ng/mL`) | **27%** (28.7%) |

*¹Dose-normalized to `1 mg/kg` PO (`0.5%` MC / `0.2%` Tween 20 suspension); IV vehicle `75%` PEG300/`25%` D5W. ²Dog excluded as tox predictor due to CYP2D15 dominance. ³Selected nonrodent tox species. Calculated `%F` verified independently from `CL` and `MW = 443.44 g/mol`.*

---

## 4. Quantitative Human Free-Exposure Arithmetic (`Cmax,u` vs. Target `IC50`)

Because human PK is CCI-redacted, **explicit cross-species projections** are computed for a 70 kg adult using `MW = 443.44 g/mol` and mouse `fu = 0.056` (sensitivity range `fu = 0.02–0.10`), explicitly flagged as **modeled—not observed human PK**:

- **Dose:** `300 mg PO QD = 300 / 70 = 4.286 mg/kg` (and HV ceiling `600 mg = 8.571 mg/kg`).
- **Linear DN Scaling (Monkey/Rat proxy, `DN Cmax = 1.0 µM/(mg/kg)`):**
  - `Cmax,total = 4.286 × 1.0 = 4.29 µM` (`1,900 ng/mL`; `4,286 nM`)
  - **`Cmax,u = Cmax,total × fu = 4,286 nM × 0.056 = 240.0 nM`** (`0.240 µM`; across `fu = 0.02–0.10`: **`85.7–428.6 nM`**)
  - `AUC0-24 ≈ 4.286 × 12.0 = 51.4 µM·h`
- **Mouse-like Conservative Proxy (`DN Cmax = 0.8 µM/(mg/kg)`):**
  - `Cmax,total = 4.286 × 0.8 = 3.43 µM` (`1,520 ng/mL`); **`Cmax,u = 3,429 nM × 0.056 = 192.0 nM`** (`fu` range: `68.6–342.9 nM`)
- **Allometric Monkey-CL Steady-State Check (`CL_human = 0.9 × (70/4)^-0.25 = 0.44 mL/min/kg = 0.0264 L/h/kg`):**
  - `F = 27%`: `AUC0-24 = 98.8 µM·h` → `Cavg,total = 4.12 µM` (`1,826 ng/mL`) → `Cavg,u (fu=0.056) = 230.6 nM`
  - `F = 46%`: `AUC0-24 = 168.4 µM·h` → `Cavg,total = 7.02 µM` → `Cavg,u = 392.9 nM`
  - `F = 67%`: `AUC0-24 = 245.3 µM·h` → `Cavg,total = 10.22 µM` → `Cavg,u = 572.3 nM`
- **HV Ceiling (`600 mg PO = 8.571 mg/kg`, Monkey/Rat DN proxy):**
  - `Cmax,total = 8.57 µM` (`3,801 ng/mL`); **`Cmax,u = 8,571 × 0.056 = 480.0 nM`** (`fu` range: `171–857 nM`)
- **CNS Exposure Bound (Mouse `BPR = 0.03`):**
  - At `300 mg QD`, projected total brain `Cbrain,total ≈ 4,286 × 0.03 = 128.6 nM` (mouse-like: `102.9 nM`); unbound brain `Cbrain,u` (assuming `Kp,uu ≤ 0.03–0.1`) is **low single-digit to <25 nM**—excluding CNS EPHX2 engagement.

### Target-Engagement Ratios (`Cmax,u / Assumed IC50`)

| Scenario (70 kg adult, `fu = 0.056`) | `Cmax,u` (nM) | vs. `100 nM` | vs. `1 µM` | vs. `10 µM` |
| :--- | :---: | :---: | :---: | :---: |
| **300 mg PO QD — Mouse DN proxy** | `192 nM` | `1.92×` | **`0.19×`** | **`0.019×`** |
| **300 mg PO QD — Monkey/Rat DN proxy** | `240 nM` | `2.40×` | **`0.24×`** | **`0.024×`** |
| **300 mg PO QD — `fu = 0.02–0.10` range** | `86–429 nM` | `0.86–4.29×` | **`0.086–0.43×`** | **`0.009–0.043×`** |
| **600 mg PO (max HV dose) — Monkey/Rat** | `480 nM` | `4.80×` | **`0.48×`** | **`0.048×`** |
| **CNS `Cbrain,total` (`300 mg`, `BPR = 0.03`)** | `~103–129 nM` *(total)* | `<1.3×` *(total; <<1× free)* | **`<0.13×`** | **`<0.013×`** |

*Context:* Only if wet-lab human EPHX2 `IC50` were **≤100 nM** would **peripheral** (hepatic/renal/vascular) sEH engagement be plausible at 300 mg QD. Note that `L. donovani` efficacy works precisely because parasite proteasome `EC50 = 40 nM` sits below sustained `Cfree` (`PMID:32667203`, Fig. 2b).

---

## 5. Safety, Off-Target Profile & Clinical Trials Audit

- **Preclinical Safety (`PMID:32667203`):** `hERG IC50 > 30 µM` (`CHEMBL240`, manual patch clamp; >60× above projected `Cmax,u`), Ames negative, rat *in vivo* micronucleus negative. Only flagged panel hit: `VMAT2` **61% inhibition at 10 µM** (`CHEMBL1893`), mitigated by `BPR = 0.03`. Predecessor `GNF6702` (`CHEMBL4541614`, `PMID:27501246`) showed no inhibition of mammalian proteasome or HepG2/CRL8155 growth (`EC50 > 2.5 µM`).
- **Clinical Monitoring Signals (Not Safety Blocks):**
  - **Renal:** `NCT07809919` Part B Cohort 5 included **iohexol measured GFR (mGFR)**, and `DNDi-LXE408-03-CL` mandates Cystatin C, BUN, ACR/PCR follow-up—indicating active tracking of serum creatinine vs. true GFR (transporter inhibition vs. nephrotoxicity).
  - **Cardiac / Hepatic / Pancreatic:** Standard exclusions in Phase 2 (`QTcF ≥ 450 ms`, `ALT/AST/bilirubin/amylase/lipase > 1.5× ULN`, `Cr > 1.5× ULN`).
  - **Pediatrics & Tolerability:** WHO PADO VL watch list (`PMID:40980123`) cites good tolerability with no specific pediatric safety red flags; minitablet formulation explored.
  - **Chronicity Gap:** Completed trials dosed **≤14 days**. No chronic (>28 days) human safety, carcinogenicity, or reproductive toxicity dataset exists.

| Trial ID | Phase / Status | Indication & Regimen | Age / N | Aging / EPHX2 Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **`NCT07809919`** | Ph1 / COMPLETED (2021) | Healthy volunteers; SAD/MAD, food effect, mGFR | 18–65 y / n=88 | FIH PK (`MAN519`); **no results posted** |
| **`NCT05593666`** (`CLXE408A12201R`) | Ph2 / COMPLETED (2025) | VL (India); **300 mg QD × 7d or 14d** vs. AmBisome | ≥18 y (+6 adol.) / n=101 | **No results posted** (`CTRI/2022/03/040775`) |
| **`NCT05957978`** (`CLXE408A12202R`) | Ph2 / COMPLETED (2025) | VL (Ethiopia); **300 mg QD × 14d** vs. SSG/PM | 18–44 y / n=52 | Excludes ≥45 y; **no results posted** |
| **`NCT06632600`** (`CLXE408B12201`) | Ph2 / RECRUITING (2025–27) | Chronic Chagas; 14d/28d vs. placebo/benznidazole | 18–60 y / n=130 est. | Excludes >60 y; cardiac/organ disease excluded |
| **`NCT06997159`** (`CLXE408C12201R`) | Ph2 / RECRUITING (2026–28) | Cutaneous leish. (AMR); BID × 14d/28d vs. miltefosine | ≥18 y / n=250 est. | PPIs prohibited; Cystatin C renal panel |
| **`ISRCTN18283468`** | Ph1 ADME (2026) | `[14C]-LXE408` mass balance / metabolism | Healthy men | **No results posted** |

**Aging / Longevity / Inflammation Trials:** **0 registered trials**; elderly populations are systematically excluded (`>65 y`, `>60 y`, `≥45 y`).

---

## 6. Final Verdict & Go/No-Go Criteria

**Verdict: `PK_LOW_EXPOSURE`**

LXE-408 demonstrates clean preclinical toxicology (`hERG > 30 µM`, genotox negative) and tolerable short-course HV dosing up to 600 mg, **but fails current repurposing criteria for human EPHX2** due to: (1) projected unbound peak exposure `Cmax,u ≈ 192–240 nM` at 300 mg QD being **sub-IC50 at 1 µM (`0.24×`) and 10 µM (`0.024×`)**, (2) **poor BBB exposure (`BPR = 0.03`)**, (3) **zero experimental human EPHX2 bioactivity**, (4) **undisclosed CCI human PK/PPB**, and (5) **no >14-day completed safety data** plus PPI interaction risk.

**Re-evaluation triggers** (to upgrade toward `PK_REACHABLE_CHRONIC` for **peripheral** EPHX2 only): (a) biochemical human `EPHX2` (`P34913`) `IC50 ≤ 50–100 nM` (approaching `AR9281`/`GSK2256294`), and (b) disclosed `NCT07809919`/`ISRCTN18283468` PK confirming `Cmin,u > IC50` with clarified renal mGFR/creatinine findings.

**Primary References:** `PMID:32667203` (`PMC7549094`, *J Med Chem* 2020;63:10773–10781); `PMID:27501246` (*Nature* 2016;537:229–233); `PMID:30962368` (*PNAS* 2019;116:9318–9323); `PMID:36859332` (*Parasit Vectors* 2023); `PMID:40980123` (*Front Pediatr* 2025); `PMID:42127151` (*PLoS Negl Trop Dis* 2026); `PMID:42875406` (*Expert Opin Investig Drugs* 2026); `DNDi-LXE408-01-VL`, `-02-VL`, `-03-CL` (v1.0, 28 Jan 2025); `CHEMBL4748352`, `CHEMBL4665701`, `CHEMBL2409`, `UniProt:P34913`.