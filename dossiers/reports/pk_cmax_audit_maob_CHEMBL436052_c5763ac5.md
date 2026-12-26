<!-- task_key=pk_cmax_audit:maob_CHEMBL436052 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-pro) -->

# Tier 10 Clinical PK & Cmax Audit: AXAMOZIDE (`CHEMBL436052` / `HR 723`) vs. MAO-B (`P27338`)

## 1. Executive Summary & Verdict

**Verdict: `PK_LOW_EXPOSURE`** *(with secondary **D2/hERG safety-and-mechanism red flag** blocking dose escalation)*

**Axamozide** (`CHEMBL436052`; code **`HR 723`**, Hoechst AG; `CAS 85076-06-8`; `UNII: MCG9O55T6K`; `PubChem CID 170359`; `INN 5717`, Proposed List 53) is a discontinued benzimidazolone-piperidine neuroleptic containing the **5-chloro-1-(piperidin-4-yl)-1,3-dihydro-2H-benzimidazol-2-one** core of domperidone (`CHEMBL219916`) tethered to a **1,4-benzodioxan-2-ylmethyl** group. Although ChEMBL records `max_phase = 2.0`, primary-source audits of **OpenFDA**, **DailyMed**, **FDA GSRS**, **NCI Thesaurus**, **ClinicalTrials.gov v2**, **EuropePMC**, **OpenAlex**, **ChEMBL**, and **Crossref** establish:

1. **Zero public regulatory labels or human PK data:** No FDA/DailyMed SPL, no marketing approval (`first_approval = null`, `withdrawn_flag = false`, `oral/parenteral/topical = false`; GSRS tracks substance record `EVMPD SUB05621MIG` only), zero ChEMBL metabolism/warning/indication entries, and **zero peer-reviewed human PK papers** for `axamozide`, `axamozidum`, `HR 723`, `HR-723`, or `HOE 723`. Human oral dose, `%F`, food effect, CYP/UGT pathways, `fu`, `Cmax`, `AUC`, and `t1/2` are **not reported (`N/R`)**.
2. **Corrected discovery provenance:** Contrary to secondary web summaries citing Janssen, the primary paper (`CHEMBL1123926`; Henning R et al., *J Med Chem*. 1987;30(5):814–819; `PMID: 2883318`, `DOI: 10.1021/jm00388a012`) and patent **`EP0068261A1`** (priority `DE19813124366`, 1983) identify **`HR 723`** (HCl salt, compound 12) as a **Hoechst AG** neuroleptic candidate.
3. **Free-exposure shortfall & escalation barrier:** Mouse anti-apomorphine climbing (`ED50 = 0.09 mg/kg PO`, 95% CI 0.02–0.42; `0.21 mg/kg IP`, 95% CI 0.11–0.41; `PMID: 2883318`) scales via FDA BSA (`Km = 3/37`; `PMID: 17942826`) to **~0.44 mg HED (60 kg)**. Class-anchored neuroleptic exposure (`Cmax,total = 1–15 ng/mL` = `2.50–37.51 nM`, `fu = 0.01–0.05`) gives modeled **`Cmax,u = 0.050–0.750 nM` (`0.00005–0.00075 µM`)**, i.e. **`0.0005–0.0075×`** of a `100 nM` reversible `IC50`. Achieving `Cmax,u = 100 nM` at `fu = 0.02` requires **`Cmax,total = 5,000 nM` (`1,999 ng/mL`)** — >130× above class exposure and barred by **`D2` antagonism (`Ki = 30.0 nM`)** and **benzimidazolone-piperidine `hERG`/QTc class risk**.

---

## 2. Chemical Identity, Provenance & Target Context

| Field | Verified Value | Source |
| :--- | :--- | :--- |
| INN / Dev Code | `AXAMOZIDE` (`INN 5717`, PL53) / **`HR 723`** (HCl salt, cpd 12) | GSRS; `PMID: 2883318` |
| Registry IDs | `CAS 85076-06-8`; `CID 170359`; `DTXSID10868855`; `SUB05621MIG`; `NCIt C73281` | GSRS / NCIt |
| SMILES | `O=c1[nH]c2cc(Cl)ccc2n1C1CCN(CC2COc3ccccc3O2)CC1` | ChEMBL `CHEMBL436052` |
| InChIKey | `WFJWTVCUKPPEOR-UHFFFAOYSA-N` (racemic) | ChEMBL / GSRS |
| Formula / MW | `C21H22ClN3O3` / **`399.88 g/mol`** (`1 ng/mL = 2.5008 nM`) | ChEMBL |
| Properties | `ALogP 3.46`, `PSA 59.49 Å²`, `HBD 1`, `HBA 5`, `RTB 3`, `Arom 3`, `Ro5 viol 0`, `QED 0.73` | ChEMBL |
| Literature / Patent | `EP0068261A1` (1983); `PMID: 2883318` (1987; 50 OpenAlex / 47 Crossref cites) | EuropePMC / OpenAlex |
| Target / Score | `MAO-B` (`CHEMBL2039`, UniProt `P27338`, 520 aa; PDB `9FJT` 1.4 Å, `1S3E` 1.6 Å); `-11.684 kcal/mol` (`STABLE_BINDER`) | UniProt / PDBe / Task |
| Measured MAO-B | **None** (0 ChEMBL assays on `CHEMBL2039` or MAO-A) | ChEMBL API |

**Structural docking rationale:** The 1,4-benzodioxan ring is a known reversible `hMAO-B` binder — e.g., benzodioxane carboxamide `1l` (`IC50 = 8.3 nM`, `SI > 4,819`; `PMID: 38894921`, `DOI: 10.1021/acsmedchemlett.3c00532`) and thienyl chalcone `12` (`IC50 = 0.11 µM`, `SI > 333`; `PMID: 40082573`, `DOI: 10.1038/s41598-025-93076-4`). However, axamozide's protonatable piperidine and 5-chloro-benzimidazolone confer potent **dopamine `D2` antagonism** (`Ki = 30.0 nM`, bovine caudate `[3H]spiroperidol` displacement; `PMID: 2883318`), with **zero** measured MAO-B potency.

---

## 3. PK Parameter Comparison Table (Axamozide vs. Verified Benchmarks)

*All human PK metrics for axamozide are undisclosed (`N/R`). Reference drugs provide structural-class and target context only — not axamozide measurements.*

| Parameter | **Axamozide** (`CHEMBL436052`) | **Benperidol** (`CHEMBL297302`) | **Pimozide** (`CHEMBL1423`) | **Rasagiline** (MAO-B) | **Safinamide** (`CHEMBL396778`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Status / Source | Disc. (`max_phase 2.0`, 0 labels) | Approved EU | FDA (`4e954fc2-...`) | FDA (`2844e80d-...`) | FDA (`c4d65f28-...`) |
| MW / ALogP / PSA / HBD | 399.88 / 3.46 / 59.49 / 1 | 381.45 / 3.77 / 58.10 / 1 | 461.56 / 5.86 / 41.03 / 1 | N/R (propargylamine) | 302.35 / 2.37 / 64.35 / 2 |
| Oral Dose | **`N/R`** *(mouse HED ~0.44 mg)* | 6 mg (`PMID: 7701049`); 4 mg | 1–2 mg/d; max 10 mg/d (4 mg CYP2D6 PM) | 0.5–1 mg PO QD | 50–100 mg PO QD |
| `%F` (Oral) | **`N/R`** *(PO ≤ IP in mouse)* | **40.2%** tab / **48.6%** liq | >50% abs.; high 1st-pass | **~36%** | **95%** |
| Food Effect | **`N/R`** | `N/R` | Unknown | High-fat: `Cmax -60%`, `AUC -20%` | Minimal (`Tmax` delayed) |
| `Tmax` / `Cmax,total` | **`N/R`** / **`N/R`** | 2.7 h / 7.3 ng/mL tab; 1.0 h / 10.2 ng/mL liq | 6–8 h / `N/R` (13× AUC var.) | ~1 h / dose-prop. 1–6 mg | 2–3 h / linear 50–300 mg |
| `fu` (Unbound) | **`N/R`** *(modeled 0.01–0.05)* | `N/R` | `N/R` (FDA label) | 0.06–0.12 (PPB 88–94%) | 0.11–0.12 (PPB 88–89%) |
| `Vd` / `t1/2` / `CL` | **`N/R`** | 4.21–5.19 L/kg / 4.7–5.8 h / 0.50 L/h/kg | `N/R` / **~55 h** / `N/R` | 87 L / **3 h** (irrev. PD) | 165 L / **20–26 h** / 4.6 L/h |
| Metabolism | **`N/R`** *(class: CYP3A4/2D6)* | 0.1% unchanged urine (`PMID: 3366499`) | **CYP3A4** (maj.), 1A2/2D6 | **CYP1A2** + glucuronidation | Cytosolic amidase/MAO-A |
| `hERG` / QT | **`N/R`** *(class risk high)* | Neuroleptic class | **`IC50 18 nM`** (`PMID: 10762666`); QT CI | No QT block | Thorough QT tested |

*Core-matched analogue:* **Domperidone** (`CHEMBL219916`; MW 425.92, ALogP 3.35, `PSA 78.82 Å²`, `HBD 2`) shares axamozide's exact 5-chloro-1-(piperidin-4-yl)-benzimidazol-2-one core but is peripherally restricted. Axamozide drops `PSA` by `19.33 Å²` and `HBD` to `1`, restoring CNS entry. **Droperidol** (`CHEMBL1108`) blocks `hERG` at `IC50 = 32.2 nM` (`IK,250 IC50 = 28 nM`; `PMID: 10636190`).

---

## 4. BBB Penetration, CNS MPO & Preclinical PK

Pfizer **CNS MPO** (`PMID: 22778837`, `DOI: 10.1021/cn100008c`) across β-oxygen-lowered piperidine `pKa` values (`7.2–8.4`):

- `pKa 7.2` (`est. LogD7.4 3.25`): **`4.61 / 6.0`** | `pKa 7.6` (`3.05`): **`4.71 / 6.0`**
- `pKa 8.0` (`est. LogD7.4 2.76`): **`4.85 / 6.0`** | `pKa 8.4` (`2.42`): **`4.83 / 6.0`**

High `CNS MPO` (`4.61–4.85`) aligns with **mouse anti-apomorphine climbing** (`PO ED50 = 0.09 mg/kg`, `IP = 0.21 mg/kg`; `IP/PO = 2.33×`, overlapping 95% CIs across two separate experiments in `CHEMBL1123926`). Apparent oral potency indicates rodent GI uptake and BBB permeation (or active metabolite), but rat catalepsy (`ED50 > 40 mg/kg`, therapeutic ratio `>444`) does not establish human `Kp,uu`, P-gp efflux, or cardiac safety.

---

## 5. Unbound `Cmax,u` Math & MAO-B Target-Engagement Ratios

Because human `Cmax,total` and `fu` are **`N/R`**, the table models **`Cmax,u = Cmax,total × fu`** (`1 ng/mL = 1000 / 399.88 = 2.5008 nM`) using class-anchored neuroleptic exposures (benperidol `7.3–10.2 ng/mL` at `6 mg PO`, `PMID: 7701049`; pimozide `1–10 mg/d`):

| Modeled Scenario *(NOT measured human PK)* | `Cmax,total` (ng/mL / nM) | `fu` | `Cmax,u = Cmax,total × fu` | `÷ 100 nM` | `÷ 1 µM` | `÷ 10 µM` | `D2` Occ.* |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| Low (~1 mg PO) | 1.0 / 2.50 nM | 0.02 | `2.50 × 0.02 =` **0.050 nM** (`0.00005 µM`) | `0.00050×` | `0.000050×` | `0.000005×` | 0.17% |
| Mid (~4 mg PO, low `fu`) | 5.0 / 12.50 nM | 0.01 | `12.50 × 0.01 =` **0.125 nM** (`0.00013 µM`) | `0.00125×` | `0.000125×` | `0.000013×` | 0.42% |
| Mid (~4 mg PO, base) | 5.0 / 12.50 nM | 0.02 | `12.50 × 0.02 =` **0.250 nM** (`0.00025 µM`) | `0.00250×` | `0.000250×` | `0.000025×` | 0.83% |
| Mid (high `fu` sensit.) | 5.0 / 12.50 nM | 0.10 | `12.50 × 0.10 =` **1.250 nM** (`0.00125 µM`) | `0.01250×` | `0.001250×` | `0.000125×` | 4.00% |
| High (~10 mg PO) | 15.0 / 37.51 nM | 0.02 | `37.51 × 0.02 =` **0.750 nM** (`0.00075 µM`) | `0.00750×` | `0.000750×` | `0.000075×` | 2.44% |
| Optimistic bound | 50.0 / 125.04 nM | 0.05 | `125.04 × 0.05 =` **6.252 nM** (`0.00625 µM`) | `0.06252×` | `0.006252×` | `0.000625×` | 17.25% |

*\*`Cmax,u/(Cmax,u+Ki)` with `D2 Ki = 30 nM`, assuming `Kp,uu = 1`. Required `Cmax,total` for `Cmax,u = IC50`: at `fu = 0.02`, **`1,999 ng/mL` (`5,000 nM`)** for `100 nM`, **`19,994 ng/mL`** for `1 µM`, and **`199,940 ng/mL`** for `10 µM` (at `fu = 0.05`: `800 / 7,998 / 79,976 ng/mL`).*

Unlike irreversible **rasagiline**, axamozide has no covalent warhead; even at `50 ng/mL` (`fu = 0.05`), free exposure hits only **6.3%** of a `100 nM` reversible `IC50` (**0.63%** of `1 µM`).

---

## 6. ClinicalTrials.gov Audit & Aging Benchmarks

- **Axamozide / `HR 723` / `HOE 723` / `85076-06-8`:** **0 registered trials** (no aging, longevity, AD, PD, or inflammation studies).
- **MAO-B Aging/Neurodegeneration Comparators (CT.gov API v2):**
  - **`NCT00104273`** (Phase 2, COMPLETED, `N=376`): Rasagiline 1–2 mg + donepezil in mild-to-moderate Alzheimer's disease.
  - **`NCT02359552`** (Phase 2, COMPLETED, `N=50`): Rasagiline vs. placebo in Alzheimer's disease.
  - **`NCT01701089`** (Phase 1, COMPLETED, `N=17`): RO4602522 reversible MAO-B inhibitor + `[11C]-L-deprenyl-D2` PET in healthy/AD subjects.
  - **`NCT01968460`** (Phase 2/3, COMPLETED, `N=149`): P2B001 (pramipexole/rasagiline 0.75 mg) in early Parkinson's disease.

---

## 7. Safety Flags & De-Risking Recommendation

1. **Mechanistic conflict:** `D2` antagonism (`Ki = 30.0 nM`) directly opposes MAO-B inhibition's pro-dopaminergic benefit in aging/PD and adds EPS, tardive dyskinesia, sedation, and hyperprolactinemia risk.
2. **Class `hERG`/QTc & CYP risk:** Structural peers **pimozide** (`hERG IC50 = 18 nM`, `PMID: 10762666`, FDA QT contraindication, 13× AUC variability, CYP2D6-PM `4 mg/d` cap) and **droperidol** (`IC50 = 32.2 nM`, `PMID: 10636190`) underscore severe arrhythmia/DDI hazard at elevated plasma levels.
3. **Action (`PK_LOW_EXPOSURE` — Deprioritize parent):** Before any repurposing, run (i) `hMAO-B`/`hMAO-A` `IC50` & reversibility (`P27338`); (ii) human `D2`/`5-HT2A`/`α1` selectivity; (iii) `hERG` patch-clamp, PPB (`fu`), and CYP3A4/2D6 phenotyping; or (iv) **scaffold hop** to neutral **1,4-benzodioxan** chemotypes (e.g., `PMID: 38894921`) removing the basic piperidine and 5-chloro-benzimidazolone to shed `D2` and `hERG` liability.