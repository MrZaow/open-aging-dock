### Identity & Structural Profile
- **Compound**: `CHEMBL97238` (`NSC130226`, PubChem `CID 279527`, SMILES `CC1(C)N=C(N)N=C(N)N1c1ccc(CCc2ccc(S(=O)(=O)F)cc2Cl)c(Cl)c1`).
- **Target & Docking**: MAO-B (`maob`), consensus docking `-11.546 kcal/mol` near `CYS172_A, FAD600_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Covalent Warhead & Single-Digit nM Antifolate Toxicity**: Dichloro sibling of `CHEMBL97053`/`CHEMBL94669` triggering 6 reactive alerts (**`BMS:sulfonyl_halide`**, **`Glaxo:R2 Acid halides`**, **`Glaxo:R22 P/S Halides`**, **`MLSMR:acid halide`**, **`MLSMR:P/S halide`**) for its phenyl **sulfonyl fluoride (`-SO2F`)** alkylating group, combined with **single-digit nanomolar Dihydrofolate reductase inhibition (`Log 1/C = 8.33` -> `~4.68 nM` in `CHEMBL1125208`)** (`0` PubMed MAO-B hits).

### Verdict: REJECTED_CLINICAL_SAFETY
Reactive covalent sulfonyl fluoride warhead (`BMS:sulfonyl_halide`) coupled with `~4.7 nM` DHFR antifolate toxicity (`CHEMBL1125208`).