<!-- task_key=sar_panel:15pgdh_CHEMBL16303 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `15pgdh_CHEMBL16303` (`CHEMBL16303` / PubChem CID 44270821)

### 1. Parent Scaffold & 15-PGDH Pocket Context
- **Parent Hit:** `CHEMBL16303` (PubChem **CID 44270821**; `6-[4-(2H-tetrazol-5-yl)phenyl]-1,2,3,4,4a,5,6,7,8,8a-decahydroisoquinoline-3-carboxylic acid`, MW `327.4`, XLogP `0`, TPSA `104`).
- **Pre-fetched Pharmacology:** Originally profiled on ionotropic glutamate receptors (ChEMBL: AMPA IC50 `1.3–58.7 µM`, pChEMBL `4.23–5.89`; NMDA IC50 `98 to >100 µM`), zero clinical trials, no prior 15-PGDH literature (`pubmed_novelty: []`).
- **In Silico 15-PGDH Profile:** Consensus docking `-10.122 kcal/mol`, MD verdict `STABLE_BINDER`, contacting `SER138_A`, `TYR151_A`, `GLN148_A`, `PHE185_A`, `ALA140_A`, `LEU139_A`, `MET143_A`, `GLY184_A`, `THR246_A`, and cofactor `NAD302_A`.
- **Pharmacophore Architecture:** A rigid *cis*-decahydroisoquinoline-3-carboxylic acid headgroup (zwitterionic/H-bonding motif at C2–NH / C3–COOH) linked at C6 via a rigid *para*-phenylene spacer to an acidic 5-substituted tetrazole bioisostere.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Compound Name | PubChem CID | CAS | Structural Delta vs. `CHEMBL16303` | MW / XLogP / TPSA | Verified SMILES | Verified Commercial Vendors (PubChem XRefs) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent Hit** | `CHEMBL16303` | `44270821` | N/A | Racemic *para*-phenyltetrazole on C6 of decahydroisoquinoline-3-COOH | `327.4` / `0` / `104` | `O=C(O)C1CC2CC(c3ccc(-c4nn[nH]n4)cc3)CCC2CN1` | ChEMBL / MolGenie (reference hit) |
| **Analog 1** *(Bioisostere + CH2)* | `LY382884` | `656723` | `211566-75-5` | `(3S,4aR,6S,8aR)` stereoisomer; tetrazole → `-COOH` + `-CH2-` phenyl spacer | `317.4` / `0.7` / `86.6` | `C1C[C@H]2CN[C@@H](C[C@H]2C[C@H]1CC3=CC=C(C=C3)C(=O)O)C(=O)O` | AA BLOCKS, AbaChemScene, Adooq BioScience, Angene Chemical, BLD Pharm, BenchChem (13 vendors) |
| **Analog 2** *(Linker Flex)* | `Tezampanel` (`LY293558`) | `127894` | `154652-83-2` *(anhyd.)*; `317819-68-4` *(H2O)* | `(3S,4aR,6R,8aR)`; *para*-phenylene → flexible `-CH2CH2-` linker | `279.34` / `-0.8` / `104` | `C1C[C@H]2CN[C@@H](C[C@H]2C[C@H]1CCC3=NNN=N3)C(=O)O` | MedChemexpress MCE, BLD Pharm, ApexBio Technology, BOC Sciences, Mcule, Molport (15+ vendors) |
| **Analog 3** *(C3 Epimer)* | `LY 326325` | `15649468` | `177314-99-7` | C3 epimer of Tezampanel (`[C@H]` at C3); flexible `-CH2CH2-` linker | `279.34` / `-0.8` / `104` | `C1C[C@H]2CN[C@H](C[C@H]2C[C@H]1CCC3=NNN=N3)C(=O)O` | AbaChemScene, BOC Sciences, BenchChem, Biorbyt, MuseChem, TargetMol (6 vendors) |
| **Analog 4** *(Truncated Linker)* | `Decahydro-6-(2H-tetrazol-5-ylmethyl)-3-isoquinolinecarboxylic acid` | `14877981` | N/A | *para*-phenylene → truncated `-CH2-` linker (shorter span) | `265.31` / `-1.2` / `104` | `C1CC2CNC(CC2CC1CC3=NNN=N3)C(=O)O` | BenchChem, ChemTik, MuseChem (3 vendors) |
| **Analog 5** *(Ortho-Ether + Cl)* | `Dasolampanel` | `51049972` | `503294-13-1` | `(3S,4aR,6S,8aR)`; *para*-phenyl → *ortho*-tetrazolyl-3-chlorophenoxy ether | `377.8` / `0.2` / `113` | `C1C[C@H]2CN[C@@H](C[C@H]2C[C@H]1OC3=C(C(=CC=C3)Cl)C4=NNN=N4)C(=O)O` | AA BLOCKS, BLD Pharm, Biorbyt, Mcule, Molport, MuseChem (7 vendors) |
| **Negative Control** *(C3 Ester Cap)* | `Dasolampanel Etibutil` (`LY545694`) | `53307207` | `503291-52-9` | Exact match to **Dasolampanel** (`CID 51049972`) with C3-COOH masked as bulky 2-ethylbutyl ester | `462.0` / `4.9` / `102` | `CCC(CC)COC(=O)[C@@H]1C[C@H]2C[C@H](CC[C@H]2CN1)OC3=C(C(=CC=C3)Cl)C4=NNN=N4` | Adooq BioScience, BLD Pharm, Biorbyt, CymitQuimica, Mcule, MedChemexpress MCE (7 vendors) |

*(Optional enantiomeric/polar backup also verified in stock: `LY 215490`, CID `9817134`, CAS `150010-68-7`, 11 vendors, antipode of Tezampanel).*

---

### 3. Testable SAR Hypothesis & Predicted Potency Cliffs

1. **Primary Polar Anchor & Predicted >10–50-fold Potency Cliff (`Dasolampanel` CID `51049972` vs. `Dasolampanel Etibutil` CID `53307207`):**
   - **Hypothesis:** In the 15-PGDH SDR catalytic pocket, the C3-carboxylate of the decahydroisoquinoline headgroup forms essential electrostatic/H-bonding contacts with the catalytic **SER138_A / TYR151_A** triad and **GLN148_A / NAD302_A** nicotinamide-ribose region, while **GLY184_A / THR246_A / ALA140_A** tightly enclose the headgroup.
   - **Prediction:** Capping the C3-COOH with a branched 2-ethylbutyl ester in `Dasolampanel Etibutil` (`CID 53307207`, `HBD 3→2`, `MW +84.2 Da`, `XLogP +4.7`) simultaneously removes the anionic H-bond/salt-bridge acceptor-donor pair and introduces a severe steric clash in the buried induced-fit pocket, producing a **sharp potency cliff (>10–50× loss of inhibition, IC50 > 50–100 µM)** relative to free-acid `Dasolampanel` (`CID 51049972`) in **esterase-free recombinant 15-PGDH biochemical assays**.
   - **Assay Guardrail:** Run the negative control in purified recombinant 15-PGDH + NAD+ buffer (no serum/lysate esterases) and verify <5% hydrolysis by LC-MS to prevent prodrug conversion back to `CID 51049972`.

2. **Aromatic Tunnel Packing & Span Dependence (`CHEMBL16303` vs. `LY382884` vs. `Tezampanel` vs. `CID 14877981`):**
   - **Hypothesis:** The central *para*-phenylene ring of `CHEMBL16303` traverses the hydrophobic channel lined by **PHE185_A, LEU139_A, MET143_A, and ALA140_A**, rigidifying the vector between the C3-COOH head and the C6-tetrazole tail.
   - **Prediction:**
     - Retaining the phenyl ring while replacing the *para*-tetrazole with a *para*-carboxylate (`LY382884`, `CID 656723`) tests whether **PHE185_A** π-stacking is preserved and whether a di-carboxylate outperforms or trails the mono-carboxylate/tetrazole bioisostere.
     - Deleting the phenyl ring (`Tezampanel`, `CID 127894`, `-CH2CH2-`; and `CID 14877981`, `-CH2-`) eliminates **PHE185_A** aromatic π-stacking and increases conformational entropy; we predict a **steep potency drop (≥5–20×)** for `Tezampanel` and **complete or near-complete loss** for the shorter `-CH2-` analog `CID 14877981` if spanning both **SER138/TYR151** and **GLN148/THR246** is required.

3. **Stereochemical & Vector Sensitivity (`Tezampanel` CID `127894` vs. `LY 326325` CID `15649468`, and `Dasolampanel` CID `51049972`):**
   - **Hypothesis:** The C3 stereocenter dictates the axial/equatorial projection of the `-COOH` relative to the decahydroisoquinoline ring; comparing `Tezampanel` (`3S`, `CID 127894`) vs. `LY 326325` (`3R`, `CID 15649468`) tests chiral recognition by **SER138_A/TYR151_A**, while `Dasolampanel` (`CID 51049972`) probes *ortho* vs. *para* tetrazole presentation and *meta*-chloro tolerance near **PHE185_A / ALA140_A**.