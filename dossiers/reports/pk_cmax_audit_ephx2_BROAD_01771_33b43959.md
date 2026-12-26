<!-- task_key=pk_cmax_audit:ephx2_BROAD_01771 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Fenofibrate (`BROAD_01771`) vs. Soluble Epoxide Hydrolase (`EPHX2` / sEH)

**Candidate ID:** `ephx2_BROAD_01771` | **PubChem CID:** `3339` | **CAS:** `49562-28-9` | **ChEMBL:** `CHEMBL672` (fenofibrate), `CHEMBL981` (fenofibric acid)  
**Physicochemical Properties:** MW `360.8` g/mol (parent ester), XLogP `5.2`, Rotatable Bonds `7`, SMILES `CC(C)OC(=O)C(C)(C)Oc1ccc(C(=O)c2ccc(Cl)cc2)cc1`  
**Development Phase:** FDA-approved (`Launched`, TriCor / Trilipix) | **Predicted Docking Score:** `-9.218 kcal/mol`

---

## 1. Oral Dosing Regimen & Bioavailability (`%F`)

Per the FDA label for **TriCor (fenofibrate)** (DailyMed SPL `84b2af1b-365e-4723-ac5f-bc826ec47772`, Sections 2 & 12.3):
- **Standard Adult Regimen:**
  - *Primary hypercholesterolemia / mixed dyslipidemia:* **145 mg orally once daily** (equivalent under fed conditions to 200 mg micronized fenofibrate or three 48 mg tablets; choline fenofibrate equivalent is **135 mg once daily**).
  - *Severe hypertriglyceridemia:* **48–145 mg orally once daily** (max 145 mg/day; initiate at 48 mg/day in mild-to-moderate renal impairment).
- **Oral Bioavailability (`%F`):** Absolute bioavailability **cannot be determined** because fenofibrate is virtually insoluble in aqueous media suitable for IV injection. However, gastrointestinal absorption is substantial: following an oral radiolabeled dose in healthy volunteers, **~60%** of the dose was recovered in urine (primarily as fenofibric acid and its glucuronide) and **~25%** in feces (indicating **≥60% absorbed fraction**).
- **Prodrug Hydrolysis (Critical PK Finding):** Fenofibrate is an **ester prodrug** that is **rapidly and completely hydrolyzed by esterases** in the gut/blood into its active circulating moiety, **fenofibric acid** (`CHEMBL981`, MW ~318.75 g/mol). **No unchanged fenofibrate is detected in human plasma** following oral administration.

---

## 2. Human Plasma `Cmax`, Protein Binding, Half-Life & BBB Penetration

| Parameter | Parent Prodrug: Fenofibrate (`CHEMBL672`) | Active Circulating Metabolite: Fenofibric Acid (`CHEMBL981`) |
| :--- | :--- | :--- |
| **Plasma Detectability** | **Undetectable (~0 nM)** | Primary circulating species (100% of measured systemic exposure) |
| **Single-Dose Total `Cmax` (145 mg)** | ~0 nM | **7.5–8.3 µg/mL** (~23.5–26.0 µM) [FDA Clinical Pharm Reviews; 135 mg choline salt: 5.8–8.4 µg/mL] |
| **Steady-State Total `Cmax` (145 mg QD)** | ~0 nM | **~15.0–16.6 µg/mL** (~47.1–52.1 µM; ~2× accumulation by Day 9) |
| **Plasma Protein Binding / `fu`** | N/A in systemic plasma | **~99% bound** (`fu ≈ 0.01`) in normal & hyperlipidemic subjects |
| **Unbound Plasma `Cmax,u` (Single / SS)** | **~0 nM** | **~235–260 nM** (single dose) / **~470–520 nM** (steady state) |
| **`Tmax` & Elimination `t1/2`** | Rapidly hydrolyzed pre-systemically | `Tmax`: **6–8 h** (TriCor 145 mg; 2–8 h across formulations); `t1/2`: **20 h** |
| **BBB / CNS Penetration** | Negligible systemic parent to cross BBB | **Slow and limited BBB penetration**; low endothelial permeability in vitro and trace/very low brain parenchyma levels in rodent tissue distribution studies (often undetectable in intracranial tumors under standard oral dosing; PMID `42069577` notes BBB limits in GBM). |

---

## 3. Target Potency Comparison (`EPHX2` / sEH) & Biological Feasibility

1. **Zero Systemic Exposure of the Docked Ligand (`fenofibrate`):** Docking (`consensus_kcal = -9.218 kcal/mol`, corresponding theoretically to $K_d \approx 173\text{ nM}$ at 298 K) was performed on the **lipophilic isopropyl ester (`BROAD_01771`, XLogP 5.2)**. Because esterases convert 100% of absorbed drug into fenofibric acid before/during systemic entry, **unbound plasma `Cmax` of intact fenofibrate is ~0 nM**, precluding direct engagement of sEH in vivo.
2. **Lack of Validated `EPHX2` Inhibition & CNS Mismatch:** Querying ChEMBL (`CHEMBL672` and `CHEMBL981`) returned **0 bioactivity assays** against human `EPHX2` / soluble epoxide hydrolase. Even if the carboxylate metabolite **fenofibric acid** retained weak binding, its steady-state unbound plasma `Cmax` (**~470–520 nM**) is substantially attenuated across the BBB for CNS/neurodegenerative sEH indications (e.g., Alzheimer's disease), where unbound brain concentrations are expected to fall well below plasma levels.
3. **Mechanistic Paradox (PPARα Induction of *EPHX2*):** As a PPARα agonist, fenofibrate transcriptionally **induces *EPHX2* expression** and alters CYP/arachidonic acid metabolism (cf. `PMID: 8349641`, `17442729`), which could counteract functional sEH pathway inhibition.

---

## 4. ClinicalTrials.gov & Safety Assessment

- **Aging / Neurological / Bioavailability Trials:**
  - `NCT00839293` (Phase 1, Completed): Bioavailability of fenofibric acid (ABT-335).
  - `NCT00627653` (Unknown status): PPAR-α agonist effects on age-related changes in myocardial metabolism and mechanical function.
  - `NCT03515213` (Phase 2, Completed): Safety and efficacy of fenofibrate in Huntington's disease.
  - `NCT00683176` (Phase 2, Completed), `NCT04907084` (Phase 2, Completed), `NCT04885153` (Completed): Choline fenofibrate / fenofibrate in retinal & macular pathology (MacTel Type 2, macular edema).
  - `NCT00816829` (Phase 2, Terminated): Fenofibrate in sleep apnea syndrome.
- **Safety / Population Notes:** Oral clearance is comparable in elderly (77–87 y: 1.2 L/h) vs. young adults (1.1 L/h) with normal renal function, supporting chronic 145 mg QD dosing. However, it is **contraindicated in severe renal impairment (eGFR < 30 mL/min/1.73m²)** (2.7-fold exposure increase), active liver disease, and gallbladder disease, and carries CYP2C9/warfarin and myopathy interaction warnings.

---

## 5. Final Verdict: **`PK_LOW_EXPOSURE`**

Although fenofibrate achieves high steady-state concentrations of its metabolite fenofibric acid peripherally, the docked species (`BROAD_01771`, fenofibrate isopropyl ester) has **0 nM (undetectable) plasma exposure** in humans due to complete esterase hydrolysis. Furthermore, fenofibric acid is **99% plasma protein bound (`fu ≈ 0.01`)**, exhibits **slow/limited BBB penetration** for CNS `EPHX2` targeting, lacks any experimental `EPHX2` IC50 in ChEMBL, and transcriptionally upregulates *EPHX2* via PPARα.