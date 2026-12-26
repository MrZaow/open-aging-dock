<!-- task_key=sar_panel:cd38_CHEMBL31478 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — CD38 Candidate `CHEMBL31478` (CID `44279363`)

## 1. Parent Anchor & Pocket Context
- **Candidate**: `CHEMBL31478` | **PubChem CID**: `44279363` | **IUPAC**: `2,5-di(piperidin-1-yl)-5H-chromeno[4,3-d]pyrimidine`
- **SMILES**: `C1CCN(CC1)C2C3=CN=C(N=C3C4=CC=CC=C4O2)N5CCCCC5`
- **Physicochemical Profile**: MW `350.5` Da | XLogP `3.7` | TPSA `41.5 Å²` | HBD `0` | HBA `5` | Rotatable Bonds `2`
- **Computational Profile**: Consensus Docking `-10.761 kcal/mol` | MD Verdict: `STABLE_BINDER`
- **Key Pocket Residues**: `GLU146_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`, `VAL225_A`
- **Prior Evidence & Sourcing Note**: Pre-fetched ChEMBL/PubMed/ClinicalTrials show 0 human CD38 bioactivity records (only 3 unquantified *Cavia porcellus* `CHEMBL369` `IC50` records), 0 clinical trials, and 0 PubMed hits. Immediate `2,5-diamino-5H-chromeno[4,3-d]pyrimidine` literature congeners (`CHEMBL30675`/CID `44279276`, `CHEMBL31709`/CID `44279332`, `CHEMBL288323`/CID `403283`, `CHEMBL289244`/CID `44279146`, `CHEMBL30742`/CID `10405759`, `CHEMBL30741`/CID `10360772`) have no PubChem `Chemical Vendors` listings; therefore, all 6 panel members below were verified as commercially purchasable on PubChem.

---

## 2. Commercially Purchasable Matched SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | PubChem CID | CAS / Catalog IDs (Verified Vendors) | Name / Scaffold Change vs. Parent | SMILES | MW / XLogP / TPSA | Structural Probe & Pocket Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `44279363` | — / `CHEMBL31478` | `2,5-di(piperidin-1-yl)-5H-chromeno[4,3-d]pyrimidine` | `C1CCN(CC1)C2C3=CN=C(N=C3C4=CC=CC=C4O2)N5CCCCC5` | `350.5` / `3.7` / `41.5` | Anchor binder: tricyclic core clamps `TRP125_A`/`TRP189_A`; piperidines pack `VAL185_A`/`VAL225_A` & C5 pocket; pyrimidine `N1`/`N3` face polar `GLU146_A`/`THR221_A`/`SER186_A`. |
| **Analog 1** (Core Fragment) | `358186` | CAS `109466-23-1`; `AKOS012857046` (`10X CHEM`, `AKos`, `Angene`, `CymitQuimica`) | `5H-chromeno[4,3-d]pyrimidin-2-amine` (`CHEMBL1982176`; strips both piperidines) | `C1C2=CN=C(N=C2C3=CC=CC=C3O1)N` | `199.21` / `1.1` / `61.0` | Tests minimal tricyclic LE and whether `TRP125_A`/`TRP189_A` stacking + `C2-NH2` H-bonding (`GLU146_A`/`THR221_A`) suffice without C2/C5 piperidine hydrophobic bulk. |
| **Analog 2** (C2-4-Me-Benzamide) | `3270154` | CAS `866041-30-7`; `AKOS005097053`, `MLS000327477`, `SMR000180434` (PubChem Vendors) | `N-(5H-chromeno[4,3-d]pyrimidin-2-yl)-4-methylbenzamide` (`CHEMBL1299499`) | `CC1=CC=C(C=C1)C(=O)NC2=NC=C3COC4=CC=CC=C4C3=N2` | `317.3` / `2.9` / `64.1` | Replaces C2-piperidine with planar aryl amide (adds NH HBD + C=O HBA) & removes C5-piperidine; tests polar bridging to `THR221_A`/`SER186_A`/`LYS190_A` + para-Me packing in `VAL185_A`/`VAL225_A`. |
| **Analog 3** (C2-4-F-Benzamide) | `3723579` | CAS `866041-31-8`; `AKOS005097085`, `MLS000720772`, `SMR000336753` (`EvitaChem`, `eMolecules`, `Ambinter`, `Molport`) | `N-(5H-chromeno[4,3-d]pyrimidin-2-yl)-4-fluorobenzamide` | `C1C2=CN=C(N=C2C3=CC=CC=C3O1)NC(=O)C4=CC=C(C=C4)F` | `321.3` / `2.7` / `64.1` | Electronic & lipophilicity matched pair to CID `3270154` (`4-F` vs `4-Me`); probes HBD acidification of amide NH and `F` electrostatics near `LYS190_A`/`SER186_A`. |
| **Analog 4** (C2-4-Cl-Benzamide) | `3427067` | CAS `866041-28-3`; `AKOS005097022`, `MLS000327467`, `SMR000180433` (`CHEMBL1547838`; PubChem Vendors) | `4-chloro-N-(5H-chromeno[4,3-d]pyrimidin-2-yl)benzamide` | `C1C2=CN=C(N=C2C3=CC=CC=C3O1)NC(=O)C4=CC=C(C=C4)Cl` | `337.8` / `3.2` / `64.1` | Steric/polarizable `4-Cl` matched pair to `3723579` (`4-F`) and `3270154` (`4-Me`); closest MW/XLogP match to parent on the exact chromenopyrimidine core. |
| **Analog 5** (Ring-Opened Scaffold Hop) | `46346080` | `AKOS002008250` (`CHEMBL4993895`; `AKos`, `Ambinter`) | `6-[(4-ethoxyphenyl)methyl]-2-(4-methylpiperidin-1-yl)-7,8-dihydro-5H-pyrido[4,3-d]pyrimidine` | `CCOC1=CC=C(C=C1)CN2CCC3=NC(=NC=C3C2)N4CCC(CC4)C` | `366.5` / `3.7` / `41.5` | Preserves the exact `2-(piperidin-1-yl)pyrimidine` pharmacophore (`4-Me` probe, identical XLogP `3.7` & TPSA `41.5`) while opening the `5H-chromeno` core; tests requirement for tricyclic planarity & C5-hemiaminal ether. |
| **Negative Control** | `16017026` | `AKOS001875375` (`Mcule`, `Ambinter`, `ChemDiv`, `Molport`, `AKos`) | `4-(3-chlorophenyl)-N-(2-ethoxyphenyl)-5H-chromeno[4,3-d]pyrimidin-2-amine` | `CCOC1=CC=CC=C1NC2=NC(=C3COC4=CC=CC=C4C3=N2)C5=CC(=CC=C5)Cl` | `429.9` / `5.9` / `56.3` | **Blocks key polar contact & clashes**: bulky C4-`3-Cl-phenyl` flanks & sterically shields pyrimidine `N3` (disrupting `GLU146_A`/`THR221_A`/`SER186_A`), while bulky `2-ethoxyaniline` at C2 clashes with `TRP125_A`/`TRP189_A`/`VAL185_A`/`VAL225_A`. |

*(Optional backup commercial regioisomers on the same series if additional SAR depth is desired: `2-Cl` benzamide CID `4363776` / CAS `866041-25-0` / `AKOS005096989` and `2,4-diCl` CID `4309236` / CAS `866048-81-9` / `AKOS005097086`.)*

---

## 3. Testable SAR & Potency-Cliff Hypotheses
In human CD38, `TRP125_A` and `TRP189_A` form the aromatic hydrophobic clamp of the catalytic pocket, `VAL185_A`/`VAL225_A` extend the lipophilic wall, and `GLU146_A`, `THR221_A`, `SER186_A`, and `LYS190_A` (alongside `NA7402_A`) define the polar H-bonding and electrostatic floor. Testing this 6-compound panel in a CD38 NAD⁺/ε-NAD⁺ hydrolase & cyclase inhibition assay yields three falsifiable readouts:

1. **C2/C5 Piperidine Contribution & Core Ligand Efficiency (`44279363` vs. `358186`)**:
   - *Hypothesis*: If `-10.761 kcal/mol` stability relies heavily on hydrophobic burial of the two `sp³`-rich piperidines in the `VAL185_A`/`VAL225_A` and C5 subpockets, fragment `358186` (`MW 199.21`) will show a ≥10–30× potency drop (or weak mM/high-μM IC₅₀) despite retaining `TRP125_A`/`TRP189_A` π-stacking. Conversely, measurable activity for `358186` (`LE ≥ 0.35`) confirms the `5H-chromeno[4,3-d]pyrimidin-2-amine` core is the true anchor.
2. **Planar C2-Benzamide vs. Aliphatic C2-Piperidine & Tricyclic Rigidity (`3270154`, `3723579`, `3427067`, `46346080`)**:
   - *Hypothesis*: Replacing the non-planar C2-piperidine and C5-`N,O`-acetal with a `C2-NH-C(=O)-Ar` vector (`3270154`/`3723579`/`3427067`) trades `sp³` pocket-filling for an H-bond donor/acceptor pair aimed at `THR221_A`/`GLU146_A`/`SER186_A`. A sharp `4-Cl` (`3427067`) > `4-Me` (`3270154`) > `4-F` (`3723579`) rank order would implicate a lipophilic/halogen contact with `VAL185_A`/`VAL225_A`, whereas `4-F` superiority would point to amide NH acidification strengthening H-bonding to `GLU146_A`/`THR221_A`. Meanwhile, `46346080` directly decouples the `2-(piperidin-1-yl)pyrimidine` motif from the rigid chromene core: loss of activity in `46346080` confirms rigid `5H-chromeno` coplanarity is mandatory to satisfy the `TRP125_A`/`TRP189_A` clamp.
3. **C4-Aryl Polar-Shielding & Steric Potency Cliff (`16017026` Negative Control)**:
   - *Hypothesis*: Installing the C4-`3-chlorophenyl` ring directly adjacent to pyrimidine `N3` in `16017026`, coupled with the ortho-substituted `2-ethoxyaniline` at C2 (`MW 429.9`, `XLogP 5.9`), will produce a **≥50-fold potency cliff (complete loss of CD38 inhibition up to 30–50 μM)** by sterically blocking pyrimidine `N3` engagement of `GLU146_A`/`THR221_A`/`SER186_A` and clashing with the `TRP125_A`/`TRP189_A` pocket walls.