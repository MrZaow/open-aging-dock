<!-- task_key=sar_panel:15pgdh_CHEMBL17533 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## 1. Parent Hit Profile & Binding-Site Context

- **Candidate:** `CHEMBL17533` (`15pgdh_CHEMBL17533`) | **PubChem CID:** `14548135`
- **IUPAC:** `1,1,1-trifluoro-N-[3-(quinolin-2-ylmethylsulfanyl)phenyl]methanesulfonamide`
- **SMILES:** `O=S(=O)(Nc1cccc(SCc2ccc3ccccc3n2)c1)C(F)(F)F`
- **Physicochemical Profile:** MW `398.4`, XLogP `4.4`, HBD `1`, HBA `8`, TPSA `92.7`, Rotatable Bonds `5`
- **Computational Anchor:** Consensus docking `-10.133 kcal/mol`, MD verdict `STABLE_BINDER`
- **15-PGDH Pocket Residues:** `ASN95_A`, `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `NAD302_A`

Structurally, `CHEMBL17533` is a biaryl-linked trifluoromethanesulfonamide comprising a hydrophobic **2-(methylsulfanyl)quinoline** tail and a **meta-substituted phenyl triflamide** (`-NHSO2CF3`) polar headgroup (`pKa ~4–5` typical for aryl triflamides). In 15-PGDH, `LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, and `ILE194_A` form the hydrophobic substrate tunnel that accommodates the quinoline and central phenyl ring, while `GLN148_A`, `ASN95_A`, `GLY184_A`, and the `NAD302_A` cofactor region define the polar catalytic/sub-pocket interface where the acidic triflamide NH and sulfonyl oxygens anchor.

---

## 2. Matched Commercially Purchasable SAR Panel

All analogs below preserve the `2-(quinolin-2-ylmethyl-X)phenyl` core and were verified in PubChem with active commercial vendors and CAS registry numbers.

| Role | Name / ID | PubChem CID (ChEMBL) | CAS | MW / XLogP | Structural Delta vs. `CHEMBL17533` | Verified Vendors (PubChem) | Mechanistic Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL17533` | `14548135` (`CHEMBL17533`) | `—` | `398.4` / `4.4` | Reference: `-CH2S-`, *m*-`NHSO2CF3` | Literature/Catalog | Baseline (`-10.133 kcal/mol`, `STABLE_BINDER`) |
| **Analog 1** | **Ritolukast** (`Wy-48252`) | `60539` (`CHEMBL17344`) | `111974-60-8` | `382.4` / `3.9` | Linker bioisostere: `-CH2S-` → `-CH2O-` | `24` (BOC Sciences, Molport, BLD Pharm, CymitQuimica, AbaChemScene) | Tests C–S vs. C–O dihedral angle & `MET143_A`/`LEU139_A` packing |
| **Analog 2** | **SR 2640** | `128355` (`CHEMBL18132`) | `105350-26-3` | `370.4` / `5.3` | `-CH2O-` linker; `-NHSO2CF3` → *o*-carboxyaniline (`-NH-Ph-2-COOH`) | `30` (BenchChem, Smolecule, eNovation, Biorbyt) | Tests planar carboxylate vs. tetrahedral triflamide at `GLN148_A`/`NAD302_A` |
| **Analog 3** | **CGP 57698** | `9888588` (`CHEMBL178221`) | `168082-74-4` | `424.5` / `4.0` | `7-F`-quinoline; `-CH2O-` linker; `-NHSO2CF3` → `-NHCOCH2C(Et)2COOH` | `5` (MedChemexpress MCE, Adooq, BenchChem, RR Scientific) | Probes `7-F` quinoline electronics & gem-diethyl steric tolerance (`ILE190_A`/`ILE194_A`) |
| **Analog 4** | **Wy 45911** | `129110` (`CHEMBL287012`) | `105785-61-3` | `380.4` / `2.3` | `-CH2O-` linker; `-NHSO2CF3` → `-N(OH)CO(CH2)2COOMe` | `2` (RR Scientific, BenchChem) | Replaces acidic triflamide NH with *N*-hydroxy-ester (`ΔXLogP = -2.1`) |
| **Analog 5** | `3-(quinolin-2-ylmethoxy)aniline` | `13688376` (`—`) | `105326-65-6` | `250.29` / `3.0` | `-CH2O-` linker; deletes `-SO2CF3` (`-NH2`) | `11` (Mcule, Chem-Space, 10X CHEM, AKos, Debye) | Quantifies triflamide warhead contribution on the intact *meta* core |
| **Neg. Control** | `4-(quinolin-2-ylmethoxy)aniline` | `2747569` (`—`) | `105326-95-2` | `250.29` / `3.0` | `-CH2O-` linker; *meta* → *para* shift + deletes `-SO2CF3` | `32` (AbaChemScene, MolCore, CymitQuimica, Smolecule) | Blocks key *meta* polar contact (`GLN148_A`/`ASN95_A`) & misaligns exit vector |

*(Note: If an exact `-CH2S-` thioether negative control is desired alongside `2747569`, `3-(quinolin-2-ylmethylsulfanyl)aniline`, PubChem CID `14548128`, `AKOS017685233`, MW `266.4`, XLogP `3.5`, is also listed via AKos Consulting & Solutions.)*

---

## 3. Canonical SMILES Reference

- **CID `60539` (Ritolukast):** `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NS(=O)(=O)C(F)(F)F`
- **CID `128355` (SR 2640):** `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NC4=CC=CC=C4C(=O)O`
- **CID `9888588` (CGP 57698):** `CCC(CC)(CC(=O)NC1=CC(=CC=C1)OCC2=NC3=C(C=CC(=C3)F)C=C2)C(=O)O`
- **CID `129110` (Wy 45911):** `COC(=O)CCC(=O)N(C1=CC(=CC=C1)OCC2=NC3=CC=CC=C3C=C2)O`
- **CID `13688376`:** `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)N`
- **CID `2747569` (Negative Control):** `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=C(C=C3)N`

---

## 4. Testable SAR Hypothesis & Predicted Potency Cliff

1. **Primary Polar Anchor Cliff (Triflamide Acidic NH/SO2 vs. Neutral Aniline/Ester):**
   The strongly polarized triflamide (`-NHSO2CF3`) in `CHEMBL17533` (`CID 14548135`) and **Ritolukast** (`CID 60539`) provides both a low-pKa hydrogen-bond donor/anionic nitrogen and two tetrahedral `S=O` acceptors oriented at the *meta* vector toward `GLN148_A`, `ASN95_A`, and the `NAD302_A` cofactor interface. **Hypothesis:** Removing `-SO2CF3` (`CID 13688376`) or simultaneously shifting to the *para* vector (`CID 2747569`, negative control) will produce a **>=10–50-fold potency cliff** (loss of biochemical 15-PGDH IC50 and thermal stabilization) despite retaining the quinoline-aryl hydrophobic anchor (`LEU139_A`, `ALA140_A`, `MET143_A`, `LEU191_A`).
2. **Thioether vs. Ether Linker Geometry (`CHEMBL17533` vs. `CID 60539`):**
   Because C–S (`~1.8 Å`, tighter C–S–C angle) differs from C–O (`~1.4 Å`, wider C–O–C angle), **Ritolukast** (`CID 60539`, `XLogP 3.9` vs. `4.4`) tests whether `MET143_A`/`LEU139_A` hydrophobic S-packing and hinge geometry are strictly required for the `-10.133 kcal/mol` pose or whether the ether linker maintains equipotent binding with improved solubility (`ΔTPSA = -16`, `ΔXLogP = -0.5`).
3. **Acidic Isostere & Steric Tunnel Tolerance (`CID 128355` vs. `CID 9888588` vs. `CID 129110`):**
   - If the pocket requires an **acidic negative charge** near `GLN148_A`/`NAD302_A`, carboxylate isosteres **SR 2640** (`CID 128355`) and **CGP 57698** (`CID 9888588`) will retain partial 15-PGDH inhibition whereas the neutral methyl ester **Wy 45911** (`CID 129110`) will drop sharply.
   - Conversely, if the `ILE190_A`/`ILE194_A`/`GLY184_A` subpocket is sterically tight around the *meta* substituent, **Ritolukast** (`CID 60539`, compact `-NHSO2CF3`) will markedly outperform both the bulky *o*-phenylcarboxylate (`CID 128355`) and gem-diethyl chain (`CID 9888588`), directly defining the steric boundary of the polar subpocket.

**Recommended Assay Sequence:** Screen `60539`, `128355`, `9888588`, `129110`, `13688376`, and negative control `2747569` at 8-point dose-response (`100 µM` down to `50 nM`) in an NAD+-coupled recombinant human 15-PGDH fluorescence/absorbance assay (`PGE2` substrate + `NAD+`) with orthogonal DSF (`ΔTm`) confirmation.