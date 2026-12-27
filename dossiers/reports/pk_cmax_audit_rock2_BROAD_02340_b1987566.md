<!-- task_key=pk_cmax_audit:rock2_BROAD_02340 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Cmax Audit — JNJ-38877618 (`OMO-1`, `BROAD_02340`) for ROCK2 (`O75116`)

**Task Key:** `pk_cmax_audit:rock2_BROAD_02340` | **Candidate:** `JNJ-38877618` / `OMO-1` | **Target:** ROCK2 (`UniProt:O75116`, `CHEMBL2973`) | **Verdict:** **`PK_SAFETY_BLOCK`**

## 1. Identity, Physicochemical Profile & Regulatory Status

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| Primary / Synonyms | `JNJ-38877618`, `OMO-1`, `JNJ38877618`, `OMO1`, `MET Kinase Inhibitor OMO-1` | `PubChem CID 57654476`, `CHEMBL5095255` |
| External IDs | `CAS 943540-74-7`; `UNII E0B2IZB5H5`; `DrugBank DB16883`; `NSC-807626`; `CHEBI:758832`; `NCI-C148537` | `PubChem CID 57654476` |
| InChIKey / Formula | `KOAWAWHSMVKCON-UHFFFAOYSA-N` / `C20H12F2N6` | `PubChem CID 57654476`, `CHEMBL5095255` |
| Canonical SMILES | `FC(F)(c1ccc2ncccc2c1)c1nnc2ccc(-c3ccncc3)nn12` | `CHEMBL5095255` |
| Molecular Weight | `374.35 Da` (ChEMBL `full_mwt`); `374.3 Da` (PubChem) | `CHEMBL5095255`, `PubChem CID 57654476` |
| Physchem Descriptors | `XLogP 2.7`, `ALogP 3.87`, `TPSA 68.86 Å²`, `HBD 0`, `HBA 6–7`, `RotB 3`, `5 aromatic rings`, `Ro5 violations: 0`, `QED 0.48` | `PubChem`, `CHEMBL5095255` |
| Regulatory / Labels | **No FDA / EMA / DailyMed label** (OpenFDA 404; DailyMed 0 hits; max phase = Phase 1, discontinued) | OpenFDA, DailyMed, `CHEMBL5095255` |
| Consensus Docking | `-11.138 kcal/mol` (`STABLE_BINDER` in silico on ROCK2) | Task payload |

JNJ-38877618 (`OMO-1`) is a Janssen-discovered, Octimet Oncology-licensed, orally administered ATP-competitive **dual MET kinase (`UniProt:P08581`) / OCT-2 (`SLC22A2`) inhibitor**, structurally derived from **JNJ-38877605** (`CHEMBL2133806`) by replacing the 1-methyl-1H-pyrazol-4-yl ring with a **pyridin-4-yl** substituent while retaining the unsubstituted `6-(difluoromethyl)quinoline` and `[1,2,4]triazolo[4,3-b]pyridazine` core. Clinical development was terminated for strategic reasons (including lack of funding) after Phase 1 (`PMID:37260332`, `NCT03138083`).

---

## 2. Human Clinical Pharmacokinetics, ADME & BBB Table

| PK / ADME Parameter | Value / Observation | Notes & Primary Source |
| :--- | :--- | :--- |
| **Standard Oral Dose** | **250 mg BID** continuous (RP2D, 21-day cycles); tested 100–400 mg BID (`NCT03138083`); SAD 6–350 mg & MAD **60 mg BID × 7 d** (`NCT01964872`) | `PMID:37260332` (`PMC10712729`); `DOI:10.1158/1538-7445.am2015-ct309` |
| **Oral Bioavailability (`%F`)** | **Not quantitatively reported** (no human IV arm; described qualitatively as "orally bioavailable") | `PMID:37260332`; `DOI:10.1158/1538-7445.am2018-4791` |
| **Food Effect** | **Not formally quantified**; administered **with food** in `NCT03138083` (4–5 h interval between 1st and 2nd daily dose). Liquid→capsule switch occurred at 18 mg in `NCT01964872`. | `PMID:37260332`; `CT309` |
| **Peak Total Plasma `Cmax` (RP2D)** | **`1,372 ng/mL` = `3.665 µM` (`3,665.0 nM`)** at 250 mg BID (`1,372 / 374.35 = 3.665 µM`). Fig. 2 geometric-mean curve peaks: ~`600 ng/mL` (`1.60 µM`) at 100 mg BID, ~`1,030 ng/mL` (`2.75 µM`) at 250 mg BID, ~`1,770 ng/mL` (`4.73 µM`) at 400 mg BID. | `PMID:37260332` text & Fig. 2 (`PMC10712729`) |
| **Healthy MAD `Cmax` (est.)** | Not published in `CT309`. Linear dose-scaling from 250 mg BID (`1,372 ng/mL`) gives ~`329 ng/mL` (`0.880 µM` total) at 60 mg BID (caveat: different formulation/fed state). | Derived from `PMID:37260332` + `CT309` |
| **`AUC(0–8 h)` & `Cav(0–8 h)` (RP2D)** | **`AUC(0–8 h) = 5,684 h·ng/mL`**; dose-proportional without accumulation. `Cav(0–8 h) = 5,684 / 8 = 710.5 ng/mL` = **`1.898 µM` (`1,898.0 nM`)**. | `PMID:37260332` |
| **Elimination Half-Life (`t1/2`)** | **`2.5–3 h`** (`ke ≈ 0.231–0.277 h⁻¹`) | `PMID:37260332` |
| **`Tmax`** | Median **`5–7.8 h`** across escalation cohorts (exceeds `t1/2` because the 2nd BID dose at 4–5 h creates a second peak; 1st peak ~1–3 h in Fig. 2) | `PMID:37260332` |
| **24-h Trough (`C24h`) (RP2D)** | ~**`30–50 ng/mL` (`80–134 nM` total)** visually in Fig. 2 (1-comp tail from `C8h ≈ 870 ng/mL` with `t1/2 = 2.5–3 h` predicts `27.5–57.6 nM`, ~64–133× washout vs `Cmax`). | `PMID:37260332` Fig. 2 & PK modeling |
| **Est. `CL/F` & `Vd/F` (RP2D)** | Illustrative 1-comp extrapolation (`500 mg/d`, est. `AUC(0–24 h) ≈ 8,785–9,356 h·ng/mL`): **`CL/F ≈ 53–57 L/h`**, **`Vd/F ≈ 205–231 L`**. (No tabular values disclosed in main text.) | Calculated from `PMID:37260332` |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** (`DB16883`, PubChem, ChEMBL, `PMID:37260332`). Given lipophilic planar heteroaromatic scaffold (`XLogP 2.7`, `ALogP 3.87`, 5 aromatic rings), typical `fu` is ~`0.01–0.10` (sensitivity analysis below). | Database audit |
| **Unbound `Cmax,u` (RP2D)** | `Cmax,u = 3,665.0 nM × fu`: **`36.7 nM`** (`fu=0.01`), **`183.3 nM`** (`fu=0.05`), **`366.5 nM`** (`fu=0.10`), **`733.0 nM`** (`fu=0.20`). | Explicit calculation (Section 3) |
| **Metabolism (CYP / AO / UGT)** | Specific human mass-balance/UGT pathways **not published**. Protocol `NCT03138083` **excludes potent aldehyde oxidase (AO) inhibitors**, **CYP2B6 substrates**, St John's Wort, and cannabinoids, directly implicating **AO and CYP2B6 liabilities**; `NCT01964872` hit a **major-metabolite preclinical tox ceiling**. Comparator `JNJ-38877605` undergoes **AO oxidation** at the quinoline ring (insoluble 2-hydroxyquinoline M3/M5 crystals in rabbits/humans), **CYP3A4** oxidation, and **UGT N-glucuronidation** (M10); also cited in AO substrate datasets (`CHEMBL4049400`, `CHEMBL4613262`). | `NCT03138083`; `CT309`; `PMID:25745036`; `PMID:28263602`; `PMID:32191458`; `PMID:31385704` |
| **Renal / Transporter (OCT-2)** | **Potent OCT-2 (`SLC22A2`) inhibitor**: inhibits active renal secretion of creatinine (elevations +6.6% to +121.5% across all cohorts; 38–43% TEAE) and tryptophan (↑ plasma Trp 9,475→10,605 ng/mL, `P=0.014`; ↓ kyn/Trp 57→49, `P<0.001`). **Diabetes / metformin excluded** due to OCT-2 DDI risk. | `PMID:37260332` |
| **BBB / CNS Penetration** | **Not experimentally reported** (no human CSF or `Kp,uu,brain` data; symptomatic CNS metastases excluded in `NCT03138083`). Preclinically active in U87-MG glioblastoma xenografts (`AACR 4791`). Physchem (`MW 374`, `TPSA 68.9 Å²`, `HBD 0`, `XLogP 2.7`, `RotB 3`, weak base) is compatible with passive BBB crossing, but **P-gp/BCRP efflux and `Kp,uu` are unknown**. | `NCT03138083`; `AACR 4791`; `PubChem` |
| **Preclinical Analog PK** | `JNJ-38877605` (`CHEMBL2133806`) in SD rat (5 mg/kg PO): `Cmax = 6,288 nM`, `AUC = 17,325 ng·h/mL`, `t1/2 = 2.97 h`, `CL/F = 5.81 mL/min/kg`, `Vd/F = 1.48 L/kg` (`CHEMBL3817824`); human plasma CL est. `12 mL/min/kg` (`CHEMBL4321795`). | `PMID:27288183`; `PMID:31385704` |

---

## 3. Free-Concentration Arithmetic & Target-Engagement Ratios (`Cmax,u / IC50`)

Using `Cmax,total = 1,372 ng/mL` at RP2D (`250 mg BID`, `MW = 374.35 Da`):
- `Cmax,total = (1,372 × 1,000) / 374.35 = 3,665.0 nM = 3.665 µM`
- `Cav(0–8 h),total = (5,684 / 8 × 1,000) / 374.35 = 1,898.0 nM = 1.898 µM`
- `C24h,total ≈ (40 × 1,000) / 374.35 = 106.9 nM = 0.107 µM` (Fig. 2 visual midpoint)

Because experimental human `fu` is **not disclosed**, exact free concentrations (`Cmax,u = Cmax,total × fu`) and coverage ratios are computed across a sensitivity matrix:

| Assumed `fu` | `Cmax,u` (`nM` / `µM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | `Cmax,u / c-Met IC50 (2 nM)` | `C24,u` (`nM`) | `C24,u / 100 nM` |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`0.01`** (99% bound) | `36.7 nM` (`0.0367 µM`) | **0.37×** | **0.037×** | **0.0037×** | 18.3× | `1.1 nM` | 0.011× |
| **`0.02`** (98% bound) | `73.3 nM` (`0.0733 µM`) | **0.73×** | **0.073×** | **0.0073×** | 36.7× | `2.1 nM` | 0.021× |
| **`0.05`** (95% bound)* | `183.3 nM` (`0.1833 µM`) | **1.83×** | **0.183×** | **0.0183×** | 91.6× | `5.3 nM` | 0.053× |
| **`0.10`** (90% bound)* | `366.5 nM` (`0.3665 µM`) | **3.67×** | **0.367×** | **0.0367×** | 183.3× | `10.7 nM` | 0.107× |
| **`0.20`** (80% bound) | `733.0 nM` (`0.7330 µM`) | **7.33×** | **0.733×** | **0.0733×** | 366.5× | `21.4 nM` | 0.214× |
| **`0.50`** (50% bound) | `1,832.5 nM` (`1.8325 µM`) | **18.33×** | **1.833×** | **0.1833×** | 916.3× | `53.4 nM` | 0.534× |
| **`1.00`** (total ceiling) | `3,665.0 nM` (`3.6650 µM`) | 36.65× | 3.665× | 0.3665× | 1,832.5× | `106.9 nM` | 1.069× |

*\*Most plausible `fu` range (`0.01–0.10`) for a lipophilic 5-ring heteroaromatic kinase inhibitor (`ALogP 3.87`).*

**Critical Target-Selectivity Reality Check (ROCK2 vs c-Met):**
- `CHEMBL5095255` (`JNJ-38877618`) has **0 ChEMBL bioactivity records** against ROCK2 (or any kinase); published biochemical potency is **c-Met `Kd = 1.4 nM`**, **wt `IC50 = 2 nM`**, **`M1268T IC50 = 3 nM`** (`AACR 4791`; `PMID:33731699`). Paired tumor biopsy at 200 mg BID confirmed near-complete p-MET suppression (`PMID:37260332`).
- Its ultra-close structural analog **JNJ-38877605** (`CHEMBL2133806`) was profiled across ~300 kinases by Kinobeads (`CHEMBL3991601`, Klaeger et al., *Science* 2017, `PMID:29191878`): **c-Met `Kd = 2.0 nM`**, NQO2 `Kd = 323 nM`, PIP4K2C `Kd = 320 nM`, and **`ROCK2 (CHEMBL2973) Kd > 30,000 nM` (>15,000-fold selectivity against ROCK2)**.
- Thus, assuming realistic ROCK2 potency ≥1–30 µM, **`Cmax,u / IC50` is `0.001–0.37×`** (far below engagement), whereas **c-Met is saturated at `18–183× IC50`**! Even at a hypothetical `100 nM` ROCK2 `IC50`, `Cmax,u` only pulses briefly (`1.8–3.7×` at `fu=0.05–0.10`), then crashes to `0.05–0.11×` overnight (`t1/2 = 2.5–3 h`).

---

## 4. ClinicalTrials.gov Audit & Aging / Geroprotection Relevance

Only **2 clinical trials** exist for `JNJ-38877618` / `OMO-1` worldwide (**0 trials** for aging, longevity, fibrosis, neurodegeneration, or chronic inflammation):

| Trial ID | Sponsor / Phase / Status | Population & Regimen (`n`) | Key Findings & Safety |
| :--- | :--- | :--- | :--- |
| **`NCT01964872`** | Janssen Cilag / Phase 1 / **COMPLETED** (2013–2014) | Healthy males (`n = 84`); SAD 6–350 mg; MAD **60 mg BID × 7 d** (4.5 h & 12 h intervals); optional 50–65 y cohort | Dose-proportional PK; no renal toxicity. **Escalation halted by a major metabolite nearing the preclinical toxicology ceiling** (`CT309`). |
| **`NCT03138083`** (`EudraCT 2017-000878-11`) | Octimet Oncology / Phase 1/2 / **TERMINATED** (2017–2020; strategic/funding) | Solid malignancies (`n = 40`): 24 escalation (100–400 mg BID), 15 expansion (200–250 mg BID), 1 + gefitinib | **RP2D 250 mg BID** (350–400 mg BID unsuitable for chronic dosing). `METex14` NSCLC: 8/9 evaluable SD, 0 PR. Drug-related TEAEs: **96% all-grade, 25% Grade ≥3, 29% SAE**. |

*Comparator class-alert trials:* **`NCT00651365`** (`JNJ-38877605`, TERMINATED — SCr ↑ at sub-therapeutic 40–60 mg OD from AO-generated insoluble 2-hydroxyquinoline crystals, `PMID:25745036`); **`NCT00606879` / `NCT00607399`** (`SGX523`, TERMINATED — same AO quinoline crystal nephropathy, `PMID:20421447`, `PMID:22547164`).

---

## 5. Safety & Translational Verdict: **`PK_SAFETY_BLOCK`**

Although `JNJ-38877618` achieves low-micromolar *total* `Cmax` (`3.665 µM` at 250 mg BID) and would transiently pulse above a hypothetical `100 nM` target (`fu = 0.05–0.10`, `t1/2 = 2.5–3 h`) while falling short at `1–10 µM` (`Cmax,u/IC50 = 0.004–0.37×`), it fails **every** translational bar for chronic ROCK2 geroprotection:
1. **Healthy-volunteer toxicology ceiling:** `NCT01964872` capped MAD at **60 mg BID** (24% of oncology RP2D) due to an undisclosed major metabolite approaching preclinical tox limits (`CT309`).
2. **Poor chronic tolerability at RP2D (250 mg BID):** **25% (4/16) tox discontinuation** at 100–250 mg BID (50% at 350–400 mg BID); nausea 57%, vomiting 43%, fatigue 43% (14% Gr 3), blood creatinine ↑ 43% (14% Gr 3), plus >1.5× Cystatin C spike when combined with gefitinib (`PMID:37260332`).
3. **Metabolic & transporter liabilities:** Unsubstituted quinoline **AO risk** (class precedent `JNJ-38877605`/`SGX523` crystal nephropathy; potent AO inhibitors and CYP2B6 substrates excluded), **potent OCT-2 inhibition** (contraindicates **metformin** co-administration and confounds renal monitoring).
4. **Inverted therapeutic window (c-Met vs ROCK2):** Potent c-Met blockade (`IC50 = 2 nM`) occurs at ~100× lower exposure than any plausible ROCK2 activity (analog `JNJ-38877605` `Kd > 30 µM`), risking chronic RTK disruption and AKT/mTOR withdrawal "flare" (`PMID:37760640`).

**Recommendation:** Reject `JNJ-38877618` (`OMO-1`) as a ROCK2 aging candidate. Do not advance without experimental ROCK2 `IC50`, human `fu`/`%F`, and metabolite toxicology resolution.

### Key Verified References
- `PMID:37260332` / `PMC10712729` (`DOI:10.1093/oncolo/oyad146`): Pruis et al., *The Oncologist* 2023;28(12):e1248–e1258.
- `DOI:10.1158/1538-7445.am2015-ct309`: Millington et al., *Cancer Res.* 2015;75(15 Suppl):CT309 (`NCT01964872`).
- `DOI:10.1158/1538-7445.am2018-4791`: Libouban et al., *Cancer Res.* 2018;78(13 Suppl):4791.
- `PMID:33731699` / `PMC7969607` (`DOI:10.1038/s41523-021-00234-8`): Steenbrugge et al., *npj Breast Cancer* 2021.
- `PMID:25745036` / `PMC4433755` (`DOI:10.1158/1078-0432.CCR-14-3258`): Lolkema et al., *Clin Cancer Res.* 2015;21:2297–2304.
- `PMID:29191878` (`DOI:10.1126/science.aan4368`, `CHEMBL3991601`): Klaeger et al., *Science* 2017.
- `PMID:37760640` / `PMC10526818` (`DOI:10.3390/cancers15184672`): *Cancers* 2023 MET review.
- `PMID:27288183` (`CHEMBL3817824`); `PMID:28263602` (`CHEMBL4049400`); `PMID:31385704` (`CHEMBL4321795`); `PMID:32191458` (`CHEMBL4613262`); `PMID:20421447`; `PMID:22547164`.