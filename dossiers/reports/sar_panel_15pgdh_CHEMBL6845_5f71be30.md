<!-- task_key=sar_panel:15pgdh_CHEMBL6845 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `CHEMBL6845` (`15pgdh_CHEMBL6845`)

## 1. Parent Candidate Summary
- **Candidate**: `CHEMBL6845` | **PubChem CID**: `10521037` | **Target**: 15-PGDH (`15pgdh`)
- **SMILES**: `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1`
- **Physicochemical Profile**: MW `339.3`, XLogP `2.9`, HBD `1`, HBA `5`
- **Prior Modeling & Public Bioactivity**: Consensus docking `-9.914 kcal/mol` (`STABLE_BINDER`); pocket contact residues `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD301_A`. Public ChEMBL bioactivity is limited to weak micromolar inhibition of PTP1B (`CHEMBL335`, `IC50 = 9000 nM`, pChEMBL `5.05`) and tPA (`CHEMBL1873`, `IC50 = 24000 nM`, pChEMBL `4.62`), with zero prior 15-PGDH literature or clinical trial records.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

Because the parent `2-butenyl-1,2,4-oxadiazolidine-3,5-dione` literature series (`CHEMBL6845` / `CHEMBL117243`) is not directly stocked under PubChem Chemical Vendors, the panel pairs **(a)** commercially stocked `1,2,4-oxadiazolidine-3,5-dione` warhead-matched analogs, **(b)** `meta`-arylmethoxy `1,3-thiazolidine-2,4-dione` (TZD) cyclic-imide bioisosteres, **(c)** a `3-(pyridin-2-ylmethoxy)phenyl` `(E)`-alkenyl carboxylate analog, and **(d)** an `N`-alkylated TZD negative control. All 6 compounds are verified under PubChem `Chemical Vendors` (`SourceCategory`).

| Role | Compound / Catalog ID | PubChem CID | CAS | Verified SMILES | MW / XLogP / HBD | Structural Variation vs `CHEMBL6845` |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **Parent** | `CHEMBL6845` *(Ref)* | `10521037` | N/A | `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccn2)c1` | 339.3 / 2.9 / 1 | `1,2,4-Oxadiazolidine-3,5-dione` + `(E)`-butenyl + `3-(2-pyridylmethoxy)phenyl` |
| **Analog 1** *(Warhead match, hydrophobic tail)* | `CHEMBL475053` / TargetMol `T68243` *(Na+ salt; free acid CID `44572095`)* | `44572094` *(salt)* / `44572095` *(acid)* | `955925-61-8` | `CC1=C(C(=CC=C1)C)C2=CC=CC(=C2)COC3=CC=C(C=C3)CN4C(=O)NC(=O)O4` *(free acid)* | 402.4 / 5.0 / 1 *(free acid)* | Retains exact `1,2,4-oxadiazolidine-3,5-dione`; replaces butenyl/2-pyridyl with `para`-benzyl + `(2',6'-dimethylbiphenyl-3-yl)methoxy` |
| **Analog 2** *(Warhead match, polar tail)* | `ASP-4178` / `CHEMBL3900797` | `57787398` | Not listed in PubChem | `CC1=C(C=CC(=C1)OCCO)C2=CC=CC(=C2)COC3=CC=C(C=C3)CN4C(=O)NC(=O)O4` | 448.5 / 3.9 / 2 | Retains `1,2,4-oxadiazolidine-3,5-dione`; adds distal `2-hydroxyethoxy` HBD/HBA on biphenyl tail |
| **Analog 3** *(TZD bioisostere, mono-Cl)* | `CHEMBL4159299` / `AKOS002397171` | `49890666` | Not listed in PubChem | `C1=CC(=CC(=C1)OCC2=CC=C(C=C2)Cl)/C=C\3/C(=O)NC(=O)S3` | 345.8 / 4.3 / 1 | Swaps warhead to `1,3-thiazolidine-2,4-dione` (`(Z)`-benzylidene); `meta`-(4-chlorobenzyloxy)phenyl tests loss of pyridine N HBA |
| **Analog 4** *(TZD bioisostere, di-Cl)* | `CHEMBL602738` / `AKOS000542062` / `ST51191027` | `1227452` | Not listed in PubChem | `C1=CC(=CC(=C1)OCC2=C(C=C(C=C2)Cl)Cl)/C=C\3/C(=O)NC(=O)S3` | 380.2 / 4.9 / 1 | Matched-pair `2,4-dichlorobenzyloxy` expansion on Analog 3 to probe distal hydrophobic subpocket steric limits |
| **Analog 5** *(2-Pyridylmethoxy + alkenyl match)* | `(E)-3-[3-fluoro-5-(pyridin-2-ylmethoxy)phenyl]prop-2-enoic acid` | `116453692` | Not listed in PubChem | `C1=CC=NC(=C1)COC2=CC(=CC(=C2)/C=C/C(=O)O)F` | 273.26 / 2.4 / 1 | Retains exact `3-(pyridin-2-ylmethoxy)phenyl` + `(E)`-alkene; replaces cyclic dione with linear acrylic acid (`5-F` phenyl) |
| **Negative Control** *(N-blocked TZD)* | `ZINC12343722` / `STK155232` / `AKOS000333965` | `2190475` | `692281-73-5` | `C=CCN1C(=O)/C(=C\C2=CC(=CC=C2)OCC3=CC=C(C=C3)F)/SC1=O` | 369.4 / 4.6 / 0 | **N3-allyl TZD**: caps the acidic cyclic imide `N-H` (`HBD: 1 -> 0`) and projects an allyl group into the polar/cofactor pocket |

---

## 3. Testable SAR Hypothesis & Predicted Potency Cliff

### Mechanistic Pocket Model
`CHEMBL6845` exhibits a bipartite pharmacophore anchored across two distinct zones of the 15-PGDH active site:
1. **Polar / Cofactor-Adjacent Anchor (`GLN147_A`, `GLN148_A`, `GLY184_A`, `NAD301_A`)**: The acidic `1,2,4-oxadiazolidine-3,5-dione` headgroup (`N4-H` donor, `C3=O`/`C5=O` acceptors, pKa ~4–6) engages the `GLN147_A`/`GLN148_A` amide network and sits adjacent to `NAD301_A` and the `GLY184_A` backbone.
2. **Hydrophobic Channel (`LEU139_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE210_A`, `MET213_A`)**: The `(E)`-butenyl phenyl ether projects the `3-(pyridin-2-ylmethoxy)` tail down the lipophilic cleft lined by `LEU139_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE210_A`, and `MET213_A`.

### Three Testable Potency-Cliff Predictions
1. **Primary Potency Cliff (Warhead N-H Blockade — Negative Control `CID 2190475` vs `CID 49890666`/`1227452`)**:
   - *Hypothesis*: Deprotonatable / H-bond-donating cyclic imide `N-H` engagement with `GLN148_A` (and/or `NAD301_A` dipole) is essential for binding. N3-allylation in `CID 2190475` removes the sole HBD (`1 -> 0`), abolishes imide ionization, and introduces a steric clash against `GLN147_A`/`GLN148_A`/`GLY184_A`.
   - *Experimental Test*: In a 15-PGDH enzymatic inhibition assay (`NAD+` / `PGE2` turnover), `CID 2190475` is predicted to show a **>=10-fold potency cliff (or complete loss of activity up to 50 µM)** relative to its unmethylated/unalkylated `meta`-halobenzyloxy TZD peers (`CID 49890666`, `CID 1227452`).
2. **Cyclic Dione vs Acyclic Carboxylate & Pyridine-N Contribution (`CID 116453692` vs `CID 49890666`)**:
   - *Hypothesis*: Comparing `CID 116453692` (exact `3-(pyridin-2-ylmethoxy)phenyl` + `(E)`-alkenyl + acyclic `-COOH`) against `CID 49890666` (cyclic TZD + `4-Cl-benzyloxy`, lacking pyridine N) deconvolutes whether potency is driven primarily by the bidentate cyclic dione carbonyls (`GLN147_A`/`GLN148_A`/`GLY184_A`) or by a specific polar contact of the `2-pyridyl` nitrogen within the cleft. Retention of activity by `CID 49890666`/`1227452` combined with weak activity of `CID 116453692` confirms the cyclic imide bidentate geometry is required; the reverse implicates `2-pyridyl` selectivity.
3. **Hydrophobic Cleft Expansion & Polarity Tolerance (`CID 44572094` vs `CID 57787398`, and `CID 49890666` vs `CID 1227452`)**:
   - *Hypothesis*: `CID 44572094` and `CID 57787398` test whether the `1,2,4-oxadiazolidine-3,5-dione` warhead tolerates a rigidified `para`-benzyl biphenyl tail in the `LEU139_A/MET143_A/ILE190_A/LEU191_A/ILE210_A/MET213_A` channel, while `CID 57787398` probes whether a terminal `2-hydroxyethoxy` group improves solubility (`XLogP 3.9` vs `5.0`) without incurring a desolvation penalty in that hydrophobic pocket.