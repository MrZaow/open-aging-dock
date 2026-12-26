<!-- task_key=sar_panel:nlrp3_CHEMBL21908 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — NLRP3 NACHT Binder `CHEMBL21908`

## 1. Parent Scaffold & Target Pocket Context
- **Parent Hit:** `CHEMBL21908` (PubChem CID `10090114`) | SMILES: `Cn1c(=O)ccc2cc(COc3cccc(C4(C)CCOCC4)c3)ccc21`
- **Physicochemical Profile:** MW `363.4`, XLogP `3.9`, TPSA `38.8 Å²`, HBD `0`, HBA `3`, RotB `4`
- **In Silico Docking / MD:** Consensus `-9.509 kcal/mol`, Verdict `STABLE_BINDER`
- **NLRP3 NACHT Pocket Residues:** `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, `PHE575_A`, `PRO352_A`
- **Known Off-Target Activity:** `CHEMBL215` (5-lipoxygenase / 5-LOX) `IC50 = 440.0 nM` (`pChEMBL = 6.36`). Because `CHEMBL21908` belongs to the Zeneca/ICI 6-(phenoxymethyl)-1-methylquinolin-2(1H)-one 5-LOX inhibitor series and lacks direct catalog stock (`0` PubChem vendors), selecting purchasable matched analogs from this chemotype enables immediate experimental SAR while simultaneously deconvoluting direct NLRP3 binding from 5-LOX pathway cross-talk.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Analogs + 1 Negative Control)

| Role | Name / ID | PubChem CID | CAS | SMILES | MW / XLogP / TPSA | HBD / HBA / RotB | Verified Vendors | SAR Vector Probed |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| **Parent** | `CHEMBL21908` | `10090114` | — | `Cn1c(=O)ccc2cc(COc3cccc(C4(C)CCOCC4)c3)ccc21` | `363.4 / 3.9 / 38.8` | `0 / 3 / 4` | N/A (Synthesis/Benchmark) | Reference `STABLE_BINDER` (`-9.509 kcal/mol`) |
| **Analog 1** | **ZD-2138** (`CHEMBL20403`) | `132306` | `140841-32-3` | `CN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F` | `397.4 / 2.9 / 48.0` | `0 / 5 / 5` | MedChemExpress (`HY-169138`), Sigma-Aldrich, TargetMol, XcessBio | THP C4 `Me → OMe` + central aryl `5-F`; tests polar HBA at quaternary center & `PHE575_A` π-tuning + 5-LOX positive control |
| **Analog 2** | **ZM-230487** (`ICI-230487`) | `132998` | `155944-23-3` | `CCN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F` | `411.5 / 3.3 / 48.0` | `0 / 5 / 6` | Glixx Labs, AmBeed, Cymit Química, ABI Chem, Ambinter, AKos | Matched pair to `ZD-2138`: quinolone `N1-Me → N1-Et`; probes steric ceiling near `ALA227_A`/`ALA228_A`/`PRO352_A` |
| **Analog 3** | **Cilostamide** | `2753` | `68550-75-4` | `CN(C1CCCCC1)C(=O)CCCOC2=CC3=C(C=C2)NC(=O)C=C3` | `342.4 / 2.9 / 58.6` | `1 / 3 / 6` | Sigma-Aldrich, Calbiochem, MolPort, ABI Chem | Unmasks quinolone `N1-H` (`HBD=1`) + replaces rigid aryl-THP with flexible `O(CH2)3CON(Me)Cy`; removes 5-LOX pharmacophore |
| **Analog 4** | `4-[(4-methoxyphenoxy)methyl]quinolin-2(1H)-one` (`ZINC1428922`) | `1508968` | — | `COC1=CC=C(C=C1)OCC2=CC(=O)NC3=CC=CC=C32` | `281.3 / 2.3 / 47.6` | `1 / 3 / 4` | ChemBridge, MolPort, Vitas-M, AKos, ABI Chem | C6 → C4 attachment shift + complete THP deletion; quantifies `ΔΔG` of quaternary THP in `ILE411_A`/`LEU628_A`/`MET661_A` pocket |
| **Analog 5** | `1-Ethyl-6-methoxy-2-quinolinone` | `114297` | `63816-12-6` | `CCN1C2=C(C=CC1=O)C=C(C=C2)OC` | `203.2 / 1.9 / 29.5` | `0 / 2 / 2` | ChemBridge, MolPort, Vitas-M, AKos, ABI Chem | Minimal `N1-Et-6-OR` quinolone headgroup fragment; measures ligand efficiency (`LE`) of lactam anchor alone |
| **Neg. Control** | **ICI-211965** | `164272` | `129424-08-4` | `CCC(C1=CC(=CC=C1)OCC2=CC3=CC=CC=C3C=C2)(C4=NC=CS4)OC` | `389.5 / 5.8 / 59.6` | `0 / 4 / 7` | MedChemExpress (`HY-100148`), Adooq (`A12465`), ABI Chem, Angene | **Abolishes quinolone `C=O` H-bond acceptor** (`→` apolar naphthalene) + replaces THP with bulkier `1-OMe-1-(thiazol-2-yl)propyl` while retaining 5-LOX activity |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Negative-Control Cliff (`CHEMBL21908` / `ZD-2138` vs `ICI-211965`):**
   - *Hypothesis:* The 1-methylquinolin-2(1H)-one lactam carbonyl (`C=O`) forms a critical H-bond/electrostatic anchor with `ARG578_A` / `GLN624_A` (or Walker-A `ALA228_A` backbone NH), while the bicyclic heteroaromatic ring engages `PHE575_A` and `PRO352_A`. Replacing the quinolone-2-one with an apolar naphthalene and substituting the compact THP with a branched `1-methoxy-1-(thiazol-2-yl)propyl` group (`ICI-211965`, CID `164272`) is predicted to trigger a **>10–30-fold potency cliff** in direct NLRP3 NACHT binding (SPR/MST/nanoDSF) despite retaining potent cellular 5-LOX inhibition—cleanly separating on-target NLRP3 engagement from leukotriene-mediated inflammasome suppression.
2. **THP C4 Polarity vs Hydrophobic Packing (`ZD-2138` vs `ZM-230487` vs `CID 1508968`):**
   - *Hypothesis:* In the `ILE411_A`–`LEU628_A`–`MET661_A`–`GLU629_A` subpocket, `ZD-2138` (`CID 132306`, C4-OMe + 5-F) tests whether adding an exocyclic oxygen (`-OMe`) gains a water-mediated/direct polar contact with `GLN624_A`/`GLU629_A` or incurs a desolvation penalty (`ΔXLogP = -1.0` vs parent). Extending `N1-Me → N1-Et` (`ZM-230487`, `CID 132998`) probes steric clearance against `ALA227_A`/`PRO352_A`; a sharp drop from `ZD-2138` to `ZM-230487` indicates a tight `N1` steric wall. Complete removal of the THP ring (`CID 1508968`) and truncation to the warhead (`CID 114297`) are predicted to drop affinity ≥20-fold, confirming the THP quaternary cage drives hydrophobic shape complementarity.
3. **N1-H Lactam & Tail Flexibility (`Cilostamide`, `CID 2753`):**
   - *Hypothesis:* Unmasking `N1-H` allows direct H-bond donation to `GLU629_A` or `ALA227_A` backbone `C=O`, but replacing the rigid meta-phenoxy-THP with a flexible butyramide-cyclohexyl chain is expected to reduce entropic pre-organization and lose THP ether oxygen contacts (`10×`–`50×` potency loss unless `N1-H` compensates).

---

## 4. Recommended Experimental Assay Cascade
1. **Biophysical Target Engagement (Direct NLRP3 NACHT):** Surface Plasmon Resonance (SPR) or nanoDSF (`ΔTm`) on recombinant human NLRP3 NACHT (`10-pt` dose-response, `0.05–50 µM`, `MCC950` positive control).
2. **Cellular Inflammasome Assay:** LPS + nigericin IL-1β / caspase-1 inhibition in THP-1 macrophages (`ZD-2138` vs `ICI-211965` side-by-side) to verify that NLRP3-active quinolones suppress IL-1β independently of 5-LOX inhibition (`ICI-211965` inactive or right-shifted if purely 5-LOX-driven).