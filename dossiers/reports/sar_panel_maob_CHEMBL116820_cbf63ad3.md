<!-- task_key=sar_panel:maob_CHEMBL116820 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

### 1. Parent Anchor & Pocket Context (`maob_CHEMBL116820`)

- **Parent**: `CHEMBL116820` (`CID 10595449`; `C23H20N2O3`, MW `372.4`, XLogP `3.9`, TPSA `58.6`, HBD `1`, HBA `3`, RotBonds `3`).
- **Scaffold Architecture**: Linear three-module rod (~14 Å) comprising a twisted *o*-toluoyl cap (`2-methylbenzoyl`), a *para*-aminobenzoyl linker (`1,4-phenylene-NH-C(=O)-`), and a `2,3-dihydro-1,4-benzoxazine` bicyclic heterocycle.
- **Consensus Docking**: `-12.178 kcal/mol` in the bipartite **MAO-B** active site (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `LEU171_A`, `PHE343_A`, `TYR326_A`, `TYR398_A`, `TYR435_A`).
- **Known Off-Target Baseline (ChEMBL `CHEMBL1129629`)**: Weak vasopressin receptor antagonism (`V1a` IC50 = `7700.0 nM`; `V2` IC50 = `4100.0 nM`), providing a built-in selectivity counter-screen benchmark.

---

### 2. Matched SAR Follow-Up Panel (5 Purchasable Analogs + 1 Negative Control)

All 6 follow-up compounds have verified **PubChem Chemical Vendors** listings (catalog/supplier IDs noted where indexed in PubChem).

| Role | PubChem CID | ChEMBL / CAS / Catalog IDs | Structural Delta vs. Parent (`CID 10595449`) | MW / XLogP / TPSA | HBD / HBA | Canonical SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `10595449` | `CHEMBL116820`, `BDBM50052923` | Reference (`2-Me-Ph` / `1,4-Ph` / `benzoxazine`) | `372.4` / `3.9` / `58.6` | `1` / `3` | `CC1=CC=CC=C1C(=O)NC2=CC=C(C=C2)C(=O)N3CCOC4=CC=CC=C43` |
| **Analog 1** (Cap bioisostere) | `31921207` | `EOS87915`, `AKOS034244010`, `Z367534340` | `2-Me-Ph` → `2-furyl` (keeps `benzoxazine` core) | `348.4` / `2.9` / `71.8` | `1` / `4` | `C1COC2=CC=CC=C2N1C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CO4` |
| **Analog 2** (Core O→CH2 + des-Me) | `10642000` | `CHEMBL333139`, `ZINC10461620`, `BDBM50052940` | `2-Me-Ph` → `Ph` + `benzoxazine O` → `CH2` (`THQ`) | `356.4` / `4.2` / `49.4` | `1` / `2` | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CC=C4` |
| **Analog 3** (Ortho-Cl twist) | `2981363` | `CHEMBL118660`, `BDBM50052935` | `2-Me` → `2-Cl` + `benzoxazine O` → `CH2` (`THQ`) | `390.9` / `4.8` / `49.4` | `1` / `2` | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CC=C4Cl` |
| **Analog 4** (Double-diff THQ/furyl) | `2984025` | `CHEMBL118892`, `HMS1599D10`, `BDBM50052933` | `2-Me-Ph` → `2-furyl` + `benzoxazine O` → `CH2` (`THQ`) | `346.4` / `3.6` / `62.6` | `1` / `3` | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CO4` |
| **Analog 5** (O→S heterocycle) | `2980459` | `CHEMBL1388968`, `MLS001162976`, `HMS2817C13`, `AKOS017110439` | `2-Me-Ph` → `2-thienyl` + `benzoxazine O` → `CH2` (`THQ`) | `362.4` / `4.2` / `77.7` | `1` / `3` | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CS4` |
| **Neg. Control** (Ortho-kink) | `8105663` | `CHEMBL119291`, CAS `137979-52-3`, `EBC-07237` | `1,4-Ph` → `1,2-Ph` regioisomer of `CID 10642000` | `356.4` / `4.7` / `49.4` | `1` / `2` | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=CC=C3NC(=O)C4=CC=CC=C4` |

---

### 3. Testable SAR & Potency-Cliff Hypotheses

1. **Linear Rod Span & Gatekeeper Passage (Negative-Control Potency Cliff — `CID 8105663` vs. `CID 10642000`)**:
   - **Mechanism**: Shifting the linker from `1,4-` (`CID 10642000`) to `1,2-phenylene` (`CID 8105663`, identical MW `356.4`, HBD `1`, HBA `2`) induces an acute ~60° backbone kink and favors an intramolecular 6-membered `N-H···O=C` hydrogen bond (`XLogP` rises from `4.2` to `4.7`).
   - **Pocket Consequence**: The kinked geometry cannot simultaneously span the `TYR398/TYR435/PHE343` aromatic cage and the `LEU171/ILE198` entrance cavity past the narrow `ILE199/TYR326` gatekeeper, while intramolecular NH sequestration blocks polar engagement with `GLN206`/`CYS172`.
   - **Prediction**: `CID 8105663` will exhibit a ≥10–50× MAO-B IC50 potency cliff (or complete loss of inhibition up to 10 µM) relative to matched `para`-isomer `CID 10642000`.

2. **Benzoxazine Ether Oxygen vs. THQ CH2 (Double-Difference Cycle: `10595449`/`31921207` vs. `10642000`/`2984025`)**:
   - **Hypothesis**: Swapping the morpholine ether oxygen of `2,3-dihydro-1,4-benzoxazine` (`HBA 3–4`) for methylene in `THQ` (`HBA 2–3`) tests whether `CYS172_A`, `GLN206_A`, or `TYR326_A` forms a productive H-bond with the benzoxazine ring oxygen or whether lipophilic packing (`XLogP +0.3 to +0.7`) dominates.
   - **Prediction**: If benzoxazine `O` accepts a key H-bond, `CID 31921207` will outperform `CID 2984025`; if hydrophobic cavity desolvation dominates, `CID 2984025` and `CID 2980459` (`2-thienyl`, `XLogP 4.2`) will retain or improve potency.

3. **Ortho-Substituent Conformational Twist (`CID 10642000` vs. `CID 2981363`) & Ring Size (`CID 2984025` / `CID 2980459`)**:
   - **Hypothesis**: Comparing planar unsubstituted benzamide `CID 10642000` (`2-H`) against ortho-chloro `CID 2981363` (`2-Cl`, steric/dihedral mimic of parent `2-Me`) directly measures whether non-coplanar twisting of the terminal aryl ring is required for orthogonal π-stacking inside the `TYR398/TYR435/PHE343` cage or avoiding clashes with `ILE199/TYR326`, while `CID 31921207`/`2984025`/`2980459` probe 5-membered heteroaromatic steric tolerance (`furyl` vs. `thienyl`, `XLogP 2.9–4.2`).

---

### 4. Recommended Experimental Validation Sequence

1. **Primary Assay**: Human recombinant MAO-B (and MAO-A selectivity counter-screen) fluorometric Amplex Red IC50 (8-point dose-response) across all 7 compounds (`CID 10595449` + 5 analogs + `CID 8105663`).
2. **Pass/Gate Criteria**: Active parent confirmation (`IC50 ≤ 1 µM`, MAO-B/MAO-A selectivity `> 10×`), ≥10× potency loss on ortho-kinked negative control `CID 8105663` vs. `CID 10642000`, and clear SAR separation across the `2-Cl`/`2-H`/`2-furyl`/`2-thienyl` and `benzoxazine`/`THQ` axes.