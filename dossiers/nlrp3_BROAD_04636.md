# Tier 1 Primary Audit — Vorapaxar (`BROAD_04636`) vs. NLRP3 (`CHEMBL1741208`)

**Task ID:** `nlrp3_BROAD_04636` | **Audit Verdict:** `REJECTED_CLINICAL_SAFETY` | **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (neither chronic daily nor intermittent pulse suitable in humans without PAR-1/hemostasis decoupling)

---

## 1. Executive Summary

Vorapaxar (`CHEMBL493982`; sulfate salt `CHEMBL2107386`, former brand **Zontivity**) is a first-in-class, orally active, himbacine-derived PAR-1 antagonist (`Ki = 8.1 nM`, `CHEMBL3974`) approved by the FDA in May 2014 (`NDA 204886`) for secondary prevention of thrombotic events post-MI or in PAD, **withdrawn in the EU in June 2017** (`EMA/733103/2014`), and **listed as Discontinued in the US** (`NDA 204886`, Drugs@FDA, no generic ANDAs).

Despite a strong consensus docking score (`-9.659 kcal/mol`) in the NLRP3 NACHT/Walker A region, vorapaxar is **rejected as a direct NLRP3 repurposing candidate for aging** on three converging pillars:

1. **Disqualifying clinical safety & irreversibility:** FDA **Boxed Warning** for intracranial hemorrhage (ICH) and fatal bleeding; Phase 3 **TRACER** (`NCT00527943`, `N = 12,944`) terminated early for bleeding excess (hemorrhagic stroke HR `2.74`); effectively irreversible platelet inhibition (~`50%` persisting **4 weeks** post-stop) with **no antidote** (dialysis and platelet transfusion ineffective).
2. **Severe free-concentration mismatch:** At the approved `2.08 mg QD` dose (`≥99%` plasma protein bound, `fu ≤ 0.01`), derived steady-state unbound exposure (`Cavg,u,ss ≤ 0.43–1.15 nM`; capped `Cmax,u,ss ≈ 0.5–1.3 nM`) is **`~83- to 193-fold` below** even the optimistic docking-derived `Kd,pred = 83.2 nM` (298.15 K) and **`≥1,000-fold` below** realistic µM cellular potencies. Dose escalation is blocked by on-target PAR-1 saturation at `2.08 mg QD`.
3. **Lipophilic docking pose & PAR-1 mechanistic confound:** Only **1/14 polar contacts** with `cLogP = 5.63` (1 Lipinski Ro5 violation) and low similarity to canonical NLRP3 inhibitors (`max_tanimoto = 0.2283`), lacking any diarylsulfonylurea/sulfoximine Walker A clamp. While zero ChEMBL or title-level literature evidence supports direct NLRP3 binding, vorapaxar **is** already published as a **PAR-1–dependent senolytic** in aged/NASH liver fibrosis (`PMID:37169907`; `PMID:37036206`), creating an immediate pathway confound for phenotypic inflammasome screens.

---

## 2. Compound Identity, Physicochemical Profile & Market Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Name / Synonyms | Vorapaxar; SCH 530348; MK-5348; Zontivity | DailyMed SPL / ChEMBL |
| CAS Numbers | `618385-01-6` (free base); `705260-08-8` (sulfate) | Wikidata / EuropePMC |
| Database IDs | `CHEMBL493982` / `CHEMBL2107386`; PubChem `10077130` / `10077129`; `DB09030`; UNII `ZCE93644N2` / `IN66038E6C` | ChEMBL / Wikidata |
| InChIKey | `ZBGXUVOIWDMMJE-QHNZEKIYSA-N` | Wikidata |
| Formula / MW | `C29H33FN2O4` (`492.59 Da` base); `∙H2SO4` (`590.7 Da` salt) | ChEMBL / FDA SPL §11 |
| Physicochemistry | `ALogP = 5.63` (**Ro5 violation: 1**); `TPSA = 77.52 Å²`; `HBD = 1`, `HBA = 5`, `RotB = 5`; `QED = 0.5476` (ChEMBL `0.55`) | ChEMBL `CHEMBL493982` / Task |
| Solubility | Free sulfate freely soluble in methanol; slightly soluble in pH 1 aqueous media; solubility decreases with rising pH | FDA SPL §11 |
| US FDA Status | `NDA 204886` approved `2014-05-08` (Rx-only); **Discontinued** (Key Therapeutics; `reference_standard: No`; **no generics/ANDAs**) | OpenFDA Drugs@FDA |
| EU EMA Status | Authorized `2015-01-19` (`EMA/733103/2014`); **Withdrawn `2017-06-23`** by EC at MSD request (commercial reasons) | EMA EPAR |
| OTC / Lab Access | **Not OTC / no cheap generic.** Research chemical only (fine-chemical vendors via CAS `618385-01-6` / `705260-08-8`) | OpenFDA / EMA |

---

## 3. Novelty, Pathway Confounds & Structural Docking Assessment

### 3.1 Literature Novelty Check (EuropePMC & ChEMBL)
- **Direct NLRP3 binding/inhibition:** **0 records** in ChEMBL for `CHEMBL493982` vs. `CHEMBL1741208` (`NLRP3_HUMAN`, UniProt `Q96P20`) and **0 title hits** in EuropePMC for `(vorapaxar OR "SCH 530348") AND (NLRP3 OR inflammasome OR pyroptosis)`. Broader full-text search returned 64 hits, driven by reviews and upstream PAR-1–NLRP3 signaling rather than direct vorapaxar–NLRP3 engagement.
- **Aging & senescence precedent (critical finding):** Two 2023 studies already established vorapaxar as a **senolytic/anti-fibrotic agent via THBD–PAR-1 signaling**, not NLRP3:
  - *Cell Research* (`PMID:37169907`, `10.1038/s41422-023-00820-4`): Thrombomodulin (THBD) stabilizes pro-survival endosomal PAR-1 signaling in senescent cells; vorapaxar ablates senescent cells and alleviates age-related liver fibrosis.
  - *Hepatology* (`PMID:37036206`, `10.1097/hep.0000000000000401`): Vorapaxar targets "undead" senescent hepatocytes via THBD–PAR-1 and ameliorates NASH/fibrosis in murine models.
- **Upstream PAR-1–inflammation/NLRP3 crosstalk:**
  - Renal epithelial injury (`PMID:42815856`, 2026): Both *F2R*/PAR-1 knockdown and vorapaxar attenuated venom-induced PAR-1–NLRP3–IL-1β activation.
  - Atherosclerosis (`PMID:34944024`, 2021): Vorapaxar reduced plaque-infiltrating leukocytes, oxLDL uptake, and shifted macrophages toward M2 in *ApoE* KO mice, showing platelet-independent vascular anti-inflammatory effects.
  - **Human endotoxemia (`NCT02875028`, `PMID:29864779`, `N = 16`):** Single/split `10–20 mg` loading dose (>80% TRAP inhibition) cut LPS-induced TNF-α by `66%`, IL-6 by `50%`, CRP by `23%`, F1+2 by `27%`, vWF by `29%`, and sE-selectin by `30%`.
  - **Human chronic HIV inflammation (`NCT02394730`, ADVICE, `PMID:30257802`, `N = 65`):** `2.5 mg` sulfate QD × 12 weeks produced **no significant change in D-dimer** (`-0.02 log10 ng/mL`, 95% CI `-0.10` to `0.05`, `p = 0.56`) alongside **25 bleeding events** (23 mild, 1 moderate, 1 severe).
  - **Phase 2/3 systemic biomarkers (FDA SPL §12.2):** No meaningful reductions in P-selectin, sCD40L, or hs-CRP in patients.

**Translational implication:** Any IL-1β/pyroptosis readout in PAR-1–expressing macrophages or hepatocytes cannot distinguish direct NLRP3 inhibition from upstream PAR-1 blockade without orthogonal *F2R* KO and direct binding assays (SPR/DSF/BRET).

### 3.2 Docking Pose vs. Canonical NLRP3 NACHT Pocket
- **Predicted binding:** `consensus = -9.659 kcal/mol` (`conf1 = -9.902`, `conf2 = -9.417`), **14 contacts**, **1 polar contact**, `max_tanimoto = 0.2283`.
- **Structural context:** Contact residues (`ALA227_A`, `ALA228_A`, `PRO352_A`, `MET408_A`, `ILE411_A`, `THR439_A`, `PHE575_A`, `ARG578_A`, `GLN624_A`, `SER626_A`) map to the canonical **NACHT domain** (UniProt `Q96P20`, aa `220–536`) overlapping the **Walker A motif** (`aa 226–234`) targeted by MCC950/CRID3 (`PMID:31525186`; cryo-EM `PDB:7PZC`, 3.9 Å; X-ray `PDB:7ALV`, 2.835 Å).
- **Medicinal-chemistry critique:** Only **1/14 polar contacts** for a rigid, highly lipophilic himbacine scaffold (`ALogP = 5.63`) strongly suggests **entropy/desolvation-biased hydrophobic packing** rather than genuine Walker A hydrogen-bond networking (MCC950 anchors `ALA227/ALA228` and `ARG578` electrostatically via its sulfonylurea anion). No experimental MD (`md_verdict: null`) is available.

---

## 4. ChEMBL Pharmacology & Off-Target Safety Matrix (`CHEMBL493982`)

258 bioactivity records fetched (`0` on `CHEMBL1741208` NLRP3; ChEMBL `drug_warnings: []` despite FDA BBW).

| Target (`ChEMBL ID`) | Organism | Metric & Value | `pChEMBL` | Doc / Notes | Free-Exposure Margin (`Cmax,u ≤ 1 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PAR-1** (`CHEMBL3974`) | Human | **`Ki = 8.1 nM`** (`1.1–13 nM`); `IC50 = 25–47 nM` | `7.33–8.96` | `CHEMBL1150318` (`PMID:18447380`); `CHEMBL1268933` (`8.0 nM`); `CHEMBL3108665` (`8.5 nM`) | **≤0.12×** (saturated via slow off-rate; `PMID:23222541`, `PMID:26022529`) |
| PAR-2/3/4 (`5963`/`5477`/`4691`) | Human | Inactive / selective for PAR-1 | — | `CHEMBL1150318`; `PMID:26022529` | Selective |
| **Mu-opioid MOR** (`CHEMBL233`) | Human | `AC50 = 820.2 nM` | `6.09` | `CHEMBL5291721` safety panel | `~820×` |
| **VMAT** (`CHEMBL4828`) | Rat | `AC50 = 1,300 nM` | `5.89` | `CHEMBL5291721` | `~1,300×` |
| **BSEP** (`CHEMBL6020`) | Human | `AC50 = 2,200 nM` | `5.66` | `CHEMBL5291721` (cholestatic DILI liability if escalated) | `~2,200×` |
| **Adenosine A3** (`CHEMBL256`) | Human | `AC50 = 2,429 nM` | `5.62` | `CHEMBL5291721` | `~2,429×` |
| **hERG** (`CHEMBL240`) | Human | **`AC50 = 3,900 nM`** | `5.41` | `CHEMBL5291721` (TQT negative up to 48× RHD) | `~3,900×` |
| **NET** (`CHEMBL222`) | Human | `AC50 = 4,555.3 nM` | `5.34` | `CHEMBL5291721` | `~4,555×` |
| **GPR183** (`CHEMBL3259470`) | Human | `IC50 = 4,765.2 nM` | `5.32` | `CHEMBL5442687` | `~4,765×` |
| **GPR35** (`CHEMBL1293267`) | Human | `IC50 = 7,574 nM` | `5.12` | `CHEMBL5442687` | `~7,574×` |
| **NLRP3** (`CHEMBL1741208`) | Human | **Not tested (0 hits)** | — | Predicted `Kd = 83.2 nM` (298 K) | **0.005–0.012× (83–193× below)** |

*Preclinical PK benchmark (`CHEMBL1150318`):* Rat `F = 33%`, `t1/2 = 5.1 h`, `Cmax = 670 nM`; Rhesus monkey `F = 86%`, `t1/2 = 13.0 h`, `Cmax = 1,300 nM`.

---

## 5. Human Pharmacokinetics, Metabolism & Free-Concentration Math

| Parameter | Human Value (RHD = `2.08 mg` base / `2.5 mg` sulfate PO QD) | Primary Source |
| :--- | :--- | :--- |
| Oral Bioavailability (`%F`) | **`~100%`** (microdosing study); `Tmax = 1 h` (range 1–2 h fasted) | FDA SPL §12.3 (`f2abe3ed`) |
| Food Effect | High-fat meal: no meaningful AUC change; `Cmax -21%`; `Tmax +45 min` | FDA SPL §12.3 |
| Distribution (`Vd`) & PPB (`fu`) | **`Vd = 424 L`** (95% CI `351–512 L`); **`≥99%` bound** (`fu ≤ 0.01`, albumin) for parent & M20 | FDA SPL §12.3 |
| Metabolism (First-Pass/Hepatic) | **CYP3A4** (major) & **CYP2J2**; active metabolite **M20** (SCH 2046273, ~`20%` of parent AUC); excreted amine **M19** (ketoconazole HLM `IC50 = 0.73 µM`, `89%` inhib.) | FDA SPL §12.3; `PMID:20926621` |
| Excretion / Mass Balance | `84%` total recovery over 6 weeks: **`58%` feces, `25%` urine**; no unchanged drug in urine | FDA SPL §12.3 |
| Half-Life & Accumulation | **Effective `t1/2 = 3–4 days`**; **terminal `t1/2 = 8 days`** (5–13 d; M20 similar); steady-state by **Day 21**, **5–6× accumulation** | FDA SPL §12.3; `PMID:25138682` |
| PD Offset | `≥80%` TRAP inhibition in 1 week; **`~50%` inhibition persists 4 weeks post-stop** | FDA SPL §12.2 |
| CNS / BBB Penetration | **Not quantified in FDA label** (no human CSF `Kp,uu`); high `PPB (≥99%)` & `ALogP 5.63` limit free brain exposure, though PAR-1 is neuronal and ICH occurs in CNS | FDA SPL §12.1, §12.3 |
| Transporter / CYP DDI | Weak intestinal P-gp inhibitor (digoxin unaffected); no clinically relevant CYP/OATP/BCRP/OAT/OCT inhibition; **avoid strong CYP3A inhibitors/inducers**; no DDI with prasugrel (`PMID:28403576`) | FDA SPL §5.2, §7.1, §12.3 |

### Explicit Free-Concentration (`Cmax,u` vs. `Kd,pred` / `IC50`) Math
DailyMed SPL XML omits the numeric `Cmax,ss` (embedded inside figure images), so steady-state concentration is bounded transparently from verified FDA label parameters (`D = 2.08 mg = 2,080 µg`, `F ≈ 1.0`, `Vd = 424 L`, `MW = 492.59 Da`, `τ = 24 h`, `fu ≤ 0.01`):

- Using **effective `t1/2 = 3–4 d` (`72–96 h`)**: `CL/F = ln(2)/t1/2 × Vd = 3.06–4.08 L/h` → `AUCτ,ss = 510–680 ng·h/mL` → `Cavg,ss = 21.2–28.3 ng/mL = 43.1–57.5 nM` → **`Cavg,u,ss ≤ 0.43–0.57 nM`**. (Even using terminal `t1/2 = 8 d`, `CL/F = 1.53 L/h` → `Cavg,ss = 56.6 ng/mL = 114.9 nM` → `Cavg,u,ss ≤ 1.15 nM`.)
- Assuming peak-to-trough ≤ `2×`, realistic steady-state **`Cmax,u,ss ≤ ~1.0 nM`** (single `40 mg` loading dose / `424 L` = `94.3 ng/mL = 191.5 nM` total → **`Cmax,u ≤ 1.9 nM`**).
- Docking conversion (`ΔG = RT ln Kd`): `-9.659 kcal/mol` → **`Kd,pred = 83.2 nM` at 298.15 K** (range `55.2–125.1 nM`) or **`156.3 nM` at 310.15 K** (range `105.3–231.4 nM`).
- **Target-engagement ratio:** At `Cavg,u,ss = 0.43–0.57 nM` (or `Cmax,u,ss ≤ 1.0 nM`), unbound exposure is **`0.0052–0.012×` `Kd,pred` (`83–193×` below)** at 298.15 K, **`156–363×` below** at 310.15 K, and **`1,000–2,326×` below** a realistic `1 µM` cellular `IC50`. By contrast, on-target **PAR-1** is driven to ≥80% occupancy because slow off-rate kinetic trapping (`PMID:23222541`) bypasses equilibrium `Cmax,u/Ki`.

---

## 6. Clinical Safety, Trials & Regulatory Risk Synthesis

| Safety Domain | Verified Finding | Source / Classification |
| :--- | :--- | :--- |
| **FDA Boxed Warning** | **Bleeding risk including ICH and fatal bleeding.** Contraindicated in prior stroke, TIA, ICH, or active pathological bleeding. | FDA SPL Boxed Warning, §4.1–4.2 |
| **TRACER Phase 3** (`NCT00527943`, `N = 12,944`) | **TERMINATED early by DSMB** (median 502 d). Primary endpoint missed (18.5% vs 19.9%, `HR 0.92`, `p = 0.07`). Mod/sev bleeding **`7.2% vs 5.2%`** (`HR 1.35`, 95% CI `1.16–1.58`); hemorrhagic stroke **`0.45% vs 0.14%`** (`HR 2.74`, 95% CI `1.22–6.15`). | `PMID:22077816`; `PMID:30526198` |
| **TRA 2°P-TIMI 50** (`NCT00526474`, `N = 26,449`) | DSMB halted prior-stroke arm for ICH (`PMID:22443427`). Post-MI/PAD non-stroke/TIA subgroup (`n = 20,108`, FDA Table 1): GUSTO mod/sev **`3.0% vs 2.0%`** (`HR 1.55`); any GUSTO **`25.0% vs 17.6%`** (`HR 1.52`); clinically significant **`13.4% vs 9.5%`** (`HR 1.47`); GI bleed **`4.0% vs 3.0%`** (`HR 1.37`); ICH **`0.4% vs 0.3%`** (`HR 1.46`, `0.92–2.31`); fatal **`0.2% vs 0.1%`** (`HR 1.15`). | FDA SPL Table 1; `PMID:22443427` |
| **FAERS Post-Marketing** | `198` total reports; top terms: GI haemorrhage (`15`), epistaxis (`11`), death (`8`), haemorrhage (`7`), CVA (`4`). | OpenFDA FAERS |
| **Reversibility / Overdose** | **No reversal agent.** Neither dialysis nor platelet transfusion reverses antiplatelet effect; ~`50%` inhibition at 4 weeks. | FDA SPL §5.1, §10 |
| **hERG / QTc** | In vitro hERG `AC50 = 3.9 µM`, but **thorough QT study negative** up to **48× RHD** (~`100 mg` base) due to high PPB (`≥99%`). | `CHEMBL5291721`; FDA SPL §12.2 |
| **DILI / Hepatic** | Low aminotransferase elevation rate; **no clinically apparent acute liver injury** reported. Avoid in severe hepatic impairment (bleeding risk). Note BSEP `AC50 = 2.2 µM` if escalated. | LiverTox `PMID:31644210`; FDA SPL §8.7 |
| **Carcinogenicity / Genotox / Fertility** | Negative 2-yr rat (`9–29×` AUC) & mouse (`30×` AUC) carcinogenicity; negative Ames, lymphocyte, micronucleus; no fertility effect (`40–67×` AUC). Stop in pregnancy; breastfeeding not recommended. | FDA SPL §8.1–8.2, §13.1 |

---

## 7. Final Verdict & Actionable Recommendations

- **Verdict:** **`REJECTED_CLINICAL_SAFETY`** (`CHRONIC_DAILY_CANDIDATE`: **No**; `INTERMITTENT_PULSE_ONLY`: **No** — 8-day `t1/2` and 4-week platelet inhibition turn any systemic pulse into month-long irreversible bleeding exposure with no antidote).
- **Do NOT advance vorapaxar** into direct NLRP3 geroprotection assays or systemic human aging studies.
- **If the scientific team wishes to test the *biology* (not the drug):** Keep vorapaxar strictly as a **tool compound** in *in vitro* **THBD–PAR-1 senolysis / liver fibrosis** work (`PMID:37169907`, `PMID:37036206`), paired with *F2R* KO and direct NLRP3 target-engagement controls (MCC950 comparator) to rule out upstream PAR-1 confounding. For aging/NLRP3 translation, pivot to **PAR-1–sparing direct NLRP3 scaffolds** (e.g., sulfonylurea/sulfoximine or LRR-targeted chemotypes) with reversible PK and no hemostatic liability.