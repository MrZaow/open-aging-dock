## Target & Candidate Overview
- **Target**: `nnmt` (Nicotinamide N-methyltransferase, `CHEMBL2346486`).
- **Candidate**: `CHEMBL107280` (N-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide), PubChem CID `6435514`, CAS `93040-60-9`, MW `243.23`, ALogP `2.85`, PSA `29.10`, RotB `3`, `ro3_pass = Y`, **QED `0.8125`**.
- **Docking Summary**: Ensemble Vina `-8.641 kcal/mol` (`conf1=-8.896`, `conf2=-8.386`, Ligand Efficiency ~`0.51 kcal/mol/HA`), `max_tanimoto=0.2639`, 13 contacts / 6 polar contacts (`ASP167_A`, `ASP197_A`, `SER201_A`, `SER213_A`, `TYR20_A`, `TYR204_A`).

## Verified ChEMBL / PubChem / PubMed Audit
- **ChEMBL & PubChem**: `0` ChEMBL nM off-target hits, `0 / 4` active PubChem assays, `0` PubMed NNMT hits.
- **Medicinal Chemistry Note**: Commercially registered (`CAS 93040-60-9`). Verify lack of covalent thiol reactivity of the secondary cinnamamide via GSH trapping and advance to **OpenMM MD** + biochemical NNMT SAH-methyltransferase IC50 assay.