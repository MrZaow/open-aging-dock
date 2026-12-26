<!-- task_key=pk_cmax_audit:ephx2_CHEMBL1631723 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Exposure Audit — PROGERININ vs. EPHX2 (sEH)

- **Candidate ID:** `ephx2_CHEMBL1631723` | **Name:** Progerinin (`SLC-D011`, `KC-3`, `KC3`; USAN/INN)
- **Identifiers:** `CHEMBL1631723` | PubChem `CID 46220467` | `CAS 2249696-72-6` | DrugBank `DB17634` | `UNII 426P9HSR8I` | `KEGG D12872` | `CHEBI:749939` | `NCI-C206974` | InChIKey `KTTIANPTCWGYCN-JLXBBBJOSA-N`
- **SMILES:** `CC1(C)Oc2cc3oc(=O)ccc3cc2C[C@@H]1OC/C=C/c1ccccc1` (`C23H22O4`, MW `362.43` g/mol)
- **Target:** Soluble epoxide hydrolase (`sEH / EPHX2`, `UniProt:P34913`, `CHEMBL2409`) | **Docking:** `-11.467 kcal/mol` (`STABLE_BINDER`)
- **Regulatory Status:** Investigational **Phase 2** (no FDA/EMA approval; `openFDA`: 404 Not Found; `DailyMed`: 0 SPLs; `FAERS`: 0 records). Sponsor: PRG Science & Technology Co., Ltd.
- **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Executive Summary & Data Transparency

Progerinin (`SLC-D011`) is a neutral, lipophilic decursinol-derived `(7S)`-cinnamyl ether pyranocoumarin (`XLogP 4.6`, `ALogP 4.61`, `HBD 0`, `TPSA 44.8–48.7 Å²`) originally developed to disrupt the **progerin–lamin A** protein–protein interaction (PPI) in Hutchinson-Gilford progeria syndrome (HGPS) and Werner syndrome (WS) (`PMID:33398110`; `PMID:33907225`). It has **zero experimentally measured biochemical activity against EPHX2 (`CHEMBL2409`)** in ChEMBL/PubChem (only two mouse B16-F10 melanin/viability entries: `CHEMBL1641169`, 33.8% inhibition at `100 µM`; `CHEMBL1641170`, `AID 548092/548093`).

Across all three registered ClinicalTrials.gov studies (`NCT04512963`, `NCT06775041`, `NCT05847179`), **`hasResults = False`** and **no quantitative human `Cmax`, `AUC`, `t1/2`, `%F`, or `fu` values have been publicly released**. However, primary preclinical rat IV/PO PK curves, oral bioavailability (`%F = 58.1–65.9%`), and hERG inhibition (`Fig. 2B–C`) were retrieved from `PMID:33398110` (`PMCID:PMC7782499`), and qualitative Phase 1 human safety, food-effect, dosing, and CYP3A4 DDI outcomes were verified in `PMID:37759521` (`PMCID:PMC10527460`) and ClinicalTrials.gov API v2.

> **Key Gap Flag:** Exact human PK summary tables (and PMC Supplementary File `MOESM2_ESM.pdf` Figs. S5–S6 containing PPB/CYP/microsomal stability) were not accessible via public APIs (PMC supplement returned a verification gate, not accessed). Free-fraction (`fu = 0.02`, range `0.01–0.05`) and human `Cmax` estimates below are therefore explicitly labeled **preclinical-scaled models**, not observed human PK.

---

## 2. Physicochemical, Regulatory & Clinical Trial Landscape

### Physicochemical Profile (ChEMBL / PubChem)
| Property | Value | Source / Translational Implication |
| :--- | :--- | :--- |
| Formula / MW | `C23H22O4` / `362.43` Da (`362.4`) | ChEMBL / PubChem; Ro5 violations = `0`, QED = `0.64` |
| Lipophilicity (`XLogP` / `ALogP`) | `4.6` / `4.61` (neutral, no ionizable center → `LogD7.4 ≈ 4.6`) | Very low aqueous solubility; high PPB & `Vss` risk |
| `TPSA` / `HBD` / `HBA` / `RTB` | `44.8 Å²` (`48.67 Å²` ChEMBL) / `0` / `4` / `4` | Passive permeation favorable; lipid-assisted absorption |
| Aromatic rings / NP-likeness | `3` / `1.64` | Decursinol pyranocoumarin + *trans*-cinnamyl ether |
| **CNS MPO** (Wager 2010) | **~`4.18 / 6.0`** (`cLogP 0.20`, `cLogD 0.00`, `MW 0.98`, `TPSA/HBD/pKa 1.00`) | Passive BBB entry predicted favorable; high `fu,brain` depletion risk |

### ClinicalTrials.gov Audit (verified API v2) & Aging/Indication Relevance
| NCT ID | Phase / Status | Population (n) | Oral Formulation & Regimen | Aging / sEH Relevance |
| :--- | :--- | :--- | :--- | :--- |
| `NCT04512963` (`PRG-PRO-001`) | Phase 1 / `COMPLETED` (2021-07-27) | Healthy adults 18–45 yr (`n=64`; `n=63` final: 47 SAD, 16 MAD) | `100 mg/g` oral nano-suspension; SAD (6 cohorts + 2 food-effect) & MAD (2 cohorts), **up to `2,400 mg`** (`PMID:37759521`) | First-in-human safety/PK; no longevity PD endpoints |
| `NCT06775041` | Phase 2a / `COMPLETED` (2026-04-30) | Pediatric/adult HGPS ≥1 yr (`n=10`) | `250 mg` / `350 mg` oral sachets; **`500–1,500 mg/day` (`250–750 mg BID`) with food** + lonafarnib SOC | Segmental progeria (primary: plasma progerin change, DLTs, PK) |
| `NCT05847179` | Phase 2 / `RECRUITING` (est. 2026-10–2027-12) | Adult Werner syndrome ≥18 yr (`n=5`) | Oral sachet; **`2,400 mg/day` (`1,200 mg BID`) with food** for 1 year | Progeroid aging: BMD, aortic PWV, OGTT/insulin resistance, lipids, SPPB, PK |

- **Additional indication note:** ChEMBL `drug_indication` cites **diabetic neuropathy (Phase 1)** via the USAN record `PROGERININ` (no corresponding CT.gov trial). Notably, sEH/EPHX2 inhibitors (e.g., `EC5026`) also target neuropathic pain (`PMID:33550801`).
- **No general aging, longevity, inflammation, or AD/CNS trials exist** for Progerinin (PRG S&T's other two CT.gov trials test distinct molecules: `Amisodin`, `NCT07221240`, and `PRG-N-01`, `NCT07131722`). An exploratory 2025 preprint (`DOI:10.1101/2025.09.10.25335131`) evaluated topical cosmetic serum on human skin aging.

---

## 3. Master PK, ADME & Safety Parameter Table

| Parameter | Human Value | Preclinical / Analog Value | Primary Source |
| :--- | :--- | :--- | :--- |
| **Standard oral dose** | WS: **`1,200 mg BID`** (`2,400 mg/day`, ~`17.1 mg/kg/dose` @ 70 kg); HGPS: **`500–1,500 mg/day` BID**; FIH max: **`2,400 mg`** | Mouse PO efficacy: `50 mg/kg/day` (monoolein); Rat PK: `1 mg/kg IV`, `5 & 10 mg/kg PO` | `NCT05847179`, `NCT06775041`, `PMID:37759521`, `PMID:33398110` |
| **Oral bioavailability (`%F`)** | **Not disclosed** (no human IV arm) | **Rat: `65.9%` (`5 mg/kg`), `58.1%` (`10 mg/kg`)** (10% NMP / 90% PEG400); *digitized re-check: `67.8%` / `43.6%`* | `PMID:33398110` (Fig. 2C) |
| **Food effect** | **Positive** (*fasting < low-fat < high-fat* exposure); Phase 2 mandates **with food** (exact fold-ratio undisclosed) | Poor water solubility; monoolein lipid carrier required for oral mouse dosing | `PMID:37759521`, `PMID:33398110` |
| **Peak plasma `Cmax,total`** | **Not disclosed**; linear-from-rat `1,200 mg` (70 kg): ~**`56.6 ng/mL` (`156 nM`)** | **Rat Fig. 2C (digitized):** PO `5 mg/kg` ≈ `27 ng/mL` (`74.5 nM`, `Tmax 2 h`); PO `10 mg/kg` ≈ **`33 ng/mL` (`91.1 nM`, `Tmax 4 h`)**; IV `1 mg/kg` `C0 ≈ 105 ng/mL` (`289 nM`) | `PMID:33398110` (Fig. 2C) |
| **Plasma protein binding (`fu`)** | **Not disclosed** (evaluated qualitatively in Fig. S6e, `PMID:33398110`) | Est. neutral lipophilic (`XLogP 4.61`): **PPB `95–99%` (`fu ≈ 0.01–0.05`; central `fu = 0.02`)** | Assumed (flagged gap) |
| **Unbound `Cmax,u`** | Linear-from-rat `1,200 mg` @ `fu=0.02`: **`3.12 nM`** (`1.56–7.80 nM` range) | Rat PO `10 mg/kg` @ `fu=0.02`: **`1.82 nM`** (`0.91–4.55 nM`) | Derived (`Cmax,tot × fu`) |
| **`AUC` & `t1/2`** | **Not disclosed** | Rat IV `1 mg/kg`: `AUC0–inf ≈ 47 ng·h/mL`, **`t1/2 ≈ 1.2 h`**; PO `5/10 mg/kg`: `AUC0–8 ≈ 143/183 ng·h/mL`, `t1/2,app ≈ 2.0 h` | `PMID:33398110` (Fig. 2C, digitized) |
| **`CL` / `Vz` (rat IV anomaly)** | **Not disclosed** | Implied `CL ≈ 21.2 L/h/kg` (`354 mL/min/kg`, >5× rat hepatic blood flow ~`55–70 mL/min/kg`!); `Vz ≈ 36.9 L/kg` | Digitized anomaly check |
| **Metabolism / CYP / UGT / DDI** | Phase 1 **itraconazole (CYP3A4 inh.) + phenytoin ER (CYP3A4 ind.)**: *"not clinically significant"*, no dose adjustment needed | Analog decursin/DA undergo hepatic esterase cleavage to decursinol (`PMID:39779619`); Progerinin **replaces ester with cinnamyl ether**, improving stability vs. `JH4` | `PMID:37759521`, `PMID:33398110`, `PMID:39779619` |
| **BBB / Tissue distribution** | **No experimental `Kp`/`Kp,uu` or CSF data**; HGPS spares brain (miR-9 silences progerin) | Lipophilic neutral scaffold (`TPSA 44.8–48.7`, `HBD 0`) favors passive BBB crossing, but high `XLogP 4.61` suppresses `fu,brain`; cardiac progerin cleared orally in mice | `PMID:37759521`, `PMID:37174632` |
| **hERG & Preclinical Safety** | Phase 1 (`≤2,400 mg`): *"no safety concerns"* across doses/food conditions | **`SLC-D011` hERG: `14.67 ± 4.74%` @ `1 µM` (`n=21`); `66.31 ± 16.77%` @ `10 µM` (`n=3`)** (quinidine `48.5–52.3%` @ `1 µM`) → **2-pt Hill `IC50 ≈ 5.27 µM`** (`nH=1.06`); no severe rat/dog single-dose toxicity reported | `PMID:33398110` (Fig. 2B), `PMID:37759521` |

*Corrections audit:* Both Author Corrections to `PMID:33398110` (`PMID:33654172`, 2021 — lonafarnib source; `PMID:42365148`, 2026 — Fig. 4c Kaplan-Meier duplication) leave **Fig. 2 PK and hERG data unaltered**.

**Critical PK Anomaly Flag (Fig. 2C):** In `PMID:33398110`, `SLC-D011` (PO `10 mg/kg`) shows a **~200× lower total plasma `Cmax` (`~33 ng/mL`) than its close analog `JH010` (`~7,000 ng/mL`, Fig. 2A)** despite similar oral `%F` (`58–66%` vs `69.9%`). Implied rat plasma clearance (`~354 mL/min/kg`) vastly exceeds hepatic blood flow (`55–70 mL/min/kg`), indicating either **extreme tissue sequestration / high `Vz` (~`37 L/kg`) + high blood-to-plasma partitioning**, **rapid extrahepatic/plasma clearance**, or an unreported **non-standard scaling/matrix factor** in Fig. 2C. Notably, cellular progerin-clearance activity starts at `100 nM` (`Fig. 2D–F`, `36 ng/mL` total, low-serum assay) and peaks at `0.5–5 µM` (`181–1,812 ng/mL`), suggesting either substantial tissue accumulation in vivo or higher exposure in the human `100 mg/g` nano-suspension/sachet with food.

---

## 4. Target-Engagement Math (`Cmax,u` vs. Assumed `EPHX2` `IC50`)

Explicit formula: $C_{\max,u} = C_{\max,\text{total}} \times f_u$, where $C_{\max,\text{total}}\,[\text{nM}] = (C_{\max,\text{total}}\,[\text{ng/mL}] / 362.43) \times 1000$.

| Exposure Scenario | `Cmax,tot` (`ng/mL` / `nM` / `µM`) | `fu` | **`Cmax,u`** (`nM` / `µM`) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | hERG Margin (`5,270 nM / Cmax,u`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Rat PO `10 mg/kg` (Fig. 2C obs.) | `33.0` / `91.1 nM` / `0.091 µM` | `0.02` | **`1.82 nM`** / `0.00182 µM` | `0.0182` | `0.00182` | `0.000182` | `2,894×` |
| Rat PO `10 mg/kg` (`fu` sensitivity) | `33.0` / `91.1 nM` / `0.091 µM` | `0.01`–`0.05` | `0.91–4.55 nM` | `0.0091–0.0455` | `0.00091–0.00455` | `0.00009–0.00046` | `1,158–5,788×` |
| Human `750 mg` BID (HGPS, 70 kg, lin.) | `35.4` / `97.6 nM` / `0.098 µM` | `0.02` | **`1.95 nM`** / `0.00195 µM` | `0.0195` | `0.00195` | `0.000195` | `2,701×` |
| **Human `1,200 mg` BID (WS, 70 kg, lin. — base)** | `56.6` / `156.1 nM` / `0.156 µM` | `0.02` | **`3.12 nM`** / `0.00312 µM` | **`0.0312`** | **`0.00312`** | **`0.000312`** | **`1,688×`** |
| Human `1,200 mg` BID (WS, 60 kg, lin.) | `66.0` / `182.1 nM` / `0.182 µM` | `0.02` | **`3.64 nM`** / `0.00364 µM` | `0.0364` | `0.00364` | `0.000364` | `1,447×` |
| Human `1,200 mg` (**5×** fed/nano upside) | `282.9` / `780.4 nM` / `0.780 µM` | `0.02` | **`15.6 nM`** / `0.0156 µM` | `0.156` | `0.0156` | `0.00156` | `338×` |
| Human `1,200 mg` (**10×** extreme upside) | `565.7` / `1,561 nM` / `1.56 µM` | `0.02` | **`31.2 nM`** / `0.0312 µM` | `0.312` | `0.0312` | `0.00312` | `169×` |
| Human `1,200 mg` (**10×**, `fu=0.05`) | `565.7` / `1,561 nM` / `1.56 µM` | `0.05` | **`78.0 nM`** / `0.0780 µM` | `0.780` | `0.0780` | `0.00780` | `68×` |
| **Req. for `Cmax,u = 100 nM` (`fu=0.02`)** | **`1,812` / `5,000 nM` / `5.00 µM`** | `0.02` | `100.0 nM` / `0.100 µM` | `1.00` | `0.100` | `0.010` | **`53×`** |
| **Redfern `30×` hERG limit (`fu=0.02`)** | `3,183` / `8,783 nM` / `8.78 µM` | `0.02` | `175.7 nM` / `0.176 µM` | `1.76` | `0.176` | `0.018` | **`30×`** |

### Benchmark Context: Clinical sEH (`EPHX2`) Inhibitors on `CHEMBL2409`
| Inhibitor | ChEMBL / Max Phase | `EPHX2` Potency | Human Dose & `t1/2` | Reference |
| :--- | :--- | :--- | :--- | :--- |
| `GSK2256294` | `CHEMBL3818875` / Ph 2 | `IC50 = 0.027–0.028 nM` (rec. human sEH) | `2–20 mg QD`, `t1/2 = 25–43 h`, 99.8% sEH inh. @ 20 mg | `PMID:26620151` |
| `EC5026` | `CHEMBL4752759` / Ph 1a/1b | `Ki < 0.05 nM`, `IC50 = 0.4 nM` | `8–24 mg QD`, `t1/2 = 41.8–66.9 h`, fed `+66% Cmax` | `PMID:39300734`, `PMID:33550801` |
| `AR9281` | `CHEMBL436774` / Ph 2 | `IC50 = 7–15 nM` (HUVEC `57 nM`) | Retired/repositioned | ChEMBL `CHEMBL2409` |
| `t-AUCB` | `CHEMBL242459` / Preclinical | `IC50 = 0.5–2.0 nM` | Tool compound | ChEMBL `CHEMBL2409` |

Whereas validated sEH inhibitors carry a urea/amide transition-state mimic yielding **sub-nanomolar potency (`0.03–0.4 nM`)** and **`t1/2 = 25–67 h`**, Progerinin lacks that catalytic pharmacophore and exhibits short rat `t1/2` (`1.2–2.0 h`). Although sEH inhibition is mechanistically linked to senescence/inflammation suppression (`PMID:41495558`), docking energy alone (`-11.467 kcal/mol`) does not establish sub-10 nM affinity.

---

## 5. Final Verdict & Translational Recommendations

**Verdict: `PK_LOW_EXPOSURE`**

1. **Insufficient predicted free exposure:** Base-case human `Cmax,u ≈ 3.12 nM` (`1.56–7.80 nM` for `fu = 0.01–0.05`) is **`32×` below `100 nM`**, **`320×` below `1 µM`**, and **`3,200×` below `10 µM`**. Even under a `5×`–`10×` fed/nano-suspension exposure boost, `Cmax,u` (`15.6–31.2 nM` at `fu=0.02`) still fails to cross `100 nM`, ruling out `PK_REACHABLE_CHRONIC` and `PK_PULSE_ONLY`.
2. **Not `PK_SAFETY_BLOCK`:** Phase 1 (`NCT04512963`, up to `2,400 mg`) showed no dose-limiting safety concerns, and `hERG IC50 ≈ 5.27 µM` retains a `68–1,688×` margin across modeled exposures. However, note the **narrow window (`5.0 µM` total → `100 nM` unbound vs. `8.78 µM` total → `30×` hERG limit at `fu=0.02`)** if unpublished human `Cmax` proves much higher than rat scaling.
3. **Go/No-Go Re-evaluation Triggers:**
   - **Measure human `EPHX2` (`UniProt:P34913`) `IC50`/`Ki` biochemically** (e.g., CMNPC/14,15-EET substrate assay) before further computational advancement. Only a genuine `<3 nM` `Ki` would justify revisiting exposure at `Cmax,u ≈ 3 nM`.
   - **Obtain disclosed human `NCT04512963` / `NCT06775041` CSR PK (`Cmax`, `AUC`, `t1/2`, `fu`)**; if actual human `Cmax,tot ≥ 5 µM` (`≥1,812 ng/mL`) with `fu ≥ 0.02`, re-classify to `PK_PULSE_ONLY` (for `IC50 = 100 nM`) **and** verify QTc safety margin.
   - **Verify experimental PPB (`fu`), blood-to-plasma ratio (`B/P`), and BBB `Kp,uu,brain`** to resolve the Fig. 2C high-clearance anomaly (`~354 mL/min/kg`) and assess CNS relevance.