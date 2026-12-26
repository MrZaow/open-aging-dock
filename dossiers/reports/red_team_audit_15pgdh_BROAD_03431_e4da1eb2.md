<!-- task_key=red_team_audit:15pgdh_BROAD_03431 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: Picotamide (`15pgdh_BROAD_03431` / `CHEMBL1257015`)

## Executive Verdict: `NEEDS_COUNTER_SCREEN`
Picotamide is a launched, orally active antiplatelet drug (Plactidil; CAS `32828-81-2` anhydrous, `80530-63-8` monohydrate) with a clean DILI signal and positive 2-year mortality data in diabetic peripheral artery disease (DAVID trial, PMID `15474700`). However, **zero experimental evidence** links picotamide to 15-PGDH (`HPGD`) inhibition, its primary pharmacology (`KD = 325 nM` at human platelet TP receptors) introduces **bleeding and vasoactive liabilities** at clinical doses (`600 mg BID`), and ChEMBL qHTS flags **CYP3A4 activity (`AC50 = 3.16 µM`)** and **BLM helicase (`2.8 nM`)**. Before spending GPU MD compute, a direct cell-free 15-PGDH biochemical `IC50` and selectivity counter-screen is required.

---

## 1. Novelty & Target-Engagement Challenge
- **PubMed / EuropePMC Novelty:** `pubmed_novelty` returned `0` hits; a targeted EuropePMC search (`picotamide AND (15-PGDH OR HPGD OR hydroxyprostaglandin)`) returned only 2 indirect reviews (PMID `35068281`, `22500225`) with **no experimental 15-PGDH assay data**.
- **Docking Inflation Risk:** Consensus docking (`-9.861 kcal/mol` to `SER138`/`NAD302`, Tanimoto `0.236`) relies on a rigid score for a relatively flexible bis-pyridyl isophthalamide (`MW = 376.42`, `rtb = 7`, `HBD = 2`, `HBA = 5`, `TPSA = 93.21 Å²`, `aLogP = 2.35`, `QED = 0.66`, `Ro5 violations = 0`). Both `md_verdict` and `md_rmsd_mean_A` are `null`.
- **Prostanoid Pathway Confounding:** Picotamide is an approved **dual TXA2 synthase inhibitor and TXA2/TP receptor antagonist** (`CHEMBL1835` / TP receptor; PMID `17583179`) that spares endothelial PGI2. Any downstream eicosanoid/prostanoid phenotypic readout in cells or tissue could be confounded by TXA2/PGI2 rebalancing rather than direct 15-PGDH enzymatic blockade.

---

## 2. PK Realism: Oral `%F` & Free `Cmax` vs. `IC50`
- **Clinical Dosing & PK:** Administered orally in multi-hundred-mg regimens—**300 mg TID (900 mg/day)** (PMID `18653106`, `1832611`) or **600 mg BID (1,200 mg/day)** (PMID `15474700`). Open compendia (DrugCentral/literature) report oral `%F ≈ 50%`, plasma protein binding `48–49%` (`fu ≈ 0.51–0.52`), and an `8–10 h` plasma/pharmacodynamic window requiring BID–TID dosing; explicit human Phase I numerical `Cmax` values are sparsely reported in open digital databases.
- **Potency Window vs. Primary Target:** On human platelets, `[3H]`-picotamide binds TP receptors with equilibrium `KD = 325 nM` (PMID `8032666`), radioligand `Ki ≈ 1.47–1.65 µM`, arachidonate aggregation `IC50 ≈ 18 µM`, and TXA2 synthase `IC50 ≈ 150 µM`.
- **Implication for 15-PGDH:** Achieving systemic target engagement without triggering full antiplatelet/bleeding pharmacology or requiring gram-scale daily dosing demands a biochemical 15-PGDH `IC50 << 325 nM` (ideally low nanomolar). If actual 15-PGDH `IC50` is `>10 µM`, therapeutic selectivity over TXA2/TP and CYP3A4 fails.

---

## 3. Chronic vs. Pulse Regimen Safety Profile
- **On-Target Hemorrhagic & Vasoactive Liability:** Although DAVID (`n = 1,209` T2D + PAD patients, 24 months; PMID `15474700`) showed lower 2-year all-cause mortality and fewer severe bleeds than aspirin `320 mg OD`, picotamide still impairs platelet aggregation (`ADP`, `AA`, `collagen`) and reduces fibrinogen (PMID `18653106`), and is contraindicated in active peptic ulcer or hemorrhagic diathesis. It also exhibits non-TP smooth muscle antagonism (5-HT `pA2 = 5.81`, phenylephrine `pA2 = 3.93`; PMID `9408024`; porcine renal/coronary EFS `~100–300 µM`; PMID `33929093`). For chronic or pulsed anti-aging use in older adults (often co-prescribed anticoagulants/NSAIDs), antiplatelet activity is a significant liability unless dosed far below `300–600 mg`.
- **DILI & hERG:** Clean DILI profile—ChEMBL DILIps validation (`CHEMBL1909294`) scores `0.0` (DILI-negative), and preclinical data show protection in mouse TNF/GalN lethal hepatitis (PMID `10675538`). Open ChEMBL records contain **no hERG patch-clamp `IC50`** (data gap, not verified clean in ChEMBL).
- **ChEMBL qHTS Off-Targets (`CHEMBL1201862`):**
  - **CYP3A4:** `AC50 = 3,162.28 nM` (~`3.16 µM`, plus `CYP1A2 AC50 = 15.85 µM`) — DDI risk at gram/day oral dosing.
  - **RecQ-like DNA helicase BLM:** `2.8 nM` potency in confirmatory qHTS — requires orthogonal verification/exclusion given genomic stability risks.
  - Lower-potency hits: D1 dopamine (`5.80 µM`), Pin1 (`19.01 µM`), TSH receptor (`39.81 µM`).
- **BBB Permeability:** `TPSA = 93.21 Å²` (`HBD = 2`, `MW = 376.42`) predicts limited/borderline passive BBB penetration, restricting expected exposure mainly to peripheral tissues (muscle, GI, kidney, vasculature).

---

## 4. CAS, Regulatory & Vendor Access
- **CAS:** `32828-81-2` (anhydrous); `80530-63-8` (monohydrate).
- **Access:** Commercially available from chemical vendors (e.g., MedChemExpress) and marketed regionally in Italy (Plactidil 300 mg), but **0 trials** on ClinicalTrials.gov and not FDA-approved; superseded by clopidogrel/aspirin in modern PAD guidelines (PMID `32819249`).

---

## 5. Required Gating Counter-Screens (Before GPU MD)
1. **Cell-free recombinant human 15-PGDH (`HPGD`) enzymatic `IC50`** (NAD+-dependent PGE2 oxidation, with and without detergent to rule out aggregation): **Go/No-Go threshold `IC50 < 300 nM`** to clear the `325 nM` TP receptor `KD` and `3.16 µM` CYP3A4 flag.
2. **hERG patch-clamp & CYP3A4 substrate/inhibition IC50** if biochemical 15-PGDH potency `< 1 µM` is confirmed, plus orthogonal exclusion of the `2.8 nM` BLM helicase qHTS hit.