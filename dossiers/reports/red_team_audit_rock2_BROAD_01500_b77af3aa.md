<!-- task_key=red_team_audit:rock2_BROAD_01500 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Tier 4 Red-Team Audit: Dolutegravir (`rock2_BROAD_01500`) vs ROCK2 (`CHEMBL2973`)

### 1. Executive Challenge to `prior_verdict` and `STABLE_BINDER` MD
Although dolutegravir (`BROAD_01500`, `CHEMBL1229211` / `CHEMBL1213165`, PubChem CID `54726191`) passed short-timescale MD (`md_verdict: STABLE_BINDER`, `md_rmsd_mean_A = 0.828 Å`) after scoring `-10.174 kcal/mol` on ROCK2 (`CHEMBL2973`), **no additional GPU MD compute should be spent** on this candidate. Advancing an in silico hit from an HIV integrase strand transfer inhibitor (INSTI) into further MD refinement ignores severe pharmacokinetic, pharmacophore-artifact, and clinical-repurposing barriers that justify **`DOWNGRADE_RISK`**.

---

### 2. PubMed Novelty & Prior Bioactivity
- **ROCK2 Novelty Confirmed:** Pre-fetched PubMed novelty was empty (`[]`), and targeted PubMed E-utilities queries for `dolutegravir AND (ROCK2 OR ROCK1 OR Rho-associated)` returned `0` results.
- **ChEMBL Profile (`CHEMBL1229211` / `CHEMBL1213165`):** Out of `251` (`CHEMBL1229211`) and `213` (`CHEMBL1213165`) curated records, there are **zero** ROCK2 or ROCK1 bioactivity entries. Verified activities include:
  - **HIV-1 integrase (`CHEMBL3471`):** `IC50 = 0.5–2.7 nM`; **HIV-1 (`CHEMBL378`):** `EC50 = 0.51–2.2 nM`
  - **Sigma non-opioid intracellular receptor 1 (`CHEMBL4153`):** `Ki = 71.0 nM`
  - **Renal OCT2 / SLC22A2 (`CHEMBL1743122`):** `IC50 = 1,900 nM` (`91.0%` inhibition)
  - **UGT1A1 (`CHEMBL1287617`) / CYP3A4 (`CHEMBL340`):** minimal inhibition (`IC50 = 33,000–100,000 nM`)
- **Pharmacophore Artifact Risk:** Dolutegravir's carbamoyl pyridone core is engineered to chelate two divalent `Mg2+` ions in the HIV-1 integrase active site. In ATP-site kinase docking (ROCK2 coordinates `Mg2+`-ATP), metal-chelating scaffolds frequently generate inflated docking scores (`-10.174 kcal/mol`) and stable local MD poses that fail to translate into true biochemical kinase inhibition.

---

### 3. Oral Bioavailability, Delivery & PK/IC50 Realism
- **Absorption & Metabolism:** Per the FDA Tivicay prescribing information, **absolute human oral bioavailability (`%F`) is not established** (preclinical ChEMBL `%F`: `25%` monkey, `35%` dog, `34%` rat). High-fat food increases AUC by `66%` and `Cmax` by `67%`, and **polyvalent cations (`Mg2+`, `Ca2+`, `Fe2+/3+`, `Al3+`)** chelate dolutegravir in the GI tract, requiring a `2 h before / 6 h after` dosing separation when fasted. Clearance is primarily hepatic **UGT1A1** glucuronidation with minor **CYP3A** oxidation (UGT1A1 poor metabolizers show ~`32%` lower clearance / ~`46%` higher AUC).
- **Unbound Plasma `Cmax` Ceiling:** At `50 mg QD` steady state, FDA USPI geometric mean total `Cmax = 3.67 µg/mL` (`8.75 µM` at MW `419.4`); at `50 mg BID`, total `Cmax = 4.15 µg/mL` (`9.90 µM`). Because human plasma protein binding is `>=98.9%` to `>=99.3%` (`fu = 0.007–0.011`; ChEMBL `Fu = 0.007`), **unbound `Cmax` at 50 mg QD is strictly `61.3–96.3 nM`** (tighter than the `<=96 nM` bound cited in `prior_reason`).
- **Potency Gap:** Even taking `-10.174 kcal/mol` literally (`Kd ≈ 34.4 nM` at `298 K`, `RT = 0.592 kcal/mol`), the `Cmax,u / Kd` ratio is only `~1.8–2.8×`. If true biochemical ROCK2 `IC50` is `>=150–200 nM`, meaningful in vivo ROCK2 engagement is pharmacologically unreachable at approved doses, and liposomal/phytosomal reformulation will not overcome systemic `>99%` plasma protein binding.

---

### 4. Regimen & Safety Fit (Longevity / Aging Context)
- **Classification:** Approved in HIV for **`CHRONIC_DAILY_CANDIDATE`** dosing (`50 mg QD`), with low **hERG/QT** risk (negative human thorough QT study) and rare severe **DILI** (mainly transient ALT/AST elevations, especially in HBV/HCV co-infection). However, **for non-HIV aging repurposing it carries multiple disqualifying or high-risk liabilities**:
  1. **Metabolic & CNS Adverse Effects:** Associated with **weight gain / BMI increase** (counterproductive for longevity) and **neuropsychiatric AEs** (insomnia, anxiety, depression, headache) driven by **active BBB/CSF penetration** (CSF concentrations exceed HIV `IC90` and approximate or exceed unbound plasma levels).
  2. **Renal Transporter & Longevity DDI Conflict:** Potent **OCT2 (`IC50 = 1.9 µM`)** and **MATE1** inhibition causes benign serum creatinine elevation, contraindicates dofetilide, and **substantially increases metformin exposure**—a major conflict in aging cohorts.
  3. **Polyvalent Cation Chelation & Reproductive Caution:** Chelates standard longevity supplements (`Mg`, `Ca`, `Fe` when fasted) and carries an FDA warning for **embryo-fetal / neural tube defect** risk around conception, plus rare hypersensitivity reactions and potent **primary antiretroviral activity** (`EC50 ~ 0.5–2.2 nM`) plus **Sigma-1 binding (`Ki = 71 nM`)**.

---

### 5. Lab & OTC Access
- **CAS:** `1051375-16-6` (confirmed via PubChem CID `54726191`).
- **Commercial / OTC Status:** Research-grade powder is available from specialty chemical vendors for biochemical testing, but clinically dolutegravir (Tivicay) is a **prescription-only antiretroviral**, **NOT OTC**, with **no FDA-approved AB-rated generic commercially available in the US** (MPP-licensed generics are restricted to low- and middle-income countries).

---

### 6. Required Gate Before Any Further Investment
Halt further GPU MD. Only revisit if a **low-cost wet-lab biochemical counter-screen** demonstrates:
1. **ROCK2 (`CHEMBL2973`) biochemical `IC50/Ki < 50–100 nM`** (with `Mg2+` concentration / EDTA controls to exclude non-specific chelation artifacts), and
2. **Isoform selectivity over `ROCK1`** (to avoid pan-ROCK systemic hypotension) plus broad kinome profiling.