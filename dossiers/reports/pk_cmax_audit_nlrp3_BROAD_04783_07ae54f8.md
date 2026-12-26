<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04783 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit: Zoliflodacin (`nlrp3_BROAD_04783`)

**Target:** NLRP3 (UniProt `Q96P20` / `NLRP3_HUMAN`) | **Docking:** −9.632 kcal/mol (`STABLE_BINDER`; **0 wet-lab NLRP3 hits**)
**Molecule:** Zoliflodacin (AZD0914, ETX0914, **NUZOLVENCE**; `CHEMBL3544978`; InChIKey `ZSWMIFNWDQEXDT-ZESJGQACSA-N`; UNII `FWL2263R77`; NDC `68547-915-10`)
**Regulatory Status:** **U.S. FDA Approved (2025-12-12; NDA 219491, NME/Priority/QIDP/Fast Track)** — **single 3 g oral dose** for uncomplicated urogenital gonorrhea (≥12 y, ≥35 kg; SPL `2026-10-13`, DailyMed `4beda35a-21b0-4b34-84ea-be6ea8cae50f`). *Task lists Phase 3; approval followed `NCT03959527` (`PMID:41391465`).*
**Verdict:** **`PK_SAFETY_BLOCK`** *(high transient pulse PK, not `PK_LOW_EXPOSURE`, but chronic/repeat-pulse aging repurposing is blocked by repro/testicular toxicity, absent repeat-dose/carcinogenicity data, QTc, poor BBB, and AMR stewardship).*

---

## 1. Dosing Regimen, Bioavailability & Food Effect

Spiropyrimidinetrione bacterial type II topoisomerase inhibitor (GyrB): `C22H22FN5O7`, MW **487.44 g/mol**, ALogP **1.20**, LogD7.4 **1.7–2.0**, TPSA **143.31 Å²**, HBD **2**, HBA **9**, RotB **1**, QED **0.57**, Ro5 violations **0** (`CHEMBL3544978`).

- **Approved regimen:** **3 g single oral dose** (granules in 60 mL water + 60 mL rinse). Take **with food** if ≥50 kg (attains `fAUC0-∞/MIC ≥70.6`); take **fasted** (1 h before / 2 h after food) if 35–<50 kg to avoid exceeding the TQT `Cmax` threshold (`42.1 µg/mL` total).
- **Max human dosing:** Single 4 g PO dose (MTD not reached; **0 multi-day human trials**).
- **Oral bioavailability (`%F`):** **Not determined in humans** (no IV arm; FDA Integrated Review [IR] Ref ID `5710355`, p. 40). Preclinical `%F`: **46%** CD-1 mice (`43.5%`, `PMID:32914979`), **28%** Han Wistar rats (`31.0%`, `PMID:32914979`), **58%** cynomolgus monkeys, **42%–95%** Beagle dogs (formulation-dependent; IR p. 121).
- **Food effect (`3 g`):** Moderate-fat meal (`462 kcal`, 39% fat; `NCT05635305`) raises `Cmax` **1.49×** (GMR 149.2%, 90% CI 138.5–160.7%) and `AUC0-∞` **1.53×** (152.9%, 145.2–161.0%). High-fat meal (`884 kcal`, 55% fat; `NCT03718806`, `PMID:36824016`) raises `Cmax` **1.52×** (152.4%) and `AUC0-∞` **2.01×** (200.9%); median `Tmax` shifts 2.5–3.0 h → 4.0–6.0 h.

---

## 2. Human PK Parameter Table (`Cmax,u = Cmax,total × fu`)

Using MW = `487.44 g/mol` and FDA label PPB **83%** (**`fu = 0.17`**; equilibrium dialysis mean unbound `16.97% ± 0.93%`, 1–50 µM, Study KPJ005, IR p. 158; ChEMBL `fu = 0.18`, `PMID:32914979`). Values are geometric mean (%GCV); `Tmax` median.

| Cohort / Regimen | `Cmax` (µg/mL) | `Cmax` (µM / nM) | `Cmax,u` (µM / nM) | `AUC0-∞` (µg·h/mL) | `fAUC` (µM·h) | `Tmax` / `t1/2` (h) | Source |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **3 g fed, pts** (PopPK n=24) | 28.5 (21.6%) | 58.47 / 58,469 | **9.94 / 9,940**‡ | 353 (24.1%) | 123.1 | 4.0 / ~5.4–5.5 | Label Table 5 |
| **3 g fed, pts** (NCA n=23)* | 31.8 (27.3%) | 65.24 / 65,239 | **11.09 / 11,091** | 330 (`0-last`) | 115.1 | 4.62 / 5.36 | IR Table 106 |
| **3 g fed mod, HV** (ZoliDr n=31) | 26.7 (25.4%) | 54.78 / 54,776 | **9.31 / 9,312** | 241 (27.8%) | 84.1 | 4.0 / 5.5 | IR p. 40, T98 |
| **3 g fasted, HV** (ZoliDr n=31) | 17.9 (29.4%) | 36.72 / 36,722 | **6.24 / 6,243** | 157 (28.8%) | 54.8 | 2.5 / 6.4 | IR p. 40, T98 |
| **3 g fed HF, HV** (ZoliPa n=23) | 27.1 (24.7%) | 55.60 / 55,597 | **9.45 / 9,451** | 343 (21.2%) | 119.6 | 6.0 / 6.02 | IR Table 100 |
| **4 g fed HF, HV** (ZoliPa n=24) | 37.5 (24.7%) | 76.93 / 76,933 | **13.08 / 13,079** | 486 (24.0%) | 169.5 | 4.0 / 5.84 | IR Table 100 |
| **4 g fasted, HV** (TQT n=66) | 19.36 (31%) | 39.72 / 39,718 | **6.75 / 6,752** | 174.9 (29%) | 61.0 | 3.02 / 5.92 | IR Table 107 |
| **2 g fasted, HV** (TQT n=68) | 11.77 (25%) | 24.15 / 24,147 | **4.10 / 4,105** | 103.5 (30%) | 36.1 | 3.02 / 5.49 | IR Table 107 |
| **800 mg fasted, HV** (SAD n=6) | 10.0 (18.7%) | 20.52 / 20,515 | **3.49 / 3,488** | 68.3 (22.5%) | 23.8 | 2.00 / 6.25 | IR Table 103 |
| **400 mg fasted, HV** (SAD n=6) | 4.87 (14.4%) | 9.99 / 9,991 | **1.70 / 1,698** | 31.3 (13.9%) | 10.9 | 2.00 / 5.22 | IR Table 103 |
| **200 mg fasted, HV** (SAD n=6) | 2.01 (12.1%) | 4.12 / 4,124 | **0.70 / 701** | 14.6 (10.5%) | 5.1 | 2.26 / 5.58 | IR Table 103 |
| **Sim 3 g fed, F 35–<50 kg** | 40.4 (p95: 54.8) | 82.88 (112.4) | **14.09 (19.11)** | — | — | — | IR p. 203 |

*Linear PK ≤800 mg; less than proportional 800 mg–4 g. ‡`fu=0.18` sensitivity: **10.52 µM**. \*IR Table 106 prints `CL/F = 9090 L/h`, an evident unit typo for **9,090 mL/h = 9.09 L/h** (`3e6 µg / 330,000 h·ng/mL`).*

### ADME, Metabolism & CNS/BBB Distribution

| Domain | Verified Finding |
| :--- | :--- |
| **`Vz/F`, `CL/F`, `Rb`** | `Vz/F` 177 L fasted / 98.7 L fed (PBPK `Vss` 0.56 L/kg). `CL/F` 19.1 L/h fasted / 12.5 L/h fed (`CLr` 0.45–0.58 L/h). Blood:plasma **0.69** (total `14C` 0.659–0.712; Label T4, IR p. 185, 212). |
| **Mass balance (`NCT02298920`)** | **97.8%** recovery (192 h): **79.6% feces (1.5% parent)**, **18.2% urine (2.5% parent)**; >95% metabolized (`PMID:30373802`, IR p. 41, 185). Parent **57.5%–72.3%** of plasma `14C` (internal IR diff p. 41 vs 185); major metabolite **M3** (16.4%, morpholine oxidation/cleavage). |
| **Metabolism & DDIs** | CYP + non-CYP hydrolysis/gut-flora reduction (31 metabolites; **no UGT** reported; `PMID:27122100`). rCYP: **CYP3A4/5 68.4%**, 1A2 14.1%, 2C9 10.0%, 2C8 4.9%, 2C19 2.7%, 2D6 0%. Clinical itraconazole (`NCT05635305`): AUC **1.38×**, `Cmax` 1.03× (`fm,CYP3A4 = 0.31`; non-CYP ≥30% hepatic). **Moderate/strong CYP3A4 inducers CONTRAINDICATED** (PBPK: rifampin AUC **−56%**, efavirenz **−41%**; Label §4, 7.1). |
| **Transporters** | Substrate: **P-gp (ER 19.7–373), BCRP (ER 3.56–32.2), OATP1B1/3**. Inhibitor IC50: **OATP1B1 7.7 µM**, **OATP1B3 9.23 µM**, **OAT3 13.5 µM**, OAT1 47.7 µM, BCRP 55.5 µM, MATE1/2K >100 µM, P-gp 299 µM (IR T94, p. 164). |
| **BBB / CNS penetration** | **Poor/restricted.** Rat IV `[14C]`: highest in liver/kidney; **only small radioactivity in brain up to 1 h** (no human CSF/brain data; IR p. 69). TPSA **143.31 Å²**, P-gp/BCRP efflux, and PAMPA `Peff = 0.039×10⁻⁶ cm/s` (`CHEMBL5328250`, `PMID:37506559`) disfavor BBB entry (vs jejunal `Peff,man = 7.75×10⁻⁴ cm/s`, BCS II, IR p. 210–212). |
| **Theoretical accumulation** | `t1/2` 5.5–6.4 h → QD `R_ac` **1.05–1.08×** (BID **1.28–1.38×**), ~12× swing (`Ctrough,24h ≈ 0.61–0.80 µM`). |

---

## 3. Target-Engagement Ratios (`Cmax,u / Assumed IC50`)

Arithmetic (Label Table 5): `28.5 µg/mL × 1000 / 487.44 × 0.17 = 9.94 µM (9,940 nM)` (IR p. 161 rounds to `10 µM`).

| Regimen | `Cmax,u` (nM) | `IC50 = 100 nM` | `IC50 = 1 µM` | `IC50 = 10 µM` | `Cav,u,24h` (µM) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **3 g fed, pts** (Label T5) | **9,940** | **99.4×** | **9.94×** | **0.99×** | **5.13** |
| **3 g fed mod, HV** (ZoliDr) | **9,312** | **93.1×** | **9.31×** | **0.93×** | **3.50** |
| **3 g fasted, HV** (ZoliDr) | **6,243** | **62.4×** | **6.24×** | **0.62×** | **2.28** |
| **800 mg fasted, HV** | **3,488** | **34.9×** | **3.49×** | **0.35×** | **0.99** |
| **200 mg fasted, HV** | **701** | **7.01×** | **0.70×** | **0.07×** | **0.21** |

Exposure transiently covers peripheral `100 nM–1 µM` targets (and `~1×` at `10 µM`), but **NLRP3 IC50 is unmeasured** and **CNS/microglial NLRP3 is effectively unreachable**.

---

## 4. Safety & Chronic-Dosing Blockers

1. **Teratogenicity (`NOAEL < 1×` MRHD):** Mouse EFD: **fetal exencephaly** + implant loss at 500 mg/kg/d (**1.6–2× AUC**); **NOAEL 250 mg/kg/d (0.6× AUC)**. Rat FEFD: reduced fetal weight/ossification at all doses (LOAEL ~3× AUC), 3× early intrauterine deaths at 500 mg/kg/d (5.5–6× AUC). Pregnancy test mandated (Label §2.1, 5.1, 8.1; IR T24).
2. **Testicular toxicity & infertility:** 4-wk oral rats: 31% reduced fertility + partner embryo loss at 500 mg/kg/d (**~4× AUC**), **100% infertile** at 1,000 mg/kg/d (**~8× AUC**), incomplete tubular recovery at 57 d/3 mo; seminal vesicle depletion at 200 mg/kg/d (**~3× AUC**). 4-wk oral dogs: testicular degeneration ≥200 mg/kg/d (~7–8× AUC), **hypospermatogenesis persisting in 2/3 dogs at 3 mo recovery**. **3-month male contraception required post single dose** (Label §5.2–5.3, 13.1; PMR `NCT07640477`).
3. **No chronic human, carcinogenicity, or geriatric data:** 0 repeat-dose human trials; **no carcinogenicity studies**; insufficient ≥65 y data (Label §8.5). **Ames TA102+** (bacterial topo II mechanism; negative MLA & rat micronucleus). Human topo IIα IC50 >30× etoposide (IR p. 116–117).
4. **QTc & off-target margins (vs `Cmax,u = 9.94 µM`):** TQT (`NCT03613649`, `PMID:34606332`): max ΔΔQTcF **1.42 ms** (2 g fasted) / **3.04 ms** (4 g fasted); 10 ms upper-CI threshold `42.1 µg/mL` total (**14.68 µM** unbound = **1.48×**), though 35–<50 kg fed females reach p95 **11.2 ms** (IR p. 38–39, 190). Channels: hERG **449 µM (45×)**, `hKv4.3` 157.1 µM (15.8×), `hNav1.2` 171.9 µM (17.3×), `hCav1.2` 325.5 µM (32.7×). Secondary binding (IR p. 69): adenosine transporter **27.5 µM (2.8×)**, GABAA TBPS/TBOB **45.5/53.8 µM (4.6×/5.4×)**, 5-HT2B **119.4 µM (12.0×)**. **OATP1B1 (7.7 µM, 0.77×)** and **OATP1B3 (9.23 µM, 0.93×)** inhibited at `Cmax,u`. Trial 1 neutropenia (12% vs 14% CTX+AZM) likely Duffy-null/DANC confounding, though 14-d IV rats showed 34–45% neutrophil drops (IR p. 85–87, 134).
5. **AMR / CDI stewardship:** QIDP last-line oral anti-gonococcal agent (5-y US resistance PMR; `gyrB`/MtrCDE resistance, `PMID:42708644`; CDI warning §5.5); Label §1.2/5.6 discourages non-bacterial use.

---

## 5. ClinicalTrials.gov Inventory (10 Trials; **0 Aging / NLRP3**)

| NCT ID | Phase | Status | N | Ages | Purpose |
| :--- | :---: | :--- | :---: | :---: | :--- |
| `NCT01929629` | 1 | COMPLETED | 100 | 18–55 y | SAD 200 mg–4 g & FE (`PMID:30373802`) |
| `NCT02298920` | 1 | COMPLETED | 6 | 18–55 y | `[14C]` 3 g ADME/mass balance |
| `NCT03404167` | 1 | COMPLETED | 8 | 18–45 y | Single 4 g GFOS PK |
| `NCT03613649` | 1 | COMPLETED | 72 | 18–45 y | Thorough QT 2 g/4 g (`PMID:34606332`) |
| `NCT03718806` | 1 | COMPLETED | 48 | 18–55 y | High-fat FE 3 g/4 g (`PMID:36824016`) |
| `NCT05635305` | 1 | COMPLETED | 50 | 18–55 y | BE, mod-fat FE & itraconazole DDI |
| `NCT02257918` | 2 | COMPLETED | 180 | 18–55 y | Gonorrhea 2 g/3 g (`PMID:30403954`) |
| `NCT03959527` | 3 | COMPLETED | 1,011 | ≥12 y | Pivotal NI gonorrhea (`PMID:41391465`) |
| `NCT07640477` | 4 | NOT_YET_RECRUITING | 200 | 18–45 y | PMR: human testicular function |
| `NCT07926997` | 4 | NOT_YET_RECRUITING | 10 | 18–45 y | PMR: lactating breast-milk PK |

---

## 6. Conclusion: **`PK_SAFETY_BLOCK`**

Zoliflodacin achieves **high transient unbound exposure** after a single 3 g oral dose (`Cmax,u = 9.94 µM` fed / `6.24 µM` fasted; pure-PK profile resembles `PK_PULSE_ONLY`, not `PK_LOW_EXPOSURE`), but **cannot advance for chronic or repeat-pulse NLRP3 aging indications (`PK_SAFETY_BLOCK`)** due to teratogenicity below clinical exposure (NOAEL 0.6× AUC), incomplete-recovery testicular toxicity (`NCT07640477`), absent repeat-dose/carcinogenicity data, Ames TA102+, concentration-dependent QTc, OATP1B1/1B3 inhibition at `Cmax,u`, poor BBB entry, and critical AMR/CDI stewardship. If NLRP3 (`Q96P20`) activity validates experimentally, pursue **non-antibacterial, non-teratogenic, BBB-penetrant analogs** lacking topoisomerase II liability.

**References:** FDA NDA 219491 Label (2025/2026) & IR (Ref ID `5710355`); `CHEMBL3544978`; UniProt `Q96P20`; `PMID:30373802` (`PMC6325203`); `PMID:36824016` (`PMC10176008`); `PMID:34606332` (`PMC8597722`); `PMID:30403954`; `PMID:41391465` (`PMC12784215`); `PMID:27122100`; `PMID:26158756`; `PMID:26168713` (`PMC4501059`); `PMID:32329999`; `PMID:32914979`; `PMID:37506559`; `PMID:42204860` (`PMC13678065`); `PMID:42708644` (`PMC13712826`).