## Target & Candidate Overview
- **Target**: `ephx2` (Human Soluble Epoxide Hydrolase / sEH, UniProt `P34913`, ChEMBL `CHEMBL2409`)
- **Candidate**: `MK-0557` (`BROAD_02802`, ChEMBL `CHEMBL595573` / `CHEMBL4591460`, PubChem CID `11491176`, CAS `328232-95-7`)
- **Clinical Phase**: `Phase 3` (Merck oral program, 1 mg/day × 52 weeks across 1,661 adults, NCT00092859)

## Computational Funnel Results
- **Docking & Dual Rescoring (`enrich_finalists`)**:
  - Multi-conformation AutoDock Vina consensus: `-11.51 kcal/mol` (`8QZD`: `-11.00 kcal/mol`, `8S77`: `-12.02 kcal/mol`)
  - Vinardo rescore: `-7.841 kcal/mol` | Dual consensus: `-9.42 kcal/mol`
  - Ligand Efficiency: `LE = 0.367` (`30` heavy atoms) | Lipophilic Ligand Efficiency: `LLE = 4.47`
  - Negative control amide N-methylation (`NEG_N_methyl_amide_blocker`): drops Vina affinity by `+1.16 kcal/mol` (`-9.848 kcal/mol`), supporting active amide NH engagement.
- **Boltz-2 Independent 3D Co-Folding (Wave 2, Colab Tesla T4)**:
  - `binder_probability = 0.778` (**77.8%**)
  - `ipTM = 0.9805` | `ligand_ipTM = 0.9805` | `complex_pLDDT = 0.9659` | `confidence_score = 0.9688`
  - Predicted potency: `affinity_pred_logIC50_uM = -0.7767` (~167 nM)
- **Explicit-Water TIP3P MD Validation (`310 K`, `150 mM NaCl`, PME, Colab Tesla T4)**:
  - `50 ps` screening (`8S77`, Apple M1): `STABLE_BINDER`, `RMSD = 1.045 A`, `100%` contacts, `-41.69 kcal/mol`
  - **`5 ns` (`5000 ps`, `replicates=1`, `8S77`, OpenCL Tesla T4)**:
    - **Verdict**: **`MARGINAL_EXPLICIT`** (missed the strict `<= 3.000 A` gate by `0.005 A`)
    - `rmsd_mean_A = 3.005 ± 0.522 A` | `rmsd_last1ns_mean_A = 3.117 A` | `rmsd_final_A = 3.469 A` | `rmsd_max_A = 3.999 A`
    - `contact_persistence_pct = 100.0%` (`48.2` contacts/frame)
    - `hbond_occupancy_pct = 100.0%`: locked on catalytic triad/pocket residues **`TYR383_A` (100.0%)**, `GLN384_A` (40.0%), **`HIS524_A` (37.0%)**, `MET419_A` (18.0%), **`TYR466_A` (12.0%)**
    - **OBC2 MM-GBSA**: `-36.03 ± 3.71 kcal/mol`

## Verified Pharmacology, ADMET & Clinical Safety
- **Clinical Human Tolerability**: In the multicenter randomized double-blind placebo-controlled Phase 3 obesity trial (**Erondu et al., *Cell Metabolism* 2006, PMID:17011500; ClinicalTrials.gov NCT00092859**), oral MK-0557 (`1 mg/day` for 52 weeks in `1,661` overweight/obese adults) was well tolerated with an acceptable chronic safety profile; development was discontinued strictly for insufficient weight-loss efficacy rather than toxicity.
- **ADMET & MedChem (`enrich_finalists`)**: `MW 406.42`, `WLogP 3.60`, `TPSA 86.11 A^2`, `HBD 1`, `HBA 5`, `RotB 3`, `QED 0.6719`, `SA Score 3.21`, `Lipinski = 0` violations, `Veber OK`, `GI absorption = OK`, `hERG risk = FAIBLE`, zero `PAINS`/`Brenk`/`NIH` structural alerts. (`CYP` flag `ÉLEVÉ`, peripheral/low `BBB` predicted by BOILED-Egg).
- **Selectivity Caveats**:
  - Primary high-affinity human target: **Neuropeptide Y receptor Y5 (`NPY5R`)** (`IC50 = 1.26–2.1 nM`, `Ki = 1.6 nM`). Any EPHX2 repurposing evaluation must establish whether EPHX2 biochemical potency separates from or overlaps NPY5R CNS/metabolic dosing (`1 mg/day` achieved PET NPY5R saturation in humans).
  - Off-target counter-docking panel (`Vina`): comparable scores observed on `SIRT2` (`-11.718 kcal/mol`), `SIRT1` (`-11.583 kcal/mol`), and `BST-1` (`-11.157 kcal/mol`).
- **Commercial Availability**: **In stock** (`CAS 328232-95-7`, PubChem `CID 11491176`, MedChemExpress / PubChem vendors; 0 synthesis steps).

## Recommended Bench Validation Protocol (If Pursued Beyond Watchlist)
1. **3-replicate explicit-water MD check (`3 × 2 ns`)** on `EPHX2` (`8S77`) to resolve the `3.005 A` borderline relaxation vs `<= 3.0 A` stability gate.
2. **Primary biochemical assay**: Recombinant human sEH (`EPHX2`) hydrolase inhibition IC50 curve (PHOME or CMNPC fluorogenic substrate, `1 nM – 30 µM`) vs reference inhibitors `TPPU` / `AUDA`.
3. **Counter-screen**: Functional `NPY5R` radioligand/cAMP selectivity ratio + `hERG` & `SIRT1/SIRT2` biochemical counter-screen.

## Verdict
**UNCERTAIN_NEEDS_DATA**: Strong Boltz-2 (`77.8%`), clean human 52-week Phase 3 tolerability (`PMID:17011500`), `100%` pocket contacts and `100%` catalytic `TYR383` H-bond (`MM-GBSA -36.03 kcal/mol`), and in-stock availability (`CAS 328232-95-7`), **but withheld from « Prêt labo » promotion** because single-trajectory 5 ns explicit-water MD landed right on **`3.005 A` (`MARGINAL_EXPLICIT` vs `<= 3.0 A` cutoff)** and requires `3×2 ns` replicate confirmation plus experimental `EPHX2`/`NPY5R` selectivity profiling.
