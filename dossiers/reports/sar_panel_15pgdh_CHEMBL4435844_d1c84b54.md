<!-- task_key=sar_panel:15pgdh_CHEMBL4435844 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `CHEMBL4435844` vs 15-PGDH (`15pgdh`)

## 1. Parent Anchor Profile
- **Candidate**: `CHEMBL4435844` (PubChem **CID 155511477**; `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one`)
- **SMILES**: `CC1=C(C(=O)OC2=C1C=CC(=C2)OCCN3CCC4=CC=CC=C4C3)C`
- **PhysChem**: MW `349.4` | XLogP `3.7` | TPSA `38.8` | HBD `0` | HBA `4` | RotBonds `4`
- **In Silico Pose**: Consensus `-10.518 kcal/mol` (`STABLE_BINDER`) occupying the 15-PGDH cofactor-adjacent hydrophobic/polar cleft (`LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `ILE210_A`, `NAD302_A`).
- **Known Off-Target Baseline (`CHEMBL4325869`)**: ABCB1 (P-gp) `IC50 = 15,000 nM` (`pChEMBL = 4.82`); MRP1 `IC50 > 100,000 nM`.

---

## 2. Matched SAR Analog & Negative-Control Panel

| Role | Name / Structural Delta vs Parent | PubChem CID | CAS / Catalog / ChEMBL IDs | SMILES | MW | XLogP | TPSA | HBD/HBA | RotB | Vendor Check |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Parent** | `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one` | `155511477` | `CHEMBL4435844`, `BDBM50506881` | `CC1=C(C(=O)OC2=C1C=CC(=C2)OCCN3CCC4=CC=CC=C4C3)C` | 349.4 | 3.7 | 38.8 | 0 / 4 | 4 | ChEMBL ref |
| **Analog 1** *(C3-des-Me)* | `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-4-methylchromen-2-one` (deletes coumarin C3-Me) | `78793322` | `AKOS017099031` | `CC1=CC(=O)OC2=C1C=CC(=C2)OCCN3CCC4=CC=CC=C4C3` | 335.4 | 3.4 | 38.8 | 0 / 4 | 4 | PubChem Vendors: **True** |
| **Analog 2** *(THIQ → Pip)* | `4-methyl-7-(2-(1-piperidinyl)ethoxy)-2H-1-benzopyran-2-one` (deletes THIQ aryl ring + C3-Me) | `915272` | **CAS `54536-29-7`**, `CHEMBL4091054` | `CC1=CC(=O)OC2=C1C=CC(=C2)OCCN3CCCCC3` | 287.35 | 3.1 | 38.8 | 0 / 4 | 4 | PubChem Vendors: **True** |
| **Analog 3** *(Propoxy + 4-Cl-BnPip)* | `Picumast` (`7-[3-[4-[(4-chlorophenyl)methyl]piperazin-1-yl]propoxy]-3,4-dimethylchromen-2-one`) | `431850` | **CAS `39577-19-0`**, `AKOS005066633`, `CHEMBL2106970` | `CC1=C(C(=O)OC2=C1C=CC(=C2)OCCCN3CCN(CC3)CC4=CC=C(C=C4)Cl)C` | 441.0 | 4.5 | 42.0 | 0 / 5 | 7 | PubChem Vendors: **True** |
| **Analog 4** *(2-OH-propoxy HBD)* | `7-[3-(3,4-dihydro-1H-isoquinolin-2-yl)-2-hydroxypropoxy]-4-methylchromen-2-one` | `2998870` | PubChem CID verified | `CC1=CC(=O)OC2=C1C=CC(=C2)OCC(CN3CCC4=CC=CC=C4C3)O` | 365.4 | 2.7 | 59.0 | 1 / 5 | 5 | Vendor tab not queried |
| **Analog 5** *(6,7-diOMe-THIQ)* | `7-[2-(6,7-dimethoxy-3,4-dihydro-1H-isoquinolin-2-yl)ethoxy]-3,4-dimethylchromen-2-one` | `155511549` | `CHEMBL4436042` | `CC1=C(C(=O)OC2=C1C=CC(=C2)OCCN3CCC4=CC(=C(C=C4C3)OC)OC)C` | 409.5 | 3.7 | 57.2 | 0 / 6 | 6 | Vendor tab 429 (ChEMBL series) |
| **Neg Ctrl 1** *(Primary — Amide lock)* | `7-[2-(3,4-dihydro-1H-isoquinolin-2-yl)-2-oxoethoxy]-4-methylchromen-2-one` (tertiary amine → neutral amide) | `2998457` | `AKOS017002576`, `Enamine_002744`, `CHEMBL1548716` | `CC1=CC(=O)OC2=C1C=CC(=C2)OCC(=O)N3CCC4=CC=CC=C4C3` | 349.4 | 2.9 | 55.8 | 0 / 4 | 3 | PubChem Vendors: **True** |
| **Neg Ctrl 2** *(Core fragment)* | `7-(benzyloxy)-3,4-dimethyl-2H-chromen-2-one` (deletes ethyl-amine entirely) | `882800` | **CAS `129910-55-0`**, `AKOS016378878`, `CHEMBL111309` | `CC1=C(C(=O)OC2=C1C=CC(=C2)OCC3=CC=CC=C3)C` | 280.3 | 3.7 | 35.5 | 0 / 3 | 3 | PubChem Vendors: **True** |

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Basic Amine & Vector Cliff (`Neg Ctrl 1`, CID `2998457` vs Analog 1, CID `78793322`)**:
   - **Structural perturbation**: Isosteric `CH2 → C=O` oxidation converts the basic THIQ tertiary amine (`sp3` pyramidal N, protonatable at physiological pH) into a neutral, planar tertiary amide (`MW = 349.4` unchanged; `RotBonds` drops `4 → 3`; `TPSA` increases `38.8 → 55.8`).
   - **Prediction**: **>=10–30× potency cliff (loss of inhibition)** if the protonated `N+–H` or lone pair engages the polar `GLN148_A` / `NAD302_A` nicotinamide-ribose/pyrophosphate micro-environment, or if the rigidified amide carbonyl clashes with the `ILE190_A`/`LEU191_A`/`ILE194_A` hydrophobic wall. Conversely, **Neg Ctrl 2** (`CID 882800`, `CAS 129910-55-0`) isolates whether the `3,4-dimethylcoumarin` core + simple aryl ether contributes basal binding without the amine.

2. **Coumarin C3-Methyl Packing (`Analog 1`, CID `78793322` vs Parent, CID `155511477`)**:
   - **Prediction**: Deleting the C3-methyl (`349.4 → 335.4`) probes the hydrophobic subpocket formed by `LEU139_A`, `ALA140_A`, `MET143_A`, and `GLY184_A` near the `NAD302_A` cofactor. Retention within 2–3× indicates C3-Me is solvent-exposed/non-essential and unlocks simplified `4-methylcoumarin` catalog SAR; a >5× drop maps a tight hydrophobic anchor around `MET143_A`/`LEU139_A`.

3. **THIQ Aromatic π-Packing vs Basicity (`Analog 2`, CID `915272` vs Analog 1, CID `78793322`)**:
   - **Prediction**: Stripping the fused benzene ring of THIQ to piperidine (`MW 335.4 → 287.35`, `XLogP 3.4 → 3.1`) preserves the basic tertiary amine while removing aromatic π-surface. A major drop in `CID 915272` proves that hydrophobic/π packing against `ILE190_A`, `LEU191_A`, `ILE194_A`, and `ILE210_A` (or `NAD302_A` ring stacking) is required for the `-10.518 kcal/mol` stability.

4. **Linker Polarity / Exit-Vector & Off-Target Selectivity (`Analogs 3, 4, 5`)**:
   - **Analog 4 (`CID 2998870`)**: Inserts a secondary `2-OH` H-bond donor (`TPSA 59`, `HBD = 1`) to test productive H-bonding to `GLN148_A` or `NAD302_A` while reducing lipophilicity (`XLogP 2.7`).
   - **Analog 3 (`Picumast`, `CID 431850`)**: Tests 3-carbon tether tolerance and distal `4-Cl-benzyl` extension on the exact `3,4-dimethylcoumarin` core.
   - **Analog 5 (`CID 155511549` / `CHEMBL4436042`)**: Tests steric tolerance at THIQ C6/C7 (`6,7-diOMe`); critically, `CHEMBL4325869` reports ABCB1 `IC50` shifting from `15,000 nM` (parent) to `380 nM` (`~39×` stronger P-gp inhibition), serving as a built-in efflux/off-target counter-screen warning against bulky dimethoxy-THIQ substitution.

---

## 4. Recommended Assay Execution Order
1. **Primary biochemical 15-PGDH enzymatic IC50 + NAD+ competition check**: Parent (`CID 155511477`), `Neg Ctrl 1` (`CID 2998457`), `Neg Ctrl 2` (`CID 882800`), `Analog 1` (`CID 78793322`), and `Analog 2` (`CID 915272`).
2. **Follow-up expansion**: `Analog 3` (`Picumast`, `CID 431850`), `Analog 4` (`CID 2998870`), and `Analog 5` (`CID 155511549`, pending stock confirmation) + parallel ABCB1 counter-screen.