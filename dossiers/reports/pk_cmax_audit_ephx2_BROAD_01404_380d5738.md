<!-- task_key=pk_cmax_audit:ephx2_BROAD_01404 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: `dexamethasone-acetate` (`ephx2_BROAD_01404`)

### 1. Compound & Formulation Context
- **Candidate**: `dexamethasone-acetate` (`BROAD_01404`, CAS `1177-87-3`, PubChem CID `236702`, ChEMBL `CHEMBL1530428`, MW `434.5 g/mol`, XLogP `2.8`).
- **Prodrug / Route Distinction**: Dexamethasone acetate is the poorly water-soluble 21-acetate ester prodrug of **dexamethasone** (`CHEMBL384467`, free alcohol MW `392.46 g/mol`). Clinically, dexamethasone acetate (*Decadron-LA*, 8 mg/mL equivalent, discontinued in the US) is formulated as a microcrystalline suspension for **intramuscular (IM) depot, intra-articular, or soft-tissue injection**, as well as topical/ophthalmic/microsphere formulations (e.g., PMIDs `41532726`, `40126618`, `39931937`), **not** as a standard oral tablet. Systemic exposure following hydrolysis is governed by active **dexamethasone**.

---

### 2. Human Clinical Dosing & Pharmacokinetics (FDA Label & PubMed)
Because systemic oral products deliver dexamethasone base/sodium phosphate, systemic human PK parameters for active dexamethasone are anchored by FDA labeling (HEMADY 20 mg tablet) and crossover bioequivalence studies:

| Parameter | Value | Source |
| :--- | :--- | :--- |
| **Clinical Oral Dosing (Parent)** | **0.5–9 mg/day** (anti-inflammatory/endocrine); **20–40 mg** intermittent pulse (oncology) | FDA Labels (Dexamethasone / HEMADY) |
| **IM / Intra-articular (Acetate)** | **2–4 mg** (large joint), **0.8–1 mg** (small joint), or **8 mg/mL** IM depot | Historical Decadron-LA labeling |
| **Oral Bioavailability (`%F`)** | **~75.9%** (range **60–80%**); high-fat meal reduces `Cmax` by ~23% without altering `AUCinf` | PMID `25964727`; FDA HEMADY Label |
| **Plasma Protein Binding & `fu`** | **~77%** bound (primarily albumin) → **`fu` ≈ 0.23 (23%)** | FDA HEMADY Label |
| **Total `Cmax` (2 mg oral)** | **9.17 ng/mL** tablet (`23.4 nM`), `Tmax = 0.97 h` (liquid: `9.35 ng/mL`) | PMID `22047811` |
| **Unbound `Cmax,u` (2 mg oral)** | **~5.4 nM** (`23.4 nM × 0.23`) | Calculated from PMID `22047811` & FDA `fu` |
| **Total `Cmax` (20 mg oral pulse)** | **247 ng/mL** (geometric mean, 31% CV; `629 nM` / `0.63 µM`); fasting mean **257.2 ng/mL** (`655 nM`), `Tmax ≈ 1.0 h` | FDA HEMADY Label; PMID `32900662` |
| **Unbound `Cmax,u` (20 mg oral)** | **~145 nM (`0.145 µM`)** (up to `151 nM` fasting) | Calculated from FDA HEMADY Label & `fu` |
| **Half-Life (`t1/2`) & Clearance** | Plasma `t1/2` **~4.0 h** (`CL/F = 15.7 L/h`, CYP3A4 metabolism, `<10%` renal); biologic `t1/2` **36–54 h** | FDA HEMADY Label; PMID `32900662` |
| **BBB / CSF Penetration** | Crosses BBB (used in cerebral edema & CNS infection); **CSF:plasma ratio ~0.15 (15%)** | Primate/clinical CSF PK; PMIDs `41408415`, `33658385` |

*Note*: Dexamethasone acetate IM depot suspensions exhibit slow, sustained release from the injection site, producing lower peak `Cmax` per mg than immediate-release oral tablets.

---

### 3. Target Engagement Comparison (`sEH / EPHX2`) & Clinical Trials
- **Docking vs. Experimental Potency**: Despite a consensus docking score of **-9.105 kcal/mol** against `Soluble epoxide hydrolase (sEH / EPHX2)`, ChEMBL bioactivity records for both `CHEMBL1530428` (dexamethasone acetate) and `CHEMBL384467` (dexamethasone) contain **zero EPHX2 inhibition entries**. In enzymatic sEH screening literature, dexamethasone serves as a negative/glucocorticoid reference control with **no direct enzymatic inhibition (`IC50 > 100 µM`, i.e., `>100,000 nM`)**.
- **Exposure Gap**: Even at an oncology-grade 20 mg oral pulse, unbound plasma `Cmax,u` (**~145 nM**) is **>690-fold below** `100 µM` (and at a 2 mg chronic dose, `~5.4 nM` is **>18,500-fold below** `100 µM`). CSF unbound concentrations (~15% of total or free partitioning) are similarly sub-micromolar.
- **ClinicalTrials.gov Landscape**: Active/historical trials evaluate dexamethasone primarily as an anti-inflammatory, antiemetic, perioperative analgesic, or oncology backbone rather than a geroprotector—including `NCT03729804` (Phase 3 KRd vs VRd in multiple myeloma), `NCT01310855` (Phase 2 glioblastoma), `NCT07771049` (Phase 1/2 colorectal surgery), `NCT04008043`, `NCT03339284`, and frailty-stratified hematology trials (`NCT05911321` Isa-Pom-Dex in elderly/frail RRMM, `NCT03720041` frailty-adjusted myeloma therapy, `NCT04223661` withdrawn).

---

### 4. Safety Liabilities & Verdict: `PK_SAFETY_BLOCK`
- **Glucocorticoid Toxicity Blocks Chronic Aging Use & Dose Escalation**: Per FDA Warnings & Precautions (HEMADY), systemic dexamethasone carries severe dose- and duration-dependent toxicities incompatible with chronic geroprotective dosing: **HPA-axis suppression, Cushing's syndrome, hyperglycemia/diabetes, immunosuppression & opportunistic/latent infection reactivation, osteoporosis/fractures, muscle catabolism/sarcopenia, hypertension/electrolyte imbalance, venous/arterial thromboembolism, cataracts/glaucoma, and GI perforation**.
- **Conclusion (`PK_SAFETY_BLOCK`)**: Potent glucocorticoid receptor agonism occurs in the low-nanomolar range (`Cmax,u` 5.4–145 nM) and precludes chronic daily administration in aging populations or dose escalation toward any putative micromolar `EPHX2` activity (`IC50 > 100 µM`), alongside the non-oral IM/local depot status of the acetate ester itself.