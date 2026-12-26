<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04718 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 PK & Safety Audit: XL647 / Tesevatinib (`nlrp3_BROAD_04718`)

**Verdict: `PK_SAFETY_BLOCK`** *(chronic QTc/pneumonitis/DILI/RTK toxicity block + severe unbound exposure deficit vs. NLRP3)*

## 1. Identity, Regulatory Status & Provenance

| Attribute | Verified Value | Source |
|---|---|---|
| Name/Synonyms | **XL647**, **tesevatinib** (USAN/INN), **KD019**, **KD-020**, **EXEL-7647**, PRIM-001 | PubChem `CID 10458325`; `CHEMBL3544983` |
| Free Base/Salt | `C24H25Cl2FN4O2` (**MW `491.39`**, `1 ng/mL = 2.0350 nM`); tosylate MW `663.60` (`GKB6T21I50`) | `CHEMBL3544983`/`3544982`; GSRS |
| CAS/InChIKey/UNII | `781613-23-8` (`651031-01-5`); `HVXKQKFEHMGHSL-GOOCMWNKSA-N`; `F6XM2TN5A1` | PubChem; NCATS GSRS |
| External IDs | DrugBank `DB11973`; BindingDB monomer `209863` | PubChem PUG-View; UniChem |
| Physicochemical | `XLogP 5.8`, `TPSA 59.51 Å²`, `HBD 1`, `HBA 6–7`, `RB 6`, `Ro5 viol=1`, `QED 0.44` | PubChem; `CHEMBL3544983` |
| Target Audited | **NLRP3** (`UniProt Q96P20`, `CHEMBL1741208`) — `-9.434 kcal/mol` (`MARGINAL_BINDER`), **`0` hits** | Task JSON; ChEMBL |
| Regulatory/FAERS | **Unapproved** (Ph3 term.; no FDA/EMA/DailyMed label). FAERS: `2` serious cases (2016, +trastuzumab): *amylase↑*; *diarrhoea+QT prolonged* | OpenFDA (404 DrugsFDA/Label); `NCT01487174` |

*Provenance:* `PMID:30030583` (Das 2018) PK tables are paywalled and no label exists. Human PK values come from posted ClinicalTrials.gov results (`NCT01559363`, `NCT02154529`); `t1/2` (`50–70 h`) from DrugBank `DB11973`; `fu,p`/`fu,b`/`Kp`/`Kp,uu` from `PMID:33785646` (`PMC8172524`).

## 2. Dosing Regimens & Core PK Parameters

| Parameter | Verified Value/Status | Condition/Notes | Source |
|---|---|---|---|
| Oncology MTD | **`300 mg` PO QD** cont.; **`350 mg` (`4.68 mg/kg`) PO QD 5d/14d** | 50 mg tablets; NSCLC/GBM/solid tumors | `PMID:30030583`; `PMID:22722787` |
| Non-Oncology Dose | **`50–150 mg` PO QD**; `150 mg` M/Th or MWF; `0.25–1.0 mg/kg` SD liq. | ADPKD (`≤25.3 mo`); ped. ARPKD | `NCT01559363`, `NCT03203642`, `NCT03096080` |
| Oral `%F` | **Not publicly reported** (no IV absolute `%F` study) | `XLogP 5.8`; dual P-gp/BCRP substrate | PubMed/EPMC/`DB11973` gap |
| Food Effect | **Not publicly reported** | No fed/fasted PK study disclosed | PubMed/EPMC/CT.gov gap |
| CYP/UGT/Metab. | **Not publicly reported** (no `[¹⁴C]` mass-balance or DDI study) | Unverified (`O`-methoxy, `N`-methyl alerts) | PubMed/EPMC/CT.gov gap |
| `fu,p` (Plasma) | **Human: not reported.** **Mouse RED: `0.0156`** (`98.44%` bound) | Surrogate below + `0.005–0.05` scan | `PMID:33785646` (`PMC8172524`) |
| `fu,b` (Brain) | **Mouse RED: `0.0011`** (`99.89%` bound) | 4× homogenate dilution; rec. 84–101% | `PMID:33785646` (`PMC8172524`) |
| Half-Life (`t1/2`) | **Human: `50–70 h`** (mouse: `14.0 h` plasma, `13.3 h` brain) | AR check: `38–62 h` BC, `73–80 h` ADPKD | `DB11973`; `PMC8172524`; CT.gov |
| `Tmax` (PO) | D1: `7.2–16.4 h`; SS: **`3.59–12.0 h`** (med. `4.0–6.0 h` BC) | Slow absorption (mouse PO `Tmax=16 h`) | `NCT01559363`; `NCT02154529` |
| Accum. Ratio (`AR`) | `AR_AUC0-24`: **`4.92–5.33`** (D14/D1 ADPKD); **`2.80–4.23`** (C2D1 BC) | `AR_Cmax`: `2.21–3.46`; ~10–15 d to SS | `NCT01559363`; `NCT02154529` |
| `Ctrough,total` (SS) | `50 mg` QD: **`54.4–59.5 ng/mL`** (`111–121 nM`); `100 mg`: `90.3–93.7`; `150 mg`: `164–180` | ADPKD D14–28 (`50 mg` M2–M6: `44.8–54.9`) | `NCT01559363` |

*AR check:* `AR=1/(1−e^(−k·24))` gives `t1/2=58.5 h` (`AR 4.04`, `150 mg` BC), `61.7 h` (`4.23`, `250 mg`), `37.7 h` (`2.80`, `300 mg`), and `73.3–80.0 h` (`AR 4.92–5.33`, ADPKD D14/D1), corroborating `DB11973` (`50–70 h`).

## 3. Human Exposure & Unbound Target-Engagement Math

`MW=491.39` (`nM = ng/mL × 2.0350`); **`Cmax,u = Cmax,total × fu,p`** (`fu,p=0.0156`); **`Cb,u,max = Cmax,u × Kp,uu`** (`0.06–0.13`, WT mouse):

|Regimen (`n`)|`Cmax` ng/mL (**nM**)|`AUC` h·ng/mL|`Cmax,u` nM (µM)|`/100 nM`|`/1 µM`|`/10 µM`|`Cb,u` nM|
|---|---|---|---|---|---|---|---|
|`50 mg` QD D14 (`NCT01559363`, `23`)|`65.9±24.8` (**134.1**)|`1430` (`0-24`)|**`2.09`** (`0.0021`)|`0.021×`|`0.0021×`|`0.00021×`|`0.13–0.27`|
|`100 mg` QD D14 (`NCT01559363`, `8`)|`116±31.8` (**236.1**)|`2700` (`0-24`)|**`3.68`** (`0.0037`)|`0.037×`|`0.0037×`|`0.00037×`|`0.22–0.48`|
|`150 mg` QD D14 (`NCT01559363`, `5`)|`205±65.4` (**417.2**)|`4200` (`0-24`)|**`6.51`** (`0.0065`)|`0.065×`|`0.0065×`|`0.00065×`|`0.39–0.85`|
|`150 mg` M/Th D25 (`NCT01559363`, `5`)|`84.0±29.2` (**170.9**)|`1740` (`0-24`)|**`2.67`** (`0.0027`)|`0.027×`|`0.0027×`|`0.00027×`|`0.16–0.35`|
|`150 mg` MWF D12 (`NCT01559363`, `5`)|`102±41.5` (**207.6**)|`2280` (`0-24`)|**`3.24`** (`0.0032`)|`0.032×`|`0.0032×`|`0.00032×`|`0.19–0.42`|
|`150 mg` QD+trast. (`NCT02154529`, `3`)|`276±84.4` (**561.7**)|`5120` (`0-t`)|**`8.76`** (`0.0088`)|`0.088×`|`0.0088×`|`0.00088×`|`0.53–1.14`|
|`250 mg` QD+trast. (`NCT02154529`, `3`)*|`614±261` (**1250**)|`13000` (`0-t`)|**`19.5`** (`0.0195`)|`0.195×`|`0.0195×`|`0.00195×`|`1.17–2.53`|
|`300 mg` QD+trast. (`NCT02154529`, `7`)|`394±177` (**801.8**)|`8200` (`0-t`)|**`12.5`** (`0.0125`)|`0.125×`|`0.0125×`|`0.00125×`|`0.75–1.63`|

*\*Small-sample outlier (`n=3`, SD 43%) exceeding `300 mg` QD (`n=7`). C2D1 `Cavg` (`AUC0-t/24`, `t≈24 h`) = `434 / 1102 / 695 nM` total (`6.8 / 17.2 / 10.8 nM` unbound).*

**`fu,p` sensitivity (`Cmax,u` nM; vs `100 nM` / `1 µM`):**

|Assumed `fu,p` (% bound)|`50 mg` QD (`134 nM`)|`150 mg` QD (`417 nM`)|`300 mg` QD (`802 nM`)|
|---|---|---|---|
|`0.005` (`99.5%`)|`0.67` (`0.007×`/`0.0007×`)|`2.09` (`0.021×`/`0.0021×`)|`4.01` (`0.040×`/`0.0040×`)|
|**`0.0156` (`98.44%`, RED)**|**`2.09`** (`0.021×`/`0.0021×`)|**`6.51`** (`0.065×`/`0.0065×`)|**`12.5`** (`0.125×`/`0.0125×`)|
|`0.050` (`95.0%`)|`6.71` (`0.067×`/`0.0067×`)|`20.9` (`0.209×`/`0.0209×`)|`40.1` (`0.401×`/`0.0401×`)|

At `fu,p=0.0156`, `Cmax,u` is **`8×–48×` below `100 nM`**, **`80×–478×` below `1 µM`**, and **`799×–4,785×` below `10 µM`**. Even at `fu,p=0.05`, `300 mg` QD (`40.1 nM`) misses `100 nM`. `PK_PULSE_ONLY` fails because `t1/2=50–70 h` flattens SS peaks (`Cmax/Ctrough=1.21–1.28`).

## 4. BBB Penetration & Active Efflux (`PMID:33785646` / `PMC8172524`)

Despite deceptive total `Kp` (`1.16–2.00` WT mouse; historical `2.3–4.4`, `PMC6037690`), extreme brain binding (`fu,b=0.0011`) and dual MDR1/BCRP efflux crush unbound CNS delivery:

|FVB Model|Dosing|`Cbrain`|`Kp`|`Cb,u`/`Cp,u`|**`Kp,uu`**|TKO/WT `Kp`|
|---|---|---|---|---|---|---|
|WT (`n=4`/pt)|`70 mg/kg` PO, `2 h`|`0.72 µg/g`|`0.53`|`0.78 / 20.66 ng/mL`|**`0.038`**|—|
|TKO (`Mdr1a/b⁻/⁻Bcrp⁻/⁻`)|`70 mg/kg` PO, `2 h`|`10.03 µg/g`|`5.73`|`10.86 / 31.50 ng/mL`|`0.34–0.40`|**`10.8×`**|
|WT (48 h curve)|`70 mg/kg` PO|`Cmax 7.57 µg/g`|**`1.90`** (AUC)|`1.90×0.0011/0.0156`|**`0.13`** (AUC)|—|
|WT (ALZET pump)|IP inf., `48 h` SS|`1.46 µg/g`|`1.16`|`1.59 / 26.86 ng/mL`|**`0.059`**|—|
|TKO (ALZET pump)|IP inf., `48 h` SS|`30.6 µg/g`|`25.10`|`33.11 / 18.96 ng/mL`|`1.75`|**`21.6×`**|

Benchmarks (`PMC8172524`): `Kp,uu` AZD3759 `1.3`, GDC-0084 `0.4`, osimertinib `0.3`, erlotinib `0.30` vs. **tesevatinib `0.03–0.08` (single/SS) to `0.13` (AUC)**. Leptomeningeal metastases ORR = **`0%`** (`NCT02616393` Cohort B); rGBM ORR = **`2.5%`**, PFS-6 `22.5%` (`NCT02844439`) — CNS NLRP3 is unreachable.

## 5. On-Target Kinase Selectivity Window (`CHEMBL3544983`)

|Target (Source)|`IC50`/`Kd`|`Cmax,u` Margin (`2.1–12.5 nM`)|Impact|
|---|---|---|---|
|**EGFR** (`CHEMBL4393671`, `PMC8172524`)|`IC50=0.3 nM` (`Kd 38`)|**`7.0×–41.7×`**|Obligate rash/diarrhea|
|**VEGFR2** (`PMC8172524`; `CHEMBL3882729`)|`IC50=1.5 nM` (`<50`)|**`1.4×–8.3×`**|Anti-angiogenic/renal/CV|
|**MAPKAPK3** (`CHEMBL3991601`)|`Kd=2.0 nM`|`1.0×–6.3×`|p38-MAPK perturbation|
|**EPHA1/EPHA7/EPHB4** (`CHEMBL3991601`)|`Kd=8/22/37 nM`|`0.26×–1.6×` (EPHA1)|Vascular remodeling|
|**SRC/HER2** (`PMC8172524`; `PMID:18413839`)|`IC50=10.3/16.1 nM`|`0.13×–1.2×`|Cardiotoxicity/mucosal|
|**RIPK2** (`CHEMBL3991601`)|**`Kd=33.0 nM`**|`0.06×–0.38×`|**NOD1/2 assay confound**|
|**VEGFR1/RET/DDR1** (`CHEMBL3882729`/`3991601`)|`50/64/73 nM`|`0.03×–0.25×`|Pan-kinase toxicity|
|**NLRP3** (`Q96P20`, `CHEMBL1741208`)|**None (`0` hits)**|`0.02–0.13×` (`100 nM`)|**No window**|

## 6. Clinical Safety Blockers & Trial Landscape

|Trial/Ref|Setting & Dose (`n`)|**QT Prolongation**|GI/Skin AEs|Severe/Organ Toxicity|
|---|---|---|---|---|
|**`NCT03203642`** (Ph2 RCT)|ADPKD `50 mg` QD vs PBO, ≤25.3 mo (`38`/`40`)|**`3/38 (7.9%)` vs `0/40`**|Diarrhea `55.3%` vs `32.5%`; nausea `36.8%` vs `15%`; dizziness `31.6%` vs `0%`; rash `23.7%` vs `15%`|SAEs `15.8%` vs `5%`; **eGFR Δ M12 `-6.80` vs `-2.18`**, M24 `-9.73` vs `-6.41`|
|**`NCT01559363`** (Ph1b/2a)|ADPKD `50–150 mg` QD/int. (`69`)|**`6/69 (8.7%)`** *(50 mg `8.3%`, 100 mg `25%`)*|Diarrhea `29/69`, nausea `22/69`, rash `20/69`, spasms `16/69`|CK↑ `20/69`, Cr↑ `13/69`, ALT↑ `11/69`; SAE: angioedema, suic. ideation (`1` ea.)|
|**`NCT02844439`** (Ph2)|rGBM `300 mg` QD (`40`)|**`7/40 (17.5%)`**|Diarrhea `77.5%`, acneiform `42.5%`, rash `32.5%`|ALT/AST↑ `20%` ea.; AKI SAE `1/40`|
|**`NCT02616393`** (Ph2)|NSCLC BM/LM `300 mg` QD (`36`)|**`15/36 (41.7%)`**|Diarrhea `66.7%`, fatigue `44.4%`, rash `30.6%`|**DILI SAE `1/36 (2.8%)`**; AKI SAE `2/36`|
|**`NCT02154529`** (Ph1/2)|HER2+ BC `150–350 mg`+trast. (`17`, *term.*)|**`1/17 (5.9%)`** (+arrhythmia `1/17`)|Diarrhea `82.4%` (SAE `17.6%`), acneiform `9/17`|**Cardiac arrest SAE `1/17 (300 mg)`**; bili/AST↑ SAE `1` ea.|
|**`PMID:30030583`** (Ph1)|Solid tumors (`n=42`/`31`)|QTc prolongation noted|Diarrhea, nausea, rash, fatigue, dysgeusia|**DLT: Grade 3 pneumonitis (`1/6`, `300 mg` QD)**|

**Aging/Inflammation Trials:** Across **14 relevant trials** (`NCT01487174` [Ph3 NSCLC, *term.*, `n=8`], `NCT00522145`, `NCT00364780`, `NCT00086528`, `NCT00336765`, `NCT00704392` [*w/d*], `NCT02205463` [*w/d*], `NCT02616393`, `NCT02844439`, `NCT02154529` [*term.*], `NCT01559363`, `NCT02616055` [*term.*], `NCT03203642`, `NCT03096080`; excl. unrelated CAR-T hit `NCT03854994`), **0 target aging, longevity, senescence, frailty, or NLRP3**. Chronic ADPKD (`50 mg` QD, `NCT03203642`) showed negligible htTKV change at EOS (`0.0604` vs `0.0589`; CT.gov unit-label quirk, `PMC12842028`), faster M12/M24 eGFR decline, and `7.9%` QTc prolongation.

## 7. Conclusion

**Verdict: `PK_SAFETY_BLOCK`.** Hard-reject XL647/tesevatinib for chronic NLRP3 geroprotection: unapproved TKI lacking `%F`/food-effect/CYP/human `fu,p` disclosures; **QTc prolongation (`7.9%` at `50 mg` QD → `41.7%` at `300 mg` QD)**, **Grade 3 pneumonitis DLT**, **DILI**, **cardiac arrest**, faster eGFR decline, and `0.3–38 nM` pan-RTK toxicity (plus `RIPK2 Kd=33 nM` confound). Concurrently, surrogate `Cmax,u` (`2.1–12.5 nM`; CNS `Cb,u=0.13–1.6 nM`) sits `8×–48×` below `100 nM` and `80×–478×` below `1 µM`, precluding safe dose escalation.