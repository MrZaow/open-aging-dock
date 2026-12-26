<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04748 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Exposure Audit: Zaldaride (`nlrp3_BROAD_04748`)

**Compound:** `BROAD_04748` — **zaldaride** (clinical salt: maleate; aliases: CGS 9343B, Zy 17617B, KW-5617)
**Target:** NLRP3 (`UniProt:Q96P20`, `NLRP3_HUMAN`) | **Docking / MD:** `-10.066 kcal/mol` (`STABLE_BINDER`)
**Verdict:** **`PK_LOW_EXPOSURE`** *(secondary `PK_SAFETY_BLOCK` ceiling on dose escalation)*

## Executive Summary

Zaldaride is an unapproved, orally dosed, **gut-restricted calmodulin (CaM) inhibitor** tested in acute traveler's diarrhea (TD) RCTs (`PMID:8440431`, `8562742`, `8574720`). Despite strong in silico NLRP3 docking (`-10.066 kcal/mol`), **zero direct NLRP3 binding/functional data exist** in PubMed, EuropePMC, ChEMBL, or PubChem BioAssay (0 inflammasome/caspase-1/IL-1β assays among 1,006 records for `CID 65909`). **No FDA/EMA/DailyMed label** and **no published human PK study** (`Cmax`, `AUC`, `%F`, `t1/2`, `fu`) exist; `ClinicalTrials.gov` lists **0 trials** across all aliases.

Primary rat IV/PO studies (`PMID:10706407`, `10784416`, `10669047`) show **high, saturable first-pass clearance** (`CL = 2.33–2.45 L/h/kg` IV; `%F = 1.50%` M, `7.26%` F at `1 mg/kg PO`) and **GI-local action** (IV/SC dosing failed in secretory diarrhea). Extrapolating the clinical **`20 mg PO QID`** (`80 mg/d` maleate) dose gives predicted human **`Cmax,total ≈ 1.1–71 nM`** and **`Cmax,u ≈ 0.03–7.1 nM`** (`fu = 0.01–0.10`), **≥28–770× below `100 nM`** and **≥280–7,700× below `1 µM`**. Escalating doses to force systemic exposure collides with **Kv (`0.81 µM`), hERG (`8.5–11.2 µM`), CYP3A4/2D6 (`1.4–2.5 µM`)**, and ubiquitous CaM toxicity.

## 1. Chemical Identity, Stereochemistry & Regulatory Status

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Prompt SMILES | `(4S)-(+)`-zaldaride (`C[C@@]1(CN2CCC(n3c(=O)[nH]c4ccccc43)CC2)OCc2ccccc2-n2cccc21`) | Exact match: `CID 92460626` |
| `(4S)-(+)` Enantiomer | `CID 92460626`, CAS `274264-08-3`, UNII `X1ED06YWYN`, InChIKey `HTGCJAAPDHZCHL-SANMLTNESA-N` | PubChem / NCATS |
| Racemic Free Base | `CHEMBL1474352`, `CID 65909`, CAS `109826-26-8`, UNII `GH66PET6S3`, InChIKey `HTGCJAAPDHZCHL-UHFFFAOYSA-N` | ChEMBL / Wikidata `Q27163434` |
| 1:1 Maleate Salt | `CHEMBL5483013`, `CID 6450522`, CAS `109826-27-9`, UNII `K7SG01P7NJ`, InChIKey `NGODOSILXOFQPH-BTJKTKAUSA-N` | PubChem / Wikidata `Q27282060` |
| Formula / MW | FB `C26H28N4O2` (**428.53**); Salt `C30H32N4O6` (**544.61**; FB frac `0.7869`) | ChEMBL / PubChem / NCATS |
| Physchem | `XLogP 2.9` / `ALogP 4.20`; `TPSA 49.7–55.2 Å²`; `HBD 1`, `HBA 3–5`, `RotB 3`; `Ro5=0`, `QED 0.53` | PubChem / ChEMBL |
| Canonical Target | CaM antagonist: CaM-PDE `IC50 = 3.3 µM`, PKC `>100 µM`, D2 `[3H]spiperone` `4.8 µM` | `PMID:3033469` |
| Approval / Phase | **Unapproved**: OpenFDA Drugs@FDA/Labels/FAERS = **404 (0)**; DailyMed = **0**. ChEMBL & PubChem list **`max_phase = 2`** (`withdrawn=False`); prompt lists Phase 3 (1995 Nile-cruise RCT, `n=436`, `PMID:8574720`). 2024 review: *not recommended due to insufficient evidence* (`PMID:39463598`). | OpenFDA / DailyMed / ChEMBL / `PMC11512002` |

*Notes:* Clinical RCTs dosed **racemic** maleate (`50:50 R/S`), while docked SMILES is **`(4S)-(+)`-zaldaride**. In male rats (`30 mg/kg PO`, `PMID:10784416`), `S(+)` showed **2.08× `Cmax`** and **3.64× `AUC0–12`** vs `R(-)` (`1.49×`/`1.35×` vs racemate), indicating stereoselective first-pass clearance despite equipotent antisecretory `IC50` (`2.9–4.0 µM`). `CHEMBL5483013` erroneously links a BRS-3 `EC50=240 nM` entry from `CHEMBL1145035` (`PMID:12723954`, peptidomimetics); treated as a curation artifact.

## 2. Clinical Dosing & Pharmacokinetic Parameter Table

Three acute **48 h** oral TD RCTs (no OTC product, no chronic `>48 h` trial):
- `PMID:8440431` (*Gastroenterology* 1993, `n=176`): `5`, `10`, or **`20 mg PO QID`** (`80 mg/d` maleate = `62.95 mg/d` FB; `0.286 mg/kg` salt / `0.225 mg/kg` FB per dose in 70 kg adult). `20 mg QID` cut diarrhea duration `−53%` (`P<0.01`).
- `PMID:8562742` (*Clin Infect Dis* 1995, `n=179`): **`20 mg PO QID`** vs loperamide/placebo (`−30%` unformed stools, `−23%` duration, 0–48 h).
- `PMID:8574720` (*Eur J Gastroenterol Hepatol* 1995, `n=436`): `20 mg QID` or **`40 mg` load + `20 mg×3` D1, `20 mg QID` D2** (`100 mg` D1 = `78.69 mg` FB); loading arm matched loperamide cure rate and was *well tolerated*.

| Parameter | Human Data | Rat PK (SD, `n=4`, `PMID:10706407` & `10784416`) | Source |
| :--- | :--- | :--- | :--- |
| Oral Dose | `20 mg QID` (48 h); opt. `40 mg` load | `1, 3, 10, 30 mg/kg PO`; `1 mg/kg IV` | `PMID:8440431`, `8574720` |
| Oral `%F` | **Not reported** (no human IV/PO PK) | **M:** `1.50%` (1), `2.32%` (3), `6.45%` (10), N.C. (30). **F:** `7.26%` (1), `17.73%` (3), `36.03%` (10), `91.45%` (30 mg/kg) | `PMID:10706407` (Table 3) |
| Food Effect | **Not reported** | Fasted 18–24 h pre-dose | `PMID:10706407` |
| `Cmax,total` | **Not reported**; LC assay validated for **`pmol/mL` (low nM)** human plasma | **M PO:** `4.0` (`9.3 nM`), `25.3` (`59 nM`), `187.4` (`437 nM`), `377.8 ng/mL` (`882 nM`). **F PO:** `17.3` (`40.4 nM`), `93.4` (`218 nM`), `557` (`1,300 nM`), `1,696 ng/mL` (`3,959 nM`). **M 30 mg/kg:** `S(+)` `565` (`1,319 nM`); `R(-)` `271 ng/mL` (`632 nM`) | `PMID:1639914`, `10706407`, `10784416` *(FB MW 428.53; salt basis 1.27× lower nM)* |
| `Tmax` | Not reported | M `0.5–1 h`; F `0.5–3 h`; `S(+)` `1–2 h` | `PMID:10706407`, `10784416` |
| `AUC` (`ng·h/mL`) | Not reported | **IV (1 mg/kg):** M `407.6`, F `430.0`. **PO `AUC0–∞`:** M `5.9` (1), `28.0` (3), `262.9` (10), `1,652` (30); F `31.0` (1), `216.7` (3), `1,546` (10), `11,564` (30). **M 30 mg/kg `AUC0–12`:** `S(+)` `2,230`, `R(-)` `613` | `PMID:10706407`, `10784416` |
| `t1/2` | Not reported (QID `τ=6 h`: `R_acc ≈ 1.04–1.50×` if `t1/2=1.3–3.8 h`) | **IV (1):** M `0.1/0.6 h` (`α/β`), F `0.5/1.3 h`. **PO:** M `0.6–1.4 h`, F `0.7–7.8 h`; `S(+)` `3.77 h`, `R(-)` `2.05 h` | `PMID:10706407`, `10784416` |
| `CL` / est. `Vz` | Not reported | **IV `CL`:** M `2.45`, F `2.33 L/h/kg` (`39–41 mL/min/kg`). Derived `Vz`: M `2.12`, F `4.37 L/kg` | `PMID:10706407` (Table 2) |
| CYP / Metab. | **No human ADME/UGT data.** qHTS inhib.: **CYP3A4 `1.74–2.19 µM`**, **CYP3A7 `1.74 µM`**, **CYP2D6 `1.38–2.45 µM`**, CYP2C9 `9.8–15.6 µM`, CYP2C19 `21.9–23.5 µM`, CYP1A2 inactive (`28.7–30.9 µM`); PXR `4.47 µM` (CYP3A4 ind. inactive) | Equal IV `CL` in M/F but **5.3–7.7× higher PO AUC in F** → saturable, sex-dependent gut/hepatic first-pass metabolism | `PMID:10706407`; `AID 1645840–2`, `1671196–9`, `1671201`, `1963596`, `2282659`, `2284096`, `2284391/3–5`, `1346984/5` |
| PPB (`fu`) | **Undisclosed.** Assumed **`fu = 0.01–0.10`** (central `0.05`) from basic lipophilic amine physchem (`XLogP 2.9 / ALogP 4.20`) | Not reported | Assumption (flagged) |
| BBB / Tissue | **No human CSF or `Kp,uu,brain`.** MW `428.5`, `TPSA 49.7–55.2 Å²`, `HBD 1` permit passive BBB entry if unbound; P-gp qHTS inactive/inconcl. (`AID 1346986/7`, `9.2–29.1 µM`). Rodents show *few CNS effects* at GI doses | **Local GI action:** IV/SC failed vs PO in rat secretory diarrhea | `PMID:10669047`, `10784416`; `AID 1346986/7` |

*(Open-API verification only; DrugBank requires auth and was not queried.)*

## 3. Unbound Exposure Math (`Cmax,u = Cmax,total × fu`) & Target Engagement

Using `MW_free = 428.5328 g/mol` (`1 ng/mL = 2.3335 nM`) and `20 mg` maleate = `15.74 mg` FB (`0.286 mg/kg` salt in 70 kg adult):
- **1-comp cross-check** (`Vd = 210–350 L`, `F = 1.5–10%`, peak factor `0.7`): `Cmax,total = 0.47–5.25 ng/mL` (**`1.1–12.2 nM`**); `F=25%, Vd=210 L` → `13.1 ng/mL` (`30.6 nM`).
- **Worked example** (female-rat HED-scaled `20 mg PO`, `Km` ratio `37/6`): `Cmax,total = 17.3 × (20/70) × (37/6) = 30.48 ng/mL = 71.1 nM`; at `fu = 0.05`, **`Cmax,u = 71.1 × 0.05 = 3.56 nM`**.

| Scenario | `Cmax,tot` (ng/mL / nM) | `Cmax,u` (nM) at `fu = 0.01 / 0.05 / 0.10` | `Cmax,u / 100 nM` (`fu=0.05`) | `Cmax,u / 1 µM` (`fu=0.05`) | `Cmax,u / 10 µM` (`fu=0.05`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| M-rat dose-scaled `20 mg PO` (`F=1.5%`) | `1.14` / `2.7` | `0.03` / **`0.13`** / `0.27` | `0.0013×` | `0.00013×` | `0.000013×` |
| M-rat HED-scaled `20 mg PO` (`1.76 mg/kg`) | `7.05` / `16.4` | `0.16` / **`0.82`** / `1.64` | `0.0082×` | `0.00082×` | `0.000082×` |
| F-rat dose-scaled `20 mg PO` (`F=7.3%`) | `4.94` / `11.5` | `0.12` / **`0.58`** / `1.15` | `0.0058×` | `0.00058×` | `0.000058×` |
| F-rat HED-scaled `20 mg PO` (`1.76 mg/kg`) | `30.5` / `71.1` | `0.71` / **`3.56`** / `7.11` | `0.0356×` | `0.00356×` | `0.000356×` |
| Stress: `40 mg` load / QID SS (`F≈10–20%`) | `40.0` / `93.3` | `0.93` / **`4.67`** / `9.33` | `0.0467×` | `0.00467×` | `0.000467×` |
| Rat `10 mg/kg` M (`35×` human mg/kg) | `187` / `437` | `4.37` / **`21.9`** / `43.7` | `0.2187×` | `0.02187×` | `0.002187×` |
| Rat `30 mg/kg` `S(+)` M (`105×` human) | `565` / `1,319` | `13.2` / **`65.9`** / `131.9` | `0.6592×` | `0.06592×` | `0.006592×` |

At clinical dosing, even the `40 ng/mL` stress test leaves `Cmax,u` **`11–107×` below `100 nM`**, **`107–1,075×` below `1 µM`**, and **`354–3,548×` below CaM `IC50` (`3.3 µM`)**. Pure `(4S)-(+)` dosing lifts exposure only `~1.5×` vs racemate (`PMID:10784416`), keeping all ratios `≪1`.

## 4. Safety, Off-Targets & ClinicalTrials.gov Landscape

Acute 48 h TD dosing was tolerated across **791 RCT patients** (`PMID:8440431`, `8562742`, `8574720`), likely because low systemic exposure spared off-targets. **Chronic dose escalation faces hard liabilities:**
- **Cardiac / ion channels:** CaM-independent, use-dependent coronary **Kv block (`IC50 = 0.81 µM`, `PMID:25796172`)**; **hERG inhibition** across 3 qHTS assays (`AID 1671200` `8.49 µM`, `AID 2284432` `8.68 µM`, `AID 588834` `11.2 µM`); cardiac `Na+`/PC12 `Ca2+/Na+/K+/nAChR` and skeletal muscle AP block (`PMID:7504810`, `1379190`, `8732249`).
- **DDI & cytotoxicity:** Potent **CYP2D6 (`1.38–2.45 µM`)**, **CYP3A4 (`1.74–2.19 µM`)**, **CYP3A7 (`1.74 µM`)**, **HTR2A (`1.83 µM`, `AID 1963586`)**, CYP2C9 (`9.8–15.6 µM`), CYP2C19 (`21.9–23.5 µM`); high-µM MMP/differential cytotoxicity (`AID 720635` `29.8 µM`; `AID 743012/14/15` `21.1–29.8 µM`; trophoblast lethal at `100 µM`, `PMID:9194406`).
- **On-target CaM toxicity:** Blocks basal autophagy / alkalinizes lysosomes (`PMID:35285161`), destabilizes ERα (`PMID:16314411`), and inhibits insulin secretion (`PMID:2657441`, `1328847`).

**ClinicalTrials.gov & NLRP3 context:** **`0` zaldaride trials** (incl. `KW-5617`, `CGS 9343B`, `Zy 17617B`). Sole EuropePMC NLRP3 co-mention (`PMID:35643072`, `PMC9108036`) cites colchicine and zaldaride independently; upstream CaMKIIδ→NLRP3 biology exists (`PMID:30571348`) but CaM inhibition is unselective. Active NLRP3 benchmarks: `NCT07157735`/`NCT01768975` (dapansutrile), `NCT06556173` (VTX3232, PD), `NCT06129409`/`NCT07220629` (NT-0796), `NCT04868968`/`NCT05552469` (DFV890), `NCT01105507` (canakinumab).

## 5. Conclusion

**`PK_LOW_EXPOSURE`** (primary clinical-dose exposure failure; secondary **`PK_SAFETY_BLOCK` ceiling** if escalated). At `20 mg PO QID`, zaldaride is an unapproved, high-first-pass, gut-restricted drug lacking human PK/label disclosure whose estimated `Cmax,u` (`0.03–7.1 nM`) sits orders of magnitude below `100 nM–10 µM` target potencies. **No-Go** for systemic NLRP3 repurposing without wet-lab NLRP3 validation (`IC50 < 1 nM`), measured human PK/`fu`, and removal of Kv/hERG/CYP liabilities.