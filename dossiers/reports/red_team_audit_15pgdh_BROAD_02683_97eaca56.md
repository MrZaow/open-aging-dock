<!-- task_key=red_team_audit:15pgdh_BROAD_02683 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 4 Red-Team Audit — Mebendazole vs. 15-PGDH (`HPGD`)

**Candidate:** `15pgdh_BROAD_02683` · **Name:** mebendazole (`CHEMBL685`, CAS `31431-39-7`) · **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`UniProt P15428`, `HPGD`, EC `1.1.1.141`, 266 aa, `CHEMBL1293255`) · **Consensus Docking:** `-10.014 kcal/mol` (no MD, no `IC50`/`Ki`) · **Prior Verdict:** `UNCERTAIN_NEEDS_DATA` (`INTERMITTENT_PULSE_ONLY`) · **Red-Team Verdict:** **`DOWNGRADE_RISK`**

---

## 1. Executive Challenge to Prior Verdict

The prior assessment (`UNCERTAIN_NEEDS_DATA` / `INTERMITTENT_PULSE_ONLY`) understates **four hidden disqualifiers** uncovered by multi-source verification:

1. **Severe, inverted polypharmacology missed by prior triage.** Mebendazole is not merely a tubulin inhibitor: it binds **DYRK1B** at **`Kd = 7 nM`** (`IC50 = 360 nM`, `PMID:31010428`) and **MAPK14 (p38α)** at **`IC50 = 104 ± 46 nM`** (`PMID:33021050`), driving a **pro-inflammatory M2→M1 macrophage switch**—directly opposing the reparative macrophage/PGE₂ niche documented in aged muscle 15-PGDH biology (`PMID:33303683`).
2. **Quantified Phase 1 hepatotoxicity independent of cytotoxic chemotherapy.** High-dose oral trials report **26.7% (4/15)** Grade 3 ALT/AST elevations at 200 mg/kg/day (`PMID:33506200`, `NCT01729260`) and **Grade 3 GGT, bilirubin, and AST elevations plus lymphopenia** in pediatric *monotherapy* (`PMID:41458919`).
3. **Formulation/prodrug rescue backfires.** Urea-based prodrugs (`PMID:43093735`) and cyclodextrin complexes (`PMID:43169150`) boost systemic exposure, but raising `Cmax,u` **worsens** engagement of DYRK1B, MAPK14, and mammalian tubulin plus DILI/neutropenia risk rather than fixing target selectivity.
4. **Structural/docking false-positive bias and 15-PGDH tumor-suppressor paradox.** `-10.014 kcal/mol` implies `Kd ≈ 46–88 nM` (`LE = 0.455 kcal/mol/HA`), yet 0/50 nearest ChEMBL analogs (`Tanimoto ≥ 0.40`) have recorded 15-PGDH activity. Meanwhile, systemic 15-PGDH inhibition carries on-target pro-tumorigenic PGE₂ risk (e.g., colorectal cancer progression).

---

## 2. Novelty, Target Biology & SAR Verification

- **PubMed / EuropePMC novelty:** Zero peer-reviewed studies report mebendazole inhibiting or modulating human 15-PGDH (`HPGD`). EuropePMC returned 5 incidental co-mentions (`mebendazole` + `15-PGDH`/`HPGD`/`SW033291`), none experimental (e.g., oncology review `PMID:32124955`; in silico Ewing sarcoma paper `PMID:35721972`). Direct PubMed strict query and ChEMBL `CHEMBL1293255` contain **0** records for `CHEMBL685`.
- **Physicochemical properties (`CHEMBL685`):** Formula `C16H13N3O3`; MW **`295.30 Da`**; `aLogP = 2.97`; `TPSA = 84.08 Å²`; `HBD = 2`, `HBA = 4`, `RTB = 3`, `3` aromatic rings, `22` heavy atoms; `0` Ro5 violations; `QED = 0.73`. Note tautomer equivalence: task SMILES `COC(=O)Nc1nc2ccc(C(=O)c3ccccc3)cc2[nH]1` corresponds to canonical ChEMBL `COC(=O)Nc1nc2cc(C(=O)c3ccccc3)ccc2[nH]1` (5/6-benzoylbenzimidazole-2-carbamate).
- **Thermodynamic plausibility & docking critique:** At `ΔG = -10.014 kcal/mol`, $K_d = \exp(\Delta G / RT)$ corresponds to **`45.7 nM`** (298 K) or **`87.8 nM`** (310 K), giving an unusually aggressive ligand efficiency **`LE = 0.455 kcal/mol/HA`**. Empirical docking frequently over-scores flat 3-ring aromatic-carbonyl chemotypes (benzimidazole + benzophenone) via π-stacking inside the hydrophobic SDR substrate channel of 15-PGDH (6 PDBs on `P15428`: `2GDZ`, `8CVN`, `8CWL`, `8FD8`, `9PFL`, `9PFM`).
- **ChEMBL 15-PGDH benchmark gap (`CHEMBL1293255`, 783 `IC50` rows):** Potent modern 15-PGDH inhibitors are picomolar/sub-nanomolar **5,6- and 6,6-fused bicyclic alcohols/heteroaryls** (`CHEMBL6115043`, `PMID:40104792`: `CHEMBL6151495` **`0.05 nM`**, `CHEMBL6170291` **`0.05–0.22 nM`**, `CHEMBL6173663` **`0.06–0.27 nM`**, `CHEMBL6152103` **`0.06 nM`**). None of the 50 closest ChEMBL neighbors (`Tanimoto ≥ 0.40`) to mebendazole are tested active on `CHEMBL1293255`. Without MD stability or recombinant enzyme `IC50`, docking alone does not justify advancing a promiscuous drug over purpose-built sub-nM scaffolds (or literature tool `SW033291`, `PMID:33303683`, `PMID:41308124`).

---

## 3. Quantitative Human PK, Free-Drug Math & Delivery

- **Oral bioavailability (`%F`) & first-pass metabolism:** Absolute human `%F` of `[³H]`-mebendazole **oral solution** was **`17%`** (pilot, IV `t1/2 = 1.16 h`, oral `0.74 h`, `Vd = 2.03 L/kg`, `PMID:7126419`) and **`22%`** (crossover n=5, IV `t1/2 = 1.12 h`, oral `0.93 h`, `Tmax = 0.42 h`, `PMID:3978023`). Gastrointestinal absorption of *dissolved* drug is nearly complete, so low `%F` reflects **extensive first-pass hepatic clearance** (primarily CYP3A4-mediated; elevated by cimetidine, suppressed by carbamazepine). Commercial tablets add **dissolution-rate limitation**, yielding absorption-limited apparent `t1/2 ≈ 2.8–9 h`, enterohepatic recycling, massive inter-individual variability, and **`<2%` unchanged urinary excretion** (FDA label). Note metabolite correction: `PMID:3978023` identifies the major unconjugated metabolite as **`2-amino-5(6)-[α-hydroxybenzyl]benzimidazole`**, not `2-amino-5(6)-benzoylbenzimidazole`.
- **Plasma protein binding:** **`90–95%`** (`fu = 0.05–0.10`, FDA label).
- **Food effect (FDA label, 500 mg single chewable dose):** Fasted `Cmax = 14.0 ng/mL` (`AUC_last = 175 ng·h/mL`, `Tmax = 1.5 h`) vs. high-fat meal **`56.2 ng/mL`** (`AUC_last = 456 ng·h/mL`, `Tmax = 4.0 h`) — a **`4.0×` `Cmax`** and **`2.6×` AUC** increase.

| Clinical Dosing Scenario | Total `Cmax` (ng/mL) | Total `Cmax` (nM) | Unbound `Cmax,u` (`fu = 0.05–0.10`, nM) | Ratio `Cmax,u / DYRK1B Kd (7 nM)` | Ratio `Cmax,u / MAPK14 IC50 (104 nM)` | Hypothetical Ratio at `15-PGDH IC50 = 100 nM` | Hypothetical Ratio at `15-PGDH IC50 = 500 nM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 500 mg single, fasted (FDA label) | 14.0 | 47.4 | **2.37 – 4.74** | 0.34 – 0.68× | 0.02 – 0.05× | 0.02 – 0.05× | 0.005 – 0.01× |
| 500 mg single, high-fat meal (FDA label) | 56.2 | 190.3 | **9.52 – 19.03** | **1.36 – 2.72×** | 0.09 – 0.18× | 0.10 – 0.19× | 0.02 – 0.04× |
| High-dose echinococcosis/oncology, low end | 17.0 | 57.6 | **2.88 – 5.76** | 0.41 – 0.82× | 0.03 – 0.06× | 0.03 – 0.06× | 0.006 – 0.01× |
| High-dose typical peak (150 ng/mL) | 150.0 | 508.0 | **25.4 – 50.8** | **3.63 – 7.26×** | 0.24 – 0.49× | 0.25 – 0.51× | 0.05 – 0.10× |
| High-dose upper peak (500 ng/mL) | 500.0 | 1,693.2 | **84.7 – 169.3** | **12.1 – 24.2×** | **0.81 – 1.63×** | 0.85 – 1.69× | 0.17 – 0.34× |

*Interpretation:* MW = `295.30 Da`; `nM = (ng/mL ÷ 295.30) × 1000`. Achieving `Cmax,u / IC50 ≥ 1.0` for 15-PGDH would require either an **extraordinary `<20 nM` true `IC50`** at the 500 mg fed label dose or **upper-range high-dose oncology exposure** (`~500 ng/mL` total, `IC50 ≤ 100 nM`). In *both* regimes, **DYRK1B is saturated 1.4–24× above its `Kd`**, leaving zero therapeutic selectivity window.

- **Polymorphism & delivery strategies:** **Polymorph A** (`~9.8 µg/mL`, most stable) minimizes systemic uptake; **Polymorph B** (`~71.3 µg/mL`) is unstable/more toxic; **Polymorph C** (`~35.4 µg/mL`, patented for glioma/oncology e.g., `US11110079B2`) is the systemic oral reference. **Urea-based prodrug `2i`** (`PMID:43093735`, 2026) achieved **`~10×` higher `Cmax`** and **`~2×` AUC** in mice (note formulation confound: solution prodrug vs. parent suspension), while HP-β-cyclodextrin complexes (`PMID:43169150`) and lipid nano-systems improve dissolution. **Crucial caveat:** none of these reduce hepatic first-pass *metabolite* load at equal AUC or separate 15-PGDH activity from off-target kinase/tubulin toxicity.

---

## 4. Polypharmacology, Off-Targets & Safety Profile

| Target / Liability | ID / Assay | Potency / Finding | Translational Impact |
| :--- | :--- | :--- | :--- |
| **DYRK1B** (human) | `PMID:31010428` | **`Kd = 7 nM`**, `IC50 = 360 nM` | **Severe confound:** M2→M1 pro-inflammatory macrophage polarization opposes PGE₂-driven muscle repair (`PMID:33303683`) |
| **MAPK14 / p38α** (human) | `PMID:33021050` | **`IC50 = 104 ± 46 nM`** (biochem + live cells) | Alters inflammatory/stress signaling at high systemic peaks; invalidates pure 15-PGDH mechanistic attribution |
| **Mammalian tubulin / cytotoxicity** | `CHEMBL4251617` (`PMID:29288939`); `PMID:33021050` | `SK-OV-3 EC50 = 500 nM`; `A549 EC50 = 900 nM`; GBM `IC50 = 288 nM–2.1 µM` | Anti-mitotic cytostasis, marrow suppression, **aneugenicity** alert (`PMID:34386097`, `PMID:42198488`) |
| **VEGFR2 (`KDR`)** | `CHEMBL279` (`PMID:22780961`, `PMID:33636537`) | `IC50 = 3.6–4.3 µM` (repeat `8.8 µM`) | Weak at standard `Cmax,u`, relevant only if local/tissue accumulation or high-dose loading |
| **ABL1** | `CHEMBL1862` (`PMID:22369268`, `PMID:22795629`) | `Ki = 4.6 µM`; `IC50 = 5.0 µM` | Low direct risk at standard `Cmax,u` (`<20 nM`) |
| **ABCB1 (P-gp)** | `CHEMBL4302` (`CHEMBL1908284`) | ATPase activator (`ratio = 2.0`); calcein-AM `38.6%` | Potential efflux/CNS and DDI liability (confounds BBB reliability) |
| **hERG (`KCNH2`) / COX-1 / COX-2 / GPCR panel** | `CHEMBL240`, `CHEMBL221`, `CHEMBL230` (`PMID:37468498`, `CHEMBL1909046`) | **Clean:** hERG `AC50 > 30 µM` (`<50%` @ `10 µM`); COX-1/2 & ~30 GPCRs `<50%` @ `10 µM` | Low direct QT/torsades and NSAID/COX confounding risk |

- **Clinical toxicity & regimen classification (`REJECTED_CLINICAL_SAFETY` for chronic healthy-aging; strictly `INTERMITTENT_PULSE_ONLY` at best for experimental oncology/parasitology):**
  - **DILI / Hepatotoxicity:** `NCT01729260` (`PMID:33506200`, n=24 + TMZ): **4/15 (26.7%)** at 200 mg/kg/day had reversible **Grade 3 ALT/AST** after 1 month. Pediatric *monotherapy* (`PMID:41458919`, n=17, 1,250–2,500 mg/m²/day): Grade 3 **GGT, bilirubin, and AST**, lymphopenia (`n = 6`), Grade 4 vomiting (`n = 1`), mean PFS `7.6 weeks`. LiverTox (`PMID:31643915`): rare acute hepatocellular/mixed DILI on multi-day/prolonged courses. Long-term echinococcosis (`PMID:4025689`, `PMID:3148786`) requires continuous TDM and LFT/CBC surveillance.
  - **Hematologic:** FDA label warns of reversible **neutropenia** and **agranulocytosis** (+ glomerulonephritis) on high/prolonged dosing; `NCT01837862` (`PMID:38234020`, n=10 + bev/irinotecan) logged G3/4 neutropenia (`n = 3`) and lymphopenia (`n = 4`).
  - **Severe DDI:** Avoid concomitant **metronidazole** — FDA warning for life-threatening **Stevens-Johnson syndrome (SJS) / toxic epidermal necrolysis (TEN)**.
  - **Teratogenicity / Embryotoxicity:** Embryotoxic and teratogenic in rats; **contraindicated in pregnancy** (especially 1st trimester).
  - **Target-level oncology caveat:** 15-PGDH (`HPGD`) acts as a tumor suppressor in colorectal cancer via PGE₂ clearance; chronic systemic inhibition risks pro-tumorigenic signaling in aged populations, requiring tissue-targeted or strictly pulsed paradigms (`PMID:43176735`, `PMID:43017731`).

---

## 5. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation / Novelty** | Novel in literature (0 PubMed/ChEMBL hits), but zero MD, zero `IC50`/`Ki`, and 0/50 active ChEMBL analogs (`Tanimoto ≥ 0.40`); high docking false-positive risk (`LE = 0.455`) | **HIGH** | `CHEMBL1293255`; `P15428`; `PMID:40104792` |
| **Selectivity / Off-Target** | **`DYRK1B Kd = 7 nM`** (M1 macrophage switch) & **`MAPK14 IC50 = 104 nM`** invert selectivity window vs. predicted `15-PGDH Kd ≈ 46–88 nM`; tubulin cytotoxicity `288–900 nM` | **CRITICAL** | `PMID:31010428`; `PMID:33021050`; `CHEMBL4251617` |
| **Oral PK / `Cmax,u` Margin** | Low `%F` (`17–22%` solution, lower tablets), `fu = 0.05–0.10`, 4× food effect; fed 500 mg `Cmax,u = 9.5–19 nM` hits DYRK1B (`1.4–2.7×`) before plausible 15-PGDH engagement | **HIGH** | `PMID:7126419`; `PMID:3978023`; FDA label |
| **DILI & Hematologic Safety** | 26.7% G3 ALT/AST at 200 mg/kg/d; monotherapy G3 GGT/bili/AST; agranulocytosis/neutropenia; metronidazole SJS/TEN | **CRITICAL** | `PMID:33506200`; `PMID:41458919`; `PMID:31643915`; FDA label |
| **Genotox / Repro / hERG** | Aneugenicity class alert & rat teratogenicity (pregnancy contraindication); **hERG clean** (`AC50 > 30 µM`) & COX-1/2 clean | **HIGH** *(cardiac LOW)* | `PMID:34386097`; `PMID:42198488`; `PMID:37468498` |
| **Access / Cost / FTO** | CAS `31431-39-7`; cheap OTC (`P`) in UK (£4.50–10) & pharmacy BE (€6–12), Rx-only US ($50–200+ cash); Polymorph C & 15-PGDH use patents (`US11110079B2`, `WO2020252146A1`) | **LOW–MOD** | FDA/UK/BE status; patent filings |

---

## 6. Lab Access, FTO & Decisive Kill-Gate

- **Access:** Widely stocked generic/chemical standard (`CAS 31431-39-7`). Cheap OTC *Ovex*/*Vermox* in UK (`~£4.50–10`) and pharmacy *Vermox* in Belgium (`~€6–12`); US *Emverm* is Rx-only (`~$50–200+` cash without insurance).
- **FTO:** Base molecule off-patent (launched 1971), but oncology/Polymorph C (`US11110079B2`) and 15-PGDH aged-tissue rejuvenation method-of-use (`WO2020252146A1`) filings restrict commercial repurposing freedom.
- **Recommendation (`DOWNGRADE_RISK`):** Deprioritize mebendazole for 15-PGDH geroscience repurposing relative to selective non-tubulin/non-kinase 15-PGDH scaffolds (`CHEMBL6115043` bicyclics, `0.05–0.27 nM`). Only run a low-cost orthogonal kill-gate if screening the entire scaffold cluster: cell-free recombinant human **15-PGDH (`P15428`) `IC50`** paired with counter-screens for **`DYRK1B`**, **`MAPK14`**, and **mammalian tubulin polymerization** — require **`15-PGDH IC50 < 20 nM`** AND **`>50×` selectivity over `DYRK1B`** (virtually unreachable for parent mebendazole given `DYRK1B Kd = 7 nM`).