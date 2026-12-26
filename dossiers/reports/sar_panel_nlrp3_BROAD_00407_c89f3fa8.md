<!-- task_key=sar_panel:nlrp3_BROAD_00407 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: Aprepitant (`BROAD_00407`) on NLRP3 NACHT Domain

### 1. Parent Anchor & Pocket Context
- **Parent Candidate**: **Aprepitant** (`BROAD_00407`; PubChem CID `135413536`; CAS `170729-80-3`, `321125-94-4`; Launched NK1R antagonist)
- **Canonical Isomeric SMILES**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H](N(CCO2)CC3=NNC(=O)N3)C4=CC=C(C=C4)F`
- **Physicochemical Profile**: `C23H21F7N4O3`, MW `534.4`, XLogP `4.2`, TPSA `75.2` Å², HBD `2`, HBA `12`, Rotatable Bonds `6`
- **Target & Docking/MD Profile**: NLRP3 (`nlrp3`), consensus docking `-9.726` kcal/mol, MD verdict `STABLE_BINDER`
- **Key Pocket Residues**:
  - *Polar / Charged & Walker A Cluster*: `ALA227_A`, `ALA228_A`, `ARG351_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ASP662_A`
  - *Hydrophobic / Fluorophilic Subpocket*: `MET408_A`, `ILE411_A`, `LEU628_A`
- **Literature Anchor**: Pre-fetched PubMed evidence includes `PMID:41254086` (*Sci Rep*, 2025), reporting that aprepitant attenuates acute lung injury in a rat hepatic ischemia-reperfusion model via the NLRP3/IL-1β signaling pathway.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All six compounds are verified in PubChem with active commercial vendor listings (`Chemical Vendors` present in PubChem):

| Role | Compound Name | PubChem CID | CAS Number(s) | MW / XLogP / TPSA | HBD / HBA | Structural Modification vs. Aprepitant | Pocket Vector Probed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **Aprepitant** (`MK-869`) | `135413536` | `170729-80-3` | `534.4` / `4.2` / `75.2` | `2` / `12` | Reference `(1R,2R,3S)` morpholine-triazolone | Full pharmacophore baseline |
| **Analog 1** | **Defluoro Aprepitant** | `135547943` | `170729-76-7` | `516.4` / `4.1` / `75.2` | `2` / `11` | `4-F -> H` on C3-phenyl ring | C3-aryl *para*-F packing near `MET408_A` / `ILE411_A` / `LEU628_A` |
| **Analog 2** | **L-760,735** | `9809077` | `171242-11-8` | `575.5` / `4.3` / `66.5` | `1` / `13` | Triazolone -> `[4-((dimethylamino)methyl)-1,2,3-triazole]` | Neutral `2-HBD` triazolone vs. basic amine salt bridge (`GLU629_A`/`ASP662_A`) |
| **Analog 3** | **Fosaprepitant** *(cell-free comparator)* | `135413538` | `172673-20-0` | `614.4` / `1.0` / `124.0` | `3` / `15` | Triazolone `NH -> N-P(=O)(OH)2` | Dianionic phosphate bulk & electrostatics at `ARG351_A`/`ARG578_A` vs. `GLU629_A`/`ASP662_A` |
| **Analog 4** | **Aprepitant N-Oxide** | `137184357` | `172673-23-3` | `550.4` / `3.6` / `90.0` | `2` / `12` | Morpholine `N -> N+-O-` | Morpholine lone-pair/dipole & triazolone exit vector |
| **Analog 5** | **(R,R,R)-Aprepitant** | `135925275` | `1148113-53-4` | `534.4` / `4.2` / `75.2` | `2` / `12` | Single C3 inversion `(2R,3S) -> (2R,3R)` (*trans* morpholine) | Stereochemical coupling between C2 bis-(CF3)-phenethoxy & C3 4-F-phenyl |
| **Negative Control** | **Des-triazolone Aprepitant Morpholine** | `10113945` | `171338-27-5` | `437.4` / `4.7` / `30.5` | `1` / `10` | Deletes entire `(5-oxo-1,2,4-triazol-3-yl)methyl` arm | **Ablates key polar contact** with `ARG351_A`/`ARG578_A`/`GLN624_A`/`GLU629_A`/`ASP662_A` while retaining lipophilic core |

*(Optional complementary chiral control if plate capacity allows: **ent-Aprepitant**, PubChem CID `135934925`, CAS `172822-29-6`, MW `534.4`, XLogP `4.2`, TPSA `75.2`, which preserves all 2D descriptors identically while inverting all three chiral centers `(1S,2S,3R)` to test steric pocket clash.)*

#### Verified Canonical Isomeric SMILES
- **Defluoro Aprepitant (`135547943`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H](N(CCO2)CC3=NNC(=O)N3)C4=CC=CC=C4`
- **L-760,735 (`9809077`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H](N(CCO2)CC3=NNN=C3CN(C)C)C4=CC=C(C=C4)F`
- **Fosaprepitant (`135413538`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H](N(CCO2)CC3=NN(C(=O)N3)P(=O)(O)O)C4=CC=C(C=C4)F`
- **Aprepitant N-Oxide (`137184357`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H]([N+](CCO2)(CC3=NNC(=O)N3)[O-])C4=CC=C(C=C4)F`
- **(R,R,R)-Aprepitant (`135925275`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@H](N(CCO2)CC3=NNC(=O)N3)C4=CC=C(C=C4)F`
- **Des-triazolone Morpholine (`10113945`)**: `C[C@H](C1=CC(=CC(=C1)C(F)(F)F)C(F)(F)F)O[C@@H]2[C@@H](NCCO2)C3=CC=C(C=C3)F`

---

### 3. Testable SAR Hypothesis & Predicted Potency Cliff

**Core Hypothesis (Bipartite Anchor-and-Latch Mechanism):**
Aprepitant achieves its `-9.726` kcal/mol `STABLE_BINDER` state in NLRP3 by pairing (1) a **stereochemically locked *cis*-(2R,3S)-morpholine hydrophobic anchor**—where the `(1R)-1-[3,5-bis(CF3)phenyl]ethoxy` and `4-fluorophenyl` rings wedge into the `MET408_A / ILE411_A / LEU628_A` hydrophobic subpocket—with (2) a **neutral, bidentate `(5-oxo-1,2,4-triazol-3-yl)methyl` polar latch** (`2 HBD` + `C=O` acceptor) that bridges the `ARG351_A / ARG578_A / GLN624_A / GLU629_A / ASP662_A` polar cluster (adjacent to `ALA227_A / ALA228_A`).

**Predicted Potency Cliff & Falsifiable Assay Outcomes:**
1. **Primary Polar-Latch Cliff (`CID 10113945` vs. `CID 135413536`)**: Deleting the triazolone arm (`CID 10113945`, `ΔTPSA = -44.7` Å², `XLogP 4.7`) is predicted to cause a **≥10–50× potency cliff** (or complete loss of specific binding in SPR/DSF and NLRP3 ATPase/IL-1β assays), despite retaining high lipophilicity (`XLogP 4.7`). If `CID 10113945` retains sub-micromolar activity comparable to aprepitant, nonspecific lipophilic binding or non-site-specific inhibition must be suspected rather than pocket-driven polar recognition.
2. **Headgroup Electronics & Electrostatics (`CID 9809077` & `CID 135413538`)**:
   - **L-760,735 (`CID 9809077`)** tests whether replacing the neutral `2-HBD` triazolone with a protonatable `(dimethylamino)methyl-1,2,3-triazole` (`1 HBD`) preserves binding via a salt bridge to `GLU629_A`/`ASP662_A`, or drops potency due to loss of the triazolone `C=O` acceptor toward `ARG351_A`/`ARG578_A`/`GLN624_A`.
   - **Fosaprepitant (`CID 135413538`)** in a **phosphatase-free biochemical NLRP3 assay** directly tests tolerance for a bulky dianionic `N-PO3^2-` at the triazolone face (predicted to suffer electrostatic repulsion near `GLU629_A`/`ASP662_A` or steric clash unless reoriented exclusively toward `ARG351_A`/`ARG578_A`); in cellular LPS+nigericin BMDM/THP-1 assays, phosphatase cleavage should restore parent-like potency, cleanly separating direct NLRP3 SAR from prodrug conversion.
3. **Conformational & Vector Sensitivity (`CID 135925275` & `CID 137184357`)**:
   - **(R,R,R)-Aprepitant (`CID 135925275`)** tests whether breaking the *cis*-morpholine C2/C3 aryl alignment triggers a **stereochemical potency cliff** due to steric clash in `MET408_A`/`ILE411_A`/`LEU628_A` and misalignment of the triazolone vector.
   - **Aprepitant N-Oxide (`CID 137184357`)** probes sensitivity of the `N4-CH2-triazolone` exit geometry and morpholine nitrogen electronics (`XLogP` drops `4.2 -> 3.6`, `TPSA` rises `75.2 -> 90.0`).
4. **Minimal Hydrophobic Perturbation (`CID 135547943`)**: **Defluoro Aprepitant (`CID 135547943`)** isolates the `4-F` substituent effect; a flat `1–3×` shift indicates tolerance for C3-aryl optimization, whereas a `>5×` drop pinpoints a tight fluorophilic/polar contact near `MET408_A`/`ILE411_A`/`LEU628_A` or `ARG578_A`.

**Recommended Assay Cascade**: Run all 6 panel members + aprepitant in parallel via (a) cell-free recombinant NLRP3 NACHT binding/ATPase (SPR/MST + ATPase, critical for intact fosaprepitant) and (b) THP-1/BMDM LPS + nigericin IL-1β/LDH release dose-response alongside CellTiter-Glo cytotoxicity counter-screen (plus NK1R selectivity check where relevant).