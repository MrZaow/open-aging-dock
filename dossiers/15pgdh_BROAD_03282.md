### Identity & Docking Context
- **Compound**: PD-118057 (`BROAD_03282`, `CHEMBL521083`, PubChem `CID 9864959`, CAS `313674-97-4`, SMILES `O=C(O)c1ccccc1Nc1ccc(CCc2ccc(Cl)c(Cl)c2)cc1`)
- **Target**: 15-PGDH (`15pgdh`), consensus docking `-10.514 kcal/mol` engaging `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A` (no MD trajectory).

### Live ChEMBL, PubChem & Literature Evidence
- **Physicochemical Profile**: MW `386.28`, `ALogP = 6.22` (1 Ro5 violation), TPSA `49.33`, HBD `2`, HBA `2`, QED `0.53`.
- **hERG / Cardiac Ion Channel Liability**: PubMed PK/safety hits (5 articles, including `PMID 15976038`, `PMID 23840331`, `PMID 31664867`) establish PD-118057 as a selective **hERG (Kv11.1) potassium channel activator/enhancer** binding the pore helix (F619/L622) and attenuating inactivation, enhancing IKr ~45% at `3 uM` and >110% at `10 uM`. Pharmacological hERG over-activation excessively shortens cardiac action potential duration and effective refractory period, creating drug-induced Short QT Syndrome (SQTS) and re-entrant ventricular fibrillation risk.
- **ChEMBL Bioactivity & Novelty**: 11 nM activities (`sub100nm = 0`; weakest off-target hits `2000 nM` Unchecked `CHEMBL1143331`, `11220.2 nM` KAT2A `CHEMBL1201862`, `15848.9 nM` TDP1), 0/43 active PubChem assays, and `0` PubMed co-occurrences with 15-PGDH/HPGD. Beaker PAINS `0` (`MLSMR:vinyl michael acceptor1` alert).

### Verdict: REJECTED_CLINICAL_SAFETY
Unacceptable mechanism-based cardiac electrophysiology hazard (potent hERG/Kv11.1 activation / Short QT arrhythmia risk) combined with excessive lipophilicity (`ALogP 6.22`) precludes chronic systemic 15-PGDH repurposing.