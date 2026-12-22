# Primary Scientific Audit: GSK-1521498 (`CHEMBL4297383`) against MAO-B (`CHEMBL2039`)

## 1. Executive Summary & Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(conditional on experimental MAO-B validation and confirmation of a therapeutic window separated from potent mu-opioid receptor antagonism)*
- **Summary:** GSK-1521498 is a discontinued Phase 2 selective mu-opioid receptor (`CHEMBL233`) inverse agonist/antagonist with **0 prior PubMed/ChEMBL reports** linking it to Monoamine oxidase B (MAO-B; `CHEMBL2039`, `UniProt:P27338`) or aging/longevity. It scores strongly in consensus docking (`-11.948 kcal/mol`, `max_tanimoto = 0.2031`) across canonical MAO-B cavity residues (`ILE199_A`, `TYR326_A`, `TYR398_A`, `PHE343_A`, `CYS172_A`). While Phase 1/2 oral trials demonstrated acceptable short-term human safety, two critical gaps preclude `PROMISING_NOVEL`: (1) **zero experimental MAO-B `IC50`/`Ki` data** and unexecuted MD (`md_verdict: null`), and (2) **unverified human `%F`, unbound `Cmax`, and plasma protein binding (`fu`)**, paired with potent on-target MOR occupancy (`EC50 ≈ 7.10 ng/mL` / ~`15 nM`) that would dominate pharmacology at clinical doses (`2–5 mg/day`).

---

## 2. Target Plausibility & Structural Novelty
- **Target:** Monoamine oxidase B (`CHEMBL2039`, `UniProt:P27338`).
- **Docking & Interaction Profile:** Consensus binding energy `-11.948 kcal/mol` (`conf1 = -10.63 kcal/mol`, `conf2 = -13.265 kcal/mol`), `12` total contacts (`4` polar) with `CYS172_A, GLN206_A, ILE198_A, ILE199_A, ILE316_A, LEU171_A, PHE168_A, PHE343_A, TYR326_A, TYR398_A`. Notably, `ILE199_A` (substrate-entry gate) and `TYR326_A`/`TYR398_A`/`PHE343_A` (aromatic cage) are classic determinants of selective MAO-B inhibition.
- **Novelty Check:**
  - **PubMed / EuropePMC:** `0` articles co-mentioning GSK-1521498 and MAO-B or aging/longevity.
  - **ChEMBL Bioactivity:** `0` `nM` activity records for `CHEMBL4297383` on `CHEMBL2039`.
  - **Structural Similarity:** `max_tanimoto = 0.2031` relative to known MAO-B ligands, confirming scaffold novelty.

---

## 3. Known Pharmacology & Off-Target Liability
- **Primary Mechanism (`CHEMBL233`):** ChEMBL mechanism record (`mec_id: 7815`) identifies GSK-1521498 as a selective **Mu-opioid receptor (`MOR`) antagonist / inverse agonist** (`PMID:23147384`, `PMID:26141191`).
- **Central Target Engagement:** Human brain PET/occupancy data establish a direct plasma-concentration-to-MOR-occupancy relationship with an `EC50 ≈ 7.10 ng/mL` (~`15–18 nM`).
- **Repurposing Implications:** High-affinity MOR inverse agonism at low-nanomolar brain concentrations represents a major pharmacological off-target relative to MAO-B aging indications, risking hedonic blunting and antagonism of endogenous opioids or analgesic therapies unless MAO-B inhibition occurs at sub-`nM` concentrations (`Ki`/`IC50 < 1 nM`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
- **Physicochemical Profile:** Formula `C24H20F2N4`, MW `402.45 g/mol`, `XLogP = 4.9` (`ALogP = 4.67`), PSA `53.60 Å²`, HBD `2`, HBA `3`, `5` rotatable bonds, `QED = 0.5099`. High lipophilicity (`XLogP = 4.9`) suggests probable extensive plasma protein binding (low `fu`) and hepatic clearance dependency.
- **Clinical Dosing & PK (`PMID:21610207`, `PMID:23147384`, `NCT00857883`, `NCT00976105`, `NCT01195792`):**
  - Orally active (oral solution and capsule formulations tested).
  - Single ascending doses: `10–150 mg` (dose-proportional `Cmax` and `AUC`, `PMID:21610207`).
  - Repeat once-daily dosing: `2, 5, and 10 mg/day` for 10–28 days (`PMID:23147384`), reaching steady state in ~`7 days`.
  - Absorption & Half-Life: `Tmax` `2–5 h` (range `1–8 h`); terminal `t1/2 ≈ 20–24 h` (compatible with chronic once-daily dosing).
- **Critical PK/PD Gaps:** Exact human absolute oral bioavailability (`%F`), exact quantitative `Cmax` (`ng/mL`) at `2–5 mg/day`, and human unbound plasma fraction (`fu`) are not reported in public abstract/API records. Without measured MAO-B `IC50`/`Ki` and unbound `Cmax`, target engagement at tolerable doses cannot be verified.

---

## 5. Clinical Safety, Regulatory & Commercial Verification
- **Clinical Safety:** Across 5 completed Phase 1/2 trials (`NCT00857883`, `NCT00976105`, `NCT01195792`, `NCT01366573`, `NCT01738867`), GSK-1521498 was well tolerated up to `100 mg` single dose (`PMID:21610207`) and `5 mg/day` for 28 days (`PMID:23147384`). No hepatotoxicity/LFT signals, no deleterious mood/anxiety effects, and no hERG/QT-driven discontinuation were reported. Development stalled due to lack of Phase 2 efficacy on body weight, fat mass, and binge-eating scores (`PMID:23147384`), not acute toxicity.
- **CAS & Availability:** Verified **CAS `1007573-18-3`** (`CID 24737629`, UNII `W0UTB622GK`). **Not FDA/EMA-approved and not available OTC**; discontinued clinical asset (Max Phase 2), available only as a specialty research chemical.

---

## 6. Recommended Next Validation Steps
1. Biochemical **MAO-B (`UniProt:P27338`) and MAO-A `IC50`/`Ki` assay** (`nM–µM` range) to verify whether true enzymatic inhibition matches `-11.948 kcal/mol` docking.
2. **Molecular dynamics (`>=100 ns`)** on `CHEMBL2039` to assess pose stability near `ILE199_A` and `FAD`.
3. Extract full human `%F`, `Cmax`, and `fu` from GSK clinical study reports (`NCT00857883`, `NCT01195792`) to check unbound `Cmax / IC50(MAO-B)` vs. MOR `EC50` (`7.10 ng/mL`).