<!-- task_key=pk_cmax_audit:ephx2_CHEMBL2027925 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK Audit (`pk_cmax_audit`) — Capeserod (`CHEMBL2027925`) vs. EPHX2 (sEH)

**Candidate:** Capeserod (`SL65.0155`, `SL-65.0155`, `SL650155`) | **Target:** Soluble epoxide hydrolase (`EPHX2`/sEH, UniProt `P34913`, `CHEMBL2409`, 555 aa)
**Docking:** `-11.252 kcal/mol` (`STABLE_BINDER`) | **Primary Pharmacology:** 5-HT4R (`HTR4`, UniProt `Q13639`, `CHEMBL1875`) partial agonist (`Ki = 0.6 nM`, `Emax = 40–50%`, `PMID:12130738`)
**Verdict:** **`PK_LOW_EXPOSURE`** *(no public human PK + potent 5-HT4R pharmacology traps feasible `Cmax,u` far below 100 nM–10 µM EPHX2 thresholds)*

---

## 1. Executive Summary & Critical Findings

1. **Zero Public Human PK / Regulatory Labels:** Capeserod (Sanofi-Synthélabo / Sanofi, `INN 8688`) is **not FDA/EMA-approved** (`0` DailyMed SPLs; `0` openFDA label/NDC/Drugs@FDA records). **No human oral dose, `%F`, food effect, CYP/UGT pathway, `fu`, `Cmax`, `AUC`, `t1/2`, `Vss`, `CL`, or human CSF/PET data** appear in PubMed, EuropePMC, or trial registries.
2. **Zero Registry Trials & Alias Resolution:** Queries for free base (`CHEMBL2027925`, CID `9805719`, CAS `769901-96-4`, UNII `8163770L8P`) and HCl salt (`CHEMBL2022742`, CID `9805718`, CAS `191023-43-5`, UNII `5M8TM6AN9Q`) returned **`0` ClinicalTrials.gov (`NCT`)**, **`0` EUCTR**, and **`0` CTIS EU** records. ChEMBL/OpenTargets list `PHASE_2`, and Bockaert et al. (`PMID:14965243`, 2004) state SL65.0155 entered Phase II for memory deficits/dementia, while OpenTargets' sole indication (**Parkinson disease**, `MONDO_0005180`) cites only TTD (`D09ZQX`) with no NCT/EudraCT ID or readout. Disambiguation: Sanofi's registered Phase 2 AD trials (`NCT00285025`, `NCT00285077`) tested **SR57667B (paliroden, `CHEMBL2107767`, CID `11567682`)**, **not** capeserod.
3. **Zero EPHX2 Evidence & 5-HT4R Selectivity Inversion:** `CHEMBL2409` (`EPHX2`) holds 5,243 curated records with **0** capeserod/SL65.0155 entries; EuropePMC has **0** co-mentions. Because human **5-HT4R `Ki = 0.6 nM`** (`PMID:12130738`), reaching `Cmax,u = 100 nM–10 µM` requires **`167×–16,667×` its 5-HT4R `Ki`**, saturating central/peripheral 5-HT4Rs and eroding reported `>100×` selectivity.

---

## 2. Chemical Identity & Physicochemical/CNS Profile

| Property / ID | Capeserod Free Base | Capeserod HCl Salt (Preclinical) | Source |
| :--- | :--- | :--- | :--- |
| **ChEMBL / PubChem** | `CHEMBL2027925` / CID `9805719` | `CHEMBL2022742` / CID `9805718` | ChEMBL, PubChem |
| **CAS / FDA UNII** | `769901-96-4` / `8163770L8P` | `191023-43-5` / `5M8TM6AN9Q` | PubChem, GSRS |
| **Cross-Refs** | `DB20267`, `TTD D09ZQX`, `IUPHAR 29`, `NCIt C77256`, `UMLS C2698978`, `DTXSID60998277`, `Q27075681` | `DTXSID10430955`, `Q75892` | GSRS, OT, Wikidata |
| **InChIKey** | `MDBNTXARNGRHEV-UHFFFAOYSA-N` | `LNNFXZHLRNQJIT-UHFFFAOYSA-N` | PubChem |
| **Formula / MW** | `C23H25ClN4O4` / `456.93 g/mol` (mono. `456.1564`) | `C23H26Cl2N4O4` / `493.4 g/mol` (×`1.0798`) | ChEMBL, PubChem |
| **LogP / TPSA** | `ALogP 3.39`, `XLogP3 3.8`; `TPSA 95.75` (ChEMBL) / `89.6 Å²` (PubChem) | Neutral parent after dissociation | ChEMBL, PubChem |
| **HBD / HBA / RotB / QED** | `HBD 1`, `HBA 7–8`, `RotB 5`, `3` arom. rings, `QED 0.59`, `0` Ro5 viol. | `HBD 2`, `HBA 7`, `RotB 5` | ChEMBL, PubChem |

**Conversion (free base, `MW = 456.93`):** `1 ng/mL = (1×10⁻⁶ / 456.93) × 10⁹ = 2.1885 nM` (`10 ng/mL = 21.89 nM`; `100 ng/mL = 218.85 nM`).

**Structural ADME/Tox Alerts:** `TPSA 89.6–95.75 Å²` sits at the passive BBB ceiling; the basic N-phenethylpiperidine (`XLogP 3.8`) increases tissue `Vd`, PPB uncertainty, and potential **hERG risk** (no public hERG `IC50`); the electron-rich **8-amino-7-chloro-1,4-benzodioxane (aniline)** flags CYP N-oxidation/reactive-metabolite liability; the **1,3,4-oxadiazol-2(3H)-one** carries potential hydrolytic/oxidative risk. (`PMID:22503248`/`22503453` used SL65.0155 purely as a `0.3 mg/kg i.p.` NOR comparator for distinct α7-nAChR oxadiazol-2-amines.)

---

## 3. Pharmacokinetic Parameter Table

| PK Parameter | Capeserod (Human) | Capeserod Preclinical (Rodent) | Prucalopride Comparator (FDA §12.3)* |
| :--- | :--- | :--- | :--- |
| **Status** | **Not approved** (Ph2, dormant) | Discontinued ~2004–2006 (`PMID:14965243`) | Approved (CIC, `2 mg p.o. QD`) |
| **Oral Dose** | **ND** (no public regimen) | `0.001–0.1 mg/kg p.o./i.p.` (`PMID:12130738`); `0.01 mg/kg i.p.` (`18485752`); `0.1–1 mg/kg i.p./s.c.` (`17011531`, `18765258`, `19596038`) | `2 mg QD` |
| **`%F` (Oral Bioavail.)** | **ND** | Oral activity at `0.001–0.1 mg/kg` proves absorption; `%F` **NR** | `>90%` (`Tmax 2–3 h`) |
| **Food Effect** | **ND** | NR | None (high-fat meal) |
| **Metabolism** | **ND** | NR (CYP aniline/piperidine alerts) | CYP3A4 substrate in vitro; 92–94% unchanged in plasma |
| **`t1/2` / `CL` / `Vss`** | **ND** | NR | `t1/2 ≈ 24 h`; `CL = 317 mL/min`; `Vss = 567 L`; 60–65% renal |
| **PPB / `fu`** | **ND** | NR | `30%` bound (`fu = 0.70`) |
| **`Cmax,total`** | **ND** | NR | `7 ng/mL` (`19.03 nM`, `MW 367.9`, ss) |
| **`Cmax,u` (`× fu`)** | **ND (uncomputable)** | NR | `19.03 × 0.70 = 13.32 nM` |
| **`AUC0–24h`** | **ND** | NR | `109 ng·h/mL` |
| **BBB Penetration** | **ND** (no CSF/PET RO) | **Yes (qualitative):** crosses BBB (`PMID:14965243`); hippocampal spine growth (`18075492`), BDNF/p-CREB/VEGF (`19596038`), aged-rat memory (`21745655`). `Kp,uu` **NR**. | Limited peripheral GI profile |

*\*Class benchmark only (**not** capeserod PK): FDA `openFDA` label for prucalopride (`2 mg QD` steady state).*

---

## 4. Bioactivity Audit & Free-Concentration Target-Engagement Math

- **ChEMBL:** `CHEMBL2027925` has `0` numeric rows; HCl salt `CHEMBL2022742` has `2` qualitative rat NOR rows (`0.3 mg/kg i.p.`, `PMID:22503248`, `22503453`).
- **PubChem (`CID 9805719`):** `14` qualitative IUPHAR-DB/GtoPdb BioAssays (`AID 624236`, `1346953` 5-HT4; `624210`/`1345615` 5-HT1A; `1346264` 5-HT1B; `1346528` 5-HT1D; `624235`/`1259419` 5-HT2A; `624219`/`1346867` 5-HT2B; `624216`/`1346893` 5-HT2C; `1345170` 5-HT6; `1345291` 5-HT7), all citing `PMID:12130738` with blank numeric values.
- **Primary Potency (`PMID:12130738`):** Human 5-HT4R **`Ki = 0.6 nM`**, `>100×` selectivity, cAMP `Emax = 40–50%` (5-HT4b/e), rat esophagus antagonism `pKb = 8.81`.
- **`EPHX2` (`CHEMBL2409`):** `0` measured values (clinical sEH comparators: `GSK2256294` [`CHEMBL3818875`, Ph2], `AR9281` [`CHEMBL436774`, Ph2]).

### 4.1 Inverse Threshold Analysis (Required Exposure for `Cmax,u / IC50 = 1.0`, `MW = 456.93`)

| Assumed EPHX2 `IC50` | Req. `Cmax,u` (nM / ng/mL) | Fold vs 5-HT4R `Ki` (`0.6 nM`) | Req. `Cmax,tot` (`fu=0.10`) | Req. `Cmax,tot` (`fu=0.05`) | Req. `Cmax,tot` (`fu=0.02`) | Req. `Cmax,tot` (`fu=0.01`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`100 nM`** | `100 nM` (`45.7 ng/mL`) | **`167×`** | `1,000 nM` (`457 ng/mL`) | `2,000 nM` (`914 ng/mL`) | `5,000 nM` (`2.28 µg/mL`) | `10,000 nM` (`4.57 µg/mL`) |
| **`1 µM`** | `1,000 nM` (`456.9 ng/mL`) | **`1,667×`** | `10,000 nM` (`4.57 µg/mL`) | `20,000 nM` (`9.14 µg/mL`) | `50,000 nM` (`22.85 µg/mL`) | `100,000 nM` (`45.69 µg/mL`) |
| **`10 µM`** | `10,000 nM` (`4,569.3 ng/mL`) | **`16,667×`** | `100,000 nM` (`45.69 µg/mL`) | `200,000 nM` (`91.39 µg/mL`) | `500,000 nM` (`228.47 µg/mL`) | `1,000,000 nM` (`456.93 µg/mL`) |

### 4.2 Illustrative 5-HT4R-Anchored Sensitivity (`Cmax,u = Cmax,total × fu`; **NOT** Observed Human PK)

| Hyp. `Cmax,total` | `fu` | `Cmax,u` (Arithmetic) | vs 5-HT4R `Ki` (`0.6 nM`) | `/100 nM` | `/1 µM` | `/10 µM` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1 ng/mL` (`2.19 nM`) | `0.05` | `2.19 × 0.05 = 0.11 nM` | `0.18×` | `0.0011` | `0.00011` | `0.000011` |
| `10 ng/mL` (`21.89 nM`) | `0.05` | `21.89 × 0.05 = 1.09 nM` | `1.82×` | `0.0109` | `0.00109` | `0.000109` |
| `10 ng/mL` (`21.89 nM`) | `0.10` | `21.89 × 0.10 = 2.19 nM` | `3.65×` | `0.0219` | `0.00219` | `0.000219` |
| `50 ng/mL` (`109.43 nM`) | `0.10` | `109.43 × 0.10 = 10.94 nM` | `18.24×` | `0.1094` | `0.01094` | `0.001094` |
| `100 ng/mL` (`218.85 nM`) | `0.10` | `218.85 × 0.10 = 21.89 nM` | `36.48×` | `0.2189` | `0.02189` | `0.002189` |

Benchmark check: FDA-approved prucalopride (`2 mg QD`, `Cmax,u = 13.32 nM`) achieves only `0.13× / 0.013× / 0.0013×` across `100 nM / 1 µM / 10 µM`.

---

## 5. ClinicalTrials.gov Audit & Safety Ceiling

- **Capeserod / SL65.0155:** **`0`** trials in ClinicalTrials.gov, EUCTR, or CTIS EU across all synonyms/salts.
- **Related Aging/CNS Context (NOT capeserod):** Sanofi AD trials `NCT00285025`/`NCT00285077` (SR57667B/paliroden, Ph2), `NCT00602680` (SSR180711C, Ph2), `NCT00103649`/`NCT00104013` (xaliproden, Ph3); 5-HT4R trials `NCT02575482`/`NCT03031574` (usmarapride/SUVN-D4010 Ph1 PK, `PMID:34251799`), `NCT03863366`/`NCT03572790`/`NCT05220228` (prucalopride cognition), `NCT02838797` (RQ-00000010, PD GI), `NCT05916625` (5-HT4R in PD).
- **Safety:** OpenTargets logs `0` drug warnings and `0` FAERS events. Preclinically, SL65.0155 showed no CV/GI/CNS liability up to `>100×` promnesic doses (`PMID:12130738`). However, **escalating `Cmax,u` to `100 nM–10 µM` (`167×–16,667×` above 5-HT4R `Ki`)** risks **human cardiac atrial 5-HT4R inotropic/arrhythmic toxicity** (`PMID:42484858`, 2026), loss of serotonergic selectivity, and uncharacterized hERG/CYP liabilities.

---

## 6. Verdict & Next Steps

**Verdict: `PK_LOW_EXPOSURE`** *(No documented human safety stop/withdrawal exists to warrant `PK_SAFETY_BLOCK`; rather, zero disclosed human PK plus sub-nM 5-HT4R anchoring prevents viable unbound exposure near `100 nM–10 µM` EPHX2 thresholds, with secondary cardiac/off-target safety escalation if overdosed.)*

**Required Go/No-Go Experiments:** (1) Enzymatic human **EPHX2 (`P34913`) `IC50`** (viable only if `<10 nM` with selectivity over 5-HT4R); (2) in vitro `fu,p`, `fu,brain`, hepatocyte `CLint`, P-gp/BCRP efflux, **hERG**, and human atrial 5-HT4R assays; (3) redesign to eliminate the aniline alert and basic piperidine—or prioritize validated clinical sEH scaffolds (`GSK2256294`, `AR9281`).

**Key Verified Citations:** `PMID:12130738` (`10.1124/jpet.102.034249`), `PMID:14965243`, `PMID:15489027`, `PMID:17011531`, `PMID:18075492`, `PMID:18485752`, `PMID:18765258`, `PMID:19596038`, `PMID:21745655`, `PMID:22503248`, `PMID:22503453`, `PMID:34251799`, `PMID:40652712`, `PMID:42484858` (`10.1007/s00210-026-05659-1`); `CHEMBL2027925`, `CHEMBL2022742`, `CHEMBL1875`, `CHEMBL2409`, `CHEMBL2107767`, `CHEMBL3818875`, `CHEMBL436774`; PubChem CID `9805719`/`9805718`; UniProt `P34913`/`Q13639`; openFDA `prucalopride` label (§12.3); OpenTargets v4 / `TTD D09ZQX`.