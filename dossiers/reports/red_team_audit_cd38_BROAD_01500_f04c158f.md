<!-- task_key=red_team_audit:cd38_BROAD_01500 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Dolutegravir (`BROAD_01500` / `cd38_BROAD_01500`) vs. CD38

**Verdict:** `NEEDS_COUNTER_SCREEN` — **Do not spend additional GPU MD compute** until recombinant CD38 enzymatic inhibition (`IC50`) and Sigma-1/2 selectivity are verified in vitro. While CD38 target novelty is genuine, dolutegravir's metal-chelating carbamoyl-pyridone scaffold risks docking/MD false positives, and ChEMBL confirms potent mammalian Sigma-2 (`Ki = 18–32 nM`) and Sigma-1 (`Ki = 71–217 nM`) off-target engagement at or below human unbound `Cmax,u` (~96 nM), alongside non-trivial clinical safety and DDI constraints.

---

### 1. PubMed Novelty & Experimental Target Evidence
* **PubMed (`dolutegravir AND (CD38 OR "ADP-ribosyl cyclase")`)**: Returned **5 records** (`PMID:42953116`, `PMID:40880360`, `PMID:39709460`, `PMID:37056779`, `PMID:30161247`). None report direct biochemical binding, inhibition, or enzymatic modulation of CD38; all measure CD38 strictly as a cell-surface T-cell/monocyte immune-activation marker during HIV/SIV antiretroviral therapy.
* **ChEMBL Bioactivity Audit**: Across `CHEMBL1229211` (dolutegravir, **251** activities) and `CHEMBL1213165` (dolutegravir sodium, **213** activities), there are **zero CD38 assays**.
* **Computational Risk**: The predicted CD38 affinity (`consensus_kcal = -10.712`, `STABLE_BINDER`, `MD RMSD = 2.837 Å`) is completely unvalidated. Dolutegravir's primary HIV-1 integrase pharmacophore (`CHEMBL3471`, `IC50 = 0.5–68 nM`, `EC50 = 1.5–6.8 nM`) relies on a divalent-metal-chelating carbamoyl-pyridone warhead, which frequently scores optimistically in in silico screens without translating to biochemical potency.

---

### 2. Oral Bioavailability, Metabolism & Clinical PK vs. Off-Targets
* **Oral Absorption & Delivery**: Absolute human `%F` is not established on the FDA Tivicay label, but oral absorption is rapid (`Tmax = 2–3 h`, delayed up to 5 h with food) and requires no specialized formulation (e.g., liposomal/sublingual) to reach systemic exposure. High-, moderate-, and low-fat meals increase AUC by 66%, 41%, and 33% and `Cmax` by 67%, 52%, and 46%, respectively. (Note: polyvalent cations chelate the drug and reduce absorption if co-administered unspaced.)
* **First-Pass & Elimination**: Metabolized primarily by hepatic **UGT1A1** glucuronidation with minor **CYP3A** oxidation (`CL/F ≈ 1.0 L/h`, `Vd/F ≈ 17.4 L`, terminal `t1/2 ≈ 14 h`). Excretion is ~53% unchanged in feces and ~31% in urine as metabolites (<1% unchanged parent). `UGT1A1` poor-metabolizer genotypes (*28/*28) raise AUC ~46% without requiring dose adjustment.
* **Clinical PK vs. Affinity & Off-Targets**:
  * At **50 mg QD** steady state, total geometric mean `Cmax ≈ 3.67 µg/mL` (~8.75 µM, MW `419.4`, `CID:54726191`).
  * Plasma protein binding is **≥98.9%** (`fu ≤ 0.011`), yielding **unbound `Cmax,u` ≈ 96 nM** (consistent with median CSF ~18 ng/mL ≈ 43 nM).
  * **ChEMBL Off-Target Saturation Risk**:
    * **Sigma-2 (`CHEMBL4105907` / `CHEMBL4105864`)**: `Ki = 18.0 nM` (`CHEMBL4613307`, `CHEMBL5131436`), `29.5 nM` (`CHEMBL5046239`), `32.0 nM` (`CHEMBL4130636`).
    * **Sigma-1 (`CHEMBL4153` / `CHEMBL3602`)**: `Ki = 71.0 nM` (`CHEMBL3397037`), `124.0 nM` (`CHEMBL5131436`), `217.0 nM` (`CHEMBL4130636`).
    * **OCT2 (`SLC22A2`, `CHEMBL1743122`)**: `IC50 = 1,900 nM` (`CHEMBL3526034`).
  * Because unbound `Cmax,u` (~96 nM) already exceeds Sigma-2 `Ki` (18–32 nM) and overlaps Sigma-1 `Ki` (71–124 nM), dolutegravir would need **sub-50 nM biochemical CD38 IC50** to achieve even minimal target selectivity at clinical exposures.

---

### 3. Regimen & Safety Classification
* **Classification**: **`INTERMITTENT_PULSE_ONLY`** (conditional on proving <50 nM CD38 potency; otherwise **`REJECTED_CLINICAL_SAFETY`** for chronic geroprotection). Not suitable as a `CHRONIC_DAILY_CANDIDATE`.
* **Key Clinical Liabilities (FDA Tivicay Label)**:
  1. **Hepatotoxicity (DILI)**: Labeled risk of severe liver injury, hypersensitivity reactions, and ALT/AST elevations (heightened in HBV/HCV coinfection), requiring LFT monitoring.
  2. **Teratogenicity**: Botswana surveillance signal for neural tube defects (linked to folate/FOLR1 antagonism); requires pregnancy testing and contraception in patients of childbearing potential.
  3. **CNS & Metabolic AEs**: High BBB penetration (`CSF ~18 ng/mL`) and Sigma-1/2 activity align with insomnia, anxiety, dizziness, depression/suicidal ideation, and INSTI-associated **weight gain**—unfavorable for chronic longevity dosing.
  4. **Renal Transporter DDIs (OCT2 / MATE1)**: Causes benign serum creatinine elevation (confounding eGFR tracking), contraindicates **dofetilide**, and increases **metformin** exposure (critical DDI in aging cohorts).
  5. **HIV Resistance Stewardship**: Chronic off-label monotherapy of a cornerstone HIV-1 INSTI risks selecting resistance in undiagnosed HIV-1 carriers.

---

### 4. Lab & Commercial/OTC Access
* **CAS**: `1051375-16-6` (`CID:54726191`, `CHEMBL1229211`).
* **Research Vendors**: In stock as high-purity research reagent at **Sigma-Aldrich** (`SBR00080`), **MedChemExpress** (`HY-13238`, ≥99% HPLC), and **Cayman Chemical** (`22191`).
* **Clinical / OTC Status**: **Rx-only** (`Tivicay`). Not available OTC, and **no AB-rated US commercial generic** is currently marketed (patent exclusivity extends toward ~2028; only tentative FDA approvals exist).

---

### 5. Recommended Next Step
1. **Skip additional GPU MD** on `cd38_BROAD_01500`.
2. Run a low-cost **recombinant human CD38 NADase / ADP-ribosyl cyclase IC50 screen** (with EDTA/cation control to rule out non-specific divalent metal chelation) plus a **Sigma-1/Sigma-2 counter-screen**.
3. Advance (via structural optimization to eliminate INSTI/Sigma-2/DILI liabilities) **only if CD38 IC50 < 50 nM**; otherwise drop.