<!-- task_key=pk_cmax_audit:maob_BROAD_01194 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical PK & Exposure Audit: CM-4620 (Zegocractin / Auxora) for MAO-B

**Candidate:** `maob_BROAD_01194` | **Compound:** CM-4620 (CM4620-IE, zegocractin, Auxora)  
**Identifiers:** PubChem CID `122507647` | CAS `1713240-67-5` | ChEMBL `CHEMBL4753998`  
**Target:** Monoamine oxidase B (MAO-B) | **Consensus Docking:** `-11.876 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

---

## 1. Physicochemical Profile & Formulation Context
- **Molecular Weight:** `421.76 g/mol` (`C19H11ClF3N3O3`; PubChem `421.8 g/mol`)
- **Lipophilicity / Polarity:** `XLogP = 4.3` (ChEMBL `alogp = 4.82`), `PSA = 73.34 Å²`, `HBD = 1`, `HBA = 5`, `Rotatable Bonds = 3`, `Ro5 violations = 0` (`CHEMBL4753998`).
- **Regulatory Status:** Unapproved investigational Phase 2 drug (CalciMedica); no FDA/EMA label exists (`Oral: False`, `MaxPhase: 2.0` in ChEMBL).

---

## 2. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Oral Bioavailability (`%F`):** **Not established / N/A clinically.** CM-4620 has **never been evaluated orally in human clinical trials**. All clinical studies use **Auxora (CM4620-IE)**, a sterile intravenous (IV) lipid nanoemulsion (`1.6 mg/mL` API) infused over **4 hours** in acute hospital settings.
- **Clinical IV Dosing Regimens (all short-term 1–4 day courses):**
  - `NCT03709342` (Phase 2 PK/PD): Single 4-hour IV infusion on Day 1.
  - `NCT03401190` (Phase 2 AP+SIRS): `1.0 mg/kg` Day 1 → `1.4 mg/kg` Days 2–4 (low dose), or `2.08 mg/kg` Days 1–2 → `1.6 mg/kg` Days 3–4 (high dose), IV over 4h.
  - `NCT04345614` (Phase 2 COVID-19 pneumonia): `2.0 mg/kg` Day 1 → `1.6 mg/kg` Days 2–3, IV over 4h.
  - `NCT04681066` (CARPO Phase 2b, `PMID: 41938843` / `PMCID: PMC13043320`): `0.5`, `1.0`, or `2.0 mg/kg` IV over 4h once daily for 3 days.

---

## 3. Human Plasma PK (`Cmax`, `fu`, Half-Life) & BBB Penetration
Posted quantitative clinical PK results from `NCT03709342` (N=7 acute pancreatitis patients receiving a single 4-hr IV infusion of CM4620-IE) show:

| Timepoint | Geometric Mean Plasma Conc. | Total Molar Conc. (`MW 421.76`) | GCV (%) |
| :--- | :--- | :--- | :--- |
| **Day 1 (`Cmax`, 30 min post-EOI)** | **`791 ng/mL`** | **`1,875 nM` (`1.88 µM`)** | `47%` |
| Day 2 (20 h post-EOI, N=5) | `109 ng/mL` | `258 nM` | — |
| Day 10 or discharge (N=7) | `76 ng/mL` | `180 nM` | `46%` |
| Day 30 (N=7) | `56 ng/mL` | `133 nM` | `32%` |

- **Protein Binding (`fu`) & Unbound `Cmax`:** Human `fu` is **not publicly disclosed** in peer-reviewed papers or trial postings. Given its lipophilic diaryl-amide structure (`XLogP = 4.3`, `alogp = 4.82`), high plasma protein binding (`fu ≈ 0.01–0.05`, i.e., `95–99%` bound) is expected, yielding an **inferred unbound IV `Cmax` of `~19–94 nM`** (uncertain without experimental `fu`).
- **Disposition & Half-Life:** Multi-compartmental PopPK (3-compartment model in `NCT04681066` CARPO) demonstrates rapid initial distribution (7.3-fold drop by 20h post-EOI) followed by a **prolonged terminal elimination phase** with `56 ng/mL` (`133 nM` total) still present at **Day 30** after a single infusion. SIRS/high-hematocrit patients exhibit lower plasma exposure due to expanded `Vd` from capillary leak.
- **BBB Penetration:** **Unverified in humans.** No human CSF or brain `Kp,uu` data exist. Preclinical biodistribution of the Auxora nanoemulsion targets peripheral inflamed organs (pancreas, lungs); one neonatal rat hypoxic-ischemic model (`PMID: 40394799`) dosed CM-4620 IP during acute BBB disruption, which does not establish intact adult human BBB permeability.

---

## 4. Target Engagement vs. Potency & Safety Assessment
- **MAO-B Activity:** **Unverified experimentally.** Zero MAO-B bioassays appear in ChEMBL (`CHEMBL4753998`) or EuropePMC. While `-11.876 kcal/mol` suggests possible nanomolar affinity—potentially overlapping the inferred IV unbound `Cmax` (`~19–94 nM`)—oral chronic exposure is non-existent.
- **Primary On-Target Safety Block (Orai1 / CRAC Channel Inhibition):** CM-4620 is a potent selective inhibitor of **Orai1/STIM1 (`IC50 = 119 nM`, `CHEMBL4831556`)** and **Orai2/STIM1 (`IC50 = 895 nM`)**, with cellular acinar protection observed at `1–100 nM` (`PMID: 38984998`). At human clinical `Cmax` (`1,875 nM` total; `~19–94 nM` est. unbound), CM-4620 directly engages Orai1/CRAC channels and suppresses stimulated T-cell **IL-2 production** (the primary PD endpoint of `NCT03709342`).
- **Why Chronic Aging Repurposing Is Blocked:**
  1. **Immunosuppression & Ca²⁺ Toxicity Risk:** Genetic `ORAI1`/`STIM1` loss-of-function causes severe immunodeficiency (`PMID: 42025270`), and sustained Orai inhibition impairs ER/mitochondrial Ca²⁺ homeostasis and glucose metabolic flexibility in cardiac fibroblasts (`PMID: 40298968`).
  2. **No Oral Formulation & Prolonged Tissue/Plasma Retention:** Strictly an acute 1–4 day IV infusion in critical care with detectable plasma drug (`56 ng/mL`) at Day 30; chronic daily dosing for a CNS aging indication would risk cumulative systemic Orai1 toxicity.

---

## 5. ClinicalTrials.gov Inventory (8 Registered Trials, 0 Aging/CNS)
All registered trials evaluate short-course IV Auxora/CM4620-IE in acute inflammatory or organ-injury indications (none in aging or neurodegeneration):
- `NCT03709342` (Phase 2, Acute Pancreatitis PK/PD — Completed, results posted)
- `NCT04681066` (Phase 2b CARPO, Acute Pancreatitis + SIRS — Completed, `PMID: 41938843`)
- `NCT03401190` (Phase 2, Acute Pancreatitis + SIRS — Completed)
- `NCT04345614` (Phase 2, Severe COVID-19 Pneumonia — Completed)
- `NCT04195347` (Phase 1/2, Asparaginase Pancreatitis — Recruiting)
- `NCT04661540` (Phase 2, Critical COVID-19 Pneumonia — Terminated)
- `NCT05171920` (Phase 2, High-Risk COVID-19 Pneumonia — Withdrawn)
- `NCT06374797` (Phase 2, Acute Kidney Injury + Lung Crosstalk — Terminated)

---

## 6. Conclusion
**Verdict: `PK_SAFETY_BLOCK`**  
CM-4620 lacks an oral clinical formulation (`%F` unstudied), lacks human BBB penetration data, exhibits a prolonged 30-day terminal plasma tail after a single IV dose (`NCT03709342`), and potently inhibits Orai1/STIM1 CRAC channels (`IC50 = 119 nM`) with clinical IL-2 suppression at the same systemic exposure—precluding chronic outpatient repurposing for CNS MAO-B inhibition.