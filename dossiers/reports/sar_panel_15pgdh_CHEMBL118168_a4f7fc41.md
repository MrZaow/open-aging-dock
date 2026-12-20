<!-- task_key=sar_panel:15pgdh_CHEMBL118168 | type=sar_panel | verdict=SAR_PANEL_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Matched SAR Panel — `15pgdh_CHEMBL118168`
**Docking & MD**: `consensus = -9.913 kcal/mol`, `md_verdict = STABLE_BINDER` (`RMSD = 2.158 A`).
**15-PGDH Pocket Residues**: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A`.
**Parent (`CHEMBL118168`)**: `CID 10540764` | SMILES `FC(F)(F)c1ccc(Nc2[nH]nc3c2CCCC3)cc1` | `MW 281.28` | `TPSA 40.7` | `XLogP 4.2`.
**Retrieval Basis**: ChEMBL `/similarity/{parent}/70.json` (0 non-parent hits) expanded via `/55.json` + `/40.json?limit=25` + PubChem PUG-REST.

### 1. Matched Close Analogs (ChEMBL + PubChem PUG-REST)
| ChEMBL ID | PubChem CID | Tanimoto | MW / TPSA / XLogP | Canonical / Isomeric SMILES | Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL418870` | `CID 10541884` | `64.4%` | `295.26` / `57.8` / `3.7` | `O=C1CCCc2n[nH]c(Nc3ccc(C(F)(F)F)cc3)c21` | 4-oxo-4,5,6,7-tetrahydroindazole; introduces C4 carbonyl H-bond acceptor near `GLN148_A`/`GLY184_A` (`TPSA +17.1 A^2`) |
| `CHEMBL116946` | `CID 10800984` | `54.8%` | `255.24` / `40.7` / `3.7` | `Cc1n[nH]c(Nc2ccc(C(F)(F)F)cc2)c1C` | Ring-opened 4,5-dimethylpyrazole; removes fused cyclohexyl ring to test `ILE190_A`/`ILE194_A`/`LEU191_A` packing |
| `CHEMBL118894` | `CID 10635802` | `47.9%` | `271.24` / `60.9` / `3` | `Cc1n[nH]c(Nc2ccc(C(F)(F)F)cc2)c1CO` | 4-(hydroxymethyl)-5-methylpyrazole; lowers `XLogP` (`4.2 -> 3.0`) and adds `-OH` donor near `ALA140_A`/`GLN148_A` |
| `CHEMBL4552297` | `CID 155554409` | `47.9%` | `293.29` / `37.8` / `4.2` | `FC(F)(F)c1ccc(Nc2ncc3c(n2)CCCC3)cc1` | 5,6,7,8-tetrahydroquinazolin-2-amine core-hop; swaps 5-membered pyrazole NH for 6-membered pyrimidine N acceptor |
| `CHEMBL1319025` | `CID 2112404` | `45.5%` | `228.21` / `24.4` / `2` | `FC(F)(F)c1ccc(NC2=NCCC2)cc1` | 4,5-dihydro-1H-pyrrol-2-amine truncation (PubChem vendors=True); minimal 5-membered cyclic amidine core (`MW 228.2`, `XLogP 2.0`) |

### 2. Matched Negative-Control Analog Hypothesis
- **N,N'-dimethylated amino-tetrahydroindazole (`di-N-Me` cap)**: `CN(c1ccc(C(F)(F)F)cc1)c1nn(C)c2c1CCCC2`
- **Mechanistic Basis**: Methylates both the exocyclic aniline NH and pyrazole NH (`HBD: 2 -> 0`), disrupting the bidentate H-bond donor array targeting `GLN148_A` / `GLY184_A` and introducing steric twist between the `4-CF3-Ph` and tetrahydroindazole rings.

### 3. Testable Potency-Cliff Hypothesis (`15-PGDH` Fluorometric NADH/PGE2 Panel)
- Because `CHEMBL118168` carries prior human DHODH annotation (`IC50 = 6.2 uM` in ChEMBL), testing this panel in the **15-PGDH fluorometric NADH/PGE2 enzyme assay** (Ex/Em 340/460 nm) with a DHODH counter-screen directly probes target divergence: if `CHEMBL418870` (4-oxo) or `CHEMBL4552297` (tetrahydroquinazoline) retains `15-PGDH` potency while losing DHODH inhibition, the `GLN148_A`/`GLY184_A` polar vector drives selectivity. Meanwhile, ring-opened `CHEMBL116946` and truncated `CHEMBL1319025` measure the hydrophobic contribution of the cyclohexyl ring inside `ILE190_A`/`ILE194_A`/`ILE210_A`/`MET213_A`, and the `di-N-Me` negative control tests `>=10-fold` cliff on NH removal.