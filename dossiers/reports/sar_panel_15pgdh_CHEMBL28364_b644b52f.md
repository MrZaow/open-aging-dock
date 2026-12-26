<!-- task_key=sar_panel:15pgdh_CHEMBL28364 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# SAR Follow-Up Panel: `CHEMBL28364` vs. 15-PGDH (`15pgdh`)

## 1. Parent Scaffold & Structural Binding Rationale
- **Candidate**: `CHEMBL28364` | **PubChem CID**: `13079670` | **CAS**: `61439-49-4` | **Commercial Vendors**: Yes (PubChem)
- **SMILES**: `O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1` (`4-{[([1,1'-Biphenyl]-4-yl)methyl]amino}benzoic acid`)
- **Docking / MD Profile**: Consensus `-10.168 kcal/mol`, MD verdict `STABLE_BINDER`
- **Pocket Architecture (`15pgdh`)**:
  - **Polar / Catalytic-Cofactor Anchor (`SER138_A`, `GLN148_A`, `THR246_A`, `NAD302_A`)**: The *para*-aminobenzoic acid (PABA) carboxylate is positioned to form bidentate H-bonds / electrostatic interactions with the catalytic `SER138_A`–`GLN148_A`–`THR246_A` triad near the `NAD302_A` cofactor nicotinamide/ribose interface.
  - **Linker & Hinge Region (`PRO183_A`, `GLY184_A`)**: The flexible `sp3` `-NH-CH2-` bridge allows the PABA ring and biphenyl axis to adopt an out-of-plane twist that threads past the `PRO183_A`–`GLY184_A` turn while preserving secondary amine H-bond donation.
  - **Distal Hydrophobic Channel (`LEU139_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`)**: The linear 4-biphenylyl tail fills the elongated lipophilic substrate channel, engaging edge-to-face / π-stacking with `PHE185_A` and van der Waals packing against `LEU139_A`, `ILE190_A`, and `LEU191_A`.

> **Public Data Context**: Pre-fetched ChEMBL (`0` nM records) and ClinicalTrials (`0`) queries returned no prior 15-PGDH bioactivity annotations for `CHEMBL28364`, making this an unannotated catalog hit requiring prospective SAR triage.

---

## 2. Verified Commercially Purchasable Matched SAR Panel

All compounds below are verified in PubChem with active **Chemical Vendors** listings (`vendors: true`).

| Role | PubChem CID | CAS / ChEMBL | Name & SMILES | MW / XLogP / TPSA | Structural Perturbation & Vector |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent Hit** | `13079670` | `61439-49-4` / `CHEMBL28364` | `4-{[([1,1'-Biphenyl]-4-yl)methyl]amino}benzoic acid`<br>`O=C(O)c1ccc(NCc2ccc(-c3ccccc3)cc2)cc1` | 303.4 / 4.6 / 49.3 Å² | Reference (`-10.168 kcal/mol`, `STABLE_BINDER`) |
| **Analog 1 (Linker)** | `4590482` | `—` / `CHEMBL3127026` | `4-(4-Biphenylylcarbonylamino)benzoic acid`<br>`O=C(O)c1ccc(NC(=O)c2ccc(-c3ccccc3)cc2)cc1` | 317.3 / 3.9 / 66.4 Å² | `-NH-CH2-` → planar `-NH-C(=O)-` amide; tests `sp2` linker rigidity & HBA near `GLY184_A`/`PRO183_A` |
| **Analog 2 (Extended Tail)** | `13079672` | `61439-56-3` / `CHEMBL443252` | `4-({[4-(Benzyloxy)phenyl]methyl}amino)benzoic acid`<br>`O=C(O)c1ccc(NCc2ccc(OCc3ccccc3)cc2)cc1` | 333.4 / 4.4 / 58.6 Å² | Biphenyl → `4-PhCH2O-Ph` (`-OCH2-` spacer); tests channel length/bend tolerance at `ILE190_A`/`LEU191_A` |
| **Analog 3 (Fused Tail)** | `962257` | `—` / `—` | `4-(Naphthalen-1-ylmethylamino)benzoic acid`<br>`O=C(O)c1ccc(NCc2cccc3ccccc23)cc1` | 277.3 / 4.2 / 49.3 Å² | 4-Biphenylyl → fused `1-naphthyl`; tests lateral width vs. linear reach along `PHE185_A`/`LEU139_A` |
| **Analog 4 (CF3 Cap)** | `20336006` | `64518-80-5` / `—` | `4-((4-(Trifluoromethyl)benzyl)amino)benzoic acid`<br>`O=C(O)c1ccc(NCc2ccc(C(F)(F)F)cc2)cc1` | 295.26 / 3.8 / 49.3 Å² | Terminal phenyl → `4-CF3` bioisostere; tests distal aryl π-stacking vs. lipophilic volume |
| **Analog 5 (Truncated)** | `853546` | `61439-54-1` / `CHEMBL32051` | `4-(Benzylamino)benzoic acid`<br>`O=C(O)c1ccc(NCc2ccccc2)cc1` | 227.26 / 2.7 / 49.3 Å² | Terminal phenyl deletion (minimal pharmacophore); isolates contribution of distal ring to binding |
| **Negative Control** | `10658964` | `—` / `—` | `N-[(4-phenylphenyl)methyl]aniline`<br>`c1ccc(-c2ccc(CNc3ccccc3)cc2)cc1` | 259.3 / 4.8 / 12.0 Å² | **Des-carboxylate deletion** (`-C(=O)O` → `-H`); abolishes `SER138_A`/`GLN148_A`/`THR246_A` polar anchor |

*(Assay note: `Ethyl 4-{[([1,1'-biphenyl]-4-yl)methyl]amino}benzoate`, PubChem CID `13079671`, CAS `61439-48-3`, `CHEMBL31984`, `vendors: true`, is also available as a steric/ester-capped biochemical-only control, whereas `CID 10658964` is non-hydrolyzable and suitable for both recombinant enzyme and cell-based 15-PGDH assays.)*

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff — Carboxylate Polar Anchor (`Parent CID 13079670` vs. `Negative Control CID 10658964`)**:
   - *Hypothesis*: Removing the PABA carboxylic acid eliminates the key anionic/H-bond anchor engaging `SER138_A`, `GLN148_A`, and `THR246_A` adjacent to `NAD302_A`.
   - *Quantitative Prediction*: **≥30–100× loss of 15-PGDH biochemical potency** (or complete loss of inhibition up to 50–100 µM) for `CID 10658964` relative to `CHEMBL28364`, confirming that hydrophobic biphenyl binding alone is insufficient and validating specific catalytic-pocket engagement over non-specific aggregation.
2. **Distal Hydrophobic Channel & π-Stacking Cliff (`Parent` → `CID 20336006` → `CID 853546` & `CID 962257`)**:
   - *Hypothesis*: Deep engagement of `ILE190_A`, `LEU191_A`, and `PHE185_A` by the second phenyl ring drives a substantial portion of the `-10.168 kcal/mol` affinity (and reduces XLogP penalty only when compensated by dispersion/π contacts).
   - *Quantitative Prediction*: Truncating the terminal phenyl (`CID 853546`, ΔXLogP = -1.9) should cause a **≥10-fold potency drop**. If `4-CF3` (`CID 20336006`) retains activity within ~2–5× of parent while `CID 853546` collapses, the distal subpocket is governed primarily by hydrophobic space-filling; if both `CID 20336006` and `1-naphthyl` (`CID 962257`) lose >10× potency, an extended, collinear biaryl π-interaction with `PHE185_A` is required.
3. **Linker Geometry & Flexibility (`Parent` vs. `CID 4590482` and `CID 13079672`)**:
   - *Hypothesis*: The `sp3` `-CH2-` dihedral allows the biphenyl axis to adjust to the `PRO183_A`/`GLY184_A` constriction without clashing.
   - *Quantitative Prediction*: Rigidifying the linker to a planar conjugated amide (`CID 4590482`) tests whether reduced conformational entropy and an extra carbonyl acceptor near `GLY184_A`/`NAD302_A` improve potency (or impose a steric clash via enforced planarity). Extending the tail via `-OCH2-` (`CID 13079672`) tests upper-channel depth tolerance beyond `LEU191_A`.

---

## 4. Recommended Assay Execution Sequence
1. **Tier-1 Biochemical Screen (Recombinant h15-PGDH + NAD⁺, fluorometric/LC-MS PGE₂ oxidation)**: Run 8-point dose-response (`0.03–100 µM`, detergent-containing buffer e.g. 0.01% Triton X-100 to rule out colloidal aggregation given XLogP 4.6–4.8) across all 7 compounds (`13079670`, `4590482`, `13079672`, `962257`, `20336006`, `853546`, `10658964`).
2. **Decision Gate**: Confirm ≥10× dynamic range between `CID 13079670` and `CID 10658964`, and identify whether linker rigidification (`CID 4590482`) or channel extension (`CID 13079672`) improves ligand efficiency (LE / LipE) prior to cell-based PGE₂ rescue assays.