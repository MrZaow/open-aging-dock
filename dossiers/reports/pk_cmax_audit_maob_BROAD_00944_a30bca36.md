<!-- task_key=pk_cmax_audit:maob_BROAD_00944 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Clinical PK & Cmax Audit: CC-401 (`maob_BROAD_00944`)

**Verdict:** `PK_SAFETY_BLOCK` *(secondary co-liability: undisclosed human PK & low PAMPA/BBB risk)*  
**Target:** Monoamine oxidase B (`MAO-B`; `UniProt:P27338`, `CHEMBL2039`, 520 aa) | **Docking:** `-11.393 kcal/mol` (`STABLE_BINDER`)  
**IDs:** `CC-401` | `CHEMBL1614713` | `CID 10430360` | `DB12432` | `UNII-NOE38VQA1W` | `NCI:C49095` | `CHEBI:91437` | `CAS 395104-30-0` & `862832-38-0` (free base) | `InChIKey: XDJCLCLBSGGNKS-UHFFFAOYSA-N` | HCl `CID 66576998` (`424.9 Da`), 2HCl `CID 129316187` (`461.4 Da`)

> **Executive Summary:** CC-401 is an unapproved, discontinued Phase 1 oncology JNK inhibitor (`NCT00126893`, `TERMINATED`, no results). **No human dose, `%F`, food effect, `Cmax`, `AUC`, `t1/2`, `fu`, or BBB penetration data are publicly disclosed** (FDA/EMA/DailyMed/ChEMBL/PubMed). CC-401 has **0/334 ChEMBL and 0/649 PubChem MAO-B/MAO-A records**, yet exhibits **potent multi-kinase polypharmacology (`Kd = 3.3–340 nM` across DYRK1A, CLK1, PKD2/3, CK1γ2/3, MELK, JNK2)**, CYP3A4/CYP2D6/CYP3A7 inhibition (`AC50 = 13.5–19.0 uM`), and low passive permeability (`PAMPA = 1e-6 cm/s`, pH 7.4). Chronic dosing at hypothetical MAO-B-engaging exposures (`100 nM–10 uM` free) is blocked on off-target safety and CNS-exposure grounds.

## 1. Chemical Identity & Scaffold Correction

| Property | Value | Source |
| :--- | :--- | :--- |
| IUPAC | `3-[3-(2-piperidin-1-ylethoxy)phenyl]-5-(1H-1,2,4-triazol-5-yl)-1H-indazole` | PubChem `CID 10430360` |
| Formula / MW | `C22H24N6O` / `388.48 g/mol` (PubChem `388.5`) | `CHEMBL1614713` |
| `XLogP` / `ALogP` / `TPSA` | `3.8` / `3.88` / `82.72 Å²` | PubChem / ChEMBL |
| `HBD` / `HBA` / `RTB` / Rings | `2` / `5` / `6` / `4` (`0` Ro5 viol.; `QED = 0.52`) | ChEMBL |
| Origin Patent | `US-20020103229-A1` (2002, indazole JNK inhibitors) | `CHEMBL3882725` |

*Correction:* NCI `C49095` and `PMID:17964301` loosely describe CC-401 as an "anthrapyrazolone" by analogy to SP600125 (`CHEMBL1725279`). Its verified structure is a **3-phenyl-5-(1,2,4-triazol-5-yl)-1H-indazole** with a basic `2-(piperidin-1-yl)ethoxy` chain.

## 2. PK & ADME Parameter Table

| Parameter | Value | Status / Source |
| :--- | :--- | :--- |
| Regulatory Label | None (`openFDA` 404; `first_approval: null`) | openFDA / ChEMBL |
| Human Dose / `%F` / Food Effect | **Not publicly disclosed** | `NCT00126893` (no results) |
| Human `Cmax,total` / `fu` / `Cmax,u` | **Not reported** (see Section 3 scenarios) | PubMed/EuropePMC/ChEMBL |
| Human `AUC` / `t1/2` / `CL` / `Vd` | **Not reported** | No disclosed PK dataset |
| Kinetic Aq. Solubility (pH 7.4) | `>38 ug/mL` (`>97.8 uM`; Moderate/High) | PubChem `AID 1645848` |
| `PAMPA` Permeability (pH 7.4) | **`1 × 10^-6 cm/s` (Low, `class = 1`)** | PubChem `AID 1508612` |
| RLM Stability (rat microsomes) | `t1/2 > 30 min` (`stable`, `class = 0`) | PubChem `AID 1508591` |
| CYP3A7 Supersome Stability | `t1/2 > 120 min` (inactive/stable) | PubChem `AID 2282659` |
| CYP Inhibition (`P450-Glo` qHTS) | CYP3A4 `AC50=13.45 uM` (78.6% eff.); CYP2D6 `15.09 uM` (81.5%); CYP3A7 `19.00 uM` (64.4%); CYP2C9 inactive (`<=57.45 uM`) | `AID 1645841`, `1645840`, `1963596`, `1645842` |
| Human Metabolism (CYP/UGT) | In vivo metabolites **not reported**; triazole + basic piperidine fit CYP3A4/2D6 inhibition | In vitro qHTS only |
| BBB / `Kp,uu,brain` | **Not measured**; **low passive CNS prediction** | `AID 1508612`, physchem |
| Preclinical In Vivo PD | Mouse HT29 xenograft: `25 mg/kg i.p. q3d` (cell `IC50 = 3.0–6.5 uM`); rat renal/hepatic I/R & anti-GBM block p-c-Jun | `PMID:26023085`, `15316358`, `15885356`, `17202416`, `17597698`, `19188913`, `20368303` |
| HT-22 Cytotoxicity (48 h MTS) | `IC50 = 51.7 uM` (`51,700 nM`) | `CHEMBL5247649` / `PMID:36876904` |

**CNS / BBB Risk:** Brain MAO-B resides on astrocytic/neuronal outer mitochondrial membranes, requiring free CNS exposure (`Cu,brain = Cmax,u,plasma × Kp,uu,brain`). Low experimental `PAMPA` (`1 × 10^-6 cm/s` at pH 7.4, reflecting protonated piperidine tertiary amine, `HBD = 2`, `TPSA = 82.72 Å²`, `MW = 388.48`, `XLogP = 3.8`) signals restricted passive GI/BBB permeability and predicts **`Kp,uu,brain << 1`** (plus P-gp efflux/lysosomal trapping liability) despite peripheral PD activity in rodents.

## 3. Target-Engagement Math (`Cmax,u` vs Assumed MAO-B `IC50`)

With `Cmax,total` and `fu` unpublished (`1 ug/mL = 2.57 uM` at `MW = 388.48 g/mol`), `Cmax,u = Cmax,total × fu` is evaluated by inversion and illustrative scenarios *(not measured human PK)*:

**A. Required Total Plasma `Cmax` (`Kp,uu = 1`)**

| `fu` | `Cmax,u = 100 nM` (`38.8 ng/mL`) | `Cmax,u = 1 uM` (`388 ng/mL`) | `Cmax,u = 10 uM` (`3.88 ug/mL`) |
| :--- | :--- | :--- | :--- |
| `0.10` | `1.00 uM` (`0.39 ug/mL`) | `10.0 uM` (`3.88 ug/mL`) | `100 uM` (`38.8 ug/mL`) |
| `0.05` | `2.00 uM` (`0.78 ug/mL`) | `20.0 uM` (`7.77 ug/mL`) | `200 uM` (`77.7 ug/mL`) |
| `0.02` | `5.00 uM` (`1.94 ug/mL`) | `50.0 uM` (`19.42 ug/mL`) | `500 uM` (`194.2 ug/mL`) |
| `0.01` | `10.00 uM` (`3.88 ug/mL`) | `100.0 uM` (`38.85 ug/mL`) | `1,000 uM` (`388.5 ug/mL`) |

**B. Illustrative `Cmax,u = Cmax,total × fu` Ratios & Occupancy**

| Scenario (`Cmax,total × fu`) | `Cmax,u` | vs `100 nM` | vs `1 uM` | vs `10 uM` |
| :--- | :--- | :--- | :--- | :--- |
| `0.5 uM` (`194 ng/mL`) × `0.02` | `10 nM` | `0.10×` | `0.010×` | `0.0010×` |
| `1.0 uM` (`388 ng/mL`) × `0.02` | `20 nM` | `0.20×` (`16.7%` occ.) | `0.020×` (`2.0%`) | `0.0020×` (`0.2%`) |
| `1.0 uM` (`388 ng/mL`) × `0.05` | `50 nM` | `0.50×` (`33.3%` occ.) | `0.050×` (`4.8%`) | `0.0050×` |
| `3.0 uM` (`1,165 ng/mL`) × `0.05` | `150 nM` | `1.50×` | `0.150×` | `0.0150×` |

*CNS adjustment:* Assuming `Kp,uu,brain = 0.05–0.20`, plasma `Cmax,u = 20–100 nM` gives **`Cu,brain = 1.0–20.0 nM`** (`0.01×–0.20×` of `100 nM`; `0.001×–0.020×` of `1 uM`).

## 4. Polypharmacology & Off-Target Safety Window

No experimental MAO-B/MAO-A data exist for CC-401 (`0/334` ChEMBL; `0/649` PubChem). Fractional occupancy `f_occ = Cu/(Cu+Kd)` across verified kinase off-targets (Kinobeads lysate `Kd` captures endogenous ATP competition; TR-FRET `Kd`/biochemical `Ki` omit cellular ATP shift):

| Off-Target (ChEMBL ID) | Metric | Potency (`nM`) | `f_occ @100 nM` | `f_occ @1 uM` | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| DYRK1A (`CHEMBL2292`) | TR-FRET `Kd` / `IC50` | `3.31` / `50.4` | `96.8%` | `99.7%` | `PMID:36876904` |
| CLK1 (`CHEMBL4224`) | TR-FRET `Kd` / `IC50` | `5.97` / `441.1` | `94.4%` | `99.4%` | `PMID:36876904` |
| JNK / JNK1 (`CHEMBL2276`) | Lit. benchmark `Ki` | `20.0` / `25.0` | `~80–83%`* | `~98%`* | `CHEMBL5316320`/`6153021` |
| PKD2 (`CHEMBL4900`) | Kinobeads `Kd` | `56` | `64.1%` | `94.7%` | `PMID:29191878` |
| PKD3 (`CHEMBL2595`) | Kinobeads `Kd` | `90` | `52.6%` | `91.7%` | `PMID:29191878` |
| CK1γ3 / γ2 (`CHEMBL5084`/`2543`) | Kinobeads `Kd` | `97` / `105` | `50.8%`/`48.8%` | `91.2%`/`90.5%` | `PMID:29191878` |
| DYRK1A (`CHEMBL2292`) | Kinobeads `Kd` | `161` | `38.3%` | `86.1%` | `PMID:29191878` |
| MELK (`CHEMBL4578`) | Kinobeads `Kd` / `IC50` | `217` / `340` | `31.5%` | `82.2%` | `PMID:29191878`/`28351607` |
| DYRK1B (`CHEMBL5543`) | Radiometric `IC50` | `249.8` | `28.6%`* | `80.0%`* | `PMID:36876904` |
| CK1γ1/ε/δ (`CHEMBL2426`/`4937`/`2828`) | Kinobeads `Kd` | `282/285/287` | `25.8–26.2%` | `77.7–78.0%` | `PMID:29191878` |
| JNK2 (`CHEMBL4179`) | Kinobeads `Kd` | `340` | `22.7%` | `74.6%` | `PMID:29191878` |
| MLCK/CK2α'/JNK1 (`CHEMBL4627`/`4070`/`2276`) | Kinobeads `Kd` | `483/584/636` | `13.6–17.2%` | `61.1–67.4%` | `PMID:29191878` |
| NQO2 / JNK3 (`CHEMBL3959`/`2637`) | Kinobeads `Kd` | `1,413` / `3,243` | `6.6%` / `3.0%` | `41.4%` / `23.6%` | `PMID:29191878` |

*\*Biochemical values omit ~1–5 mM intracellular ATP competition.* Chronic `Cu = 100 nM` would drive broad DYRK1A (β-cell replication, p27Kip1/DREAM derepression; `PMID:29514186`, `42766004`), CLK1/2/4 (splicing; `CLK4 IC50=154 nM`), PKD2/3, CK1γ, MELK, and JNK1/2 (`PMID:31994958`) inhibition; `Cu = 1 uM` saturates ≥12 kinases (`61–99.7%`).

## 5. ClinicalTrials.gov Audit & Class Context

- **Direct CC-401 (`n = 1`):** `NCT00126893` (Phase 1 AML, Celgene, `n = 36`, Oct 2005–Sep 2006, **`TERMINATED`**, `whyStopped` blank, no results). ChEMBL/PubChem list `Max Phase = 2` reflecting a secondary report in `PMID:17964301` of Phase 2 AML & healthy-volunteer Phase 1 work, but no other NCT ID is registered and `PMID:31994958` confirms development stopped.
- **Aging/longevity/neuro trials:** **0** for CC-401 (JNK aging biology reviewed in `PMID:39267721`, `29114233`, `41695995`).
- **Next-gen Celgene JNK comparators *(distinct chemotypes; not PK surrogates)*:** `CC-930`/tanzisertib (`CHEMBL1950289`, `PMID:22244937`): Phase 2 `NCT01203943` (IPF) & `NCT01466725` (discoid lupus) **terminated** (*unfavorable benefit/risk*). `CC-90001`/BMS-986360 (`CHEMBL4847106`, `PMID:36256505`, `37378860`): Phase 1/1b completed (`NCT02110420`, `NCT02510937`; oral `t1/2 = 12–28 h`), Phase 2 `NCT03142191` & `NCT04048876` **terminated** (*business objectives*).

## 6. Verdict & Gate

**Verdict: `PK_SAFETY_BLOCK`** *(with secondary `PK_LOW_EXPOSURE` CNS/data-gap co-liability).* Discontinued Phase 1 status (`NCT00126893`), absent human PK/safety disclosure, low passive PAMPA (`1e-6 cm/s`), CYP3A4/2D6/3A7 inhibition (`13.5–19.0 uM`), **zero MAO-B evidence**, and **3.3–340 nM kinase polypharmacology** preclude chronic repurposing. **Do not advance** unless recombinant human MAO-B testing first shows sub-50 nM selectivity and medicinal chemistry removes kinase/BBB liabilities.

**Verified Refs:** `NCT00126893`, `NCT01203943`, `NCT01466725`, `NCT02110420`, `NCT02510937`, `NCT03142191`, `NCT04048876`; `CHEMBL1614713`, `CHEMBL2039`, `CHEMBL3882725` (`US-20020103229-A1`), `CHEMBL3991601`, `CHEMBL4028816`, `CHEMBL5247649`, `CHEMBL5316320`, `CHEMBL6153021`; `PMID:15316358`, `15885356`, `17202416`, `17597698`, `17964301`, `19188913`, `20368303`, `22244937`, `26023085`, `28351607`, `29114233`, `29191878`, `29514186`, `31994958`, `36256505`, `36649216`, `36876904`, `37378860`, `39267721`, `39303278`, `41695995`, `42766004`; PubChem `CID 10430360`, `AID 1508591`, `1508612`, `1645840`, `1645841`, `1645842`, `1645848`, `1963596`, `2282659`; `UniProt:P27338`.