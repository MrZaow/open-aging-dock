<!-- task_key=sar_panel:nlrp3_BROAD_02316 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: ITI-214 (Lenrispodun) on NLRP3 (`nlrp3_BROAD_02316`)

**Parent Anchor:** ITI-214 / Lenrispodun (`BROAD_02316`; free base **CID 42639643**, CAS `1160521-50-5`, `CHEMBL3769414`, MW 507.6; phosphate salt **CID 72704434**, CAS `1642303-38-5`, MW 605.6) — Phase 1/2 clinical PDE1 inhibitor (`NCT03387215`, `NCT03257046`, `NCT05766813`; `PMID 34461742`, `PMID 31770590`). Docked to NLRP3 NACHT pocket (`-10.89 kcal/mol`, `STABLE_BINDER`) engaging Walker A (`ALA227_A`, `ALA228_A`), polar wall (`ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`), and hydrophobic subpocket (`PHE410_A`, `ILE411_A`, `LEU413_A`, `MET661_A`).

### Commercial & Literature Sourcing Note
PubChem **Chemical Vendors** confirms off-the-shelf catalog availability for parent **ITI-214 free base (CID 42639643, CAS `1160521-50-5`)**, **ITI-214 phosphate (CID 72704434, CAS `1642303-38-5`)**, orthogonal PDE1 tool control **DSR-141562 (CID 122540493, CAS `2007975-22-4`)**, and 85%+ Tanimoto pyrazolopyrimidine catalog comparator **GSK572A (CID 135567081, CAS `1403602-32-3`)**. Exact tetracyclic matched molecular pairs (MMPs) from the Intra-Cellular Therapies SAR series (`PMID 26789933` / `CHEMBL3769405`) have verified PubChem CIDs, ChEMBL/BindingDB/SureChEMBL depositions, and published synthetic routes, but show no public off-the-shelf PubChem vendor listings (`Vendors:False`) and therefore require custom/on-demand synthesis from commercial CROs.

---

### Matched SAR Panel & Negative-Control Design

| Name | PubChem CID | CAS / Vendor & Source | Structural Change (vs. ITI-214) | SAR Hypothesis (NLRP3 Pocket) |
| :--- | :--- | :--- | :--- | :--- |
| **ITI-214 (Parent, Free Base / Phosphate)** | `42639643` (salt `72704434`) | `1160521-50-5` / `1642303-38-5` (Commercial; `Vendors:True`) | Reference `(11R,15S)` scaffold; `6-F-pyridin-2-yl`, `-NHPh` | Anchor H-bond donor (`-NHPh`) to `ASP662_A`/`GLU629_A`; `6-F-pyridyl` near `ALA227_A`/`ALA228_A`/`ARG578_A`; cyclopentyl core in `ILE411_A`/`LEU413_A`/`MET661_A`. |
| **Analog 1: Des-fluoro-2-pyridyl** (`CHEMBL3769817`) | `11988837` | No CAS; `BDBM50150264` / `SCHEMBL772857` (`PMID 26789933`, custom synth) | `6-fluoropyridin-2-yl` → `pyridin-2-yl` (`-F` removed) | Probes `6-F` halogen/dipolar contact near `ALA227_A`/`ALA228_A` and tests pyridine $pK_a$ modulation; retained activity implies `2-pyridyl` N alone suffices. |
| **Analog 2: 5-Fluoro-2-pyridyl isomer** (`CHEMBL3769620`) | `42639959` | No CAS; `BDBM50150286` / `SCHEMBL8046139` (`PMID 26789933`, custom synth) | `6-fluoropyridin-2-yl` → `5-fluoropyridin-2-yl` (F shift) | Iso-MW/isosteric fluorine walk testing vectoring toward `ARG578_A`/`GLN624_A`; separates steric clash at C6 from electronic inductive effects on the pyridine N. |
| **Analog 3: 4-Fluorophenyl (des-aza)** (`CHEMBL3770427`) | `42640268` | No CAS; `BDBM50150262` / `SCHEMBL8046028` (`PMID 26789933`, custom synth) | `6-fluoropyridin-2-yl` → `4-fluorophenyl` (`N` → `CH`) | Deletes the terminal pyridine H-bond acceptor; tests whether `ARG578_A` or `GLN624_A` requires an HBA at the biphenyl terminus or if $\pi$/cation-$\pi$ stacking dominates. |
| **Analog 4: 4-Pyridylamino** (`CHEMBL3770947`) | `127027474` | No CAS; `BDBM50150275` (`PMID 26789933`, custom synth; PDE1 $K_i = 31\text{ nM}$) | `3-phenylamino` (`-NHPh`) → `pyridin-4-ylamino` | Introduces polar ring N into the `PHE410_A`/`ILE411_A`/`LEU413_A` hydrophobic subpocket; tests desolvation penalty while dialing down PDE1 potency >200-fold for selectivity. |
| **Analog 5: `(11S,15R)` Enantiomer** (`CHEMBL3770759`) | `124655957` | No CAS; `BDBM50150287` (`PMID 26789933`, custom synth; PDE1 $K_i = 5.4\text{ nM}$) | `(11R,15S)` → `(11S,15R)` cyclopentyl inversion | Matched eudismic stereocontrol; tests 3D shape complementarity of the fused cyclopentane bridge against `ILE411_A`, `LEU413_A`, and `MET661_A`. |
| **Negative Control: N-Methylanilino** (`CHEMBL3769495`) | `127027476` | No CAS; `BDBM50150277` (`PMID 26789933`, custom synth) | `3-phenylamino` (`-NHPh`) → `3-(N-methylanilino)` (`-N(Me)Ph`) | **Blocks key polar contact + steric clash:** eliminates the molecule's sole HBD (HBD = 0, severing `ASP662_A`/`GLU629_A` H-bond) and forces an orthogonal phenyl twist clashing with `PHE410_A`/`MET661_A`. |

*Recommended off-the-shelf catalog controls (`Vendors:True`):* **DSR-141562** (`CID 122540493`, CAS `2007975-22-4`, orthogonal PDE1 inhibitor) to deconvolve cAMP/cGMP PDE1-mediated anti-inflammatory effects (`PMID 31770590`) from direct NLRP3 NACHT binding, and **GSK572A** (`CID 135567081`, CAS `1403602-32-3`) as a purchasable `Sim >= 85%` pyrazolopyrimidine core comparator.

---

### Testable SAR Hypothesis & Predicted Potency Cliff

1. **Primary Potency Cliff (`-NHPh` → `-N(Me)Ph`, CID `42639643` vs. CID `127027476`):**
   - **Hypothesis:** ITI-214 possesses only **one H-bond donor** (the C-3 aniline `N–H`), which is predicted to anchor to the acidic carboxylate of **`ASP662_A`** or **`GLU629_A`** (or `GLN624_A` backbone/side-chain carbonyl) while orienting the phenyl ring coplanar into the **`PHE410_A` / `ILE411_A` / `LEU413_A`** hydrophobic cleft.
   - **Predicted Cliff:** Single-methylation to **`N-methylanilino` (CID `127027476`)** reduces HBD count from 1 to 0 and introduces a steric methyl clash that twists the phenyl ring out of plane (`~60–90°`), triggering a **>30–100-fold loss in direct NLRP3 binding ($K_d$)** (measurable via SPR/DSF on recombinant NLRP3 NACHT) and abrogation of ATPase/ASC-speck inhibition.
2. **Secondary Vectoring & Eudismic Tests:**
   - Comparing **`CID 42640268` (`4-F-Ph`, no pyridine N)** against **`CID 11988837` (`2-pyridyl`)** and **`CID 42639959` (`5-F-2-pyridyl`)** isolates whether `ARG578_A` / `ALA227_A–ALA228_A` requires the pyridine N acceptor; a >10-fold drop in `CID 42640268` confirms a polar contact at the terminal biaryl tail.
   - Testing **`CID 127027474` (`4-pyridyl-NH`, PDE1 $K_i = 31\text{ nM}$)** and **`DSR-141562` (CAS `2007975-22-4`)** in LPS/nigericin BMDM IL-1$\beta$ assays cleanly separates direct NLRP3 NACHT inhibition from upstream PDE1/cAMP suppression.