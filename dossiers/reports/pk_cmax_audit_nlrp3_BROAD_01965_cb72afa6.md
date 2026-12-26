<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01965 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacokinetics & Target-Engagement Audit: Gliquidone (`nlrp3_BROAD_01965`)

## Executive Summary & Verdict

- **Verdict:** **`PK_LOW_EXPOSURE`** *(compounded by a hard mechanism-based **safety ceiling**—SUR1/K<sub>ATP</sub>-mediated hypoglycemia—that blocks both dose escalation and chronic use in normoglycemic aging populations)*
- **Candidate / Target:** **Gliquidone** (`BROAD_01965`, Glurenorm® / Beglynor) vs. **NLRP3** (`UniProt:Q96P20`, `NLRP3_HUMAN`; consensus docking score `-9.678 kcal/mol`; `md_verdict: null`)
- **Regulatory Status:** **Not US FDA-approved** (OpenFDA Drugs@FDA & label endpoints returned `404 Not Found`) and **not centrally EMA-approved**. Authorized via **national procedures** in select European (e.g., Belgium, AFMPS/FAGG *Glurenorm* 30 mg scored tablets), Asian, and South American markets. *(Note: Literature papers such as `PMID:34776934` and `PMID:41022315` erroneously describe gliquidone as "FDA-approved.")*
- **Core Quantitative Conclusion:** At standard oral dosing (`30 mg` single dose; `15–90 mg/day` label range), extensive plasma protein binding (`>99%`, `fu = 0.006–0.010`) constrains mean unbound peak plasma concentration to **`Cmax,u = 7.4–12.3 nM` (`0.0074–0.0123 µM`)**. This falls **8.1–13.5× below** an optimistic `100 nM` target IC50, **81–135× below** `1 µM`, **812–1,353× below** `10 µM`, and **>1,000× below** empirical human macrophage NLRP3 inhibition potency (`IC50 > 12.3 µM`, `PMID:31712208`). Per the official Belgian *Glurenorm* SmPC (§5.2), gliquidone **does not cross the blood–brain barrier (BBB)**, further precluding CNS microglial NLRP3 engagement.

---

## 1. Chemical Identity & Physicochemical Profile

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **Generic / Brand Names** | Gliquidone (AR-DF 26 SE) / Glurenorm®, Beglynor | `PMID:9105542`, `PMID:1103897` |
| **CAS Number** | `33342-05-1` | `PMID:9105542` |
| **Database IDs** | DrugBank `DB01251`; PubChem CID `91610`; ChEMBL `CHEMBL383634` | Cross-database lookup |
| **Molecular Formula / MW** | `C27H33N3O6S` / **`527.636 g/mol`** (calculated from formula) | Task SMILES verified |
| **SMILES (input)** | `COc1ccc2c(c1)C(=O)N(CCc1ccc(S(=O)(=O)NC(=O)NC3CCCCC3)cc1)C(=O)C2(C)C` | Task JSON |
| **Class / BCS Profile** | 2nd-generation sulfonylurea; practically insoluble in water, lipophilic weak acid (calc. `LogP ~3.5`, BCS Class II dissolution-limited) | `PMID:31879830`, ChEMBL/supplier data |
| **Primary On-Target** | Pancreatic β-cell SUR1/K<sub>ATP</sub> channel (`IC50 = 450 nM` HIT-T15 patch clamp; `27.2 nM` reported in biochemical profiling) | `PMID:26044612`; vendor profiling |

---

## 2. Human Clinical Dosing & Pharmacokinetic Parameter Table

Per the Belgian AFMPS/FAGG *Glurenorm* SmPC (`e-compendium.be`) and clinical PK trials (`PMID:9105542`, `PMID:1103897`, `PMID:1243665`), standard oral formulations consist of **`30 mg` scored tablets** (halved to `15 mg`). Initiate at `15 mg` before breakfast, titrate by `15 mg` weekly; usual maintenance is **`45 mg/day`**, maximum single dose **`60 mg`**, and standard maximum daily dose **`90 mg/day`** (divided BID/TID with meals; rare resistant cases cited up to `120–180 mg/day` in older literature, with `PMID:1243665` testing `60 mg TID`).

| PK Parameter | Value / Estimate | Notes / Study Context | Primary Source |
| :--- | :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **High / near-complete absorption; exact absolute `%F` not publicly quantified** | `14C` i.v. vs. oral study (`n=10` healthy) showed matching fecal/urinary metabolite ratios; **do not confuse `~95%` fecal/biliary excretion with `%F`**. Dissolution-rate-limited (`~2.5×` `Cmax` gain with PVP K25 nanoparticles). | `PMID:1103897`, `Glurenorm` SmPC §5.2, `PMID:31879830` |
| **Food Effect** | **Dosed pre-meal (`~15 min` before breakfast/meals)** | Aligns insulin release with postprandial glucose excursion; formal fed vs. fasted bioequivalence ratio (`Cmax`/`AUC`) not reported in public SmPC/abstracts. | `PMID:9105542`, `Glurenorm` SmPC |
| **`Cmax,total` (`30 mg` PO)** | **`0.65 µg/mL` (`650 ng/mL`; `1.232 µM`, `1,232 nM`)** | Range `0.12–2.14 µg/mL` (`CV = 82%`, `n=20` T2DM, HPLC-fluorescence). Consistent with `~600 ng/mL` by RIA (`PMID:1243665`) and `700 ng/mL` plasma / `370 ng/mL` blood after `15 mg` (`PMID:1103897`, `B/P ≈ 0.53`). | `PMID:9105542`, `PMID:1243665`, `PMID:1103897` |
| **`Tmax`** | **`2.25 h` median** (`range 1.25–4.75 h`) | Typical `2–3 h` across studies. | `PMID:9105542`, `PMID:1243665` |
| **Plasma Protein Binding (`PPB` / `fu`)** | **`>99%` bound (`99.0%–99.4%`); `fu = 0.006–0.010`** | Official SmPC states `>99%`; metabolites do not displace parent binding. | `Glurenorm` SmPC §5.2; literature |
| **`Cmax,u` (`30 mg` PO, mean)** | **`7.39–12.32 nM` (`0.0074–0.0123 µM`)** | `1,231.9 nM × fu` (`0.006` to `0.010`). Range at `fu = 0.01`: `2.27–40.56 nM` (upper outlier `2.14 µg/mL`). | Derived from `PMID:9105542` + SmPC |
| **`AUC0–∞` (`30 mg` PO)** | **`5.1 µg·h/mL` (`9.67 µM·h`, `9,666 nM·h`)** | Range `1.5–10.1 µg·h/mL` (`CV = 56%`, `n=8` two-compartment model). | `PMID:9105542` |
| **Derived `Cavg,ss,u` (`30 mg QD` / `90 mg/d`)** | **`2.42–4.03 nM` / `7.25–12.08 nM`** | Linear scaling assuming negligible accumulation (`AUC0–∞/24 h × fu`). | Derived from `PMID:9105542`, `PMID:1243665` |
| **Half-life (`t1/2`)** | **Dominant `t1/2α ≈ 1.2–1.5 h`; terminal `t1/2β ≈ 8 h`** | `t1/2α` (`0.4–3.0 h`, `CV 71%`) covers plasma `>80 ng/mL`; `t1/2β` (`5.7–9.4 h`, `CV 17%`, `n=8`). PD glucose-lowering lasts `8–10 h`. No age-related `t1/2` prolongation (`42–59 y` vs. `71–75 y`). | `PMID:9105542`, `PMID:10461687`, SmPC |
| **Derived `CL/F` and `Vd/F`** | **`CL/F = 5.88 L/h` (`98 mL/min`)**; **`Vz/F = 67.9 L`** (`0.97 L/kg`), `Vd,eff/F = 10.2 L` (`0.15 L/kg`) | Calculated from `30 mg / 5.1 µg·h/mL` and `t1/2β = 8 h` (or `t1/2α = 1.2 h`) for `70 kg`. Literature also quotes `Vd ≈ 0.63 L/kg`. | Derived from `PMID:9105542` |
| **Metabolism (Phase I / II)** | **Hepatic `CYP3A4` (principal)**; minor `CYP2C9`, `CYP2C19`, `CYP2D6` | Human recombinant `CYP3A4` `Vmax/Km` is `3–12×` higher than `CYP2C9/2D6/2C19`. Unchanged drug accounts for `≥80%` of plasma radioactivity through `8 h` (`AR-DF 33` main circulating metabolite); `4` inactive/weakly active metabolites identified. No major direct UGT clearance established. | `PMID:23987740`, `PMID:1243665`, `PMID:1103897` |
| **Excretion & Special Populations** | **`~95%` biliary/fecal, `~5%` renal** | Carrier-mediated hepatic uptake implicated in rats (`PMID:24085486`). Minimal accumulation in renal insufficiency or on `60 mg TID`; caution in hepatic impairment. | `PMID:1103897`, `PMID:1243665`, `PMID:24085486` |
| **BBB / CNS Penetration** | **SmPC: Does NOT cross BBB or placenta** | **Key discrepancy:** Rodent behavioral/microglial papers infer BBB passage qualitatively (e.g., forced swim test), but no quantitative human CSF or unbound brain `Kpuu` exists. | `Glurenorm` SmPC §5.2 vs. `PMID:34776934` |

---

## 3. Exact Free-Concentration Arithmetic & Target-Engagement Ratios

Unit conversion using calculated `MW = 527.636 g/mol`:
- `Cmax,total (30 mg mean) = (0.65 µg/mL × 1,000 ng/µg) / 527.636 g/mol = 1.2319 µM = 1,231.9 nM`
- `Cmax,u (fu = 0.010, 99.0% bound) = 1,231.9 nM × 0.010 = 12.32 nM (0.01232 µM)`
- `Cmax,u (fu = 0.006, 99.4% bound) = 1,231.9 nM × 0.006 = 7.39 nM (0.00739 µM)`
- `Cmax,u (60 mg single max, 2× linear = 1.30 µg/mL, fu = 0.010) = 24.64 nM (0.02464 µM)`
- `Cmax,u (30 mg upper outlier = 2.14 µg/mL, fu = 0.010) = 40.56 nM (0.04056 µM)`

| Exposure Scenario | `Cmax,u` (nM) | Ratio vs `100 nM` | Ratio vs `1 µM` | Ratio vs `10 µM` | Ratio vs SUR1 `450 nM` (`PMID:26044612`) | Ratio vs BV2 `5 µM` (`PMID:34776934`) | Ratio vs NLRP3 `>12.3 µM` (`PMID:31712208`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `30 mg` mean, `fu = 0.006` | `7.39 nM` | **`0.074`** | **`0.0074`** | **`0.00074`** | `0.016` | `0.0015` | **`<0.00060`** |
| `30 mg` mean, `fu = 0.010` *(ref)* | **`12.32 nM`** | **`0.123`** | **`0.0123`** | **`0.00123`** | `0.027` | `0.0025` | **`<0.00100`** |
| `60 mg` max single (scaled), `fu = 0.010` | `24.64 nM` | `0.246` | `0.0246` | `0.00246` | `0.055` | `0.0049` | `<0.00200` |
| `30 mg` upper outlier (`2.14 µg/mL`), `fu = 0.010` | `40.56 nM` | `0.406` | `0.0406` | `0.00406` | `0.090` | `0.0081` | `<0.00330` |
| `Cavg,ss,u` (`30 mg QD`), `fu = 0.010` | `4.03 nM` | `0.040` | `0.0040` | `0.00040` | `0.009` | `0.0008` | `<0.00033` |

### Empirical Target Potency Reality Check (NLRP3)
1. **Human THP-1 Macrophages (`PMID:31712208`, `PMC6985747`, DOI `10.1128/aac.01777-19`):** Lowes et al. (2020) tested second-generation sulfonylureas (glyburide, glimepiride, glisoxepide, gliquidone) against *C. albicans*- and LPS+ATP-triggered NLRP3/IL-1β release. Text accompanying Fig. 3 explicitly confirms **none of the other sulfonylureas matched glyburide (`IC50 ≈ 6.4–12.3 µM`)**, while MCC950 was `~1,000×` more potent than glyburide. Thus, gliquidone's cellular NLRP3 `IC50` is **strictly `>12.3 µM`** (secondary University of Queensland eSpace record cites `~100 µM`, representing an **`~8,100×` shortfall** vs. `12.32 nM` `Cmax,u`).
2. **Microglia / Aging Models (`PMID:34776934`, `PMC8587901`, DOI `10.3389/fnagi.2021.754123`):** LPS-stimulated BV2 neuroinflammation/NLRP3 suppression used **`5 µM` *in vitro*** (`406×` above human mean `Cmax,u`, and `4×` above even *total* `Cmax`) and **`10–20 mg/kg/day` i.p.** in mice (in `5% DMSO / 10% PEG / 20% Tween 80`; non-physiological vehicle and route). No human unbound brain exposure supports translatability.
3. **Other Recent Repurposing Literature:** `PMID:41022315` (SIRT2 / HK-2 kidney injury, NLRP3 modulation) and `PMID:41798070` (CPT1A / rat DSS colitis) similarly rely on micromolar/high-dose preclinical pharmacology without demonstrating human `Cmax,u` target engagement.

---

## 4. ClinicalTrials.gov Landscape (Aging, Inflammation, Longevity)

Across **6 total studies** indexed on ClinicalTrials.gov for `gliquidone`, **zero trials evaluate aging, longevity, Alzheimer's/neurodegeneration, inflammaging, or NLRP3-driven indications**:
- **`NCT00568074`** (Phase 4, `COMPLETED`): Efficacy and safety of repaglinide, Glurenorm®, and Glucobay® in Chinese T2DM subjects.
- **`NCT07907965`** (Phase 2, `ACTIVE_NOT_RECRUITING`): Guominkang safety/efficacy in diabetic kidney disease / T2DM / albuminuria.
- **`NCT02475499`**, **`NCT02476760`**, **`NCT02456428`** (`COMPLETED`, observational/comparator): Incretin-based drugs and pancreatic cancer, acute pancreatitis, and heart failure risks in T2DM.
- **`NCT01413035`** (Phase 1/2, `UNKNOWN`): Umbilical cord/placenta-derived MSCs in T2DM.

---

## 5. Safety, DDI, and Dose-Escalation Ceiling

1. **Hypoglycemia Blocks Dose Escalation & Normoglycemic Use:** Achieving `IC50` even at `5 µM` would require `~400×` higher free systemic exposure (multi-gram daily oral doses), triggering **severe, potentially fatal hypoglycemia**. Even standard doses (`15–30 mg`) raise mealtime insulin peaks `>40%` (`PMID:9105542`), and `4/47` (`8.5%`) renal-transplant NODM patients required dose reduction for hypoglycemia (`PMID:18793545`). Sulfonylurea-induced hypoglycemia carries heightened risk of falls, syncope, and cognitive injury in frail older adults.
2. **Cardiovascular Selectivity (Relative Class Advantage):** Whole-cell patch clamp (`PMID:26044612`) shows gliquidone is far more β-cell selective than glyburide (`IC50`: `SUR1 0.45 µM`, `SUR2A 119.1 µM`, `SUR2B 149.7 µM` vs. glyburide `0.03 / 0.01 / 0.09 µM`). Thus cardiac/vascular K<sub>ATP</sub> blockade is **unlikely** at clinical `Cmax,u` (`7–12 nM`), though severe off-target exposure would erode selectivity.
3. **DDI & Variability Liability:** High inter-subject PK variability (`Cmax CV 82%`, `AUC CV 56%`; `PMID:9105542`) combined with predominant **`CYP3A4`** clearance (`PMID:23987740`) and biliary/hepatic uptake dependence (`PMID:24085486`) creates hypoglycemia risk upon co-administration with strong `CYP3A4` inhibitors (e.g., azoles, macrolides).

---

## 6. Final Translational Assessment

**Verdict: `PK_LOW_EXPOSURE`.** At every approved oral regimen (`15–90 mg/day`), gliquidone's unbound plasma peak (`7.4–12.3 nM` mean; `≤40.6 nM` outlier) fails to achieve meaningful occupancy across `100 nM` (`0.12×`), `1 µM` (`0.012×`), `10 µM` (`0.0012×`), or empirical NLRP3 potency (`>12.3 µM`, `<0.001×`). Official SmPC labeling explicitly excludes BBB penetration, contradicting CNS NLRP3 repurposing claims. Furthermore, **dose escalation is clinically impossible** due to the primary K<sub>ATP</sub>/SUR1 insulin-secretagogue mechanism causing life-threatening hypoglycemia in normoglycemic older adults—rendering gliquidone unsuitable for direct NLRP3 repurposing without medicinal-chemistry redesign decoupling the sulfonylurea SUR1 pharmacophore (cf. `MCC950`/non-hypoglycemic diarylsulfonylureas).