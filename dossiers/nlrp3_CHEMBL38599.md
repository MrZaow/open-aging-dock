# Primary Audit Dossier: `nlrp3_CHEMBL38599` (`CHEMBL38599`)

## 1. Verdict & Executive Summary
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **One-line summary**: Passes NLRP3 docking (`-9.922 kcal/mol`) with 0 structural alerts, but fails GPU MD rigidity (`MARGINAL_BINDER`, `RMSD = 4.233 Å`, weak `-18.29 kcal/mol` interaction) and carries a cromakalim `K_ATP`-channel analog scaffold (`CHEMBL1126379`).

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL38599` | **SMILES**: `CC1(C)Oc2ccc(C#N)cc2C2=C1OC(c1ccccc1)c1cccn12` | **InChIKey**: `HTOJULRHARTVDL-UHFFFAOYSA-N` | **PubChem CID**: `44287575`.
- **Docking & Benchmark**: Consensus score **`-9.922 kcal/mol`** exceeds the `-9.24 kcal/mol` PEARL cutoff (`AUROC 0.7192`, `EF10 1.97`). Individual conformations: `7ALV` (`2.84 Å`, `ADP702_A`) = **`-9.683 kcal/mol`**; `7PZC` (`3.9 Å`, `ADP1101_A`) = **`-10.161 kcal/mol`** (spread `0.478 kcal/mol`).
- **Binding Pocket & MD Liability**: Although docking finds `12` contacts (`1` polar) across `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `ASP662_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, `LEU628_A`, and `MET408_A`, GPU MD classifies it as **`MARGINAL_BINDER`** with high pose drift (**`md_rmsd_mean_A = 4.233 Å`**) and weak MD interaction energy (**`-18.29 kcal/mol`**). `max_tanimoto = 0.2048`.

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 354.41`, `ALogP = 4.87` (`PubChem XLogP = 3.7`), `TPSA = 47.18 Å²`, `HBA = 4`, `HBD = 0`, `RotBonds = 1`, `QED = 0.6264`, `0` Ro5 violations. Formula `C23H18N2O2`.
- **Structural Alerts**: `0` ChEMBL structural alerts.
- **Binding/PK Observations**: Complete absence of hydrogen-bond donors (`HBD = 0`) and minimal polar interactions (`1` polar contact) likely explains the weak MD interaction (`-18.29 kcal/mol`) and `4.233 Å` RMSD drift inside the polar `ADP`-adjacent NLRP3 pocket (`ARG578`, `ASP662`, `GLU629`). Lipophilicity is elevated (`ALogP 4.87`).

## 4. Live Literature, Bioassay & Off-Target Findings
- **Direct Bioactivity**: In `CHEMBL1126379` (1992, *"Pyrrole analogues of the pyrrolidinone moiety of the potassium channel activator cromakalim as relaxants of guinea pig trachealis"*), `CHEMBL38599` was synthesized as a rigidified tetracyclic pyrrole analog of **cromakalim** (an ATP-sensitive potassium channel `K_ATP` opener):
  - Guinea pig (`Cavia porcellus`, `CHEMBL369`) trachealis tone inhibition: **`IC50 > 2000.0 nM`**, low intrinsic activity = **`0.21`**.
  - `PubChem`: `2` assays recorded, `0` active; `0` direct PubMed hits by InChIKey.
- **Cousin SAR (>=70% Similarity)**: Only 1 analog >=70% in ChEMBL (`CHEMBL288006`, `74.5%` similarity), which shows stronger smooth-muscle relaxant potency (`IC50 = 1370.0 nM`, intrinsic activity = `0.8` in `CHEMBL369`).
- **Translational Caveat**: Although `CHEMBL38599` is weak (`>2 uM`) in guinea pig trachealis, its `2,2-dimethyl-2H-chromene-6-carbonitrile` pharmacophore is the canonical `K_ATP` channel activator core (cromakalim/lemakalim), warranting hemodynamic/vasodilation (`K_ATP` / Kir6.x) counter-screening if pursued, alongside solving the `4.233 Å` MD pose instability.

## 5. Audit Conclusion
`CHEMBL38599` is structurally clean (`0` alerts, `MW 354.41`, `0` Ro5 violations) and weakly active (`>2000 nM`) in its legacy smooth-muscle assay (`CHEMBL1126379`), but **`MARGINAL_BINDER` MD instability (`RMSD 4.233 Å`, `-18.29 kcal/mol`)** and lack of H-bond donors (`HBD = 0`) undermine confidence in stable NLRP3 engagement. Requires MD re-validation, SAR polarity introduction, and `K_ATP` counter-screening (`UNCERTAIN_NEEDS_DATA`).