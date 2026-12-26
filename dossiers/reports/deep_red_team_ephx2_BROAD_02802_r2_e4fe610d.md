<!-- task_key=deep_red_team:ephx2_BROAD_02802:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `MK-0557` (`BROAD_02802`) → `sEH / EPHX2` (`CHEMBL2409`)

**Verdict: `DOWNGRADE_RISK`** *(Retain for low-cost decisive biochemical test; do NOT promote to hit/in-vivo without resolving diastereomer mismatch, sEH potency, and NPY5R-free-exposure margin.)*

---

## 1. Executive Summary & Critical Red-Team Finding

`MK-0557` (`CHEMBL595573`, DrugBank `DB12168`, `CAS 328232-95-7`, MW `406.42`, `C22H19FN4O3`) is a discontinued Merck/Banyu Phase 3 orally active, brain-penetrant `NPY5R` antagonist (`Ki = 1.6 nM`, `IC50 = 1.26–1.3 nM`) with strong human safety exposure (`n=1,661` @ `1 mg/day` × 52 wk, `PMID:17011500`; `n=50` @ `10 mg/day` × 15 wk, `NCT00482430`) and **no `drugWarnings`** in OpenTargets. **FTO for EPHX2/aging repurposing appears clear** (core patents `US6335345B1` / `WO2001014376` expired; oncology patent `EP2262499B1` is cancer-only and lapsed in 2017 in checked national register).

However, Tier 6 verification uncovered **four material liabilities** requiring downgrade from `PROMISING_NOVEL`:
1. **Critical stereochemistry mismatch**: The `TASK JSON` SMILES (`O=C1O[C@]2(CC[C@@H](C(=O)Nc3ccn(-c4ccccc4F)n3)CC2)c2cnccc21`) corresponds to **`CHEMBL4591460`** (`InChI /t14-,22+`, `RMYZIRFUCOMQRH-XLOAEROZSA-N`, *cis* diastereomer), **NOT** clinical `MK-0557` **`CHEMBL595573`** (`InChI /t14-,22-`, `RMYZIRFUCOMQRH-CAJLXGCNSA-N`, *trans* diastereomer, `DB12168`, `CAS 328232-95-7`). Thus, the Boltz-2 pose (`ipTM 0.9805`) and 3×2 ns explicit-water MD (`2.477 Å`, MM-GBSA `-40.05 kcal/mol`) were **not run on authentic *trans* MK-0557**.
2. **Zero target validation in public data**: Across **5,243** `CHEMBL2409` (`P34913`) activities, neither `MK-0557` nor any of its **7 ChEMBL analogs ≥ 0.70 Tanimoto** (or **12 ≥ 0.60**) has ever been tested on sEH/EPHX2. EuropePMC returned **0 hits** for `("MK-0557" OR "MK0557") AND (EPHX2 OR "epoxide hydrolase" OR sEH)`.
3. **Unpublished human PK & severe `NPY5R` selectivity hurdle**: Exact human `Cmax`, `AUC`, `t1/2`, and `fu` are absent from public literature and all 5 ClinicalTrials.gov records (`hasResults=False`). Equilibrium CNS `NPY5R` occupancy (90–98%) requires unbound `Cu ≈ 14.4–78.4 nM` (`Ki = 1.6 nM`). Unless sEH `IC50 ≤ 1–10 nM` (matching clinical urea benchmarks `EC5026` / `GSK2256294`), in vivo dosing will produce **complete chronic CNS NPY5R blockade** before achieving meaningful sEH engagement.
4. **Missing primary GLP tox/QT/DILI tables**: While clinical tolerability was clean, primary quantitative `hERG IC50`, `AMES`, thorough `QT/QTc`, `CYP` time-dependent inhibition, and `ALT/AST` shift datasets are **not publicly disclosed**—limiting safety-margin projection if potency forces dose escalation above `1–10 mg/day`.

---

## 2. Patent / Freedom-to-Operate (FTO) & Liability Matrix

| Dimension | Finding / Evidence | Risk Level | Verified Source(s) |
| :--- | :--- | :--- | :--- |
| **Composition-of-Matter IP** | Spiro-fused NPY5R antagonist genus (Banyu Pharmaceutical Co., Ltd.); `US6335345B1` filed `1999-08-20`, granted `2002-01-01` (expired ~2019–2020); `WO2001014376` (`WO01/14376`, ~2020–2021 expiry). | **LOW** | Google Patents (`US6335345B1`, `WO2001014376`) |
| **Secondary Method-of-Use IP (Oncology)** | `WO2009111868` / `US2011112102` (inv. Guohua Pan) & `EP2262499B1` (`EP09720807.8`, Univ. Health Network, filed `2009-03-10`, granted `2016-12-21`, nominal expiry `2029-03-10`, **lapsed `2017-03-10`** in checked national register). **Cancer only**—non-overlapping with EPHX2/aging. | **LOW** *(monitor US/CA family if exploring oncology)* | EuropePMC `SRC:PAT`; EU national register (`EP2262499B1`) |
| **sEH / EPHX2 / Aging IP** | **Zero** MK-0557 patents claiming `EPHX2`/sEH, inflammaging, or AD/longevity. Clinical sEH IP covers distinct ureas/amides (`EC5026`, `GSK2256294`); aging biomarker filings (e.g., `EP2773191A2`) do not claim MK-0557. Formal FTO opinion still needed for unindexed Merck formulation/polymorph continuations. | **LOW / CLEAR** | Google Patents; EuropePMC (`0` hits) |
| **Stereochemical Identity** | Docked/MD SMILES = **`CHEMBL4591460`** (*cis*, `/t14-,22+`, `XLOAEROZSA-N`), **not** `MK-0557` **`CHEMBL595573`** (*trans*, `/t14-,22-`, `CAJLXGCNSA-N`, `CAS 328232-95-7`). `CHEMBL4591460` has only 3 inactive SARS-CoV-2 rows. | **HIGH** | ChEMBL molfiles; DrugBank `DB12168`; `CHEMBL4495564`/`4495565` |
| **Primary Off-Target (`NPY5R`)** | `hNPY5R`: `Ki = 1.6 nM`, `IC50 = 1.259–1.3 nM` (`CHEMBL4561`); `rNPY5R`: `IC50 = 2.1 nM` (`CHEMBL2548`). Clinically benign for weight loss (`≤1.6 kg`), but unavoidable at `≥1 mg/day` unless sEH `IC50` is single-digit nM. | **HIGH** *(selectivity inversion)* | `PMID:19720539`, `PMID:20951033`, `PMID:22445286`, `PMID:17011500` |
| **Secondary Off-Targets (ChEMBL)** | `DRD3` (`CHEMBL234`): `73.22%` @ `10 µM`, **`Ki = 3,566.15 nM`** (`2,229×` vs NPY5R). `C5AR1` (`CHEMBL2373`): `49.53%` inhib @ `10 µM` (single-plate PRESTO-Tango, agonist 33% max). All other PDSP/GPCR screens negative (`<25%` @ `10 µM`, incl. `HTR2B` `17.48%`). | **LOW–MOD** *(relevant only if µM exposure)* | `CHEMBL5442175`, `CHEMBL5442219`, `CHEMBL5209801` |
| **Cardiotox / AMES / DILI / QT** | OpenTargets `drugWarnings: []`. No serious drug-related AEs reported across 52-wk Ph3 / 24-wk Ph2 (`PMID:17712121`). **Gap:** no public quantitative `hERG IC50`, `AMES`, `QTc`, `CYP` TDI, or `ALT/AST` shift data. | **MODERATE** *(data gap, not positive signal)* | OpenTargets; `PMID:17011500`, `17426325`, `17712121` |
| **Assay Interference / Cellular** | Manual inspection *(RDKit unavailable locally)*: **no classic PAINS** (no rhodanine, catechol, Michael acceptor, nitro, quinone, azo). Alerts: (a) **masked heteroarylamine** (`1-(2-F-phenyl)-1H-pyrazol-3-yl` amide; monitor amidase cleavage/bioactivation), (b) **azaphthalide spirolactone** (check aqueous/plasma hydrolysis & `pH 7.4` stability), (c) **`MBD4` `-61.47%`** fluorescence artifact (`594 nm`), (d) **flat 60h ER-phagy spike** (`114.2–114.5%` identically at `0.5/2.0/10 µM`, `0%` at `12–36 h`). | **MODERATE** *(verify non-fluorescent readout)* | `CHEMBL5665443`, `CHEMBL5724696` (`PMID:37558952`), `CHEMBL4689842` |

---

## 3. ChEMBL Close-Analog Selectivity & SAR (`≥ 0.70` Tanimoto)

`CHEMBL2409` (`EPHX2`, UniProt `P34913`, 555 aa) catalytic triad/oxyanion clamp comprises `Asp335` (nucleophile), `Tyr466` (proton donor), `His524` (proton acceptor), and `Tyr383` (binding site). Active-site MD contacts (`TYR383` 95.7%, `TYR466` 60.7%, `ASP335` 37.3%) are plausible *in silico* for a rigid carboxamide engaging the catalytic clamp, **but none of the 7 ChEMBL analogs ≥ 0.70 Tanimoto has been assayed against sEH**.

| ChEMBL ID | Tanimoto | Structural Change vs MK-0557 | `hNPY5R` Potency | ADME / Other Bioactivity | `CHEMBL2409` (sEH) |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **`CHEMBL595573`** *(MK-0557)* | 1.00 | *trans* (*2-F* phenylpyrazole amide) | `IC50 1.3 nM` / `Ki 1.6 nM` | `LogD 3.2`; rat hep `CL 9`; MDR1 `1.05` (h) / `1.74` (m) | **Not tested** |
| **`CHEMBL4591460`** *(task input)* | 1.00* | ***cis* diastereomer** (`/t14-,22+`) | **Not tested** | SARS-CoV-2 3CL-Pro `7.1%` @ 20 µM; Vero-E6 `0.16%` @ 10 µM | **Not tested** |
| `CHEMBL2016734` | 0.803 | **Urea** linker replacing amide | `Ki 849 nM` *(531× weaker)* | HLM/RLM tested (`CHEMBL2016500`) | **Not tested** |
| `CHEMBL595560` | 0.778 | Des-fluoro phenyl (`H`) | `IC50 2.3 nM` (`r`: `2.2 nM`) | `LogD 3.1`; rat hep `CL 20`; MDR1 `6.13`/`21.1`; `BPR 1.06` | **Not tested** |
| `CHEMBL595790` | 0.769 | *4-F* (para-fluoro) isomer | `IC50 0.92 nM` (`r`: `2.1 nM`) | `LogD 3.2`; rat hep `CL 7`; MDR1 `1.29`/`1.57`; rat `MED 1 mg/kg` | **Not tested** |
| `CHEMBL2016682` | 0.768 | *N*-Me reverse **urea** linker | `Ki 0.8 nM` | HLM `CLH < 7.0`; RLM `CLH 28.0` | **Not tested** |
| `CHEMBL594164` | 0.735 | *3-F* (meta-fluoro) isomer | `IC50 2.0 nM` | `LogD 3.4`; rat hep `CL 10`; rat CSF `0.077 µM` @ 10 mg/kg | **Not tested** |

*\*2D-topology Tanimoto = 1.00; distinct stereochemistry (`/t14-,22+` vs `/t14-,22-`). Note: `CHEMBL2016734` and `CHEMBL2016682` carry canonical sEH **urea** pharmacophores—ideal orthogonal controls if spiro-azaphthalide fits the sEH tunnel.*

**Physicochemical & Structural-Alert Profile (`CHEMBL595573`):** `MW = 406.42`, `ALogP = 3.60`, `LogD7.4 = 3.2`, `TPSA = 86.11 Å²`, `HBD = 1`, `HBA = 6`, `RTB = 3`, `Ro5 = 0`, `QED = 0.67` (CNS-competent, low P-gp efflux `1.05` human / `1.74` mouse). Key chemical liabilities: (i) **pyrazole-3-carboxamide** hydrolysis would liberate `1-(2-fluorophenyl)-1H-pyrazol-3-amine` (heteroarylamine bioactivation alert; check GSH trapping in HLM), and (ii) **lactone** stability in pH 7.4 buffer, plasma esterases, and cell media over 24–60 h must be confirmed via LC-MS (`60 h` flat `114%` ER-phagy shift in `CHEMBL5724696` warrants checking reporter/media degradation).

---

## 4. Clinical Trials, PK & Quantitative Free-Concentration (`Cmax,u`) Math

### 4.1 Verified Clinical Program (All `COMPLETED`, `hasResults=False`, Merck Sharp & Dohme LLC)

| Trial ID | Phase / Design | Dose / Duration | Enrollment & Key Outcome |
| :--- | :--- | :--- | :--- |
| `NCT00533598` (0557-006) | Ph2 (2002–2003) | Dose-ranging (obesity) | `n` not listed; informed `1 mg/day` selection (`PMID:17011500`) |
| `NCT00092859` (0557-011) | Ph3 (2003–2005) | `1 mg/day` PO × 52 wk | CT.gov `n=1,500` (`PMID:17011500`: `n=1,661`); clinically non-meaningful wt loss |
| `NCT00092872` (0557-012) | Ph3 (2003–2005) | `1 mg/day` PO × 52 wk post-VLCD | `n=359` rand./`502` enrolled; `+1.5` vs `+3.1 kg` (diff `1.6 kg`, `p=0.014`); null BP/lipids/insulin/QoL (`PMID:17426325`) |
| `NCT00533481` (0557-015) | Ph2 (2004) | `1 mg/day` + orlistat/sibutramine × 24 wk | `n=497`; null augmentation (`p≥0.25`); **no serious drug-related AEs** (`PMID:17712121`) |
| `NCT00482430` (0557-027) | Ph2 (2007–2008) | **`10 mg/day` QD × 15 wk** crossover | `n=50` schizophrenia CIAS; **10× higher chronic human dose anchor** (unpublished) |

### 4.2 Unbound Concentration & Selectivity Margin Calculations

Exact human `Cmax`, `AUC`, `t1/2`, and `fu` are **unpublished**. Using verified preclinical PK anchors (`CHEMBL1152582`, `CHEMBL2016500`, `MW = 406.42 g/mol`):
- **Rat `10 mg/kg PO` (2 h):** plasma `1,590 nM`, brain `2,150 nmol/g` (`Kp = 1.35`), CSF `152 nM` → `CSF/plasma = 0.096` (with low MDR1 efflux `1.05`/`1.74`, proxy **`fu ≈ 0.096`**, ~90% protein bound).
- **Rat `5 mg/kg BID`:** `Cu,brain / hNPY5R Ki = 20` → **`Cu,brain ≈ 32 nM`** (`CHEMBL2016500`).
- **Mouse ex vivo occupancy:** plasma `10–20 ng/mL` = **`24.6–49.2 nM` total**; at `fu = 0.096`, `Cu ≈ 2.4–4.7 nM` (`1.5–2.9×` `Ki`). *(Sensitivity: `fu = 0.05` → `1.2–2.5 nM`; `fu = 0.02` → `0.5–1.0 nM`.)*
- **Human `1 mg/day` PET-RO anchor** (`PMID:17011500` / `PMID:35744852` context): equilibrium occupancy requires $C_u = K_i \cdot \frac{RO}{1 - RO}$ → **90% RO requires `Cu ≈ 14.4 nM`**; **95% RO requires `30.4 nM`**; **98% RO requires `78.4 nM`**. Linear scaling to `10 mg/day` (`NCT00482430`) implies plausible peak/trough **`Cu ≈ 24–780 nM`** *(order-of-magnitude bound pending real human PK)*.

| Comparator / Hypothetical Target `IC50` | `Cmax,u` Benchmark (`nM`) | `Cmax,u / IC50` (1 mg/d est.) | `Cmax,u / IC50` (10 mg/d est.) | NPY5R `RO` at `IC50` | Translational Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **EC5026** (`CHEMBL4752759`, sEH `IC50 0.4 nM`, `Ki <0.05 nM`) | Clinical Ph1b | — | — | N/A | **Benchmark** (selective sEH) |
| **GSK2256294** (`CHEMBL3818875`, sEH `IC50 0.027–1.59 nM`) | Clinical Ph2 | — | — | N/A | **Benchmark** (selective sEH) |
| **TPPU** (`CHEMBL1258904`, sEH `IC50 3.7 nM`, `Ki 0.91 nM`) | Tool cmpd | — | — | N/A | **Preclinical gold standard** |
| **AR9281** (`CHEMBL436774`, sEH `IC50 7–15 nM`) | Ph2 (≥90% inh) | — | — | N/A | High-dose benchmark (250–500 mg) |
| MK-0557 **if** `sEH IC50 = 10 nM` | `14–78` (1 mg) / `140–780` (10 mg) | `1.4–7.8×` | `14–78×` | **86%** | Viable **dual** (chronic) |
| MK-0557 **if** `sEH IC50 = 100 nM` | `14–78` / `140–780` | `0.14–0.78×` | `1.4–7.8×` | **98.4%** | Marginal; high dose needed |
| MK-0557 **if** `sEH IC50 = 1,000 nM` (1 µM) | `14–78` / `140–780` | `0.01–0.08×` | `0.14–0.78×` | **99.8%** | **FAIL PK/PD** (+ DRD3/C5AR1 risk) |

*Chronic vs pulse feasibility:* `sEH` inhibition for inflammaging/neuroprotection requires **sustained trough target coverage** (`EET/DHET` restoration), favoring chronic QD dosing—not senolytic pulsing. Note also a minor source discrepancy: `PMID:19720539` abstract reports rat `MED = 1 mg/kg PO` whereas ChEMBL `CHEMBL1152582` records `MED = 3.0 mg/kg PO` (`43%` inh @ 1, `61%` @ 3, `83%` @ 10 mg/kg).

---

## 5. Decisive De-Risking Assay Plan & Go/No-Go Gates

1. **In silico fix (Day 1, $0):** Re-run Boltz-2 + 3×2 ns explicit-water MD on **authentic *trans* `MK-0557` (`CHEMBL595573`, `CAJLXGCNSA-N`)** side-by-side with *cis* **`CHEMBL4591460` (`XLOAEROZSA-N`)** to verify whether binding is stereospecific.
2. **Primary biochemical screen + artifact control:** Test authentic *trans* `MK-0557` (`CAS 328232-95-7`, LC-MS/NMR stereopurity verified) and *cis* `CHEMBL4591460` (if procurable) + urea analog `CHEMBL2016734` on **recombinant human `sEH/EPHX2` (`P34913`)** using a **non-fluorescent LC-MS/MS epoxide-to-diol turnover assay (`14,15-EET → 14,15-DHET`)** ± `0.01%` Triton X-100 (eliminates aggregation and fluorescence quenching) with `TPPU` or `GSK2256294` positive control.
3. **Counter-screens & stability:** Confirm `hNPY5R` functional `IC50` (cAMP) + **buffer/plasma lactone stability** (0–24 h LC-MS, plus `3-aminopyrazole` cleavage check).
4. **Go/No-Go Gates:**
   - **GO (promote to cellular/in vivo + GLP safety package):** `sEH IC50 ≤ 100 nM` (ideally `≤ 20 nM`), clean detergent sensitivity, intact lactone (`t1/2 > 24 h`), verified *trans* MD stability; subsequently run GLP `hERG`, `AMES`, `CYP3A4/2D6` TDI + GSH trapping, human `fu`/microsomal `CL`, and repeat `U2OS` ER-phagy orthogonally (LC3-II/FAM134B blot).
   - **KILL:** `sEH IC50 > 500 nM` (unbridgeable `Cmax,u` deficit vs `1.6 nM` `NPY5R` and uncompetitive with `0.03–3.7 nM` clinical sEH benchmarks).