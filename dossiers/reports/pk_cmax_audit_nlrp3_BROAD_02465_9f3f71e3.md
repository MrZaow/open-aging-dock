<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02465 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical Pharmacokinetics & Cmax Audit — LCQ908 (Pradigastat) vs. NLRP3

- **Candidate ID:** `nlrp3_BROAD_02465` (`BROAD_02465`)
- **Primary / Canonical Target:** Diacylglycerol O-acyltransferase 1 (`DGAT1`, UniProt `O75907`, `CHEMBL6009`)
- **Evaluated Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, `CHEMBL6195757`)
- **Computational Prior:** Consensus docking = `-9.288 kcal/mol`; MD stability verdict = **`UNSTABLE_EJECTED`**
- **Regulatory Status:** **Not approved** by FDA (`openFDA` label search: 404 Not Found; `CHEMBL2364624` `first_approval = None`) or EMA. Highest development stage: **Phase 3** (FCS, Novartis) and **Phase 2** (functional constipation, Anji Pharma).
- **Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Chemical Identity, Physicochemical Profile & Target Potency Verification

| Identifier / Property | Verified Value | Source |
| :--- | :--- | :--- |
| INN / Codes | Pradigastat; `LCQ908`, `LCQ-908`, `LCQ908-NXA` (free acid); `LCQ908A` (sodium salt, `CHEMBL2364625`) | `CHEMBL2364624`, PubChem `CID 53387035` |
| CAS / UNII / DrugBank | `956136-95-1` / `2U23G6VNUZ` / `DB12866` | PubChem PUG View (`CID 53387035`) |
| Formula / MW | `C25H24F3N3O2` / **`455.48 g/mol`** (Na salt: `477.46 g/mol`) | `CHEMBL2364624` |
| Stereospecific SMILES Match | `O=C(O)C[C@H]1CC[C@H](c2ccc(-c3ccc(Nc4ccc(C(F)(F)F)nc4)cn3)cc2)CC1` (**exact match**) | Task JSON = `CHEMBL2364624` |
| InChIKey | `GXALXAKNHIROPE-QAQDUYKDSA-N` (stereospecific) / `GXALXAKNHIROPE-UHFFFAOYSA-N` (connectivity) | `CHEMBL2364624` / PubChem `CID 53387035` |
| Lipophilicity / Acid-Base | `ALogP = 6.65`, `XLogP = 5.7`, `LogD7.4 = 3.6–3.8`, `pKa = 4.1` (carboxylic acid) | `CHEMBL2364624`, `CHEMBL3301361`, `CHEMBL4304790` |
| TPSA / HBD / HBA / RTB / Ro5 | `75.11 Å²` / `2` / `4` (`8` PubChem incl. F) / `6` / `1` Ro5 violation (`LogP > 5`) | `CHEMBL2364624` / `CID 53387035` |
| Solubility / Permeability | `1.1 µM` (pH 7.4, `CHEMBL3301361`), `<5 µM` (pH 6.8); PAMPA `logPe = -5.0`; Caco-2 `Papp A→B = 8.1×10⁻⁶ cm/s`, `B→A = 2.3×10⁻⁶ cm/s`, efflux ratio `0.28` | `CHEMBL4304790` (`PMID:31413796`) |
| Canonical `DGAT1` Potency | Human DGAT1 `IC50 = 55 nM` (Sf9, `pChEMBL 7.26`), `66 nM` (HEK293), `78.24 ± 8.16 nM` (enzymatic); mouse C2C12 `EC50 = 71 nM` | `CHEMBL4304790`, `CHEMBL5143597`, `PMID:33347980` |
| Direct `NLRP3` Activity | **0 bioactivities** in ChEMBL vs. `CHEMBL4630757` (Nlrp3/Pycard), `CHEMBL5482982` (NLRP3-NEK7), and `CHEMBL6195757` (NLRP3) | ChEMBL API |

**Key Translational Distinction:** No peer-reviewed or ChEMBL evidence supports *direct* NLRP3 binding by LCQ908 (consistent with MD verdict `UNSTABLE_EJECTED`). However, independent literature shows that selective *DGAT1* inhibition (e.g., `PF-04620110`) or genetic deletion suppresses fatty-acid- and infection-induced **macrophage NLRP3 inflammasome activation and pyroptosis indirectly** via lipid droplet (LD) depletion, reduced lysosomal dysfunction/mtROS, and attenuated K⁺ efflux (`PMID:31694081`, *Diabetes Metab J* 2019; `PMID:42988825`, *Cell Death Discov* 2026), while aged `NLRP3`-KO mice show reduced hepatic `DGAT1` expression and fibrosis (`PMID:32977490`, *Cells* 2020). Thus any NLRP3 phenotype observed with LCQ908 in vitro (e.g., `1 µM` protection in β-cells, `PMID:32737468`) is attributable to on-target DGAT1/lipid remodeling rather than direct NLRP3 blockade.

---

## 2. Human Dosing, Oral Bioavailability, ADME & Master PK Table

Because LCQ908 has no FDA/EMA prescribing label, PK parameters are extracted from Novartis peer-reviewed clinical pharmacology studies (`PMID:25854859`, `25963481`, `25889044`, `27855567`, `25627776`, `25633714`, `26189431`, `25740267`, `24619917`, `27274009`) and posted **Phase 3 ClinicalTrials.gov results (`NCT01514461`)**.

| PK Parameter | Verified Human Value (Preclinical Benchmark) | Dose / Condition / Notes | Source |
| :--- | :--- | :--- | :--- |
| Clinical Oral Dosing | **10, 20, or 40 mg PO QD** (up to `40 mg/day` max chronic clinical dose); FIH SAD `1–300 mg`, MAD `1–25 mg QD × 14 d`; loading `80–100 mg QD × 3 d → 20–40 mg QD` in DDI/CAD studies | Often dosed 1 h pre-breakfast; `5–20 mg QD` in NAFLD | `NCT01514461`, `NCT01474434`, `NCT01811472`, `PMID:25854859`, `PMID:27471837` |
| Oral Bioavailability (`%F`) | **Complete / ~100% inferred** in radiolabeled human AME (comparing oral vs. IV exposure); rat `F = 83%` (5 mg/kg PO) | Fecal parent recovery reflects biliary excretion / glucuronide hydrolysis, not poor absorption | `PMID:27855567` (*Xenobiotica* 2017); `CHEMBL4304790` |
| Food Effect | Low-fat (40 mg): `Cmax +8%`, `AUClast +18%`; High-fat (40 mg): `Cmax +20%`, `AUClast +18%`; High-fat (20 mg): `Cmax +38%`, `AUClast +41%`; PopPK (13 studies): `Cmax +30%`, `AUC +30%` | `<40%` increase — **not clinically significant** | `PMID:25963481` (*Biopharm Drug Dispos* 2015) |
| `Tmax` (median) | **~10 h** (single dose, healthy); **6 h** (20 mg) & **8 h** (40 mg) (range `0–24 h`, Ph3 Wk 12); **1–10 h** (FCS Day 21) | Slow oral absorption | `PMID:25854859`, `NCT01514461`, `PMID:25889044` |
| Accumulation / Steady State | **10- to 17-fold** systemic accumulation on 14 d MAD; steady state by ~Day 14 | Driven by ultra-long terminal `t1/2` | `PMID:25854859`, `PMID:25889044` |
| Terminal Half-Life (`t1/2`) | **`~150 h`** (cited human PO) / **`125.0 h`** (single PO dose, human); rat IV `t1/2 = 5.1 h` | Extremely slow biliary/fecal elimination | `PMID:25889044` (`PMC4337059`), `CHEMBL4304790` |
| **Ph3 `Cmax,total` (`NCT01514461`)** | 20 mg QD: **`603 ± 244 ng/mL` (`1,324 ± 536 nM`)**<br>40 mg QD: **`745 ± 408 ng/mL` (`1,636 ± 896 nM`)** | Week 12 SS, FCS, low-fat diet (`n=12` / `n=9`); `Cmin = 312 / 426 ng/mL`; `Cavg = 459 / 597 ng/mL` | `NCT01514461` (CT.gov posted results) |
| **Ph1/2 `Cmax,total` (`NCT01146522`)** | 10 mg QD: **`296 ± 111 ng/mL` (`650 ± 244 nM`)**<br>20 mg QD: **`950 ± 572 ng/mL` (`2,086 ± 1,256 nM`)**<br>40 mg QD: **`2,170 ± 1,300 ng/mL` (`4,764 ± 2,854 nM`)** | Day 21 SS, FCS, 1 h pre-breakfast (`n=4` / `6` / `6`); approx. dose-proportional | `PMID:25889044` (`PMC4337059`) |
| `AUC(0–24h)` (SS) | Ph3 (`NCT01514461`): `11,000 ± 4,100` (20 mg), `14,300 ± 7,390 ng·h/mL` (40 mg)<br>Ph1/2 (`PMID:25889044`): `6,190 ± 2,660` (10 mg), `18,000 ± 10,600` (20 mg), `39,900 ± 24,100 ng·h/mL` (40 mg) | `24.2–31.4 µM·h` (Ph3); `13.6–87.6 µM·h` (Ph1/2) | `NCT01514461`, `PMID:25889044` |
| Plasma Protein Binding / `fu` | **Human PPB `>99%` (`fu < 0.01`)** across all renal/healthy groups; **rat PPB `99.7%` (`fu = 0.003`)** | Exact human decimal above 99% is not disclosed in retrieved public abstracts; sensitivity modeled below | `PMID:25627776` (*Clin Pharmacokinet* 2015); `CHEMBL4304790` |
| Clearance / Volume (`CL`, `Vd`) | HLM & human hepatocyte `CLint < 3.0 µL/min/(mg or 10⁶ cells)`; rat IV `CL = 1.0 mL/min/kg`, **`Vd = 0.1 L/kg`** | Low `Vd` implies strong restriction to plasma/vascular space | `CHEMBL3301361`, `CHEMBL4304790` |
| Metabolism (CYP / UGT) | **Minimal oxidative/CYP metabolism.** Slow conjugation to acyl glucuronide `M18.4` via **`UGT1A1`, `UGT1A3`, and `UGT2B7`** (low circulating `M18.4`) | Probenecid: no change (`90% CI 0.80–1.25`). Atazanavir (UGT1A1/1A3 inhibitor): `Cmax,ss −31%`, `AUCτ,ss −26%` (not clinically relevant) | `PMID:27855567`, `PMID:26189431` |
| Excretion & Special Populations | Slow **fecal/biliary** elimination (parent recovered in feces); **negligible renal excretion**. Severe renal impairment (40 mg SD): `Cmax +40%`, `AUCinf +18%` (mild/mod unchanged). Severe hepatic impairment (20 mg SD): `Cmax 2.74×`, `AUCinf 1.99×`, `CL/F 0.50×` (mild `AUCinf 1.49×`, mod `1.06×`) | No relationship with albumin or bilirubin (`R² < 0.3`) | `PMID:27855567`, `PMID:25627776`, `PMID:25633714` |
| Transporter / Clinical DDIs | In vitro inhibition: **BCRP `IC50 = 0.71–5 µM`**, **OATP1B1 `1.48–1.66 µM`**, **OATP1B3 `3.34 µM`**, **OAT3 `0.973 µM`**. Clinical **rosuvastatin AUC ratio `0.96`** (`Cmax,ss −14%`; static `1B1 R = 1.03`, `1B3 R = 1.01`, `BCRP G = 495` at `Igut = 351 µM`). No clinical DDI with digoxin, warfarin, or EE/LVG oral contraceptive | High gut luminal concentration vs. negligible systemic unbound fraction explains clean rosuvastatin DDI | `PMID:25740267`, `PMID:34164937` (`PMC8452302`), `PMID:24619917`, `PMID:25740268` |
| BBB / CNS Penetration | **Not measured in humans (no CSF/brain PK published).** Predicted **very poor CNS entry** | Carboxylic acid (`pKa 4.1`, >99.9% anionic at pH 7.4), `ALogP 6.65`, `TPSA 75.1 Å²`, `PPB >99%`, rat `Vd 0.1 L/kg` | `CHEMBL2364624`, `CHEMBL4304790`, `PMID:25627776` |

*Discrepancy note:* Steady-state `Cmax,total` and `AUC` at 20–40 mg QD were 1.6–2.9× higher in the 21-day `NCT01146522` FCS pilot (`n=6`, 1 h pre-breakfast) than in the 12-week `NCT01514461` Ph3 FCS study (`n=9–12`, strict low-fat diet; outcome text also references "blood" for `Cmax` and "plasma" for `AUC`). Both datasets are modeled below to bracket uncertainty.

---

## 3. Unbound Exposure Arithmetic & NLRP3 Target-Engagement Ratios

Using `MW = 455.48 g/mol`, molar concentration is `C[nM] = (C[ng/mL] / 455.48) × 1,000`, and unbound peak concentration is `Cmax,u = Cmax,total × fu`. Because human PPB is reported as **`>99%` (`fu < 0.01`, `PMID:25627776`)** without an exact second decimal, we report the **hard upper bound (`fu = 0.01`)** alongside the verified **rat plasma benchmark (`fu = 0.003`, `PPB = 99.7%`, `CHEMBL4304790`)** and a `99.9%`-bound sensitivity check (`fu = 0.001`).

| Regimen / Dataset | `Cmax,total` (nM) | `fu` Scenario | **`Cmax,u` (nM / µM)** | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | `Cmax,u / DGAT1 (55 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Ph3 FCS **20 mg QD** (`NCT01514461`) | `1,323.9` (`603 ng/mL`) | `<0.01` (human UB) | **`<13.24 nM` (`<0.0132 µM`)** | `<0.132×` | `<0.0132×` | `<0.00132×` | `<0.241×` |
| Ph3 FCS **20 mg QD** (`NCT01514461`) | `1,323.9` | `0.003` (rat PPB) | **`3.97 nM` (`0.00397 µM`)** | `0.0397×` | `0.00397×` | `0.000397×` | `0.0722×` |
| Ph3 FCS **40 mg QD** (`NCT01514461`) | `1,635.6` (`745 ng/mL`) | `<0.01` (human UB) | **`<16.36 nM` (`<0.0164 µM`)** | **`<0.164×`** | **`<0.0164×`** | **`<0.00164×`** | `<0.297×` |
| Ph3 FCS **40 mg QD** (`NCT01514461`) | `1,635.6` | `0.003` (rat PPB) | **`4.91 nM` (`0.00491 µM`)** | **`0.0491×`** | **`0.00491×`** | **`0.000491×`** | `0.0892×` |
| Ph3 FCS **40 mg QD** (`NCT01514461`) | `1,635.6` | `0.001` (sens.) | **`1.64 nM` (`0.00164 µM`)** | `0.0164×` | `0.00164×` | `0.000164×` | `0.0297×` |
| Ph1/2 FCS **10 mg QD** (`PMID:25889044`) | `649.9` (`296 ng/mL`) | `<0.01` / `0.003` | `<6.50` / `1.95 nM` | `<0.065×` / `0.020×` | `<0.0065×` / `0.0020×` | `<0.00065×` / `0.00020×` | `<0.118×` / `0.035×` |
| Ph1/2 FCS **20 mg QD** (`PMID:25889044`) | `2,085.7` (`950 ng/mL`) | `<0.01` / `0.003` | `<20.86` / `6.26 nM` | `<0.209×` / `0.063×` | `<0.0209×` / `0.0063×` | `<0.00209×` / `0.00063×` | `<0.379×` / `0.114×` |
| Ph1/2 FCS **40 mg QD** (`PMID:25889044`) | `4,764.2` (`2,170 ng/mL`) | `<0.01` / `0.003` | **`<47.64` / `14.29 nM`** | **`<0.476×` / `0.143×`** | **`<0.0476×` / `0.0143×`** | **`<0.00476×` / `0.00143×`** | `<0.866×` / `0.260×` |
| Supratherapeutic 4× (115 mg IV TQT, `PMID:27274009` scaled from Ph3) | `~6,543` (`~2,980 ng/mL`) | `<0.01` / `0.003` | `<65.4` / `19.6 nM` | `<0.654×` / `0.196×` | `<0.0654×` / `0.0196×` | `<0.00654×` / `0.00196×` | `<1.19×` / `0.357×` |

**Interpretation:** Even under the most permissive scenario (`fu = 0.01` upper bound, higher Ph1/2 40 mg QD cohort), `Cmax,u` (`<47.6 nM`) never reaches `1×` even at `IC50 = 100 nM` (`<0.48×`). At Phase 3 `40 mg QD` (`Cmax,u < 16.4 nM`, rat-PPB estimate `4.91 nM`), systemic unbound exposure falls **6–20× short of `100 nM`**, **61–204× short of `1 µM`**, and **611–2,037× short of `10 µM`**. Peak-to-trough fluctuation is very flat (`Cmin/Cmax = 0.52–0.57` in `NCT01514461`; `Cavg,u < 13.1 nM` at 40 mg), confirming sustained *chronic* exposure — meaning the failure mode is **low unbound exposure (`PK_LOW_EXPOSURE`)**, not pulse-only kinetics (`PK_PULSE_ONLY`). Notably, clinical efficacy against intestinal DGAT1 works despite modest systemic `Cmax,u` because enterocyte/luminal exposure (`Igut ≈ 351 µM` at 40 mg in 250 mL) far exceeds plasma free levels — an advantage unavailable to systemic/CNS NLRP3.

---

## 4. ClinicalTrials.gov Portfolio, Aging Relevance & Safety Audit

All 11 registered ClinicalTrials.gov trials evaluate metabolic, GI, hepatic, or viral indications; **0 trials evaluate aging, longevity, frailty, Alzheimer's/Parkinson's, or NLRP3/inflammasome disorders** (PubMed aging/neurodegeneration query for `LCQ908`/`pradigastat`: `0` hits).

| NCT ID | Phase | Status (`n`) | Indication / Sponsor | Key Outcome & Safety / Discontinuation Notes |
| :--- | :--- | :--- | :--- | :--- |
| `NCT01514461` | Ph 3 | Completed (`45`) | FCS / Novartis | Wk 12 fasting TG: Placebo `+45.6%`, 20 mg `+3.7%`, 40 mg `-13.9%`. Diarrhea: `10/15` (PBO), `12/15` (20 mg), `10/14` (40 mg). SAE pancreatitis/acute: `4/15` (PBO), `5/15` (20 mg), `2/14` (40 mg). AE drops: `2` PBO, `1` (20 mg), `3` (40 mg). Death: `1` (PBO), `0` active. |
| `NCT01589237` | Ph 3 | Terminated (`38`) | FCS extension / Novartis | Part A (52 wk) completed by `31/38`; Part B terminated by sponsor (`interim benefit insufficient`). Diarrhea in Part A: `50–92%`. |
| `NCT01146522` | Ph 1/2 | Completed (`8`) | FCS / Novartis (`PMID:25889044`) | Fasting TG `-41%` (20 mg) and `-70%` (40 mg) at Day 21; diarrhea `6/6 (100%)`, abdominal pain `4/6`, flatulence `4/6`, fecal incontinence `1/6`; no SAEs or dropouts. |
| `NCT01811472` | Ph 2 | Completed (`52`) | NAFLD / Novartis | Wk 24 MRI liver fat vs. PBO: `-1.69%` (`p=0.31`, 5/10 mg), `-2.89%` (`p=0.0457` 1-sided, 10/20 mg). Diarrhea: `7/20` (PBO, 35%) vs. `24/32` (pooled active, 75%); AE drops: `4/21` (10/20 mg), `0/11` (5/10 mg), `1/20` (PBO). |
| `NCT01474434` | Ph 2 | Terminated (`41`) | CAD + HTG / Novartis | Stopped at Part A interim (`80 mg × 3 d → 20 mg × 2 d`). Diarrhea: **`15/17` (88%) & `21/24` (88%)** vs. `1/17` & `8/24` PBO; nausea `53–54%`; vomiting `25–35%`. |
| `NCT00901979` | Ph 2 | Completed (`693`) | T2DM / Novartis | Largest study (12 wk, `LCQ908A`); no results posted on CT.gov. |
| `NCT01594983` | Ph 2 | Completed (`58`) | Non-FCS severe HTG / Novartis | Alone and with fenofibrate/Lovaza; no results posted. |
| `NCT01387958` | Ph 2 | Terminated (`32`) | Hepatitis C / Novartis (`PMID:27788579`) | Terminated for **futility** after 14 d; mostly GI AEs, no hepatic AEs. |
| `NCT01594957` | Ph 1 | Completed (`53`) | Hepatic impairment / Novartis | Published `PMID:25633714` (2× `AUCinf` in severe impairment). |
| `NCT01558323` | Ph 1 | Completed (`58`) | Renal impairment / Novartis | Published `PMID:25627776` (`Cmax +40%`, `AUCinf +18%` in severe). |
| `NCT04620161` | Ph 2 | Completed (`181`) | Functional constipation / Anji Pharma | Repurposed (20 & 40 mg QD) to **exploit on-target diarrhea**; no results posted. |

**Safety Assessment (Why `PK_LOW_EXPOSURE`, Not `PK_SAFETY_BLOCK`):** LCQ908 carries **no black-box warning** (`black_box = 0`), is **negative for QTcF prolongation** at supratherapeutic 115 mg IV (`~4×` therapeutic `Cmax`, `PMID:27274009`), **negative for clinical photosensitivity** up to `40 mg QD` (`PMID:27471837`), lacks HEK293 cytotoxicity/hemolysis up to `20 µM` (`CHEMBL4513161`), and shows clean hepatic/cardiac/DDI safety in short-term trials. However, **mechanism-based GI intolerance** — diarrhea in `50–100%` of treated patients (`88%` with `80 mg` loading), nausea (`33–54%`), abdominal pain, and vomiting (`25–35%`) — represents a **hard practical ceiling at `≤40 mg QD`**, blocking any dose-escalation rescue to push systemic `Cmax,u` into the `100 nM–1 µM` range required for direct NLRP3 inhibition.

---

## 5. Final Verdict: **`PK_LOW_EXPOSURE`**

1. **Systemic Unbound Shortfall:** At the maximum tolerated chronic clinical dose (`40 mg QD`), steady-state unbound peak concentration is **`Cmax,u < 16.4 nM`** (Ph3 `NCT01514461`; `4.91 nM` at rat `fu = 0.003`) and **`< 47.6 nM`** (Ph1/2 `PMID:25889044`; `14.3 nM` at rat `fu = 0.003`) — **6–20× below `100 nM`**, **61–204× below `1 µM`**, and **611–2,037× below `10 µM`** NLRP3 `IC50` benchmarks.
2. **Negligible CNS Exposure:** Carboxylic acid ionization (`pKa 4.1`), high PPB (`>99%`), low rat `Vd` (`0.1 L/kg`), and absent CSF data contraindicate CNS NLRP3 indications.
3. **Dose-Escalation Ceiling:** Although systemic safety lacks severe off-target liabilities (TQT/photosensitivity/DDI negative), on-target DGAT1 diarrhea (`50–100%` incidence) precludes escalating oral dosing above `40 mg QD`.
4. **Recommendation:** **Deprioritize LCQ908 as a direct NLRP3 candidate** (`UNSTABLE_EJECTED` in MD + 0 ChEMBL NLRP3 acts + `PK_LOW_EXPOSURE`). Only pursue follow-up if intentionally testing *indirect* peripheral macrophage/hepatic DGAT1-LD-inflammasome crosstalk (`PMID:31694081`, `PMID:42988825`) rather than direct NLRP3 inhibition, where non-diarrheagenic or gut/myeloid-restricted next-gen chemotypes would be preferable.