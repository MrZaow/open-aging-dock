## Target & Candidate Overview
- **Target**: `nnmt` (Nicotinamide N-methyltransferase, `CHEMBL2346486`).
- **Candidate**: `CHEMBL36962` (2-(8-chloro-1,2,3,4-tetrahydroquinolin-6-yl)acetic acid), PubChem CID `44284966`, MW `225.67`, ALogP `2.33`, PSA `49.33`, RotB `2`, `ro3_pass = Y`, **QED `0.8124`**.
- **Docking Summary**: Ensemble Vina `-8.695 kcal/mol` (`conf1=-8.563`, `conf2=-8.826`, high LE ~`0.58`), `max_tanimoto=0.3200`, 14 contacts / 4 polar contacts spanning cofactor **`SAH301_A`**, **`ASP167_A`**, **`ASP197_A`**, **`SER201_A`**, **`SER213_A`**, and **`TYR204_A`**.

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL & PubChem**: `0` ChEMBL nM bioactivity hits, `0 / 4` active PubChem assays, `0` PubMed NNMT hits. Zero structural alerts.
- **Synthesis & Optimization**: Compact Rule-of-3 fragment ideal for growing into the nicotinamide/SAH pocket via amide/amine elaboration on the carboxylate or tetrahydroquinoline nitrogen; advance to **OpenMM MD**.