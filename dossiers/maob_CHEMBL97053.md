### Identity & Structural Profile
- **Compound**: `CHEMBL97053` (PubChem `CID 275907`, SMILES `CC1(C)N=C(N)N=C(N)N1c1ccc(CCc2ccc(S(=O)(=O)F)cc2)cc1`).
- **Target & Docking**: MAO-B (`maob`), consensus docking `-11.983 kcal/mol` near `CYS172_A, FAD600_A` (MD not run).

### Live ChEMBL, PubChem & Medicinal Chemistry Audit
- **Irreversible Warhead + Nanomolar Antifolate Cytotoxicity**: Triggers 6 reactive electrophile alerts (**`BMS:sulfonyl_halide`**, **`Glaxo:R2 Acid halides`**, **`Glaxo:R22 P/S Halides`**, **`MLSMR:acid halide`**, **`MLSMR:P/S halide`**) for the reactive phenyl **sulfonyl fluoride (`-SO2F`)** irreversible covalent protein-labeling warhead. Furthermore, ChEMBL `non_nm_activities` (`CHEMBL1125208`) confirms Baker's antifolate irreversible **Dihydrofolate reductase (DHFR) inhibition (`Log 1/C = 7.41` -> `~38.9 nM`)**, posing severe myelosuppression, mucositis, and promiscuous covalent toxicity (`0` PubMed MAO-B hits).

### Verdict: REJECTED_CLINICAL_SAFETY
Reactive aryl sulfonyl fluoride covalent trap (`BMS:sulfonyl_halide`) paired with `~39 nM` DHFR antifolate toxicity (`CHEMBL1125208`).