<!-- task_key=pk_cmax_audit:maob_CHEMBL2111040 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Exposure Audit: NEFLUMOZIDE (`CHEMBL2111040`) vs MAO-B (`UniProt: P27338`)

## 1. Executive Summary & Verdict

- **Candidate:** `maob_CHEMBL2111040` — **Neflumozide** (`CHEMBL2111040`, free base; HCl salt `CHEMBL2107167`; research codes `HRP 913` / `HRP-913` / `P-793913` / `P79 3913` / `PD068213`; CAS `86636-93-3` base, `86015-38-5` HCl; UNII `P3WHG5IM2W`; KEGG `D05131`; PubChem `CID:55463` / KEGG-linked `47206856`).
- **SMILES:** `O=c1[nH]c2ccccc2n1C1CCN(CCCc2noc3cc(F)ccc23)CC1` (`C22H23FN4O2`, MW `394.45 g/mol`; HCl salt `430.91 g/mol` ChEMBL / `430.90` KEGG; InChIKey `VEUGOXRZHKYDED-UHFFFAOYSA-N`).
- **Target & Computational Prior:** Human Monoamine Oxidase B (`MAO-B`, `CHEMBL2039`, `UniProt: P27338`, gene `MAOB`); consensus docking `-11.783 kcal/mol`, MD verdict `STABLE_BINDER`.
- **Verdict:** **`PK_SAFETY_BLOCK`** *(compounded by an absolute human PK data gap and sub-therapeutic MAO-B exposure at tolerable neuroleptic doses).*

**Decision Rationale:** Neflumozide is a **discontinued, never-approved Phase 2 antipsychotic** (Hoechst-Roussel Pharmaceuticals, USAN `1986`, `first_approval: null`) with **zero** FDA labels, **zero** ClinicalTrials.gov records, and **zero** published human PK data. However, its verified pharmacology (`D2` rat striatal `IC50 = 6.0 nM`; `alpha1` `IC50 = 26 nM`; `DOI:10.1002/ddr.430030305`) and direct FDA-approved hybrid scaffold analogs (**iloperidone**, **risperidone**, **paliperidone**, **benperidol**, **pimozide**, **droperidol**) establish two decisive translational blockers for MAO-B repurposing in aging/longevity indications:
1. **Unreachable MAO-B exposure at tolerable neuroleptic doses:** Analog-anchored human unbound peak plasma concentrations span `Cmax,u = 0.37–7.90 nM` (`Cmax,u / 100 nM IC50 = 0.0037–0.079`). Neither neflumozide nor any of the 6 structural analogs has **any** reported MAO-B (`CHEMBL2039`) bioactivity in ChEMBL (`0` assays each).
2. **Hard safety block upon dose escalation:** Reaching even `Cmax,u = 100 nM` (`~788.9 ng/mL` total at `fu = 0.05`) forces **94.3% equilibrium D2 occupancy** and **79.4% alpha1-adrenergic occupancy**, alongside severe class-wide **hERG/QTc cardiotoxicity** (`IC50 = 18.0–163 nM` across pimozide, droperidol, risperidone, and iloperidone) and the **FDA Boxed Warning for increased mortality in elderly patients with dementia-related psychosis**.

---

## 2. Multi-Source Regulatory, Registry & Literature Verification

| Database / Source Queried | Identifier / Query | Verified Result |
| :--- | :--- | :--- |
| **ChEMBL API** | `CHEMBL2111040` (base) / `CHEMBL2107167` (HCl) | `max_phase: 2.0` (base) / `-1.0` (HCl); `first_approval: null`; `oral: false`; `parenteral: false`; `withdrawn_flag: false`; `usan_year: 1986`; `0` indications, `0` mechanisms, `0` drug warnings, **`0` bioactivities** on both forms. InChIKey prefix `VEUGOXRZHKYDED` returns only `CHEMBL2111040`. |
| **OpenFDA API** | `label`, `drugsfda`, `ndc` (`neflumozide`) | **HTTP 404** across all three endpoints (no FDA NDA, prescribing label, or NDC listing). |
| **NCATS GSRS API** | `P3WHG5IM2W` | Substance approved by `FDA_SRS` (structural UNII registry only; no marketing approval). |
| **KEGG DRUG API** | `dr:D05131` | `Neflumozide hydrochloride (USAN)`, `CAS: 86015-38-5`, Efficacy: `Antipsychotic`, no dosing/PK fields. |
| **ClinicalTrials.gov API v2** | `neflumozide OR "HRP 913" OR "HRP-913" OR "P-793913" OR "P-7480"` | **`0` trials** (`totalCount: 0`; no aging, longevity, neurodegeneration, inflammation, or psychiatric NCT IDs). |
| **PubMed E-utilities** | Neflumozide, `HRP 913`, `P-793913`, `PD068213`, `P-7480`, CAS | `3` hits (`PMID:23926946`, `PMID:1321101`, `PMID:6113834`) — **all false positives** for neflumozide (`P-7480`/benperidol/timiperone). Query pairing `neflumozide`/`HRP 913` with `MAO`/`monoamine oxidase` returned **`0` hits**. |
| **EuropePMC API** | `"neflumozide"` / `"HRP 913"` / `"P-793913"` | `1` full-text match: `PMID:35056151` (`PMC8781553`, `DOI:10.3390/ph15010094`, *Pharmaceuticals* 2022, in silico molecular topology ALS study; exact snippet unretrieved due to XML timeout). `0` hits for `HRP 913` / `P-793913`. |
| **CrossRef / OpenAlex** | `DOI:10.1002/ddr.430030305` | Seminal preclinical paper: Fielding et al., *Drug Dev. Res.* 1983, 3(3):233–243 (`10` citations). Also cited by `PMID:32105980` (`DOI:10.1016/j.ejmech.2020.112149`, *Eur. J. Med. Chem.* 2020) and `PMID:34436892` (`DOI:10.1021/acs.jmedchem.1c00497`, *J. Med. Chem.* 2021) as scaffold precedent for 6-F-1,2-benzoxazole BPSD ligands. |
| **EMA / DailyMed / DrugBank** | Web search / Wikipedia Drugbox cross-refs | No EMA EPAR, no DailyMed SPL, no DrugBank ID assigned (Wikipedia Drugbox leaves `DrugBank`, `bioavailability`, `protein_bound`, `metabolism`, `t1/2` blank). Note: PubChem PUG-REST returned HTTP 429 during lookup. |

---

## 3. Neflumozide Physicochemical & Preclinical Pharmacology Baseline

**Calculated / ChEMBL Properties (`CHEMBL2111040`):** `MW = 394.45 g/mol` | `ALogP = 3.88` | `PSA = 67.06 Å²` | `HBD = 1` | `HBA = 5` | `RTB = 5` | `Aromatic rings = 4` | `Heavy atoms = 29` | `QED = 0.56` | `Ro5 violations = 0`. Basic tertiary piperidine amine flanked by lipophilic aromatics yields typical CNS-active cationic amphiphilic properties consistent with passive BBB permeation (note: `Kp,uu,brain` and P-gp efflux ratio are **unmeasured** for neflumozide).

**Primary Preclinical Profile — Fielding et al., 1983 (`DOI:10.1002/ddr.430030305`):**
- Rat striatal `[3H]-spiroperidol` (D2) displacement: **`IC50 = 6.0 × 10⁻⁹ M (6.0 nM)`**.
- Rat `WB-4101` (`alpha1`-adrenergic) displacement: **`IC50 = 2.6 × 10⁻⁸ M (26 nM)`**; weak `alpha`-blocking activity *in vivo*.
- Muscarinic (`QNB`) binding: slight activity only.
- *In vivo* CNS oral activity confirmed in primates: **monkey Sidman avoidance `ED50 = 0.2 mg/kg p.o.`** (rat Sidman avoidance `0.17 mg/kg i.p.`; amphetamine stereotypy `0.4 mg/kg i.p.`; amphetamine circling `0.3 mg/kg i.p.`; apomorphine stereotypy `0.8 mg/kg i.p.`; intracranial self-stimulation `0.09 mg/kg i.p.`; apomorphine circling inactive up to `10 mg/kg i.p.`).

**Structural Hybrid Dissection:** Neflumozide combines the **exact** `4-(2-oxo-1-benzimidazolinyl)piperidine` core of **benperidol / droperidol / pimozide** with the **exact** `3-(6-fluoro-1,2-benzoxazol-3-yl)propyl` moiety of **iloperidone** (and fluorobenzisoxazole pharmacophore of **risperidone / paliperidone**).

---

## 4. Clinical PK Parameter Table (Neflumozide vs Verified Hybrid-Scaffold Analogs)

*Compound-specific human PK values for neflumozide are **not reported (NR)** in any public regulatory or literature source; direct verified analog data anchor expected class ADME and exposure bounds.*

| Parameter | **Neflumozide** (`CHEMBL2111040`) | **Iloperidone** (`CHEMBL14376`, Fanapt) | **Risperidone** (`CHEMBL85`) | **Paliperidone** (`CHEMBL1621`) | **Benperidol** (`CHEMBL297302`) | **Pimozide** (`CHEMBL1423`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Scaffold Match** | Hybrid target | Exact `6-F-benzoxazol-propyl` | `6-F-benzisoxazole` (C4) | `9-OH-risperidone` | Exact `benzimidazolone-pip` | Exact `benzimidazolone-pip` |
| **MW / ALogP / PSA** | `394.45 / 3.88 / 67.1 Å²` | `426.49 / 4.83 / 64.8 Å²` | `410.49 / 3.59 / 64.2 Å²` | `426.49 / 3.08 / 84.4 Å²` | `381.45 / 3.77 / 58.1 Å²` | `461.56 / 5.86 / 41.0 Å²` |
| **Typical Oral Dose** | **NR** (monkey `0.2 mg/kg p.o.`) | `6–12 mg BID` (`12–24 mg/d`) | `4–8 mg/d` (`4–16 mg/d`) | `6 mg QD` (`3–12 mg/d` ER) | `4–6 mg` SD PK studies | `0.05–0.2 mg/kg` (max `10 mg/d`) |
| **Oral %F** | **NR** (orally active in monkey) | `96%` rel. (tab vs soln); abs NR | **`70%`** abs (CV `25%`) | **`28%`** abs (ER) | **`40.2%`** tab / **`48.6%`** liq | `>50%` absorbed (1st-pass) |
| **Food Effect** | **NR** | No sig. `Cmax`/`AUC` change (`Tmax +1 h`) | None | High-fat: `Cmax +60%`, `AUC +54%` | **NR** | **NR** |
| **Tmax** | **NR** | `2–4 h` | `~1 h` (parent) | `~24 h` (ER) | `2.7 h` tab / `1.0 h` liq | `6–8 h` (range `4–12 h`) |
| **Vd** | **NR** | `1,340–2,800 L` | `1–2 L/kg` | `487 L` | `4.21–5.19 L/kg` | **NR** |
| **Protein Binding / `fu`** | **NR** *(class sens. `0.02–0.10`)* | `~97%` bound / **`fu ≈ 0.03`** | `90%` bound / **`fu = 0.10`** | `74%` bound / **`fu = 0.26`** | **NR** *(sens. `0.05–0.10`)* | **NR** (high lipophilicity) |
| **Total `Cmax` (PK Ref)** | **NR** | `2.2 ng/mL` (`3 mg`); `5.2 ng/mL` (`5 mg` SD) | `32.44 ± 6.05 ng/mL` (`4 mg` SD) | NR in excerpt | `7.3 ng/mL` tab / `10.2` liq (`6 mg` SD) | NR in label excerpt (`13×` var.) |
| **Unbound `Cmax,u`** | **NR** *(see grid below)* | `0.155 nM` (`3 mg`); **`0.366 nM`** (`5 mg`) | **`7.90 nM`** (`4 mg` parent) | NR in excerpt | `0.96–1.91 nM` (tab, sens.) | NR |
| **AUC / `CL/F`** | **NR** | `16–50 ng·h/mL` (`3–5 mg`); `CL/F 47–102 L/h` | `157.49 ng·h/mL` (`4 mg` `0–48 h`*) | Renal clearance dominant | `CL 0.50 L/(h·kg)` (i.v.) | `13×` inter-subject var. |
| **Elimination `t1/2`** | **NR** | `18 h` EM / `33 h` PM (`13.5–14 h` SD) | `3 h` EM / `20 h` PM (`~20 h` active) | `~23 h` (`40–51 h` RI) | `4.7–5.8 h` (`7.65 h` HV) | **`~55 h`** |
| **Primary Metabolism** | **NR** *(predicted N-dealkylation + benzisoxazole scission)* | `CYP2D6`, `CYP3A4`, carbonyl red. (`P88`/`P95`) | `CYP2D6` (`9-OH`), minor N-dealkylation | Minimal CYP (`59%` unchanged urine; `<10%` scission) | Hepatic 1st-pass (`0.1%` urine unchanged) | **`CYP3A4`** (maj), `1A2`/`2D6` → `1-(4-piperidyl)-2-benzimidazolinone` |
| **BBB Penetration** | Functional primate CNS (`p.o.`) | CNS active (approved) | CNS active (approved) | CNS active (approved) | PET `[18F]FEB` rapid primate brain uptake | CNS active (approved) |
| **MAO-B (`CHEMBL2039`)** | `0` ChEMBL assays | `0` assays | `0` assays | `0` assays | `0` assays | `0` assays |
| **hERG `IC50` / QTc** | **NR** *(high class risk)* | **`161 ± 20 nM`** (`+9 ms QTc`) | **`151–163 nM`** | `1,288–1,300 nM` | No ChEMBL; lower i.v. QTc vs haloperidol | **`18.0 nM`** (fatal arrhythmia) |
| **Elderly Boxed Warning** | Discontinued | **Yes** (dementia mortality) | **Yes** (dementia mortality) | **Yes** (dementia mortality) | Acute dystonia (`2/5` at `4 mg`) | Sudden death (`~1 mg/kg`) |

*Sources: OpenFDA labels (`iloperidone` `33f60b40-3fca-11de-8f56-0002a5d5c51b`, `risperidone` `00c569bf-3bfa-4869-bc0d-e4b36887b7c1`, `paliperidone` `018cf3ca-bee9-23a6-e063-6394a90ad905`, `pimozide` `4e954fc2-fdff-486c-beb6-2b8ace717081`); PubMed `PMID:7560252`, `PMID:17381666` (*note: abstract prints `ng/L/h` typo for `ng·h/mL`), `PMID:7701049`, `PMID:3366499`, `PMID:22465688`, `PMID:34605450`, `PMID:28791627`, `PMID:1300511`; ChEMBL (`CHEMBL85`, `CHEMBL14376`, `CHEMBL1621`, `CHEMBL297302`, `CHEMBL1423`, `CHEMBL1108` droperidol `hERG IC50 = 32.2 nM`, `Black Box Warning` & `Withdrawn` for cardiotoxicity).*

**Expected Biotransformation (Predicted from Verified Analog Pathways):** (1) `CYP3A4`/`CYP2D6` oxidative **N-dealkylation** at the piperidine nitrogen yielding `1-(4-piperidyl)-2-benzimidazolinone` (identical to pimozide's verified FDA-label metabolite); (2) **1,2-benzisoxazole ring scission** (observed as a minor pathway for paliperidone); and (3) aromatic hydroxylation on the benzimidazolone or fluorobenzisoxazole ring. Strong CYP3A4/2D6 DDI susceptibility is expected (cf. rifampin lowering risperidone AUC `-72%` / `Cmax -50%`, `PMID:17381666`; ketoconazole/paroxetine augmenting iloperidone QTc).

---

## 5. Free-Concentration Arithmetic (`Cmax,u = Cmax,total × fu`) & Target-Engagement Ratios

### A. Verified Analog `Cmax,u` Anchors vs Assumed MAO-B `IC50`
- **Risperidone (`4 mg` SD, `MW = 410.49`, `PMID:17381666` & FDA label `fu = 0.10`):**
  - `Cmax,total = (32.44 ng/mL / 410.49 g/mol) × 1000 = 79.03 nM`
  - **`Cmax,u = 79.03 nM × 0.10 = 7.903 nM (0.00790 µM)`**
  - Ratios: `100 nM` → **`0.0790`** | `1 µM` → **`0.00790`** | `10 µM` → **`0.000790`**
  - hERG margin (`163 nM / 7.903 nM`): **`20.6×`** *(below the standard 30× Redfern cardiac safety threshold).*
- **Iloperidone (`5 mg` SD, `MW = 426.49`, `PMID:7560252` & FDA label `fu ≈ 0.03`):**
  - `Cmax,total = (5.2 ng/mL / 426.49 g/mol) × 1000 = 12.19 nM`
  - **`Cmax,u = 12.19 nM × 0.03 = 0.366 nM (0.000366 µM)`** *(3 mg SD: `5.16 nM` total → `0.155 nM` free)*
  - Ratios: `100 nM` → **`0.0037`** | `1 µM` → **`0.00037`** | `10 µM` → **`0.000037`**
  - hERG margin at 5 mg SD (`161 nM / 0.366 nM`): `440.2×` *(note: steady-state `12 mg BID` shows more-than-dose-proportional accumulation and produces `+9 ms QTc` clinically).*
- **Benperidol (`6 mg` SD tablet, `MW = 381.45`, `PMID:7701049`; `fu` NR, sensitivity `0.05–0.10`):**
  - `Cmax,total = (7.3 ng/mL / 381.45 g/mol) × 1000 = 19.14 nM` *(liquid `10.2 ng/mL = 26.74 nM`)*
  - `Cmax,u = 0.957 nM` (`fu=0.05`) to `1.914 nM` (`fu=0.10`) *(liquid: `1.337–2.674 nM`)*.

### B. Neflumozide (`MW = 394.45 g/mol`) Sensitivity Grid & Required Escalation

| Scenario (`Cmax,total`) | `fu` | `Cmax,u` (nM) | `Cmax,u / 100 nM` | `Cmax,u / 1 µM` | `Cmax,u / 10 µM` | Eq. D2 Occ.* (`Kd = 6 nM`) | Eq. α1 Occ.* (`IC50 = 26 nM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `5.0 ng/mL` (`12.68 nM`) | `0.05` | `0.634` | `0.0063` | `0.00063` | `0.000063` | `9.6%` | `2.4%` |
| `10.0 ng/mL` (`25.35 nM`) | `0.05` | `1.268` | `0.0127` | `0.00127` | `0.000127` | `17.4%` | `4.7%` |
| `30.0 ng/mL` (`76.06 nM`) | `0.05` | `3.803` | `0.0380` | `0.00380` | `0.000380` | `38.8%` | `12.8%` |
| `30.0 ng/mL` (`76.06 nM`) | `0.10` | `7.606` | `0.0761` | `0.00761` | `0.000761` | `55.9%` | `22.6%` |
| **Req. for `100 nM` free:** `788.9 ng/mL` (`2,000 nM`) | `0.05` | **`100.0`** | **`1.000`** | `0.100` | `0.010` | **`94.3%`** | **`79.4%`** |
| **Req. for `1 µM` free:** `7,889 ng/mL` (`20,000 nM`) | `0.05` | **`1,000.0`** | `10.00` | **`1.000`** | `0.100` | **`99.4%`** | **`97.5%`** |
| **Req. for `10 µM` free:** `78,890 ng/mL` (`200,000 nM`) | `0.05` | **`10,000.0`** | `100.0` | `10.00` | **`1.000`** | **`99.9%`** | **`99.7%`** |

*\*Equilibrium fractional occupancy approximated as `Cmax,u / (Cmax,u + IC50)` using measured rat striatal D2 `IC50 = 6.0 nM` and `WB-4101` `alpha1` `IC50 = 26 nM` (Fielding 1983, `DOI:10.1002/ddr.430030305`).*

---

## 6. Aging / Longevity Translation & Final Assessment

- **No repurposing path exists for intact neflumozide:** Even for a hypothetically potent `100 nM` MAO-B binder, achieving `Cmax,u / IC50 = 1.0` requires `>100×` higher plasma exposure than typical iloperidone/risperidone neuroleptic peaks (`~789 ng/mL` total at `fu = 0.05`), saturating CNS D2 (`94.3%`, far beyond the ~80% EPS/parkinsonism ceiling) and `alpha1` receptors (`79.4%`, syncope/falls in elderly) while colliding with class-wide hERG blockade (`18–163 nM`) and the **FDA elderly dementia-related psychosis mortality Boxed Warning**.
- **ClinicalTrials.gov aging/longevity/inflammation trials:** **None (`0` NCT records)**.
- **Recommended Action:** **NO-GO (`PK_SAFETY_BLOCK`)** for repurposing neflumozide as an MAO-B aging candidate. If the docking pose (`-11.783 kcal/mol`) reflects a genuinely interesting pharmacophore in MAO-B (`UniProt: P27338`), first run an **experimental human MAO-B biochemical `IC50` screen** plus a **basic-amine / D2 / hERG de-risking scaffold hop** (removing the protonatable piperidine–benzimidazolone D2/hERG pharmacophore). Only proceed if MAO-B potency is `< 10 nM` with `>1,000×` selectivity over D2, `alpha1`, and hERG.