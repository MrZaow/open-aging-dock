<!-- task_key=pk_cmax_audit:ephx2_CHEMBL6067964 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 10 `pk_cmax_audit`: XILMENOLONE (`CHEMBL6067964`) vs. EPHX2 (sEH)

## 1. Executive Summary & Audit Verdict

**Verdict: `PK_SAFETY_BLOCK`**

**Xilmenolone** (`CHEMBL6067964`, PubChem `CID 139407748`, `CAS 2368807-26-3`, `UNII 6B3TGU8JKY`, `DB21540`) is an investigational, **Phase 2 oral neuroactive steroid and potent positive allosteric modulator (PAM) of the GABA_A receptor** (`IC50 = 8.2 nM` / `0.0082 µM`, `PubChem AID 2284485`), **not** an approved drug and **not** a validated inhibitor of **Soluble epoxide hydrolase (sEH / `EPHX2`, UniProt `P34913`, `CHEMBL2409`)**. Zero published `EPHX2` binding or inhibition records exist in ChEMBL/PubChem.

This audit identifies two compounding, disqualifying barriers for chronic systemic aging/longevity repurposing against `EPHX2`:

1. **Sub-therapeutic unbound exposure at clinical oral doses:** No FDA/EMA label or PubMed PK paper indexes the INN *xilmenolone* directly. Patent ownership (`US12590118-B2`, Example 40; `WO2019154257-A1`; `WO2021023213-A1`) maps unambiguously to **Shanghai Hansoh Biomedical Co.** Using Jiangsu Hansoh's sole disclosed Phase 2 oral GABA_A PAM in MDD/PPD (**`HS-10353`**, `PMID:42169103`, `NCT05195203`, `NCT05938179`, `NCT05937867`) as a **sponsor-matched translational proxy** (explicitly noting that public sources do not formally equate the code `HS-10353` with the INN *xilmenolone*), steady-state fasting dosing at `50 mg QD` produces `Css,max = 197.8 ng/mL` (`466.95 nM` total). Applying structural-class plasma protein binding (`PPB >99.5%` / `fu < 0.005` for zuranolone `NDA217369`; `~99%` / `fu ≈ 0.01` for ganaxolone `NDA215904`) yields **`Cmax,u = 2.33–4.67 nM`**, which is **21×–43× below** a hypothetical `100 nM` `EPHX2` `IC50`, **214×–428× below** `1 µM`, and **2,142×–4,283× below** `10 µM`. Fasting oral absorption also saturates above `45–50 mg` (BCS Class II).
2. **Insurmountable mechanism-based CNS safety block (`PK_SAFETY_BLOCK`):** Even if lipid-based formulation or high-fat food (`4.3×` `Cmax` lift per zuranolone `NDA217369`) raised `Cmax,u` by `20×–40×` to engage a putative `100 nM` `EPHX2` `IC50`, unbound drug levels would reach **`12.2×` (at `100 nM`) to `1,220×` (at `10 µM`) above its experimental `8.2 nM` GABA_A receptor `IC50`**. The FDA-approved direct analog **zuranolone (`Zurzuvae`, `NDA217369`)** carries a **Boxed Warning** (CNS depression / impaired driving ≥12 h), **Schedule IV** controlled-substance abuse liability, **embryo-fetal toxicity**, and restricts therapy to **14 days**. Consequently, `xilmenolone` **cannot** be dose-escalated or lipid-boosted for chronic geroprotective `EPHX2` inhibition.

---

## 2. Chemical Identity, Structural Verification & Regulatory Discrepancies

| Field | Verified Value | Source / Audit Note |
| :--- | :--- | :--- |
| **INN** | `xilmenolone` (`xilmenolonum`), Recommended INN List 89 (2023); Proposed List 127 (2022) | WHO Drug Info Vol. 36(2):528 (2022); Vol. 37(1):242 (2023) |
| **IUPAC / INN Name** | `1-(3α-hydroxy-3β,15β-dimethyl-20-oxo-19-nor-5β-pregnan-21-yl)-1H-pyrazole-3-carbonitrile` | Verified visually vs. WHO RL89 structure diagram (p. 242) & SMILES |
| **Identifiers** | `CHEMBL6067964`, `CID 139407748`, `UNII 6B3TGU8JKY`, `CAS 2368807-26-3`, `DB21540`, `NCI-C190360`, `CHEBI:759890`, `BDBM801112`, `HY-147421` | ChEMBL, PubChem, NCI Thesaurus (`C190360`), MCE |
| **InChIKey / Formula** | `CYFXJTXRUOTXDL-GNBMMUGASA-N` / `C26H37N3O2` | PubChem / ChEMBL |
| **MW / Physicochemistry** | `423.60 g/mol`, `XLogP 5.1` (PubChem) / `ALogP 4.59` (ChEMBL), `TPSA 78.91 Å²`, `HBD 1`, `HBA 4–5`, `RTB 3`, `QED 0.77`, `Ro5 viol. 0` | High lipophilicity predicts extensive PPB & BCS II solubility limits |
| **Key Patents (Assignee)** | `US12590118-B2` (Ex. 40, *"Salt and crystal form of steroid derivative regulator"*), `WO2019154257-A1`, `WO2021023213-A1`, `US12139508-B2`, `EP3750908-A1`, `EP4011897-A1`, `CN110709409-A` | **Shanghai Hansoh Biomedical Co.** (BindingDB patent index; PubChem xrefs) |
| **Development Phase** | `max_phase = 2.0` (`dosed_ingredient = false`, `first_approval = null`) | ChEMBL / NCI (`Agent Affecting Nervous System`, `C78272`) |
| **Verified Primary Target** | **GABA_A receptor** (rat cortical membrane, ³⁵S-TBPS binding, 5 µM GABA): **`IC50 = 8.2 nM` (`0.0082 µM`)** | `PubChem AID 2284485` / `BindingDB_13516_1`, UniProt `P62813`, `US12590118-B2` |
| **EPHX2 Bioactivity** | **0 records** (not screened or inactive) | ChEMBL (`CHEMBL2409`, UniProt `P34913`) & PubChem |

**Data-hygiene flags resolved:**
- **Regioisomer drift:** Some vendor/CAS synonyms (e.g., ChemicalBook `CB312008048`) mislabel `2368807-26-3` as `pyrazole-4-carbonitrile` (confusing it with zuranolone). Both the canonical SMILES (`n2ccc(C#N)n2`) and the WHO RL89 chemical diagram confirm **xilmenolone is the `1H-pyrazole-3-carbonitrile` regioisomer** bearing an extra `15β-methyl` substituent.
- **CAS indexing caveat:** In WHO PL127 (`p. 528`), `2639319-18-7` appears immediately above `xilmenolonum` and `2368807-26-3` beneath `C26H37N3O2` (above `xininuradum`). PubChem maps `2368807-26-3` to `CID 139407748` (xilmenolone), `2365178-28-3` to `xininurad` (`CID 139329673`), and returns 404 for `2639319-18-7`.

---

## 3. Clinical Pharmacokinetic Parameter Table (Proxy + Approved Analogs)

*Caveat on source attribution:* Direct human PK data published specifically under the INN **xilmenolone** are **not available** in FDA/EMA labels, DailyMed, or PubMed/EuropePMC (0 hits). Table 1 integrates (a) **sponsor-matched proxy `HS-10353`** (`PMID:42169103` / `PMC13374185`, *BMC Med* 2026; Jiangsu Hansoh's sole Phase 2 oral GABA_A PAM; formal INN-to-code disclosure pending) and (b) **structurally homologous FDA-approved oral neurosteroids** (`zuranolone`, `NDA217369`; `ganaxolone`, `NDA215904`).

| PK Parameter | Xilmenolone (Direct) | `HS-10353` Proxy — `50 mg QD` Day 7 Fasted (`NCT05195203`, `PMID:42169103`) | Zuranolone — `50 mg QD` (`Zurzuvae`, `NDA217369`) | Ganaxolone — up to `600 mg TID` (`Ztalmy`, `NDA215904`) |
| :--- | :--- | :--- | :--- | :--- |
| **Molecular Weight / XLogP / TPSA** | `423.60` / `5.1` / `78.9 Å²` | NR (BCS Class II, low aqueous solubility) | `409.6` / `4.5` / `78.9 Å²` | `332.5` / `5.0` / `37.3 Å²` |
| **Clinical Regimen** | None approved (ChEMBL Phase 2) | `30` or `50 mg` PO capsules, QN × 14 d (Phase 2) | `50 mg` PO QD at bedtime × 14 d w/ fat meal | `50–600 mg` PO TID (max `1,800 mg/d`) w/ food |
| **Absolute Bioavailability (`%F`)** | Not reported | Not reported; fasting absorption saturates `>45–50 mg` | Not evaluated (FDA label 12.3) | Not reported (low/poorly soluble) |
| **Food Effect** | Not reported | Fasted only in Ph1 (`≥10 h` fast); BCS II implies positive food effect | Low-fat: `Cmax 3.5×`, `AUC 1.8×`; High-fat: `Cmax 4.3×`, `AUC 2.0×` | High-fat: `Cmax 3×`, `AUC 2×` |
| **`Tmax` (h)** | NR | `3.0 h` median (range `1.5–6.0 h`) | `5–6 h` | `2–3 h` |
| **`Cmax,total` (`ng/mL` / `nM`)** | NR | `197.8 ng/mL` (SD `61.0`) / **`466.95 nM`** (`0.467 µM`)* | NR in OpenFDA 12.3 extract | NR in OpenFDA 12.3 extract |
| **`Css,av` / `Css,min` (`ng/mL` / `nM`)** | NR | `123.9` (`292.49 nM`) / `90.94` (`214.68 nM`)* | NR (steady state Day 3–5, `Rac ≈ 1.5×`) | NR |
| **`AUCss,0–τ` (`h·ng/mL`)** | NR | `2,973` (SD `1,119`); `RAUC = 2.57`, `RCmax = 2.65` | Dose-proportional `30–60 mg` fed | Linearized w/ food |
| **`t1/2` (h)** | NR | `17.83 h` (MAD `17.11–19.26 h`; SAD `14.45–21.80 h`) | `19.7–24.6 h` | `34 h` |
| **`CLss/F` / `Vd/F`** | NR | `19.44 L/h` (`SAD 11.4–27.1 L/h`) / `SAD 209–642 L` | `33 L/h` / `>500 L` | Extensive distribution |
| **Plasma Protein Binding (`PPB`) / `fu`** | NR (est. `≥99–99.5%`, `XLogP 5.1`) | NR (not disclosed in `PMID:42169103`) | **`>99.5%` (`fu < 0.005`)**; B/P `0.54–0.58` | **`~99%` (`fu ≈ 0.01`)** |
| **`Cmax,u` (estimated `nM`)** | **Est. `2.33–4.67 nM`** (`fu 0.005–0.01`) | **`2.33 nM`** (`fu=0.005`) / **`4.67 nM`** (`fu=0.01`)* | Low single-digit nM class window | Low-to-mid single-digit nM |
| **Metabolism / Excretion** | NR | NR | Primary **`CYP3A4`**; no circulating metabolite `>10%`; 45% urine / 41% feces (`<2%` parent) | **`CYP3A4/5, 2B6, 2C19, 2D6` + `UGT1A3/1A6/1A9/2B7/2B15`**; 55% feces / 18% urine |
| **BBB / CNS Penetration** | High (CNS PAM, `TPSA 78.9 Å²`, `HBD 1`) | Active CNS engagement (`HAM-D17 -4.7`, somnolence) | High CNS penetration (driving impairment Boxed Warning) | High CNS penetration (antiseizure, CDKL5) |

*\*Molar conversions assume `MW = 423.60 g/mol` (xilmenolone) applied to `HS-10353` mass concentrations.*

**Dose-response & absorption saturation (`PMID:42169103`, Tables 5–6):**
- **SAD (fasted, healthy adults, `n=6`/cohort):** `Cmax` = `16.50` (`2 mg`), `35.83` (`6 mg`), `32.52` (`15 mg`), `77.27` (`30 mg` daytime), `91.65` (`30 mg` nighttime), `91.33` (`45 mg`), **`90.32 ng/mL` (`55 mg`)**.
- **MAD (fasted, MDD patients, `n=9`/cohort, Day 7):** `Css,max` = `74.44` (`15 mg`), `112.6` (`30 mg`), **`197.8` (`50 mg`)**, **`160.7 ng/mL` (`65 mg`)**. Exposure drops at `>45–50 mg` fasted due to BCS Class II solubility-limited absorption saturation.

---

## 4. Quantitative Free-Concentration Math & Target-Engagement Audit

Formula:
`Cmax,total [nM] = (Cmax,total [ng/mL] / 423.60 [g/mol]) × 1,000`  
`Cmax,u [nM] = Cmax,total [nM] × fu`

For the Phase 2 clinical dose (`HS-10353` `50 mg QD` Day 7 fasted):
- `Cmax,total = (197.8 / 423.60) × 1,000 = 466.95 nM` (`0.467 µM`)
- `fu = 0.005` (zuranolone `>99.5%` PPB benchmark): `Cmax,u = 466.95 × 0.005 = 2.33 nM` (`0.00233 µM`)
- `fu = 0.010` (ganaxolone `~99.0%` PPB benchmark): `Cmax,u = 466.95 × 0.010 = 4.67 nM` (`0.00467 µM`)
- `fu = 0.020` (conservative high-`fu` sensitivity): `Cmax,u = 466.95 × 0.020 = 9.34 nM` (`0.00934 µM`)

| Scenario (all vs. `MW 423.60`) | `fu` Assumption | `Cmax,u` (`nM`) | vs. `GABA_A` `8.2 nM` | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`50 mg QD` fasted (`197.8 ng/mL`)** | **`0.005` (primary)** | **`2.33 nM`** | `0.285×` | **`0.023×`** (43× below) | **`0.0023×`** (428× below) | **`0.00023×`** (4,283× below) |
| **`50 mg QD` fasted (`197.8 ng/mL`)** | **`0.010` (primary)** | **`4.67 nM`** | `0.569×` | **`0.047×`** (21× below) | **`0.0047×`** (214× below) | **`0.00047×`** (2,142× below) |
| `50 mg QD` fasted (`Css,min 90.94 ng/mL`) | `0.005 / 0.010` | `1.07 / 2.15 nM` | `0.131 / 0.262×` | `0.011 / 0.022×` | `0.0011 / 0.0022×` | `0.00011 / 0.00022×` |
| `50 mg QD` fasted (sensitivity) | `0.020` | `9.34 nM` | `1.139×` | `0.093×` | `0.0093×` | `0.00093×` |
| `65 mg QD` fasted (`160.7 ng/mL`, sat.) | `0.005 / 0.010` | `1.90 / 3.79 nM` | `0.231 / 0.463×` | `0.019 / 0.038×` | `0.0019 / 0.0038×` | `0.00019 / 0.00038×` |
| Hypothetical `4.3×` high-fat fed (`850.5 ng/mL`) | `0.005 / 0.010` | `10.04 / 20.08 nM` | **`1.22 / 2.45×`** | `0.100 / 0.201×` | `0.010 / 0.020×` | `0.0010 / 0.0020×` |
| *Unrealistic bound (`fu = 1.0`, ignores PPB)* | *`1.000`* | *`466.95 nM`* | *`56.9×`* | *`4.67×`* | *`0.467×`* | *`0.047×`* |

**Selectivity inversion:** To achieve merely `1× IC50` unbound coverage on `EPHX2`, `Cmax,u` would have to exceed xilmenolone's measured `GABA_A` `IC50` (`8.2 nM`) by **`12.2×` (`100 nM`)**, **`122×` (`1 µM`)**, or **`1,220×` (`10 µM`)**. Even under a hypothetical `4.3×` food-boosted `Cmax`, `Cmax,u` (`10–20 nM`) crosses into supra-`IC50` GABA_A territory (`1.2–2.4×`) while remaining **5×–10× short of `100 nM` `EPHX2`**.

---

## 5. Safety Profile, ClinicalTrials.gov Audit & `EPHX2` Benchmarks

**Safety liabilities blocking chronic repurposing:**
- **CNS depression / driving impairment:** `HS-10353` MAD (`NCT05195203`) showed somnolence in `3/9 (33.3%)` MDD patients at `50 mg QD` (`8.3%` overall vs. `16.7%` placebo, mild–moderate). Approved analog zuranolone (`NDA217369`) carries a **Boxed Warning** prohibiting driving/hazardous tasks for ≥12 h post-dose, produces measurable cognitive decline exacerbated by ethanol/alprazolam (`PMID:39394685`), and is **Schedule IV** (abuse/dependence).
- **Hepatic & hematologic signals (short-term Phase 1):** Mild reversible ALT/AST elevations (`<2× ULN`, incl. 1 investigator-termed mild "hepatic failure", ALT `63 U/L`, AST `47 U/L`, resolved in 9 d) and WBC decrease (`3/36`, `8.3%`, vs. `0` placebo) in `PMID:42169103`.
- **Embryo-fetal toxicity:** Zuranolone FDA Warning 5.4; precludes unmonitored broad chronic use in reproductive-age populations.

**ClinicalTrials.gov & Aging/Inflammation Landscape:**
- **Xilmenolone (INN / CAS / UNII):** **0** registered studies on ClinicalTrials.gov.
- **Hansoh `HS-10353` (sponsor-matched proxy):** 3 studies — `NCT05195203` (Phase 1, Completed, MDD/HV, `n=96`), `NCT05938179` (Phase 2, Unknown, MDD, `n=144`), `NCT05937867` (Phase 2, Unknown, PPD, `n=96`). **Zero** aging, longevity, Alzheimer's, Parkinson's, metabolic, or systemic inflammation trials. Note `PMID:40735218` (*Front Psychiatry* 2025) counts 8 Chinese trial registrations (`chinadrugtrials.org.cn`) for `HS-10353` in depression.
- **True `EPHX2` / sEH clinical benchmarks** (for geroscience context, `PMID:42867612`, `PMID:43121311`, `PMID:42903448`, `PMID:42941766`):
  - **`GSK2256294`** (`CHEMBL3818875`): human `EPHX2 IC50 = 0.027 nM` (`CHEMBL4043306`), `t1/2 = 25–43 h`, `2–20 mg QD` achieves up to `99.8%` sEH inhibition without CNS sedation (`PMID:26620151`; `NCT01762774`, `NCT02006537`, `NCT02262689`, `NCT03318783`, `NCT03486223`).
  - **`EC5026`** (`CHEMBL4752759`): human `EPHX2 Ki < 0.05 nM` (`CHEMBL4699543`), `t1/2 = 41.8–59.1 h`, fed `+66% Cmax / +53% AUC` (`PMID:39300734`; `NCT04228302`, `NCT04908995`, `NCT06089837`, `NCT06438471`, `NCT07142044` Phase 1/2 Parkinson's disease, `NCT07694544`).
  - **`AR9281`** (`CHEMBL436774`): human `EPHX2 IC50 = 7.0 nM` (`CHEMBL1146911`; `NCT00847899` Phase 2 hypertension/IGT).

---

## 6. Conclusion & Translational Recommendation

**Stop / Deprioritize (`PK_SAFETY_BLOCK`).** Xilmenolone combines (i) **zero experimental `EPHX2` evidence**, (ii) **inadequate predicted unbound exposure** (`Cmax,u ≈ 2.3–4.7 nM`, 21×–4,283× below `100 nM–10 µM`) capped by BCS Class II fasting absorption saturation (`>45–50 mg`), and (iii) an **unresolvable `8.2 nM` GABA_A PAM off-target safety block** (Boxed-Warning CNS depression, Schedule IV abuse liability, embryo-fetal risk). For `EPHX2`-targeted aging or neuroinflammation programs, **deprioritize neurosteroids** and evaluate **dedicated sub-nanomolar non-CNS-depressant sEH inhibitors** (`EC5026`, `GSK2256294`).