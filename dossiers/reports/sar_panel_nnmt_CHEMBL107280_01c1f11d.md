<!-- task_key=sar_panel:nnmt_CHEMBL107280 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Follow-Up Panel — `CHEMBL107280` on Human NNMT

### 1. Parent Scaffold & Binding-Site Context
* **Candidate**: `CHEMBL107280` — `(E)-N-ethyl-3-[3-(trifluoromethyl)phenyl]prop-2-enamide`
* **SMILES / InChIKey**: `CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | `FCIHMGBPVMONLW-VOTSOKGWSA-N`
* **PubChem CID**: `6435514` | **MW**: `243.23` | **ALogP**: `2.85` | **PSA**: `29.10 Å²` | **HBD/HBA**: `1 / 1`
* **Consensus Docking Score**: `-8.641 kcal/mol` (`md_verdict`: `null`, `chembl_total_nM_records`: `0`)
* **NNMT Contact Shell**: `TYR20_A`, `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR204_A`, `SER213_A`, `ALA247_A`

In the NNMT nicotinamide-binding pocket, `ASP197_A` is catalytically essential for substrate recognition alongside `SER201_A` and `SER213_A` near the carboxamide moiety, while `TYR20_A` and `TYR204_A` anchor the aromatic core via π-stacking/H-bonding within a hydrophobic shelf (`LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`). `CHEMBL107280` mimics nicotinamide via its *trans*-cinnamamide linker: the secondary amide (`-C(=O)NH-`) engages the polar `ASP197_A`/`SER201_A`/`SER213_A` triad, while the `3-CF3-phenyl` ring packs into the `TYR204_A`/`TYR20_A`/`LEU164_A` subpocket.

---

### 2. Matched SAR Analog & Negative-Control Panel

| Role | ID (ChEMBL / PubChem CID) | Catalog / CAS | SMILES | MW / ALogP / PSA / HBD | Vector Probed & Structural Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL107280` / CID `6435514` | Catalog (CAS n/a) | `CCNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | `243.23` / `2.85` / `29.10` / `1` | Reference hit (`-8.641 kcal/mol`); secondary `N`-Et amide + `3-CF3` phenyl |
| **Analog 1** (*N*-Me) | `CHEMBL107915` / CID `1527154` | `Molport-000-454-062` | `CNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | `229.20` / `2.46` / `29.10` / `1` | Truncates `N`-Et → `N`-Me (`-14 Da`) to test hydrophobic contact with `LEU164_A`/`ALA168_A` |
| **Analog 2** (*N*-H₂) | `CHEMBL107281` / CID `875015` | `Molport-002-186-211` | `NC(=O)/C=C/c1cccc(C(F)(F)F)c1` | `215.17` / `2.20` / `43.09` / `1`* | Dealkylated primary amide (`-CONH2`); tests extra H-bond donation to `SER201_A`/`SER213_A`/`ASP197_A` |
| **Analog 3** (*N*-Pr) | `CHEMBL4463227` / CID `18809007` | ChEMBL / PubChem (CAS n/a) | `CCCNC(=O)/C=C/c1cccc(C(F)(F)F)c1` | `257.25` / `3.24` / `29.10` / `1` | Homologates `N`-Et → `N`-Pr (`+14 Da`) to probe steric ceiling around `ALA198_A`/`ALA247_A` |
| **Analog 4** (*N*-cPr) | `CHEMBL151899` / CID `6434872` | ChEMBL / PubChem (CAS n/a) | `O=C(/C=C/c1cccc(C(F)(F)F)c1)NC1CC1` | `255.24` / `3.00` / `29.10` / `1` | Rigidifies `N`-Et into `N`-cyclopropyl (`-1` rot. bond) to probe vector geometry & entropic gain |
| **Analog 5** (`3-Br` swap) | `CHEMBL93233` (Cinromide) / CID `688145` | CAS `58473-74-8`; `Molport-001-792-411` | `CCNC(=O)/C=C/c1cccc(Br)c1` | `254.13` / `2.60` / `29.10` / `1` | Isosteric `3-CF3` → `3-Br` swap on intact `N`-Et core; tests `TYR204_A`/`TYR20_A` packing & polarizability |
| **Neg. Control** (*N,N*-diMe) | `CHEMBL104029` / CID `6435517` | ChEMBL / PubChem (CAS n/a) | `CN(C)C(=O)/C=C/c1cccc(C(F)(F)F)c1` | `243.23` / `2.81` / `20.31` / `0` | Exact isomer of parent (`MW 243.23`); removes amide `N-H` donor (`HBD 1→0`) & clashes at `ASP197_A`/`SER201_A` |

*\*Note: ChEMBL RDKit reports `hbd=1` for primary amide `CHEMBL107281`, though the `-NH2` group presents two donor hydrogens. If a commercial CAS-indexed secondary negative control with MolPort stock is needed alongside `CHEMBL104029`, `(E)-3-[3-(trifluoromethyl)phenyl]prop-2-enoic acid` (`CHEMBL2387748`, PubChem CID `719451`, CAS `67801-07-4`, `Molport-000-146-190`, `O=C(O)/C=C/c1cccc(C(F)(F)F)c1`, MW `216.16`) replaces the amide with an anionic carboxylate that electrostatically repels `ASP167_A`/`ASP197_A`.*

---

### 3. Testable SAR & Potency-Cliff Hypothesis
1. **H-Bond Donor Activity Cliff (`CHEMBL107280` vs. `CHEMBL104029`)**: Because `CHEMBL104029` is an exact constitutional isomer (`MW 243.23`, `ALogP 2.81` vs. `2.85`) lacking the amide `N-H` proton (`HBD = 0`, `PSA = 20.31 Å²`), its tertiary `N,N`-dimethyl amide cannot donate a hydrogen bond to `ASP197_A`/`SER201_A`/`SER213_A` and introduces steric bulk orthogonal to the carbonyl plane. **Prediction**: `CHEMBL104029` will exhibit a ≥10–30-fold potency cliff (or complete loss of NNMT inhibition up to `100 µM`) relative to `CHEMBL107280`, directly validating amide `N-H` engagement as the primary anchoring contact.
2. **N-Alkyl Vector Tolerance (`CHEMBL107281` → `CHEMBL107915` → `CHEMBL107280` → `CHEMBL151899` → `CHEMBL4463227`)**: If the `N`-ethyl group makes productive van der Waals contact with `LEU164_A`/`ALA168_A`/`ALA198_A`/`ALA247_A`, potency should rank `cPr/Et > Me ≥ NH2` (with `n-Pr` revealing the steric cutoff). Conversely, if `CHEMBL107281` (`-CONH2`) outperforms `CHEMBL107280`, the pocket prefers a compact, bidentate H-bond network like native nicotinamide.
3. **Meta-Substituent Sensitivity (`CHEMBL107280` vs. `CHEMBL93233`)**: Comparable activity between `3-CF3` (`CHEMBL107280`) and `3-Br` (`CHEMBL93233`, Cinromide) indicates tolerance for lipophilic meta-substituents in the `TYR204_A`/`TYR20_A` aromatic cleft; sharp divergence will discriminate fluorine-specific dipole interactions from pure steric/hydrophobic fill.
4. **Assay Guardrail (Michael Acceptor Check)**: All analogs retain the α,β-unsaturated cinnamamide motif; confirm reversible, non-covalent NNMT inhibition via time-dependent IC50 pre-incubation (0 vs. 60 min) and DTT/GSH thiol-trapping controls.