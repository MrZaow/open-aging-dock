<!-- task_key=sar_panel:15pgdh_CHEMBL17818 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `15pgdh_CHEMBL17818` (15-PGDH)

### 1. Parent Reference & Binding-Pocket Context
- **Parent Candidate**: `CHEMBL17818` (**PubChem CID `13912279`**) — *N-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide*
- **SMILES**: `CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1`
- **Physicochemical Profile**: MW `341.4` | XLogP `4.0` | TPSA `63.8 Å²` | HBD `1` | HBA `4` | Rotatable Bonds `6`
- **In Silico Baseline**: Consensus docking `-9.832 kcal/mol`; MD verdict `STABLE_BINDER`
- **Pocket Architecture (`15-PGDH` + `NAD302_A`)**:
  - **Polar / Catalytic Anchor**: `SER138_A`, `GLN148_A`, and `NAD302_A` sit adjacent to the sulfonamide (`-NH-SO2-Et`) headgroup, providing H-bond donor (`NH`) and acceptor (`S=O`) anchoring.
  - **Linker & Hydrophobic Subpocket**: `ALA140_A`, `LEU139_A`, `MET143_A`, `GLY184_A`, `PHE185_A`, `LEU191_A`, and `MET213_A` form the aromatic/lipophilic channel accommodating the `1,3-phenylene-OCH2-` spacer and the `2-naphthyl` tail.

---

### 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

All panel members below were verified in PubChem with active commercial supplier listings (ChemBridge, Vitas-M, MolPort, ChemDiv, AKos, Mcule, Aurora Fine Chemicals, Ambinter, ZINC).

| Role | PubChem CID | CAS / Catalog IDs | Name & SMILES | MW / XLogP / TPSA / HBD | Verified Vendors | SAR Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `13912279` | `CHEMBL17818` *(no catalog vendor)* | *N-[3-(naphthalen-2-ylmethoxy)phenyl]ethanesulfonamide*<br>`CCS(=O)(=O)Nc1cccc(OCc2ccc3ccccc3c2)c1` | `341.4` / `4.0` / `63.8` / `1` | Reference hit | Baseline (`-9.832 kcal/mol`, `STABLE_BINDER`) |
| **Analog 1** *(Regioisomer + tail truncation)* | `17375978` | `CHEMBL5086603`, `STK475507`, `AKOS003315064`, `ZINC000017022667` | *(Ethylsulfonyl)[4-(phenylmethoxy)phenyl]amine*<br>`CCS(=O)(=O)NC1=CC=C(C=C1)OCC2=CC=CC=C2` | `291.4` / `2.7` / `63.8` / `1` | Vitas-M, AKos, MolPort, Mcule, ZINC | `1,3`→`1,4` exit-vector shift & 2-naphthyl→phenyl truncation while preserving `-NHSO2Et` |
| **Analog 2** *(Tail halogen restoration)* | `110756758` | PubChem `CID 110756758` | *N-[4-[(4-chlorophenyl)methoxy]phenyl]ethanesulfonamide*<br>`CCS(=O)(=O)NC1=CC=C(C=C1)OCC2=CC=C(C=C2)Cl` | `325.8` / `3.3` / `63.8` / `1` | Aurora Fine Chemicals | Matched pair to `17375978`; `4-Cl` restores lipophilic bulk (`PHE185_A`/`LEU191_A`/`MET213_A`) |
| **Analog 3** *(Sulfonamide S-alkyl scan)* | `669037` | **CAS `157187-49-0`**, `CHEMBL1463660`, `STK098178`, `AKOS000390401`, `ZINC000000029518` | *N-(4-phenylmethoxyphenyl)methanesulfonamide*<br>`CS(=O)(=O)NC1=CC=C(C=C1)OCC2=CC=CC=C2` | `277.34` / `2.8` / `63.8` / `1` | ChemBridge, Vitas-M, MolPort, AKos, Mcule, ChemDiv, A2B Chem | Matched pair to `17375978`; `Et`→`Me` tests steric tolerance near `NAD302_A`/`GLY184_A` |
| **Analog 4** *(Sulfonamide S-aryl scan)* | `799154` | **CAS `349397-00-8`**, `CHEMBL5074175`, `STK058176`, `AKOS000390819`, `ZINC000000304802` | *N-(4-phenylmethoxyphenyl)benzenesulfonamide*<br>`C1=CC=C(C=C1)COC2=CC=C(C=C2)NS(=O)(=O)C3=CC=CC=C3` | `339.4` / `3.7` / `63.8` / `1` | ChemBridge, Vitas-M, MolPort, AKos, Mcule, Aurora, ChemDiv | `Et`→`Ph` on sulfur (isoweight to parent); probes `SER138_A`/`PHE185_A` aryl pocket vs clash |
| **Analog 5** *(Sulfonamide S-benzyl scan)* | `1356953` | `CHEMBL5090685`, `STK021459`, `AKOS003260338`, `ZINC000001197880` | *N-[4-(benzyloxy)phenyl]-1-phenylmethanesulfonamide*<br>`C1=CC=C(C=C1)COC2=CC=C(C=C2)NS(=O)(=O)CC3=CC=CC=C3` | `353.4` / `3.8` / `63.8` / `1` | ChemBridge, Vitas-M, MolPort, AKos, Mcule, Aurora, ChemDiv | Homologated `Bn` (`-SO2CH2Ph`); tests flexible spacer off the sulfonamide core |
| **Negative Control** *(HBD knockout)* | `47214339` | **CAS `157187-50-3`** | *N-Methyl-N-[4-(phenylmethoxy)phenyl]methanesulfonamide*<br>`CN(C1=CC=C(C=C1)OCC2=CC=CC=C2)S(=O)(=O)C` | `291.4` / `2.5` / `55.0` / **`0`** | Ambinter | **Exact N-Me matched pair to Analog 3 (`669037`)**: eliminates sulfonamide `NH` donor (`HBD 1→0`) & clashes at `SER138_A`/`GLN148_A` |

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar-Anchor Cliff (`669037` vs `47214339`)**:
   - **Hypothesis**: The sulfonamide `N-H` (`pKa ~9–10`, `HBD = 1`) is indispensable for productive 15-PGDH binding because it donates a directional hydrogen bond to the catalytic/polar triad (`SER138_A` side-chain or `GLN148_A` carbonyl/amide) near `NAD302_A`, while `S=O` oxygens stabilize the pose.
   - **Prediction**: N-methylation (`CID 47214339`, `CAS 157187-50-3`, `HBD = 0`, TPSA `-8.8 Å²`) will trigger a **≥10–50× potency cliff (or complete loss of inhibition)** relative to its exact unmethylated matched pair `CID 669037` (`CAS 157187-49-0`), confirming the `NH` contact is non-dispensable rather than a nonspecific hydrophobic effect.
2. **Hydrophobic Tail & Regioisomer Vector (`17375978` vs `110756758` vs Parent `13912279`)**:
   - **Hypothesis**: The `2-naphthyl` ring of `CHEMBL17818` fills a deep lipophilic subpocket (`PHE185_A`, `LEU191_A`, `MET213_A`, `LEU139_A`, `MET143_A`), and the `1,3` (*meta*) ether geometry bends the tail away from `GLY184_A`/`ALA140_A` into that cleft.
   - **Prediction**: Truncating `2-naphthyl` to `phenyl` and shifting `1,3`→`1,4` (`CID 17375978`) will reduce affinity (`ΔXLogP -1.3`), whereas introducing `4-Cl` (`CID 110756758`, `ΔXLogP +0.6`) should partially rescue potency if the *para* vector still reaches the `PHE185_A`/`MET213_A` subpocket. Conversely, if both `17375978` and `110756758` drop steeply relative to resynthesized parent `CHEMBL17818`, the *meta* bend (`1,3`) is strictly required—justifying follow-up synthesis of the exact *meta*-benzyloxy matched pair (`CID 3675526`) and the acidic *meta*-triflamide `CHEMBL277748` (`CID 14548138`, no commercial vendor listed).
3. **Sulfonamide Steric Envelope (`669037` vs `17375978` vs `799154` vs `1356953`)**:
   - **Hypothesis**: The `S`-substituent sits at the tight interface between `SER138_A`, `ALA140_A`, `GLY184_A`, and `NAD302_A`.
   - **Prediction**: Small alkyl groups (`Me` `669037` ≤ `Et` `17375978`) will be well tolerated or favored, whereas bulky `Ph` (`799154`) or `Bn` (`1356953`) will produce a sharp steric cliff unless the `Ph`/`Bn` ring flips outward to π-stack with `PHE185_A`/`NAD302_A`.