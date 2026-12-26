<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01511 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: Dovitinib (`nlrp3_BROAD_01511`)

- **Candidate / Target**: Dovitinib (`BROAD_01511`, TKI258, CHIR-258) vs **NLRP3** (`UniProt: Q96P20`; docking **-9.557 kcal/mol**, MD `STABLE_BINDER`)
- **IDs & Properties**: `CHEMBL522892` (freebase, `C21H21FN6O`, MW **392.44 Da**, InChIKey `PIQCTGMSNWUMAF-UHFFFAOYSA-N`), lactate hydrate `CHEMBL4297063` (MW `500.53 Da`), CAS `405169-16-6`, CID `135398510`, DrugBank `DB05928`, UNII `I35H55G906`. ALogP `2.54`, TPSA `94.04 Å²`, HBA `5`, HBD `3`, RTB `2`, QED `0.49`, Ro5 violations `0`.
- **Regulatory Status**: **NOT FDA- or EMA-approved** (OpenFDA Drugs@FDA HTTP 404; ChEMBL `max_phase=3.0`, `first_approval=null`). `PMID:28500786` erroneously calls it "FDA-approved." FDA cleared an Oncoheroes IND (Sep 2023) for juvenile osteosarcoma (`PMID:39459413`).
- **Verdict**: **`PK_SAFETY_BLOCK`**

> **Bottom Line**: Dovitinib is well absorbed, widely distributed (`Vd/F=2,160 L`), and qualitatively BBB-penetrant, but **fails chronically on safety, kinome selectivity, and DDIs**. Standard oncology dosing (`500 mg PO QD, 5d on/2d off`) yields **47.5% SAEs** in Phase 3 (`NCT01223027`), **88% Grade 3-4 AEs** in 4-wk HCC therapy (`PMID:34251745`), and triggered a toxicity stop rule in asymptomatic VHL patients (`NCT01266070`, `PMID:29805741`). With **48 kinases at `Kd <= 100 nM`**, severe **CYP1A1/1A2 DDIs**, **zero NLRP3 bioactivity data**, and **zero aging/inflammation trials**, safe chronic NLRP3 engagement is unattainable.

## 1. Human & Preclinical PK Parameter Table

| Parameter | Verified Value | Notes / Context | Source |
| :--- | :--- | :--- | :--- |
| **Clinical Dose** | **500 mg PO QD, 5d on/2d off** (100 mg cap/tab) | mRCC MTD (`PMID:23339124`), Phase 2/3 standard. Lowered to **400 mg/d** cont. (`PMID:21976540`), **125 mg/d** cont. (`PMID:18381947`), **300 mg 5d on/2d off** in GBM/DDI/chemo (`PMID:27100354`, `29101463`, `30418178`). | `NCT01223027`; `PMID:23339124` |
| **Oral `%F` / Absorption** | **Mouse `77%`; Rat `73%`** (20 mg/kg PO). **Human `%F` undisclosed**; **~81-94% absorbed** (`6-19%` unchanged in feces). | 14C mass balance (n=4, 500 mg PO): `61%` (52-69%) feces, `16%` (13-21%) urine. | `PMID:19113866` (`CHEMBL1139379`); `PMID:23010851` |
| **BE & Food Effect** | Cap vs tab BE: `AUClast` GMR **0.95** (0.88-1.01), `Cmax` **0.98** (0.91-1.05). **No food effect**. | HF meal: `AUClast +2%/-9%`, `Cmax -5%/-18%`; LF meal: `AUClast +9%/-1%`, `Cmax +6%/-10%`. | `NCT01155713`; `NCT01030055`; `NCT01421004`; `PMID:25193431`, `25648347`, `27681579` |
| **SS `Cmax,total`** | **144 ng/mL** (CV 41%) = **366.9 nM** at **300 mg 5d on/2d off**. +fluvoxamine: **259 ng/mL** (CV 45%) = **660.0 nM** (GMR **1.80**, 1.66-1.95). | Non-smokers, n=24 (`NCT01700270`). **500 mg linear ref: ~240 ng/mL (611.6 nM)** — caveat: **non-linear >400 mg/d** cont. (`PMID:23400739`). Exact 500 mg `Cmax`/`Tmax` not in public abstracts. | `PMID:29101463`; `PMID:23400739` |
| **SS `AUC0-72h`** | **2,880 ng·h/mL** (CV 47%) at 300 mg; **8,290** (60%) +fluvoxamine (GMR **2.88**, 2.58-3.20, **+188%**). | Moderate CYP1A2 victim DDI. Rodent 20 mg/kg PO `AUC`: mouse `6,000`, rat `5,667 ng·h/mL`. | `PMID:29101463`; `PMID:19113866` |
| **Volume (`Vd`)** | **Human `Vd/F = 2,160 L`** (extensive tissue distribution). | IV `Vdss`: mouse `12 L/kg`, rat `13 L/kg`. | `PMID:23010851`; `PMID:19113866` |
| **Half-Life / CL** | **Mouse `t1/2=2.7 h`, `CL=42 mL/min/kg`**; **Rat `t1/2=3.5 h`, `CL=43 mL/min/kg`**. HLM: `t1/2=15.48 min`, `CLint=52.39 mL/min/kg`. | Human `t1/2` not stated in accessible public abstracts; 5d on/2d off schedule chosen to curb accumulation alongside CYP1A autoinduction. | `PMID:19113866`; `PMID:39459413`; `PMID:23400739` |
| **Protein Binding (`fu`)** | **Exact human `%PPB`/`fu` NOT disclosed** in accessible API records. | VEGFR-TKIs typically show high PPB (`PMID:26201307`); modeled below across `fu=0.01-1.00`. | `PMID:26201307` (class) |
| **Metabolism / Excretion** | **Oxidative -> fecal (`61%` feces, `16%` urine)**; fluorobenzyl hydroxylation, methylpiperazine N-/C-oxidation. | Parent dominates plasma radioactivity. **AhR-driven CYP1A1/1A2 autoinduction** drives time-dependent PK. | `PMID:23010851`; `PMID:23400739`; `PMID:25521244` |
| **Transporters / DDIs** | Weak CYP2C19/3A4/P-gp/OATP inhib.; **BCRP `IC50=10.3±4.5 µM`** (`CHEMBL5126555`). Induces `CYP1A1/1A2`, `ABCC3`, `ABCG2`. | **Cut erlotinib `Cmax` -93% (p=0.02), `AUC0-24` -97% (p<0.01)** -> trial terminated (`PMID:26149476`). Reversible CYP3A4 TDI shift >1.5 (`PMID:29956478`). | `PMID:25521244`; `PMID:26149476`; `PMID:29956478` |
| **BBB / CNS** | **Qualitative BBB crossing**; no human CSF/`Kp,uu` published in queried abstracts. | Recurrent GBM Ph2 failed: `PFS-6` `12%` naive, **`0%`** post-bevacizumab (`NCT01753713`). | `PMID:27100354`; `PMID:31292802` |

*Data-gap transparency*: PubChem/PubMed returned HTTP 429 and `search_web` hit quota 429. Values were verified directly via **ChEMBL**, **EuropePMC**, **ClinicalTrials.gov v2**, **OpenFDA**, **UniProt**, **Wikidata**, **OpenTargets**, and **NCBI BioC** (`PMC5719485`). Undisclosed exact figures (`human %F`, `human fu`, `500 mg Cmax/Tmax/t1/2`, `Kp,uu`) are flagged, never fabricated.

## 2. Unbound `Cmax` Math & Target-Engagement Ratios

Using freebase `MW = 392.44 Da` (`CHEMBL522892`):
- **300 mg SS** (`PMID:29101463`): `144 ng/mL / 392.44 × 1,000 = 366.9 nM` (`0.367 µM`)
- **300 mg + fluvoxamine**: `259 ng/mL / 392.44 × 1,000 = 660.0 nM` (`0.660 µM`)
- **500 mg linear-scaled ref** *(non-linear caveat >400 mg/d)*: `240 ng/mL = 611.6 nM` (`0.612 µM`)

Applying `Cmax,u = Cmax,total × fu` across explicit `fu` sensitivity scenarios:

| Scenario (`Cmax,tot`) | `fu` | `Cmax,u` (nM / µM) | `/100 nM` | `/1 µM` | `/10 µM` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **300 mg SS** (`366.9 nM`) | `0.01` | `3.67 nM` (`0.0037 µM`) | `0.037` | `0.0037` | `0.00037` |
| **300 mg SS** (`366.9 nM`) | **`0.05`** | **`18.35 nM` (`0.0183 µM`)** | **`0.183`** | **`0.0183`** | **`0.00183`** |
| **300 mg SS** (`366.9 nM`) | `0.10` | `36.69 nM` (`0.0367 µM`) | `0.367` | `0.0367` | `0.00367` |
| **300 mg SS** (`366.9 nM`) | `0.20` | `73.39 nM` (`0.0734 µM`) | `0.734` | `0.0734` | `0.00734` |
| **300 mg SS** *(total cap)* | `1.00` | `366.94 nM` (`0.3669 µM`) | `3.669` | `0.3669` | `0.03669` |
| **300 mg+fluvox.** (`660.0 nM`) | `0.05` | `33.00 nM` (`0.0330 µM`) | `0.330` | `0.0330` | `0.00330` |
| **300 mg+fluvox.** (`660.0 nM`) | `0.10` | `66.00 nM` (`0.0660 µM`) | `0.660` | `0.0660` | `0.00660` |
| **500 mg lin. ref** (`611.6 nM`) | `0.01` | `6.12 nM` (`0.0061 µM`) | `0.061` | `0.0061` | `0.00061` |
| **500 mg lin. ref** (`611.6 nM`) | **`0.05`** | **`30.58 nM` (`0.0306 µM`)** | **`0.306`** | **`0.0306`** | **`0.00306`** |
| **500 mg lin. ref** (`611.6 nM`) | `0.10` | `61.16 nM` (`0.0612 µM`) | `0.612` | `0.0612` | `0.00612` |
| **500 mg lin. ref** *(total cap)* | `1.00` | `611.56 nM` (`0.6116 µM`) | `6.116` | `0.6116` | `0.06116` |

At typical VEGFR-TKI binding (`fu=0.01-0.05`), `Cmax,u` reaches only **3.7-30.6 nM** (`<=0.31` of `100 nM`; `<=0.031` of `1 µM`; `<=0.003` of `10 µM`). Achieving `Cmax,u=100 nM` requires **2-10 µM total `Cmax` (~785-3,924 ng/mL)** — **3.3-27.3× above** clinical exposure.

## 3. NLRP3 Gap & Kinome Off-Target Selectivity Window

**NLRP3 Evidence**: **0 of 1,419** `CHEMBL522892` bioactivities target NLRP3 (`CHEMBL4630757`, `5482982`, `6195757`). `PMID:40841340` (`ACS Chem Biol`, 2025) shows dovitinib inhibits **necroptosis (RIPK1)** and **ferroptosis (NRF2/HMOX1)**, *not* direct NLRP3 inflammasome activation.

**Kinome Screen (`PMID:22037378`, `CHEMBL1908390`, 442 kinases)**: **`Kd <= 100 nM`: 48 (10.9%)** | **`Kd <= 1 µM`: 131 (29.6%)** | **`Kd <= 10 µM`: 205 (46.4%)**.

| Off-Target | ChEMBL ID | Potency (nM) | Source | Ratio: `18.3 nM` (`fu=0.05`) / `Kd` |
| :--- | :---: | :---: | :--- | :---: |
| **FLT3** | `CHEMBL1974` | `Kd 0.3-0.64` (`IC50 1.0`) | `CHEMBL3991601`; `PMID:22037378` | **28.7×** (cytopenias) |
| **c-KIT** | `CHEMBL1936` | `Kd 1.6` (`IC50 1.0`) | `PMID:22037378`; `CHEMBL3997770` | **11.5×** (myelosuppression) |
| **PDGFRβ** | `CHEMBL1913` | `Kd 3.8` (`IC50 1.0-5.0`) | `PMID:18183025`; `19113866` | **4.8×** (edema/cardiac) |
| **RET** | `CHEMBL2041` | `Kd 26.0` (`Ki 5.01`) | `PMID:22037378`; `CHEMBL1201862` | **0.71×** |
| **CSF1R** | `CHEMBL1844` | `Kd 60.0` (`IC50 1.0-3.0`) | `PMID:18183025`; `19113866` | **0.31×** (macrophage shift) |
| **VEGFR1/2** | `CHEMBL1868` (R1) | `Kd 69/68` (`IC50 3/8-65`) | `PMID:18183025`; `19113866` | **0.27×** (HTN, VTE) |
| **FGFR1/2/3** | `CHEMBL2742` (F3) | `Kd 150/410/230` (`IC50 3-40`) | `PMID:18183025`; `19113866` | **0.045-0.12×** (GI, hyperTG) |
| **RIPK1** | `CHEMBL5464` | `Kd 320.0` | `PMID:18183025`; `22037378` | **0.057×** (`PMID:40841340`) |

Reaching `100 nM` free NLRP3 exposure hits **FLT3 at 156×**, **c-KIT at 62.5×**, **PDGFRβ at 26.3×**, and **VEGFR2 at 1.47×** `Kd` (up to **>15,000×** at `10 µM`).

## 4. ClinicalTrials.gov Audit (49 Studies) & Safety Profile

All **49 registered trials** are **oncology** (48 malignancies + 1 VHL tumor study, `NCT01266070`). **Zero (0) trials** address aging, longevity, senescence, NLRP3, Alzheimer's, Parkinson's, arthritis, or fibrosis.

| Trial / Study | Phase / Population | Key Outcome & Safety |
| :--- | :--- | :--- |
| **`NCT01223027`** (`PMID:24556040`) | **Ph3** GOLD mRCC vs sorafenib (`280/284` treated) | **Failed superiority** (mPFS `3.7 vs 3.6 mo`, p=`0.063`). **SAEs `47.5%` (133/280)** vs `39.4%`; **51% dose change/interruption**. Diarrhea `65.7%`, nausea `52.1%`, vomiting `42.9%`, fatigue `40.4%`, hyperTG **`19.6%`** (`0.7%` sorafenib), HTN `19.3%`. Gr 3/4: hyperTG `14%`, fatigue `10%`, HTN `8%`, diarrhea `7%`, GGT `5%`. Cardiac SAEs: MI `3/280`+acute MI `1/280`, CCF `1/280`, coronary occlusion `1/280`, LV dysfunction `1/280`, tamponade `1/280`. |
| **`NCT01232296`** (`PMID:27082062`) | **Ph2** 1L HCC vs sorafenib (`79/83`) | `mOS 8.0 vs 8.4 mo`. **SAEs `50.6%` (40/79)**; AST inc `29.1%`, bilirubin inc `25.3%`, diarrhea `60.8%`. |
| **`PMID:34251745`** | **Ph2** neoadjuvant HCC (`n=24`, **4 wk**) | **Gr 3-4 AEs `88%`** (HTN `54%`, fatigue `25%`, thrombocytopenia `21%`) despite **`83%` dose reduction/interruption**. |
| **`NCT01379534`** (`PMID:25981814`) | **Ph2** endometrial (`n=53`) | Gr 3/4 HTN `17%`, diarrhea `9%`; **PE `8%`** (4 pts); **1 fatal cardiac arrest/Gr 4 PE**. |
| **`NCT01753713`** (`PMID:31292802`) | **Ph2** recurrent GBM (`n=33`) | Failed (`PFS-6`: `12%` naive, `0%` prior anti-VEGF). **Gr 3 `67%`, Gr 4 `15%`, SAEs `51.5%` (17/33)**, 3 deaths. |
| **`NCT01266070`** (`PMID:29805741`) | **Ph2** VHL (**asymptomatic**) | **Halted after 6 pts (toxicity stopping rule; 6/6 AEs)**. |
| **`NCT05571969`** / **`NCT01700270`** | **Ph1** Allarity 2X-121 combo / CYP1A2 DDI | `NCT05571969` terminated 2024; `NCT01700270`: fluvoxamine `+188%` AUC (`PMID:29101463`). |
| **`NCT01443481`** / **`NCT02116803`** | **Ph1** hepatic (`n=38`) / **Ph2/3** ext. (`n=12`) | Hepatic PK completed (no results); extension SAEs `4/10` monotherapy. |

## 5. Verdict: **`PK_SAFETY_BLOCK`**

Dovitinib is **disqualified from chronic NLRP3/aging repurposing** by: (1) an unacceptable safety ceiling (**47.5-51.5% SAEs**, **51-83% dose modifications**, cardiac/VTE/hepatic/hyperTG toxicities, and early toxicity stop in asymptomatic VHL patients, `NCT01266070`); (2) **non-separable kinome promiscuity** (`48 kinases Kd <= 100 nM`, preventing free-drug escalation above ~`20-30 nM`); (3) **severe bidirectional CYP1A DDIs** (`-97%` erlotinib AUC; `+188%` with fluvoxamine) incompatible with geriatric polypharmacy; and (4) **zero direct NLRP3 validation or non-oncology trials**. Only kinase-sparing analog redesign (`PMID:39459413`) could merit exploration.