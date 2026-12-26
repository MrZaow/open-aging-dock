<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4297583 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Cmax Audit: Tegoprazan (`CHEMBL4297583`) vs 15-PGDH (`HPGD`, `P15428`)

**ID:** `15pgdh_CHEMBL4297583` | **Drug:** Tegoprazan (`CJ-12420`, `LXI-15028`; K-CAB®) | **Formula:** `C20H19F2N3O3` | **MW:** `387.39 g/mol`  
**SMILES:** `Cc1nc2cc(C(=O)N(C)C)cc(O[C@H]3CCOc4cc(F)cc(F)c43)c2[nH]1` | **InChIKey:** `CLIQCDHNPDMGSL-HNNXBMFYSA-N`  
**Docking:** `-9.998 kcal/mol` | **Verdict:** **`PK_PULSE_ONLY`**

## 1. Executive Summary & Target-Context Clarification

Tegoprazan is a reversible potassium-competitive acid blocker (P-CAB) of gastric H⁺/K⁺-ATPase (`CHEMBL2095173`), approved in South Korea (2018), China, and Mexico, **without FDA or EMA approval** (OpenFDA label lookup: HTTP 404; ChEMBL `max_phase = 3.0`).

**ChEMBL pre-fetch clarification:** All 9 IC50 (17 total) rows under `CHEMBL612545` ("Unchecked") derive from `CHEMBL5154922` (`PMID:35604136`, *J Med Chem* 2022) and test **recombinant pig gastric H⁺/K⁺-ATPase** (WT `IC50 = 2,300 nM`, `CHEMBL5167556`; mutants `1,800` [A339S] to `>200,000 nM` [A335V]), **not 15-PGDH**. Human 15-PGDH (`CHEMBL1293255`, UniProt `P15428`) has **0 ChEMBL activity records** for tegoprazan, and EuropePMC returns **0 hits** linking tegoprazan to 15-PGDH/HPGD/SW033291. Dedicated `CHEMBL1293255` inhibitors reach `IC50 = 0.05–0.22 nM` (`CHEMBL6151495`, `CHEMBL6170291`, `CHEMBL6173663`, `CHEMBL6152103`).

At clinical oral doses (`25–100 mg QD`), tegoprazan yields **`Cmax,u = 42.5–320.0 nM`** (`fu = 0.087`) with short `t1/2` (`4.0–5.0 h`) and low `Cavg24,u` (`14.1–52.5 nM`). Even at an optimistic `IC50 = 100 nM`, standard `50 mg QD` produces only a brief **~1.8–3.7 h pulse** (`1.1–1.8×` peak) and remains well below `1 μM` (`0.11–0.18×`) and `10 μM` (`0.011–0.018×`). Unlike acidic parietal canaliculi, cytosolic 15-PGDH offers **zero weak-base ion-trapping**. Verdict: **`PK_PULSE_ONLY`** (functionally `PK_LOW_EXPOSURE` if true 15-PGDH `IC50 ≥ 1 μM`).

## 2. Dosing Regimens, Bioavailability & Food Effect

| Regimen / Form | Status & Clinical Context | References |
| :--- | :--- | :--- |
| **50 mg PO QD** (4–8 wk; tab/ODT) | Approved KR (EE/NERD/GU/*H. pylori*), CN, MX; non-Asian trial TOP-GERD (`NCT06991348`). ODT BE w/ or w/o water & NG tube. No FDA/EMA label. | `PMID:30843245`, `PMID:42829447`, `PMID:38974342` |
| **25 mg PO QD** (up to 24 wk) | Approved KR EE maintenance; Phase 3 NSAID ulcer prophylaxis (`NCT04840550`). | `PMID:36314172`, `PMID:42325011`, `PMID:41077753` |
| **12.5 mg PO BID** (14 d) | Phase 1 exploratory; higher `Cmin,ss` & nocturnal pH control vs 25 mg QD. | `PMID:41551733` (`PMC12806658`) |
| **100 mg QD / 50 mg BID–TID** | Phase 3 EE (`NCT03006874`) and *H. pylori* dual/triple regimens (50 mg BID–TID, 100 mg BID). | `PMID:30843245`, `PMID:41531249`, `PMID:43201851` |
| **200–400 mg SAD / 200 mg MAD** | Phase 1 healthy males (`CJ-12420`); dose-proportional exposure, mild AEs only. | `PMID:31437865`, `PMID:33355910` |
| **IV (`LX22001`)** | Phase 1 SAD/MAD completed Jan 2025 in China (`N=100`); PK data not yet published. | `NCT06561542` |

- **Absolute oral `%F`:** **Not publicly disclosed** (no published human IV vs PO crossover study). `[14C]`tegoprazan mass balance (`PMID:40349123`, `NCT05883306`) recovered `97.77%` (`50.51 ± 3.35%` urine, `47.26 ± 3.06%` feces), and Caco-2 `Papp,A→B = 12.53 ± 1.32 × 10^-6 cm/s` (`PMC9230797`). It is **BCS Class II** with pH-dependent solubility (`223 mg/mL` pH 1, `0.7 mg/mL` pH 3, `0.02 mg/mL` pH 6.8, `45.3 mg/L` pH 7; `PMC9230797`, `PMC9862396`). Rat TPGS melt granulation (`PMID:42883150`) and nanosuspension (`PMID:43093721`) boosted exposure `1.8–2.1×`, confirming dissolution-limited absorption of raw drug.
- **Food effect:** `AUC` unchanged, **`Cmax` reduced ~39–46%**, `Tmax` delayed: standard meal `Cmax` GMR `0.538` (90% CI `0.500–0.579`), `AUC` `0.902` (`0.869–0.936`), `Tmax` `1.0 → 3.92 h`; high-fat meal `Cmax` GMR `0.540` (`0.421–0.691`), `AUC` `1.046` (`0.966–1.132`), `Tmax` `1.0 → 3.0 h` (obs. `803.0 → 492.0 ng/mL`, `-38.7%`) (`PMC12280725`, `PMC9230797`, `PMID:34246485`).
- **Repeat-dose `Cmax` drop:** At `100 mg QD`, Day 7 `Cmax` fell **`40.2%`** (`1,413.3 → 845.2 ng/mL`) and `52.9%` at `200 mg QD` with unchanged `AUC0–24` (`PMC9230797`, `PMC9862396`), linked to higher intragastric pH lowering solubility/dissolution rate.

## 3. Human ADME & PK Parameter Table

*(Primary unbound fraction **`fu = 0.087`** [91.3% bound]; secondary literature ref **`fu = 0.124`** [87.6% bound] in `PMC9862396` Table 1.)*

| Parameter | Value | Notes / Source |
| :--- | :--- | :--- |
| **pKa / LogP / TPSA / HBD** | `5.1` (base; `5.20`) / `1.75–2.91` (`3.75` ALogP) / `67.45 Å²` / `1` | HBA `4`, Ro5 `0`, QED `0.74` (ChEMBL, `PMC9230797`, `PMC9862396`) |
| **Protein binding (`fu`)** | **`0.087`** (alt. `0.124`) | M1 discrepancy: `0.257` (SimCYP) vs `0.01` (PK-Sim) (`PMC9230797`, `PMC9862396`) |
| **B/P ratio / `Vss`** | `0.792` (M1 `1.116`) / `1.0 L/kg` (~`70 L`; init. `1.55 L/kg`) | SimCYP Rodgers & Rowland Method 2 (`PMC9230797`) |
| **Oral `%F` (human)** | **Not disclosed** | High `Papp`, BCS II, `97.77%` total `[14C]` recovery (`PMID:40349123`) |
| **`CL` / `CLR` / `t1/2`** | `17.8 L/h` / `1.1–1.31 L/h` / **`3.65–5.39 h`** | `~5%` unchanged in urine; `[14C]` `t1/2 4.33 h` (TRA `8.72 h`); M1 `12.6–14.8 h` (`PMC9230797`, `PMC12806658`) |
| **Metabolism & Excretion** | **CYP3A4 (`71.6–75%`)**, **CYP2C19 (`20.2%`)**; total hepatic `91.8%` | M1 (`6.8–8.3%` dose; `40.1%` TRA; parent `34.8%`), oxidation, glucuronidation, sulfation; `50.5%` urine / `47.3%` feces (`PMC9862396`, `PMID:40349123`) |
| **CYP DDI & Ethnicity** | + Clarithromycin: `AUC` GMR `2.67` (`2.46–2.89`), `Cmax` `1.94` (`1.60–2.28`) | PBPK rifampicin: `AUC` ↓`5.26–5.71×`, `Cmax` ↓`3.28–3.51×`. Minimal CYP perpetrator risk (proguanil/atorvastatin/NSAIDs/tacrolimus). KR≈MX PK (`PMC12280725`, `PMC9862396`, `PMID:41553168`, `PMID:40573226`) |
| **Hepatic Impairment (50 mg)** | Mild/Mod/Severe `Cmax` GMR: `0.82/1.03/1.07`; `AUC`: `1.23/1.77/1.96` | `fu`, `t1/2`, `CLR` unchanged; no adjustment in mild HI (`PMID:39932678`, `NCT04494269`) |
| **BBB / CNS Penetration** | **No human CSF or rodent brain `Kp`/`Kp,uu` reported** | Caco-2 efflux ratio **`0.93`** (<2, non-P-gp substrate); CNS-favorable phys-chem; lower depression risk vs PPIs (`N=6.10M`, aOR PPI vs TPZ `1.34`, `PMID:41527317`) |

## 4. Free-Concentration Math & Target-Engagement Ratios

Formula: `Cmax,total [nM] = (ng/mL ÷ 387.39) × 1,000`; `Cmax,u = Cmax,total × fu`; `Cavg24,u = (AUC0–24 ÷ 387.39 ÷ 24) × 1,000 × 0.087`.

| Dose / Condition | `Cmax,tot` (ng/mL / μM) | `Cmax,u` (`fu=0.087`) | `Cmax,u` (`fu=0.124`) | `AUC0–24` (ng·h/mL) | `Cavg24,u` (nM) | `/100 nM` | `/1 μM` | `/10 μM` | `t >100 nM`* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **12.5 mg BID** D14 fed | `120.7 / 0.312` | **`27.1 nM`** | `38.6 nM` | `1,673` | `15.7` (`Cmin,u 8.8`) | `0.27×` | `0.027×` | `0.0027×` | `0 h` |
| **25 mg QD** D14 fed | `189.3 / 0.489` | **`42.5 nM`** | `60.6 nM` | `1,507` | `14.1` (`Cmin,u 2.4`) | `0.43×` | `0.043×` | `0.0043×` | `0 h` |
| **50 mg SD** fasted (`[14C]`) | `634.0 / 1.637` | **`142.4 nM`** | `202.9 nM` | NR | NR | `1.42×` | `0.142×` | `0.0142×` | `~2.2 h` |
| **50 mg SD** fasted (obs) | `803.0 / 2.073` | **`180.3 nM`** | `257.0 nM` | `2,837` | `26.5` (`C24h ~4.5`) | **`1.80×`** | **`0.180×`** | **`0.0180×`** | `~3.7 h` |
| **50 mg SD** high-fat fed | `492.0 / 1.270` | **`110.5 nM`** | `157.5 nM` | `3,017` | `28.2` | `1.10×` | `0.110×` | `0.0110×` | `~0.6 h` |
| **50 mg QD SS** (pred.) | `590.7 / 1.525` | **`132.7 nM`** | `189.1 nM` | `2,994` | `28.0` | `1.33×` | `0.133×` | `0.0133×` | `~1.8 h` |
| **50 mg SS + clarithro** | `948.2 / 2.448` | **`212.9 nM`** | `303.5 nM` | `8,199` | `76.7` | `2.13×` | `0.213×` | `0.0213×` | `~6.5 h` |
| **100 mg SD** fasted (obs) | `1,425.0 / 3.678` | **`320.0 nM`** | `456.1 nM` | `5,611` | `52.5` | **`3.20×`** | **`0.320×`** | **`0.0320×`** | `~7.6 h` |
| **100 mg QD** D7 SS (obs) | `845.2 / 2.182` | **`189.8 nM`** | `270.5 nM` | NR | NR | `1.90×` | `0.190×` | `0.0190×` | `~4.2 h` |
| **200 mg SD** (scaled†) | `2,850.0 / 7.357` | **`640.1 nM`** | `912.2 nM` | `11,222` | `105.0` | `6.40×` | `0.640×` | `0.0640×` | `~12.0 h` |

*\*Monoexponential post-`Tmax` duration above `100 nM` (`t1/2 = 4.33–4.5 h`; `6.0 h` + clarithromycin). †Linearly scaled from `100 mg` (`PMID:31437865`); Day 7 `Cmax` drops ~53% at `200 mg`. **M1** (`MW 373.36`, H⁺/K⁺-ATPase `IC50 6.19 μM` vs parent `0.53 μM`; unknown on 15-PGDH): 50 mg fasted `198.8 ng/mL` = `532.5 nM` total → `136.8 nM` (`fu=0.257`) or `5.3 nM` (`fu=0.010`).*

**Henderson-Hasselbalch ion-trapping warning:** At `50 mg SD` fasted, systemic `Cmax,u` (`180.3 nM`) is only `0.34×` porcine H⁺/K⁺-ATPase `IC50` (`0.53 μM`, `PMC9230797`; `Kd = 0.56 ± 0.04` & `2.70 ± 0.24 μM` at pH 7.2, `PMID:39547508`) and `0.078×` recombinant WT `IC50` (`2,300 nM`, `CHEMBL5167556`). Gastric efficacy relies on **~1,254× (pH 2.0) to ~3,962× (pH 1.5)** weak-base (`pKa 5.1`) accumulation in parietal canaliculi. **15-PGDH is neutral-pH cytosolic** across muscle, cartilage, HSCs, liver, heart, and BBB-myeloid cells (`PMID:41308124`, `PMID:40397680`, `PMID:42398271`, `PMID:43017731`, `PMID:42228536`): **no ion-trapping amplification occurs**, so chronic target engagement requires `IC50 ≤ 14–28 nM` at `25–50 mg QD`.

## 5. ClinicalTrials.gov & Long-Term Safety Audit

- **CT.gov (`query.intr=tegoprazan`):** **`66` trials** (`28` Completed, `10` Recruiting, `4` Active/NR, `5` NYR, `1` Enrolling by inv., `18` Unknown; P1: `20`, P2: `3`, P3: `9`, P4: `17`; `query.term` incl. `CJ-12420`/`LXI-15028`: `86`). **0** trials evaluate 15-PGDH, sarcopenia, frailty, AD/PD, fibrosis, or longevity.
- **Key chronic / vascular / PK trials:** `NCT07687706` (TegoStroke, P3, `N=1,524`, ischemic stroke on antiplatelets); `NCT04840550` (P3, `N=392`, 24-wk NSAID ulcer prevention, `PMID:42325011`); `NCT04022096` (P3, `N=351`, 24-wk EE maint., `PMID:36314172`, `PMID:41077753`); `NCT07920679` (`N=12,868`, long-term 25 mg maint. to 2030); `NCT04416581` (PROTECT-HBR, `N≈3,320`, 12 mo CV antithrombotic, `PMID:40188976`); `NCT05723510` (NOAC DDI); `NCT05267743` (P4 ERD); `NCT05883306` (`[14C]` mass balance); `NCT04494269` (hepatic impairment); `NCT06561542` (`LX22001` IV). *(Note: `PMID:42005663` Mendelian randomization nominally linked tegoprazan to aging via `ATP1B3`, not 15-PGDH.)*
- **Safety (not `PK_SAFETY_BLOCK`, but chronic liabilities exist):** Lower hepatic events vs esomeprazole (`aHR 0.73`, `PMID:42846181`); rare RUCAM-possible DILI (`0.17/100 PY`, HR `0.98` vs H2RA, `1.63` vs PPI, `PMID:42854772`); lower incident CKD vs PPIs (`HR 1.22` PPI vs TPZ, `PMID:42695987`) and no ESKD risk (`PMID:41923553`); lower GI bleeding w/o excess MACCE post-PCI (`PMID:42744843`). At 24 wk (`25 mg QD`), gastrin (`73.2 vs 97.6 pg/mL`, `P=0.012`) and hypergastrinemia `>115 pg/mL` (`16.3% vs 26.5%`, `P=0.039`) were **lower** than lansoprazole 15 mg (`PMID:41077753`). **Gaps:** No >6-mo RCT safety yet (`PMID:43017358`), no published thorough-QT/hERG study, and high-dose chronic hypochlorhydria (malabsorption, dysbiosis, enteric infection, ECL hyperplasia) plus CYP3A4 victim DDI constrain dose escalation.

## 6. Verdict: **`PK_PULSE_ONLY`**

Standard oral `50 mg` transiently clears `100 nM` unbound (`142–180 nM` fasted, `111 nM` fed, `133 nM` SS; `~1.8–3.7 h` above `100 nM`) but fails sustained chronic exposure (`Cavg24,u = 26.5–28.2 nM`, `t1/2 ~4.3–5.0 h`) and misses `1 μM` (`0.11–0.18×`) and `10 μM` (`0.011–0.018×`). **Next gate:** Run a direct human 15-PGDH (`P15428`) biochemical `IC50` assay (+ `M1`); advance only if `IC50 ≤ 25–100 nM` (plus rodent `Kp,uu,brain` for CNS indications), otherwise deprioritize as functionally `PK_LOW_EXPOSURE` in favor of sub-nM 15-PGDH scaffolds (`CHEMBL1293255`).