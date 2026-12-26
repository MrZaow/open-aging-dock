<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02946 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Clinical PK & Exposure Audit: Nalfurafine (`BROAD_02946`) vs. NLRP3 (`Q96P20`)

**Verdict:** `PK_LOW_EXPOSURE` *(hard CNS/MOR/endocrine/hERG dose-escalation ceiling prevents bridging to direct NLRP3 potency)*

## 1. Compound Identity, Regulatory Status & Target Context

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| **INN / Codes / Brands** | Nalfurafine (HCl: `TRK-820`, `AC-820`, `MT-9938`, `IMM02-KORA`; oral: *Remitch®*, *Nopicor*; IV: *Winfuran* [withdrawn EU]) | `CHEMBL267495`, `CHEMBL490665`, EMA AR |
| **CAS (HCl) / ATC / PDB** | `152658-17-8` / `V03AX02` / PDB ligand `IVB` (`476.564 Da`) | KEGG `D06405`, RCSB `IVB` |
| **InChIKey (Base / HCl)** | `XGZZHZMWIXFATA-UEZBDDGYSA-N` / `DJSFYNINGIMKAG-FQJQBBMWSA-N` | ChEMBL |
| **SMILES** | `CN(C(=O)/C=C/c1ccoc1)[C@@H]1CC[C@@]2(O)[C@H]3Cc4ccc(O)c5c4[C@@]2(CCN3CC2CC2)[C@H]1O5` | `CHEMBL267495` |
| **Physicochemical** | MW `476.57` (base) / `513.03` (HCl); `C28H32N2O5`; ALogP `3.09`; PSA `86.38 Å²`; HBD `2`, HBA `6`, RTB `5`; pKa `9.4`; QED `0.65`; Ro5 viol. `0` | `CHEMBL267495`, `CHEMBL490665` |
| **Canonical Target** | hKOR (`OPRK1`, `CHEMBL237`): `EC50 0.0082–0.05 nM` ([³⁵S]GTPγS), `Ki 0.019–0.244 nM`; β-arrestin/p38 `EC50 110 nM` (`PMID:29939744`) | ChEMBL, EMA p. 59 |
| **Audit Target** | hNLRP3 (`CHEMBL1741208`, UniProt `Q96P20`, 1,036 aa); docking `-9.294 kcal/mol` (**0 experimental bioactivities** in 219 ChEMBL rows) | ChEMBL, UniProt |
| **Regulatory Status** | **JP (PMDA, 2009):** *Remitch®* 2.5 µg PO cap/ODT (max 5 µg QD) for HD/PD/CLD pruritus. **KR/CN:** Ph3 done (`NCT01513161`; `PMID:36856148`). **US FDA:** Not approved (OpenFDA 404). **EU EMA:** *Winfuran* IV (`EMEA/H/C/002683/0000`, orphan `EU/3/02/115`) **negative CHMP opinion** 19 Dec 2013, withdrawn 17 Jan 2014. | `PMID:26005355`, `PMID:33201326`, `EMA/CHMP/138212/2014`, `EMA/33514/2014` |

**EMA *Winfuran* Refusal Summary:** In pivotal study `EU820UPV01` (n = 337 HD patients, 5 µg IV TIW), Week-4 VAS difference vs. placebo was `7.5 mm` (`p = 0.08`); post-hoc "severe UP-75" meta-analysis gave `8.9 mm` (`p = 0.055`). CHMP judged efficacy unproven against CNS/GI ADRs and AV-fistula thrombosis imbalance (18 vs. 7 cases; EMA pp. 104, 110–112).

## 2. Human & Preclinical Pharmacokinetic Parameter Table

| PK Parameter | Verified Value | Population / Notes | Source |
| :--- | :--- | :--- | :--- |
| **Clinical Oral Dose** | **2.5 µg QD** (max **5.0 µg QD**), soft cap or ODT | Adult HD, PD, CLD pruritus (JP) | `PMID:26005355`, `PMID:33201326` |
| **Oral Bioavailability (`%F`)** | **~58%** (human, oral solution, `USTRK-1/03`); 32.2% (CD-1 mouse, EMA); ~70% (mouse, LC-MS 2026) | HV / mouse | EMA pp. 32, 54; `PMID:41408869` |
| **Food Effect** | Not assessed in EMA AR (IV dossier). Fed/fasted BE study `NCT07478133` (2.5 µg ODT, n = 72) completed; **no posted results**. | Healthy adults | EMA p. 54; `NCT07478133` |
| **`Tmax` (PO)** | **3.0–4.25 h** (SD 2.5–5 µg); **3.86–4.14 h** (QD ×12 d SS) | HD patients, PO | `PMID:26005355` (`PMC4433050`) |
| **`Cmax,total` (PO)** | **3.15 pg/mL** (2.5 µg SD); **6.51 pg/mL** (5 µg SD); **5.70 pg/mL** (2.5 µg SS); **10.25 pg/mL** (5 µg SS) | HD patients, PO ×12 d | `PMID:26005355` (`PMC4433050`) |
| **`Cmax,total` (IV, 5 µg)** | **58.19 pg/mL** (SD, HD); **99.3 pg/mL** (Day 29 SS; Day 1 `161.3` incl. 2 outliers) | HD, 5-min IV infusion | EMA pp. 30, 56 |
| **PPB & `fu` (Human)** | **73.3–76.3% bound** (1 ng/mL: M `74.4±1.2%`, F `74.5±1.8%`; 10 ng/mL: `76.3`/`74.8%`; 100 ng/mL: `73.8`/`73.3%`) → **`fu = 0.255`** (range `0.237–0.267`). *Caveat: measured ≥100× above clinical pg/mL.* | Ultrafiltration, n = 3 (`SBL52-53`) | EMA Table 16, p. 55 |
| **Blood / Plasma Ratio** | **1.5–1.7** (~65% RBC distribution), conc.-independent (1–100 ng/mL) | Human M & F blood | EMA pp. 32, 55 |
| **`Vd` / `CLtot` (IV)** | `Vd`: **463–487 L** (5 µg HV), **488–580 L** (10–40 µg HV), **344–616 L** (HD SS). `CLtot`: **50–60 L/h** (HV), **33.7 L/h** (HD Day 29; Day 1 `70.8` BLQ-biased) | HV & HD patients | EMA pp. 55–56 |
| **`AUC0-∞` / Linearity** | IV linear 10–40 µg: `18.14–21.18` (`USTRK-1/01`) & `16.5–21.1 pg·h/mL/µg` (`1/02`) → 5 µg IV **~91–106 pg·h/mL** (`0.19–0.22 nM·h`). Est. 5 µg PO SD (`F=0.58`): **~52.7** (HV) / **~86.1 pg·h/mL** (HD; `0.111–0.181 nM·h`). | HV & HD patients | EMA p. 56; derived |
| **Half-life (`t1/2`)** | **~8 h** (HV, IV); **10–15 h** (HD, IV); **14.03–14.21 h** (HD, PO SD); **25.33–28.34 h** (HD, PO ×12 d SS). Below LLOQ 1 wk post-stop; no clinical accumulation. | HV & HD patients | EMA p. 55; `PMID:26005355`, `PMID:22868684` |
| **Metabolism & Excretion** | Major: *N*-17-decyclopropylmethylation → **`de-CPM`** via **`CYP3A4`** (major), `CYP2C8`/`2C19` (minor). Minor 3-glucuronidation (`NFA-G`, `de-CPM-G`, `<5%`). Recovery **92%**: **56% feces** (`33%` de-CPM) + **36% urine** (`27%` parent, `2.6%` de-CPM, `2.1%` NFA-G); ~50% plasma radioactivity unidentified. | HLM & human ³H mass balance | `PMID:22581509`; EMA pp. 33, 55–56, 60 |
| **DDIs / Special Pops.** | **Ketoconazole** (`AC120-8111`): **`+52%`–`+70%` AUC** (stronger risk in ESRD). **Hepatic:** Child-Pugh A ≈ normal; **B/C (`820HPC02`): `2–3×` exposure** (contraindicated if severe). Age/sex/weight non-significant in popPK (n = 52). | HV, HD, cirrhosis | EMA pp. 57–61 |
| **BBB & P-gp (`ABCB1`)** | **CNS-penetrant** (only approved BBB-crossing KOR agonist; central diuresis, feeding, aversion, CNS AEs). **Lowest mouse tissue radioactivity** in brain & testes. **P-gp substrate** (non-inhibitor); digoxin/verapamil unchanged mouse `Kp`, though CHMP flagged BBB P-gp DDI risk. *No quantitative human `Kp,uu`/CSF reported.* | Mouse, LLC-PK1, rat, human PD | `PMID:26058994`, `PMID:36202183`, `PMID:39362391`, `PMID:41350553`, `PMID:41408869`; EMA pp. 32, 58 |

## 3. Unbound Concentration Math & NLRP3 Target-Engagement Ratios

Using **freebase MW = `476.57 g/mol`** (`1 pg/mL = 2.0983 pM`) and **`fu = 0.255`** (EMA Table 16 mean at 1 ng/mL; `fu` range `0.237–0.267`):

$$\text{C}_{\max,\text{total}}\ (\text{pM}) = \frac{\text{C}_{\max}\ (\text{pg/mL})}{476.57} \times 1000, \qquad \text{C}_{\max,u} = \text{C}_{\max,\text{total}} \times 0.255$$

*(Using HCl MW `513.03 g/mol` lowers values by 7.1%: 10.25 pg/mL → `Cmax,u = 5.10 pM`. EMA p. 30 used HCl MW for its 7,400× hERG margin: `840 nM / [58.19/513.03 nM] = 7,406×`.)*

| Scenario | `Cmax,tot` (pg/mL) | `Cmax,tot` (pM) | **`Cmax,u` (pM)** | `Cmax,u` (nM) | `Cmax,u/100 nM` | `Cmax,u/1 µM` | `Cmax,u/10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| PO 2.5 µg SD (HD) | 3.15 | 6.61 | **1.69** | `0.00169` | `1.69e-5` | `1.69e-6` | `1.69e-7` |
| PO 5.0 µg SD (HD) | 6.51 | 13.66 | **3.48** | `0.00348` | `3.48e-5` | `3.48e-6` | `3.48e-7` |
| PO 2.5 µg QD SS (HD) | 5.70 | 11.96 | **3.05** | `0.00305` | `3.05e-5` | `3.05e-6` | `3.05e-7` |
| **PO 5.0 µg QD SS (HD)** | **10.25** | **21.51** | **5.48** | **`0.00548`** | **`5.48e-5`** | **`5.48e-6`** | **`5.48e-7`** |
| PO 5.0 µg SS + 3× (cirrhosis/CYP3A4i) | 30.75 | 64.52 | **16.45** | `0.01645` | `1.65e-4` | `1.65e-5` | `1.65e-6` |
| IV 5.0 µg SD (HD, EMA p. 30) | 58.19 | 122.10 | **31.14** | `0.03114` | `3.11e-4` | `3.11e-5` | `3.11e-6` |
| IV 5.0 µg Day 29 SS (HD, EMA p. 56) | 99.30 | 208.36 | **53.13** | `0.05313` | `5.31e-4` | `5.31e-5` | `5.31e-6` |
| IV 40 µg MTD SD (HV, ~8× linear) | ~465.5 | ~976.8 | **~249.1** | `~0.249` | `2.49e-3` | `2.49e-4` | `2.49e-5` |

- **vs. Canonical hKOR (`EC50 8.2–25 pM`):** `Cmax,u/EC50 = 0.22–0.67×` at 5 µg PO QD SS — matches clinical antipruritic efficacy.
- **vs. Direct NLRP3 (`100 nM / 1 µM / 10 µM`):** **`18,232×` / `182,322×` / `1,823,221×` shortfall** (5 µg PO SS; up to `5.93 × 10⁶×` at 2.5 µg SD). Linear scaling to `Cmax,u = 100 nM` demands **`~91.2 mg/d PO`** (`911.6 mg` for `1 µM`; `9.12 g` for `10 µM`) — **`~2,279×` the 40 µg IV HV CNS-limiting dose** (`~1,322×` oral-eq at `58% F`).

## 4. Safety, Toxicology & Escalation Blockers

- **CNS / Tolerability:** Clinical 2.5–5 µg PO QD is well tolerated long-term (JP PMS n = 3,762, 1 yr: ADRs `10.69%`, insomnia `3.38%`, constipation `0.90%`, somnolence `0.85%`, dizziness `0.61%`, zero dependence; `PMID:29391822`; 52-wk n = 211: insomnia `19.4%`, prolactin ↑ `3.3%`; `PMID:22868684`; rare hair loss `PMID:39401915`). At **10 µg PO QD** (`NCT01660243`, US Ph2), insomnia rose to `5/11 (45.5%)` & nausea `3/11 (27.3%)` vs. `1/10 (10%)` (2.5 µg), `1/13` / `0/13` (5 µg), and `1/11 (9.1%)` each (placebo). At **30–40 µg IV SD** (HV, `USTRK-1/01`, `1/02`), **temporary cognitive impairment**, dizziness, somnolence, headache, and ↓ testosterone/TSH occurred (EMA p. 59); 5 µg IV still caused 2 hallucination/feeling-abnormal discontinuations (`EU820UPV01`, EMA p. 102). High mouse doses (`0.06 mg/kg`) induce conditioned place aversion (`PMID:41350553`).
- **hERG / QTc:** hERG **`IC50 = 840 nM`** (no-effect `3 nM`, EMA p. 30) / `6,700 nM` (`CHEMBL490665`, `CHEMBL240`). TQT (5 & 20 µg IV, n = 68 HV) was negative (upper 90% CI ΔΔQTcF `5.80` / `9.51 ms`), though HD Week-4 `QTcF > 450 ms` was `16% vs. 5%` placebo (EMA pp. 100, 104). Bridging to `100 nM–1 µM` `Cmax,u` shrinks the hERG margin to **`8.4×–0.84×`**.
- **Off-Target MOR:** `hMOR Ki = 0.7–5.99 nM`, `EC50 = 0.72–1.7 nM` (partial agonist `Emax 70.4%`, `CHEMBL233`; EMA `1.9–2.21 nM`). At `100 nM` `Cmax,u`, MOR saturation (`17–143× Ki`) risks respiratory depression, sedation, and dependence.
- **Animal Tox:** 12-mo **PO dog NOAEL = `0.0003 mg/kg/day` (M)** / `0.003` (F); ↓ testosterone at **`0.001 mg/kg/day` PO** (14× human 5 µg/70 kg; Wk 52 `Cmax = 19.74 pg/mL`, EMA p. 38). 6-mo IM rat NOAEL `0.004 mg/kg/day` (reproductive atrophy ≥`0.04`). Dogs at `0.01 mg/kg/day` IM developed ataxia, convulsions, and **2 sudden/moribund deaths** (EMA p. 38). Approx. lethal dose: IV `25–50 mg/kg` (mouse/rat); PO `≤651`/`781 mg/kg` (rat M/F, EMA p. 35). Non-genotoxic, non-carcinogenic (EMA p. 52).

## 5. ClinicalTrials.gov & Aging / NLRP3 Landscape

Across **17 ClinicalTrials.gov records**, **0** target aging, longevity, or NLRP3:
- **Pruritus (14 nalfurafine + 2 `MR13A9`):** Completed/active nalfurafine: `NCT01513161` (Ph3, n=104), `NCT01248650` (Ph1), `NCT03002233` (Ph1 PK), `NCT00638495` (Ph2 CLD), `NCT02659696` (PBC), `NCT01660243` (US Ph2, 2.5–10 µg, term.), `NCT00793156` (US Ph3, unk.), `NCT04420234` (Ph1 ODT, unk.), `NCT04728984` (Ph3 ODT, unk.), `NCT07478133` (BE fed/fasted, n=72), `NCT07098351` (PD, recr.), `NCT07650851` (HD), `NCT07380113` (Ph4 sleep), `NCT07769073` (Ph4). `NCT04711603`, `NCT03802617`: IV `MR13A9`.
- **Age-Related Neurodegeneration (1 trial):** **`NCT07905976`** — Ph1 `IMM02-KORA` (nalfurafine HCl) in PD-associated dyskinesia (n = 15, Immunis, Inc., not yet recruiting, Nov 2026).
- **NLRP3 / Inflammation Literature:** **0** PubMed hits for `nalfurafine AND NLRP3/inflammasome`. Preclinical KOR-mediated remyelination occurs in EAE/cuprizone MS (`PMID:33489124`, `PMID:38899723`, `PMID:41395357`, `PMID:41408869`), alongside HSV-1/PD transcriptomic repurposing (`PMID:41497575`). Notably, in rat renal I/R AKI, **nalfurafine showed little anti-cytokine effect** across 13 elevated cytokines vs. difelikefalin (`PMID:40596915`).

## 6. Final Verdict

**`PK_LOW_EXPOSURE`** — Approved oral nalfurafine (`2.5–5 µg QD`; `%F ≈ 58%`, `fu = 0.255`) yields **`Cmax,u = 1.69–5.48 pM`**, falling **`18,232×` to `1.82 × 10⁶×` below `100 nM–10 µM`** direct NLRP3 potency benchmarks (`Q96P20`, unvalidated docking hit `-9.294 kcal/mol`). Dose escalation (~`91.2 mg/d PO` for `100 nM`), CYP3A4 inhibition, or IV dosing **cannot** safely bridge this gap due to CNS/cognitive, MOR, endocrine, convulsive, and hERG (`IC50 840 nM`) liabilities. **Deprioritize** as a direct NLRP3 inhibitor; restrict repurposing hypotheses to picomolar KOR-mediated CNS pathways (e.g., `NCT07905976`).