<!-- task_key=deep_red_team:nlrp3_CHEMBL18045:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `nlrp3_CHEMBL18045` (`CHEMBL18045`)

## Executive Verdict: `DOWNGRADE_RISK`

**Prior verdict (`PROMISING_NOVEL`) is overturned.** Re-examination of primary ChEMBL, EuropePMC, RCSB PDB, FDA/label, and patent records reveals six material red-team failures concealed in the prior summary:

1. **Prior `"safe CysLT1 (78% inhib)"` claim is a database annotation misreading.** `CHEMBL18045` was **not** profiled in a mild in vitro receptor screen; `78.0%` is **in vivo** inhibition of LTD4-induced bronchoconstriction in guinea pig after **25 mg/kg intraduodenal (ID)** dosing (`CHEMBL685980`, mis-mapped to human `CHEMBL2094254`), paired with **only `3.0%` inhibition after 50 mg/kg peroral (PO) dosing** (`CHEMBL680882`)—a **26-fold collapse (52-fold dose-adjusted)** signaling severe oral exposure/stability failure (`PMID:2498516`).
2. **Wrong regioisomer & missed covalent `BTD` warhead.** `CHEMBL18045` (`O=C1CS(=O)(=O)Nc2cc(OCc3ccc4ccccc4n3)ccc21`) is a **`1H-2,1-benzothiazin-4(3H)-one 2,2-dioxide`** (cyclic β-ketosulfonamide / benzosultam), **not** an oxicam-like `1,2-benzothiazine 1,1-dioxide`. ChEMBL flags **`MLSMR alert_id 1029` (Ketone)**, and this exact bicyclic core forms the commercial **BTD** (`CHEMBL4569928`) sulfenic-acid-trapping covalent probe (`k = 1,700 M⁻¹ s⁻¹`, ~170× faster than dimedone; `PMID:28355876`, `PMID:30565923`, `PMID:38711345`).
3. **Zero measured NLRP3 activity & potent off-target liabilities.** `CHEMBL18045` has **0** NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`) bioactivity records, whereas structural/pharmacophore neighbors show potent **CysLT1** (`Ki = 35 nM`, `CHEMBL17344`), **PDE10A** (`IC50 = 1.12–28.9 nM`, `CHEMBL3634744`/`CHEMBL3634862`), **PAD4** (`IC50 = 135–157 nM`, `US-11524959-B1`), and promiscuous **TrxR1 / Nrf2 / HepG2** activity across core-matched PubChem BioAssay hits.
4. **Ames revertant surge in a `50.0%`-similar analog (`CHEMBL127558`).** Dose-dependent revertant increases (`6 → 155`/plate without S-9; `5 → 45`/plate with S-9, `0.005–0.5 mg/plate`, `PMID:3806620`) require mandatory genotoxicity clearance.
5. **Severe class DILI precedent.** Direct NLRP3 inhibitors (**MCC950**; **GDC-2394**, `PMID:37350225` Grade 4 DILI) and clinical LTRAs (**zafirlukast** hepatotoxicity; **montelukast** March 2020 FDA neuropsychiatric Boxed Warning) carry major chronic-dosing liabilities.
6. **No composition-of-matter IP (expired prior art, not active `PATENT_BLOCK`).** Published in 1989 (`PMID:2498516`); originating Wyeth patent `US4,675,405A` expired in 2004.

---

## 1. Chemical Identity, Structural Audit & NLRP3 Pocket Assessment

| Property | Verified Value | Source / Audit Note |
| :--- | :--- | :--- |
| ChEMBL / PubChem / InChIKey | `CHEMBL18045` / `CID 14548122` / `AYFGPFPEBKQVCU-UHFFFAOYSA-N` | ChEMBL API + UniChem (no INN, `max_phase = null`) |
| Systematic Core | `7-(quinolin-2-ylmethoxy)-1H-2,1-benzothiazin-4(3H)-one 2,2-dioxide` | **2,1-isomer** (N1-aryl, C4=O, C3H2, S2O2), **not** 1,2-oxicam |
| Formula / MW / ALogP / PSA | `C18H14N2O4S` / `354.39` (`354.38` exact) / `2.75` / `85.36 Å²` | ChEMBL; HBA 5, HBD 1, RTB 3, 3 arom. rings, Ro5 = 0, QED `0.78` |
| Structural Alerts | `PAINS = 0` (prior pipeline), **ChEMBL `MLSMR alert_id 1029` (Ketone)** | **Undetected by PAINS:** active-methylene β-ketosulfonamide (`–CO–CH2–SO2–NH–`) |
| Docking / MD Metrics | Consensus `-9.38 kcal/mol`; MD RMSD `1.243 Å`; `E_int = -26.87 kcal/mol` | `max_tanimoto = 0.1829` vs known NLRP3 ligands |
| Pocket Residues (`Q96P20`) | `ALA227, ALA228, ARG578, GLN624, GLU629, ILE411, LEU413, LEU628, MET408, PHE575` | Canonical CRID3/MCC950 NACHT-LRR cleft (`PDB:7PZC`, `3.9 Å`, `PMID:35114687`; `PDB:7ALV`, `2.835 Å`, `PMID:34687713`; active disc `PDB:8EJ4`, `3.4 Å`, `PMID:36442502`) |

**Biophysical red flag:** In `PDB:7PZC` (`PMID:35114687`), CRID3/MCC950 anchors its acidic **sulfonylurea** between two arginines adjacent to the Walker A motif (`Ala227/Ala228`, `Arg578`), locking the inactive ADP-bound conformation. While `CHEMBL18045`'s acidic `2,1-benzothiazin-4-one 2,2-dioxide` moiety could plausibly mimic a sulfonylurea anion electrostatically in rigid/MD docking, **unvalidated `-9.38 kcal/mol` docking cannot overcome `0` NLRP3 potency data**—and its active `C3` methylene enables enolization/tautomerism not accurately captured by static docking protonation states. Note also that NLRP3 activation occurs in **high-ROS intracellular milieus** where cysteine sulfenylation (`Cys–SOH`) proliferates: a `BTD`-like C-nucleophile can cause **redox-dependent covalent artifacts** in cell-based IL-1β/pyroptosis screens.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No `SRC:PAT` hits in EuropePMC matched `"2,1-benzothiazin" AND NLRP3`, `"7-(quinolin-2-ylmethoxy)"`, or `"benzothiazin" AND "quinolin-2-ylmethoxy"`, and `CHEMBL18045` has **zero** `patent_id` links in ChEMBL. However, full Markush FTO requires dedicated CAS STN/SureChEMBL/Derwent searching prior to investment.

| Patent / Prior Art | Assignee / Authors | Key Dates / Status | Scope & FTO Impact |
| :--- | :--- | :--- | :--- |
| `PMID:2498516` (`J Med Chem` 1989;32:1176–1183; `DOI:10.1021/jm00126a006`) | Musser JH et al. (Wyeth-Ayerst) | Published **1989** (public domain) | **Exact prior art** disclosing `CHEMBL18045` (`78%` ID, `62%` OVA ID, `3%` PO). Blocks composition-of-matter (CoM) patenting of unmodified compound. |
| `US4,675,405A` | American Home Products Corp. (Musser & Kubrak) | Filed `1984-09-21`; issued `1987-06-23`; **expired 2004** | *Quinoline compounds as antiallergic and antithrombotic agents* (`2-quinolinylmethoxy` sulfonamide family). **Expired — no blocking effect.** |
| `US4,826,990` | American Home Products / John Wyeth (Shepherd & Chai) | Issued `1989-05-02`; **expired** | *2-Aryl substituted heterocyclic compounds* (distinct series from Musser). **Expired.** |
| `US20200361898A1` / `US11208399B2` | Novartis AG | Published 2020; active family | NLRP3 inflammasome inhibitors (core = pyridazine-phenols, distinct from `CHEMBL18045`, though generic cyclic sulfonamide/sultam text occurs in modern Markush claims). **Low direct overlap; monitor claims.** |
| `US-11524959-B1` (`CHEMBL5729471`) | Patent (PAD4 series) | 2022; active | Claims indole/azaindole PAD4 inhibitors embedding N-methyl `2,1-benzothiazin-4-one 2,2-dioxide` (`CHEMBL5916800`, `CHEMBL6038433`, `IC50 = 135–157 nM`). Distinct chemotype/target; flags core promiscuity. |

**FTO Conclusion:** **Not a `PATENT_BLOCK`** (unmodified scaffold is 1989 public-domain prior art; legacy Wyeth patents expired in 2004). **Commercial caveat:** Unmodified `CHEMBL18045` lacks CoM IP protection; only narrow method-of-use/formulation claims or novel non-reactive analogs could be patented, contingent on formal Markush FTO clearance against modern NLRP3 sultam/sulfonamide filings.

---

## 3. ChEMBL Close-Analog SAR, Selectivity & Covalent/Assay-Interference Audit

ChEMBL ECFP similarity returns **`1` molecule at `≥ 0.70` Tanimoto** (`CHEMBL18045` itself; **`0` external analogs `≥ 0.70`**), **`5` molecules at `≥ 0.50`**, and **`261` at `≥ 0.40`**. Consequently, red-team profiling must integrate (a) the **same-paper Wyeth `3-(quinolin-2-ylmethoxy)phenyl` sulfonamide series** (`CHEMBL1124479`, 48 compounds) and (b) **all `27` ChEMBL `2,1-benzothiazin-4-one 2,2-dioxide` core-matched compounds** (`O=C1CS(=O)(=O)Nc2ccccc21`).

| Compound (Relation / ChEMBL Sim) | Structural Motif | Verified Bioactivity / Reactivity | Liability Flag |
| :--- | :--- | :--- | :--- |
| **`CHEMBL18045`** (Query, `1.00`) | `7-(Q2M)-2,1-BTZ-4-one 2,2-dioxide` | GP LTD4 ID `25 mg/kg`: **`78%`**; OVA ID `50 mg/kg`: **`62%`**; GP LTD4 PO `50 mg/kg`: **`3.0%`** (`PMID:2498516`); **NLRP3: NT** | **Severe PO drop (26×; 52× dose-adj.)**; mis-annotated human CysLT1 |
| **`CHEMBL17344`** Ritolukast / Wy-48,252 (Phase 2; Wyeth lead) | `3-(Q2M)Ph-NH-SO2CF3` (acyclic) | `CysLT1 Ki = 35 nM` (`pChEMBL 7.46`, GP lung); `pKB = 7.6–7.8`; GP LTD4 PO `ID50 = 0.1 mg/kg` (`100%` at `25 mg/kg`); `5-LOX IC50 = 2.0–4.6 µM`; `COX IC50 = 3.3–9.1 µM`; `F = 49–102%`, `t1/2 = 0.5–17.7 h` | Discontinued pre-Phase 3; **`0` CT.gov trials**; potent dual LT/AA-pathway pharmacology |
| **`CHEMBL18140` / `CHEMBL418363` / `CHEMBL18061`** (Wyeth series) | `SO2CH2CF3` / `SO2CH2CO2Me` / `SO2CH2CO2H` | GP LTD4 ID `25 mg/kg`: **`100%` / `69%` / `58%`** (`CHEMBL418363` = acyclic ester isomer of `CHEMBL18045`) | Cyclization to `CHEMBL18045` retains ID efficacy but destroys PO activity |
| **`CHEMBL4569928` (`BTD`)** (exact core; N1-pent-4-yn-1-yl) | `1-(pent-4-yn-1-yl)-2,1-BTZ-4-one 2,2-dioxide` | **`k = 1,700 M⁻¹ s⁻¹`** vs CSA sulfenic-acid model (`CHEMBL5512664`, `PMID:38711345`; `PMID:30565923`; `PMID:28355876`) | **Commercial Cys-SOH covalent warhead** (~170× dimedone); liganded >500 human Cys-SOH sites (`PMID:37248412`) |
| **`CHEMBL4546485`** (exact core; N1-benzyl) | `1-benzyl-2,1-BTZ-4-one 2,2-dioxide` | **`k = 190.5 /min`**, cysteine oxidation/reactivity (`CHEMBL4350951`, `PMID:30565923`) | Covalent/redox reactivity in core *(note unit `/min` verbatim from ChEMBL)* |
| **PubChem Core Hits** (`CHEMBL1365516`, `1702079`, `1727784`, `1892457`, `1905128`, `1403457`) | Substituted `2,1-BTZ-4-one 2,2-dioxides` | `5–26` assay hits each: **TrxR1 `2.24–4.47 µM`**, **HepG2 cytotox `3.98–5.01 µM`**, **TIM10 `4.69 µM`**, Nrf2 `16–21 µM`, firefly **luciferase `19.0 µM`** | **Redox/thiol promiscuity, cytotoxicity & luciferase assay interference** *(caveat: `<0.50` sim, N-substituted/Br analogs)* |
| **`CHEMBL3634744` / `3634862` / `4583461`** (`50.0–51.9%` sim) | `Q2M`-aryl / quinoline | **PDE10A**: `IC50 = 1.12 nM` (`pChEMBL 8.95`), `28.9 nM`, `Ki = 1,100 nM` | **Severe CNS/striatal off-target risk** (`Q2M` = privileged PDE10A motif) |
| **`CHEMBL127558`** (`50.0%` sim; `PMID:3806620`) | `3-(Q2M)Ph-succinimide` | **Ames TA98/TA100/TA1535/TA1538**: `-S9`: **`6→9→12→43→155`**; `+S9`: **`5→7→7→8→45`** rev/plate (`0.005–0.5 mg/plate`) | **Dose-dependent mutagenicity signal (25.8× `-S9`, 9.0× `+S9`)** *(caveat: baseline control & per-strain data omitted in ChEMBL)* |
| **`CHEMBL5916800` / `6038433`** (core hybrid; `US-11524959-B1`) | N-Me `2,1-BTZ-4-one 2,2-dioxide` | **PAD4** `IC50 = 135 nM` / `157 nM` | Secondary inflammation target confounder |
| **`CHEMBL3397611`** / **`CHEMBL4291308`** (core) | `2,1-BTZ-4-one 2,2-dioxide` | CYP11B2 `<5%` @ `500 nM` (`PMID:25528333`); DENV3 NS5 RdRp `IC50 = 11.4 µM` (`PMID:29137867`) | Moderate tractability precedent only |

*(Q2M = quinolin-2-ylmethoxy; BTZ = benzothiazin. Caveat on `BTD`: `CHEMBL18045` is N1-unsubstituted with electron-donating 7-alkoxy vs N1-alkylated `BTD`, which will shift C3 `pKa` and `k_SOH`; exact reactivity must be measured experimentally rather than assumed equal to `1,700 M⁻¹ s⁻¹`.)*

**Assay-interference & reactive-metabolite risks:** (1) **Sulfenic-acid (`Cys–SOH`) covalent trapping** at C3 (false positives in ROS-driven THP-1/BMDM NLRP3 assays); (2) **quinoline N-oxidation / 2-arylmethoxy benzylic oxidation** to quinoline-2-carbaldehyde + unmasking of a **3-aminophenol / aniline** metabolite (mutagenicity/idiosyncratic DILI risk); (3) **firefly luciferase inhibition** seen in core analog `CHEMBL1403457` (`19 µM`); (4) **low aqueous solubility / colloidal aggregation** risk typical of planar quinolinylmethoxy scaffolds (requires Tween-20/Triton X-100 & DLS checks).

---

## 4. Clinical PK, Unbound `Cmax` Math & Safety / DILI / hERG / QT Audit

**Human PK/Clinical Reality:** `CHEMBL18045` has **zero** human PK, `fu`, `CYP`, `hERG`, `AMES`, or ClinicalTrials.gov records (`0` hits). Clinical benchmarks anchor feasibility:

- **NLRP3 benchmarks (`CHEMBL1741208` = `1,334` IC50 records):** `NT-0796` (`CHEMBL5409389`, `PMID:37874905`): PBMC `IC50 = 0.32 nM`, human whole blood `IC50 = 7.0 nM`; `MCC950` (`CHEMBL4288808`, `PMID:25686105`): mouse NLRP3 `IC50 = 8.0 nM` (`CHEMBL3779755`, halted Phase II RA for liver enzyme elevations); `Dapansutrile` (`CHEMBL3989943`, `PMID:37639823`): MDM `IC50 = 1,000 nM`; `GDC-2394` (`PMID:37350225`, `150–1,800 mg` SD, `300/900 mg` BID × 7d, `t1/2 = 4.1–8.6 h`): **halted after 2/DDI subjects developed Grade 4 DILI** despite clean rat/cyno tox.
- **Clinical LTRA comparators (FDA labels & ChEMBL):**
  - **Montelukast (`CHEMBL787`, 10 mg PO, `MW 586.20`):** `F = 64%`, `t1/2 = 2.7–5.5 h`, `PPB > 99%` (`fu ≤ 0.01`), `Cmax = 422 ng/mL` fasted (`401 ng/mL` fed, FDA NDA 20-829) = **`719.9 nM` total → `Cmax,u ≤ 7.20 nM`**. Against `CysLT1 IC50 = 0.5–2.3 nM`, `Cmax,u / IC50 = 3.13–14.4×`. **March 2020 FDA Boxed Warning:** serious neuropsychiatric events (depression, suicidality). Reported NLRP3 suppression (`PMID:41680878`, 2026) is indirect/cellular, not verified direct NACHT binding. `hERG AC50 > 30 µM` (`CHEMBL5291721`).
  - **Zafirlukast (`CHEMBL603`, 20 mg PO, `MW 575.69`):** `PPB > 99%` (`fu ≤ 0.01`), food `-40%` bioavailability, `CYP2C9` substrate / `CYP2C9 & 3A4` inhibitor, `Cmax = 326 ng/mL` = **`566.3 nM` total → `Cmax,u ≤ 5.66 nM`**. **Severe DILI/fulminant hepatitis** (incl. liver transplant). `hERG AC50 > 30 µM` (`CHEMBL5291721`).

### Explicit Free-Concentration Calculation for `CHEMBL18045` (`MW = 354.39`)
For **75% steady-state NLRP3 occupancy** (`Cmax,u = 3 × IC50_NLRP3`), assuming plausible `fu` values spanning moderate acidic sulfonamide (`0.10–0.05`) to LTRA-like (`0.02–0.01`):

| Assumed `IC50_NLRP3` | Required `Cmax,u` (nM) | `Cmax,total` (`fu=0.10`) | `Cmax,total` (`fu=0.05`) | `Cmax,total` (`fu=0.01`) | Implied `CysLT1` Occ.* (`Ki=35 nM`) | `5-LOX` Occ.* (`IC50=2 µM`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `10 nM` (elite lead) | `30 nM` | `0.30 µM` (`106 ng/mL`) | `0.60 µM` (`213 ng/mL`) | `3.0 µM` (`1,063 ng/mL`) | `46.2%` | `1.5%` |
| `100 nM` (good hit) | `300 nM` | `3.0 µM` (`1,063 ng/mL`) | `6.0 µM` (`2,126 ng/mL`) | `30 µM` (`10,632 ng/mL`) | **`89.6%`** | `13.0%` |
| `1,000 nM` (early hit) | `3,000 nM` | `30 µM` (`10,632 ng/mL`) | `60 µM` (`21,263 ng/mL`) | `300 µM` (`106,317 ng/mL`) | **`96.6%`** | **`60.0%`** |

*\*Estimated using `Cmax,u / (Cmax,u + Ki)` if equipotent to ritolukast (`CHEMBL17344`: `CysLT1 Ki = 35 nM`, `5-LOX IC50 = 2.0–4.6 µM`). Note that guinea pig `50 mg/kg` PO (`3,500 mg` linear 70-kg scale) yielded only `3.0%` inhibition.*

**Chronic vs. Pulse Feasibility:** **Chronically infeasible** in its current form. Even a `100 nM` direct NLRP3 hit would require `~1–11 µg/mL` total `Cmax` against `3%` PO animal efficacy, pushing predicted daily doses into the **high-hundreds-of-mg to gram range**—triggering the idiosyncratic DILI zone (`≥100 mg/day` + covalent warhead), **~90% CysLT1 blockade** (neuropsychiatric/class risk), and **irreversible `Cys–SOH` proteome adduction**. Pulse dosing does not mitigate genotoxicity (`CHEMBL127558` Ames signal) or idiosyncratic DILI.

---

## 5. Integrated FTO & Liability Matrix

| Risk Domain | Status | Evidence / Quantitative Metric | Severity |
| :--- | :--- | :--- | :---: |
| Patent / FTO (CoM) | Public-domain prior art; **no active block** | `PMID:2498516` (1989); `US4,675,405A` expired `2004`; `0` `SRC:PAT` hits (Markush check pending) | **LOW–MOD** (weak CoM IP) |
| Primary NLRP3 Potency | **Unverified (`0` records)** | `CHEMBL1741208`: `0` hits; benchmarks `0.32–1,000 nM` (`NT-0796`, `MCC950`, `dapansutrile`) | **HIGH** |
| Oral PK / Bioavailability | **Severe deficit** | GP LTD4: **`78%` ID (`25 mg/kg`) vs `3.0%` PO (`50 mg/kg`)** = `26×` drop (`52×` dose-adj.) | **CRITICAL** |
| Covalent / Assay Artifact | **Missed `BTD` warhead** | Exact `2,1-BTZ-4-one 2,2-dioxide` = `CHEMBL4569928` (`k = 1,700 M⁻¹ s⁻¹`, `PMID:28355876`/`38711345`) + `MLSMR 1029` | **CRITICAL** |
| Genotoxicity (AMES) | **Analog alert** | `CHEMBL127558` (`50%` sim, `PMID:3806620`): `6→155` (`-S9`), `5→45` (`+S9`) rev/plate | **HIGH** |
| DILI / Hepatotoxicity | **Compounded class + warhead** | `MCC950` Phase II halt; `GDC-2394` Grade 4 DILI (`PMID:37350225`); `zafirlukast` DILI; core HepG2 `4.0–5.0 µM` | **CRITICAL** |
| Off-Target Selectivity | **CysLT1 + PDE10A + PAD4 + TrxR1** | `CysLT1` `35 nM` (FDA Boxed Warning class); `PDE10A` `1.12–28.9 nM`; `PAD4` `135–157 nM`; `TrxR1` `2.2–4.5 µM` | **HIGH** |
| hERG / QT Liability | **Untested (`0` records)** | Basic quinoline + lipophilic aryl tail risk; LTRA comparators `>30 µM` (`CHEMBL5291721`) | **MODERATE** |

---

## 6. Mandatory De-Risking Gates Before Any Advancement

Do **not** advance `CHEMBL18045` as an aging candidate. Only evaluate experimentally as a *scaffold-validation probe* if all gating assays below pass:

1. **Direct NLRP3 Biophysical + Orthogonal Cell Confirmation:** Recombinant NACHT SPR/ITC/TSA (`PDB:7ALV`/`7PZC`) + detergent-control aggregation check + ATPase assay + THP-1/hPBMC IL-1β **and** NLRC4/AIM2/pyroptosis selectivity + **doxorubicin/luciferase artifact counter-screen** (target: `IC50 ≤ 100 nM`, `>100×` vs AIM2/NLRC4).
2. **Intrinsic Reactivity / Redox Warhead Assay:** Direct `CSA` sulfenic-acid trapping rate (`k_SOH`), `GSH` adduct trapping (`±HLM/S9`), intact-MS on NLRP3, and **C3-gem-dimethyl / C4-reduced non-enolizable negative control** to separate covalent/redox effects from reversible binding.
3. **Mandatory Counter-Screens:** Human **CysLT1** radioligand binding (`IC50 > 1 µM` desired), **PDE10A** (`IC50 > 1 µM`), **5-LOX/COX-1/2**, **PAD4**, **TrxR1**, and **hERG** manual patch-clamp (`IC50 > 10 µM` / `>30× Cmax,u`).
4. **Genotoxicity & Hepatotoxicity Gate:** Full GLP-like **Ames (5-strain ±S9)** + micronucleus (clearing `CHEMBL127558` signal), human hepatocyte **CYP/reactive-metabolite** ID (checking benzylic ether cleavage to 3-aminophenol & quinoline N-oxide), **HepG2/PHH cytotoxicity**, **BSEP**, and **Caco-2/MDCK + rat PO/IV PK** (explaining the `78% ID → 3% PO` collapse).
5. **Medicinal Chemistry Pivot:** If biochemical NLRP3 binding holds, **eliminate both liabilities** by replacing the enolizable `C3`-methylene `2,1-benzothiazin-4-one 2,2-dioxide` (e.g., C3-blocked/urea/sulfonimidamide bioisostere) and replacing the `2-quinolinylmethoxy` group to abolish CysLT1, PDE10A, and benzylic cleavage/IP overlap.