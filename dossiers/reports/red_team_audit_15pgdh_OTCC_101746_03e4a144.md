<!-- task_key=red_team_audit:15pgdh_OTCC_101746 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit: Sesamolin (`OTCC_101746`) vs. 15-PGDH (`15pgdh`)

**Candidate:** `15pgdh_OTCC_101746` | **Molecule:** Sesamolin (`CHEMBL2059646`, CID `101746`, CAS `526-07-8`)
**Target:** 15-PGDH [NAD+] (`HPGD`, UniProt `P15428`, `CHEMBL1293255`) | **Docking:** `-9.756 kcal/mol` (`md_verdict: null`)
**Prior Verdict:** `UNCERTAIN_NEEDS_DATA` | **Audit Verdict:** **`DOWNGRADE_RISK`**

## 1. Executive Challenge

The prior rationale rightly noted missing human PK, acid lability, and absent MD/wet-lab data, but **overstated three assumptions**:

1. **`CHRONIC_DAILY_CANDIDATE` is untenable:** Isolated sesamolin has no GLP repeat-dose, DILI, hERG, or genotoxicity package (`PMID:34641392`), causes developmental toxicity in zebrafish at 25–50 uM (`PMID:40819700`), bears **two methylenedioxyphenyl (MDP)** CYP-MBI/catechol-quinone alerts, and hydrolyzes to **sesamol** (high-dose rodent forestomach carcinogen, `PMID:1483943`, `PMID:9472713`). On-target **`HPGD` is a colon tumor suppressor** (`PMID:15574495`, `PMID:16880406`), favoring **`INTERMITTENT_PULSE_ONLY`** (or localized) dosing, not chronic daily systemic use.
2. **`OTC/Nutra` tractability is overstated:** Pure sesamolin (`CAS 526-07-8`, >=97–98%) is **not** an isolated OTC supplement or cheap generic—it costs **~$18,000–$46,600/g** strictly for lab use.
3. **Free-exposure collapse & docking inflation:** With **0 H-bond donors (`HBD = 0`)** against the Ser138–Tyr151–Lys155 SDR pocket, `-9.756 kcal/mol` risks hydrophobic-packing bias. Even using acid-stable **sesamin** as an optimistic human surrogate (`Cmax,tot ≈ 7.6 nM`), **`Cmax,u` (0.08–0.76 nM) sits 93–1,752× below `Kd,pred` (70.6–133.5 nM)** and >1,300× below realistic 1 uM hits.

## 2. Chemical Identity, SAR & Structural Alerts

Input SMILES `c1cc2c(cc1O[C@H]1OC[C@H]3[C@@H]1CO[C@@H]3c1ccc3c(c1)OCO3)OCO2` matches canonical `CHEMBL2059646` (InChIKey `ZZMNWJVJUKMZJY-AFHBHXEDSA-N`, `C20H18O7`, `max_phase: null`).

| Property | Sesamolin (`CHEMBL2059646`) | Sesamin (`CHEMBL252915`) | Sesamol (`CHEMBL1517998`) | SW033291 (`CHEMBL4061483`) |
| :--- | :---: | :---: | :---: | :---: |
| MW / ALogP / TPSA (Å²) | 370.36 / 2.88 / 64.61 | 354.36 / 3.22 / 55.38 | 138.12 / 1.12 / 38.69 | 412.61 / 6.18 / 61.97 |
| HBD / HBA / RotB / QED | **0** / 7 / 3 / 0.82 | 0 / 6 / 2 / 0.83 | 1 / 3 / 0 / 0.58 | carbinol OH / — / — / 0.38 |
| Human 15-PGDH (`CHEMBL1293255`) | **0 hits** | **0 hits** | **0 hits** | `Ki 0.1 nM`; `IC50 2.2–2.53 nM` |

- **0-HBD SDR Mismatch:** Human 15-PGDH structures (`PDB:2GDZ` 1.65 Å NAD+, `8CVN` 2.4 Å SW209415, `8CWL` 2.9 Å SW222746, `8FD8` 3.3 Å NADH, `9PFL` 1.65 Å, `9PFM` 1.88 Å) and top ChEMBL inhibitors (`CHEMBL6151495`, `CHEMBL6170291`, `CHEMBL6173663`, `CHEMBL6152103`: cellular `IC50 0.05–0.06 nM`, recombinant `0.22 nM`; `SW033291` `Ki 0.1 nM`, `PMID:26068857`) rely on **HBD anchoring** at Ser138–Tyr151–Lys155. Sesamolin's 27 heavy atoms (`LE = 0.361 kcal/mol/HA` virtual) lack any HBD, warranting skepticism until MD/wet-lab testing.
- **Acid-Labile Acetal (`ArO–CH(O)–`):** Unlike sesamin's C–C aryl-furofuran bond, sesamolin cleaves under first-order acid catalysis to **sesamol + samin** (or sesaminol): `Ea = 35.78 ± 1.21 kJ/mol` (50–70 °C); DFT barrier `237.83 kJ/mol` (sesamol) vs `266.95 kJ/mol` (sesaminol) (`PMID:39855136`), compromising survival in fasting gastric pH (1.5–3.5).
- **Dual 1,3-Benzodioxole (MDP):** Classic CYP450 carbene/MI-complex MBI alert plus demethylenation to reactive catechols/*o*-quinones (cf. sesamin catechol `SC-1` clastogenicity, `PMID:28844238`).

## 3. Novelty, Off-Targets & PGE2 Paradox

- **Novelty:** EuropePMC yields **1** hit for sesamolin + 15-PGDH (`PMID:29280987`, topical plant-oil review, zero biochemical data). ChEMBL `CHEMBL1293255` (783 `IC50` records) has **0** entries for sesamolin, sesamin, sesamol, or sesaminol monoglucoside (`CHEMBL2059647`). Target validation is strong: 15-PGDH drives aged muscle atrophy (`PMID:33303683`; MuSC PGE2–EP4 rescue, `PMID:40513560`), and oral **MF-300** (Epirium Bio) is entering Phase 2 for sarcopenia (`NCT07921420`, *NOT_YET_RECRUITING*).
- **Known Off-Targets (9 ChEMBL records, all weak):** Yeast α-glucosidase `IC50 200 uM` (`CHEMBL2061359`), rat maltase `<30%` (`CHEMBL2061356`), HEK293 Wnt/β-catenin `11.6%` at 20 uM (`CHEMBL2445921`), *P. aeruginosa* antibiofilm/virulence 8–160 ug/mL (MIC 150 ug/mL, `CHEMBL6153423`–`6153483`). Literature adds **human CYP46A1** (`IC50 3.34 uM`, `Ki 4.02 uM`, mixed partial competitive, `PMID:36483743`), MYH14 (`PMID:38698330`), tyrosinase (`PMID:31612825`), and *H. pylori* HsrA (`PMID:41322602`).
- **COX-2/PGE2 Antagonism Risk:** Sesame lignans reduce inflammatory PGE2/NF-kB signaling (`PMID:37457142`, `PMID:31817084`), and cleavage product **sesamol suppresses COX-2 transcription** (`PMID:24688218`). Upstream PGE2 suppression would **directly oppose** 15-PGDH inhibition in cells.

## 4. Quantitative PK, Delivery & `Cmax,u` Math

No isolated human sesamolin PK exists (`PMID:34641392`); ClinicalTrials.gov lists only 2 whole-food **tahini** trials (`NCT05396079`, `NCT04608747`, Phase `NA`). Poor water solubility limits testing and exposure (`PMID:34641392`, `PMID:39732237`).

| Species / Compound | Dose / Route | `%F` / Metabolism | Exposure (`Cmax` / `Tmax` / `t1/2`) | Ref |
| :--- | :--- | :--- | :--- | :--- |
| Human / Sesamolin | Isolated p.o. | **No data** (acid-labile) | **No data** | `PMID:34641392` |
| Human / Sesamin (surrogate) | 50 mg/d (1:1 sesamin/episesamin) | Heavy 1st-pass to SC-1/EC-1 (~70–77×)* | ~7.6 nM sesamin*, ~54 nM episesamin* (`t1/2 7.1 h`); `Tmax 5.0 h`; SC-1 `t1/2 2.4 h` | `PMID:24014208` (*2nd-ary) |
| Rat / Sesamin | Oral (unform. vs SNEDDS) | **0.3%** → **4.4%** SNEDDS (12.9×) | `[14C]`: 66.3% bile, 27.8% urine, `t1/2 4.7 h` (conjugates) | `PMID:32650503`, `27991716` |
| Rat / Sesamol (metabolite) | 50 mg/kg p.o. | **35.5 ± 8.5%** | BBB+; glucuronide/sulfate conjugates | `PMID:18636732` |

**Free-Concentration Gap** (`dG = -9.756 kcal/mol` → **`Kd,pred` = 70.6 nM @ 298 K; 133.5 nM @ 310 K**; uncalibrated Vina hits typically yield 1–10 uM or inactive). Using acid-stable sesamin `Cmax,tot ≈ 7.6 nM` as an optimistic upper bound (`fu` unmeasured):

| Assumed `fu` | Upper-Bound `Cmax,u` | Gap vs `Kd,pred` (70.6 / 133.5 nM) | Gap vs Realistic `IC50` (1 uM) |
| :---: | :---: | :---: | :---: |
| `0.01` | **0.076 nM** | **927× / 1,752×** | **13,123×** |
| `0.05` | **0.38 nM** | **185× / 350×** | **2,625×** |
| `0.10` | **0.76 nM** | **93× / 175×** | **1,313×** |

**Formulation:** Unformulated oral dosing fails via low solubility + gastric cleavage + hepatic glucuronidation/sulfation. Enteric-coated **SNEDDS/Pickering emulsion/phytosome** (`PMID:39732237`, `PMID:32650503`) could lift exposure ~10–13×, yet remains inadequate unless potency reaches **<1–5 nM**. Sublingual/topical delivery avoids gastric/hepatic loss but fits skin niches rather than systemic sarcopenia.

## 5. Safety, DDI & Regimen Fit

- **Regimen:** Downgrade `CHRONIC_DAILY_CANDIDATE` → **`INTERMITTENT_PULSE_ONLY` (conditional)**; chronic systemic exposure lacks safety justification.
- **Acute/Dev Tox:** Zebrafish embryos exposed to **25 and 50 uM** sesamolin (72 h) showed yolk sac edema, spinal curvature, blood clots, erythropoiesis defects, and 162 downregulated proteins (ribosomal, cytoskeletal, hemoglobin, ATP synthase; `PMID:40819700`).
- **Metabolite Hazards:** Stoichiometric cleavage yields 37.3 wt% **sesamol**, a **rodent forestomach SCC carcinogen** at 2% diet (31% M / 10% F rats; 38% M / 17% F mice; `PMID:1483943`) and papilloma inducer at 0.4% (15.8% vs 0% control; `PMID:9472713`) via mucosal hyperplasia (`PMID:8013396`; humans lack a forestomach, mitigating but not removing GI caution). Tyrosinase bioactivates sesamol to reactive **`sesamol-5,6-quinone`** (NAC adducts, GSH depletion; `PMID:42883844`). Sesamin shows low mouse toxicity (LD50 >2000 mg/kg, NOAEL 600 mg/kg; `PMID:43151465`), *yet its catechol SC-1 causes CHL/IU chromosomal aberrations* (GSH-blocked; negative HepG2/*in vivo*; `PMID:28844238`).
- **CYP/DDI & CNS:** Sesamolin inhibits **CYP46A1** (`IC50 3.34 uM`, `Ki 4.02 uM`, high BBB permeability/low efflux; `PMID:36483743`). Analog **sesaminol** inhibits CYP2C19 (`0.69 uM`), CYP3A4 (`0.86 uM`), CYP2D6 (`1.33 uM`), CYP1A2 (`3.57 uM`), CYP2C9 (`3.93 uM`) (`PMID:22894606`). Sesamin shows *in vitro* **CYP2C9 MBI** (459 nm MI complex, unstable 30 min; negative rat diclofenac DDI at 10–100 mg/kg; `PMID:26516586`) and CYP2C9/2C19 FDI alerts with narrow-TI drugs like phenytoin (`PMID:41799916`).
- **DILI / hERG / On-Target:** **No GLP hERG or DILI data** exist for isolated sesamolin. On-target `HPGD` knockout causes a **7.6× colon tumor increase** in *Apc*Min/+ mice (`PMID:16880406`; `PMID:15574495`), warning against chronic systemic blockade.

## 6. Lab & OTC Access

**CAS `526-07-8`** is **not** an OTC isolate or cheap generic. Research-only pricing (>=97–98%, non-human use): **Cayman ~$28/1 mg, ~$125/5 mg (`$25,000/g`)**; **MCE ~$90/5 mg (`$18,000/g`)**; **Sigma-Aldrich (`SMB00701`) ~$233/5 mg (`$46,600/g`)**. OTC options are limited to unstandardized sesame/tahini/oil or sesamin-enriched blends.

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| Target Novelty | Zero direct 15-PGDH data; 1 review co-mention | LOW | `PMID:29280987`; `CHEMBL1293255` |
| SDR SAR / Pose | `HBD=0` lacks catalytic triad donor; `md_verdict: null` | HIGH | `CHEMBL2059646`; `PDB:2GDZ`/`8CVN` |
| Acid Stability | `ArO–CH(O)–` acetal cleaves to sesamol + samin | HIGH | `PMID:39855136` (`Ea 35.78 kJ/mol`) |
| PK / `Cmax,u` | No human PK; surrogate `Cmax,u` 0.08–0.76 nM vs `Kd,pred` 71–134 nM | CRITICAL | `PMID:24014208`, `32650503`, `34641392` |
| CYP / MBI / DDI | Dual MDP; CYP46A1 `3.34 uM`; analog pan-CYP `0.69–3.93 uM` | HIGH | `PMID:36483743`, `22894606`, `26516586`, `41799916` |
| PGE2 Paradox | Sesamol/lignans suppress COX-2/PGE2 upstream | MED-HIGH | `PMID:37457142`, `24688218` |
| Safety / Tox | No GLP tox/hERG/DILI; zebrafish 25–50 uM; sesamol SCC/quinone; `HPGD` TS | HIGH | `PMID:40819700`, `1483943`, `42883844`, `16880406` |
| Cost / Access | Reagent-only `$18k–$46.6k/g`; not OTC | HIGH | Cayman, MCE, Sigma `SMB00701` |

## 8. Prioritized Go/No-Go Gate

Before formal deprioritization, a cheap ($90–$125/5 mg) falsification sequence resolves novelty:
1. **MD (`PDB:2GDZ`/`8CVN`):** 3×200 ns explicit solvent vs `SW033291` to test Ser138–Tyr151–Lys155 occupancy.
2. **Enzyme assay:** Recombinant h15-PGDH `IC50` (0.01–100 uM, ±NAD+, `SW033291` control); **No-Go if `IC50 > 1 uM`**.
3. **Cellular counter-screen:** A549 IL-1β **net PGE2 HTRF** assay to detect COX-2 antagonism.
4. **If `IC50 < 100 nM`:** SGF stability (pH 1.5, 2 h), CYP3A4/2C9/2C19 reversible+TDI/MBI, hERG, and enteric SNEDDS vs non-MDP/non-acetal analog redesign.