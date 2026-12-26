<!-- task_key=pk_cmax_audit:rock2_BROAD_01501 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Safety Audit: Domperidone (`BROAD_01501`) for ROCK2

**Candidate:** `rock2_BROAD_01501` | **Compound:** Domperidone (PubChem CID `3151`, CAS `57808-66-9`, ChEMBL `CHEMBL219916`, MW `425.9` g/mol, XLogP `3.9`)  
**Target:** Rho-associated protein kinase 2 (`ROCK2`) | **In silico:** `-10.465 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

---

### 1. Clinical Dosing Regimen & Regulatory Status
- **EMA / MHRA SmPC Regimen:** Restricted following the EMA PRAC Article 31 cardiac safety review to **10 mg orally up to three times daily (maximum 30 mg/day)** for the shortest duration possible (**usually ≤ 7 days**), strictly for **nausea and vomiting**. Chronic indications (dyspepsia, reflux, bloating) were revoked due to an unfavorable benefit–risk balance.
- **US FDA Status:** Not approved for general commercial marketing in the US; accessible only under an FDA Expanded Access IND for refractory gastroparesis (e.g., `NCT02494687`, `NCT01711918`).

### 2. Human Pharmacokinetics & Exposure Calculations
| Parameter | Verified Value | Source |
| :--- | :--- | :--- |
| **Oral Bioavailability (`%F`)** | **15%–17%** (low due to gut-wall & hepatic CYP3A4 first-pass metabolism) | EMA SmPC |
| **Food Effect** | High-fat meal increases `AUC0-24h` by ~25–33% (`75.71` vs `56.76 h·µg/L`) and delays `Tmax` (`1.66 h` vs `0.79 h`) | PMID `31933472`, `35396924` |
| **Peak Plasma `Cmax` (10 mg PO)** | **16.97 ng/mL** (fasted) / **15.11 ng/mL** (fed); SmPC reference **18–20 ng/mL** | PMID `31933472`, EMA SmPC |
| **Total `Cmax` (Molar, MW 425.9)** | **35.5–47.0 nM** (`0.035–0.047 µM`) | Derived from above |
| **Plasma Protein Binding (`fu`)** | **91%–93%** bound (`fu = 0.07–0.09`), primarily to albumin | EMA SmPC |
| **Unbound `Cmax` (`Cmax,u`)** | **2.5–4.2 nM** (`0.0025–0.0042 µM`; ~3.4–3.8 nM at `18–20 ng/mL`, `fu = 0.08`) | Derived (`Cmax × fu`) |
| **Elimination Half-Life (`T1/2`)** | **7.15 h** (fasted) to **8.72 h** (fed); up to ~15 h in SmPC (23 h in Child-Pugh B hepatic impairment) | PMID `31933472`, EMA SmPC |
| **Accumulation** | 2–3× AUC accumulation on repeated dosing (10 mg QID × 4 days); moderate hepatic impairment increases AUC 2.9× and `fu` by 25% | EMA SmPC |
| **BBB Penetration** | **Negligible / Very Low** — active efflux substrate for **P-glycoprotein (P-gp / MDR1)** at the blood–brain barrier | EMA SmPC / PK literature |

### 3. Target Potency vs. Unbound Exposure & Cardiac Safety Margin
- **ROCK2 Potency Gap:** No experimental domperidone–ROCK2 IC50/Ki is recorded in ChEMBL (`CHEMBL219916`). At the maximally permitted clinical dose (10 mg PO), systemic **unbound `Cmax` is only 2.5–4.2 nM** (and ~7–12 nM even with 2–3× repeat-dose accumulation), while **CNS exposure is blocked by P-gp efflux**—precluding central ROCK2 target engagement and limiting peripheral kinase engagement to ultra-low-nanomolar affinity.
- **Primary Target vs. hERG Liability (`CHEMBL219916`):** Domperidone's clinical free exposure matches its primary peripheral **D2/D3** potency (`DRD2` IC50 `2.5–13.6 nM`, `DRD3` IC50 `2.68 nM` / Ki `3.5 nM`), whereas **KCNH2 (hERG) IC50 = 57.54–162.18 nM** leaves a narrow cardiac safety margin if concentrations rise via dose escalation, CYP3A4 inhibitors, or hepatic impairment. (Deuterated domperidone `CIN-102` is in Phase 1 evaluation to address QT risk; PMID `41797689`).
- **Aging-Specific Contraindication / Block:** EMA PRAC identified **adults > 60 years** and **doses > 30 mg/day** as the highest-risk groups for **QTc prolongation, serious ventricular arrhythmias, and sudden cardiac death**.

### 4. ClinicalTrials.gov Landscape (Aging & Relevant Trials)
No domperidone trials target aging, longevity, fibrosis, or ROCK2-mediated indications. Relevant age-associated / safety trials include:
- **Parkinson's disease (age-related):** `NCT00305331` (Phase/edema, TERMINATED) and `NCT04653584` (observational use/misuse in France, TERMINATED); gastroparesis in PD remains an active clinical topic (PMID `42268283`).
- **Gastroparesis / GI:** `NCT02494687` (FDA Expanded Access in oncology gastroparesis, AVAILABLE), `NCT01711918` (chronic gastroparesis, COMPLETED), `NCT03617016` (functional dyspepsia, COMPLETED).
- **Cardiac / Other:** `NCT00238056` (QT interval in premature infants, COMPLETED), `NCT00284024` (lactation, TERMINATED).

### 5. Conclusion
**Verdict: `PK_SAFETY_BLOCK`.** Although domperidone exhibits strong predicted docking to ROCK2 (`-10.465 kcal/mol`), chronic repurposing in an aging population (>60 years) is blocked by **EMA PRAC cardiac safety restrictions** (QTc prolongation/ventricular arrhythmia/sudden cardiac death, max 30 mg/day for ≤7 days, hERG IC50 `57.5–162.2 nM`), compounded by **low oral bioavailability (15%–17%)**, **low unbound `Cmax` (2.5–4.2 nM)**, and **P-gp-mediated BBB exclusion**.