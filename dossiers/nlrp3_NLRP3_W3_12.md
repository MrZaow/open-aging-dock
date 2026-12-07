# Scientific Verification Dossier — NLRP3_W3_12 (Furo-tetrazole dimethylchromane-amide · AI De Novo)

- **Candidate ID:** `nlrp3_NLRP3_W3_12`
- **Target:** Human NLRP3 NACHT domain (`Q96P20` / `CHEMBL1741208`, Inflammaging)
- **Canonical SMILES (neutral / pH 7.4 tetrazolate):** `Cc1oc(-c2nn[nH]n2)cc1C(=O)Nc1ccc2c(c1)CCC(C)(C)O2` (pH 7.4 anion: `Cc1oc(-c2nnn[n-]2)cc1C(=O)Nc1ccc2c(c1)CCC(C)(C)O2`)
- **InChIKey:** `XJRISCARSSLKKB-UHFFFAOYSA-N`
- **Novelty Check (Live PubChem & ChEMBL, 2026-12-06):** `0` hits in PubChem (`CID 0`), sulfur-free and free of `MCC950` *s*-indacene / sulfonylurea cores (`tanMCC950 = 0.149`, max `known_actives` Tanimoto = `0.2179`).

## Physicochemical & 3D Docking Summary
- **RDKit:** `MW = 353.38`, `cLogP = 3.12`, `TPSA = 105.93 A^2`, `HBD = 2`, `HBA = 6`, `RotB = 3`, `QED = 0.7492`, `PAINS = 0`, `Brenk = 0`.
- **AutoDock Vina (exhaustiveness=12):** consensus **`-9.160 kcal/mol`** (`PASS_STRONG_HIT`, `0.08 kcal/mol` above the `-9.24` `PASS_PEARL` threshold; `7PZC+ADP = -9.531`, `7ALV+ADP = -8.790`), `min_pocket_contacts = 12` (`13` on `7PZC`), `min_polar_contacts = 2` (`4` on `7PZC`: `ASN656_A, ASP662_A, SER658_A, TYR632_A`).

## Orthogonal AI & Explicit-Water Physics Validation
1. **Boltz-2 Co-Folding (NLRP3-NACHT 545 aa + ADP, Wave 3):** `binder_probability = 53.74%` (`0.5374`), `ipTM = 0.9269`, predicted `logIC50 = -0.4757 uM` (`~334 nM`). Anchors locked `IN_POCKET`: `ALA228 = 2.77 A`, `TYR443 = 3.15 A`, `PRO352 = 3.16 A`, `ARG578 = 3.29 A`, `THR439 = 3.39 A`, `ADP = 7.38 A`.
2. **5 ns Explicit-Water MD (`7ALV + ADP`, TIP3P + 150 mM NaCl, 310 K NPT, OpenMM CUDA):** **`STABLE_EXPLICIT`** — mean ligand RMSD **`1.479 A`** (± `0.260`), last-1ns **`1.433 A`**, final **`1.354 A`**, max `2.634 A`, **`36.8` mean contacts** (`100.0%` persistence). Outperforms positive control **`MCC950`** (`STABLE_EXPLICIT`, mean `2.441 A`, last-1ns `2.668 A`, `35.4` contacts) and avoids the tail drift of prior `CHEMBL125343` (`MARGINAL_EXPLICIT`, `3.49 A` mean / `4.85-5.20 A` tail).

## Recommended Wet-Lab Assay
- THP-1 or murine BMDM macrophages (`LPS + nigericin -> IL-1beta ELISA`, 8-point dose-response) head-to-head against positive control **`MCC950`** (`IC50 ~7.5 nM`).

## Verdict
**`PROMISING_NOVEL`** — First `STABLE_EXPLICIT` novel AI De Novo finalist for OpenAgingLab NLRP3 campaign (`CID 0`, `QED 0.749`, `1.48 A` 5 ns explicit-water hold).
