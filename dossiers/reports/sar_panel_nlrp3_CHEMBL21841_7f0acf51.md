<!-- task_key=sar_panel:nlrp3_CHEMBL21841 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `nlrp3_CHEMBL21841` (PubChem CID `9977253`)

## 1. Parent Candidate & Pocket Context
- **Parent**: `CHEMBL21841` (PubChem CID `9977253`) — `6-[3-fluoro-5-(4-hydroxyoxan-4-yl)phenoxymethyl]-1-methylquinolin-2(1H)-one`
- **SMILES**: `CN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)O)F`
- **Physicochemical Profile**: MW `383.4` Da | XLogP `2.4` | HBD `1` | HBA `5` | TPSA `59.0` Å² | RotBonds `4`
- **NLRP3 NACHT Docking / MD**: Consensus `-9.599 kcal/mol` (`STABLE_BINDER`); pocket residues: `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, `PHE575_A`, `SER626_A`.
- **Known Bioactivity (ChEMBL)**: Weak 5-lipoxygenase (`CHEMBL215`) inhibitor (`IC50 = 1100.0 nM`, `pChEMBL = 5.96`), providing a built-in off-target counter-screen benchmark against its parent 5-LOX series (e.g., ZD-2138).

---

## 2. Matched SAR Analog & Negative-Control Panel

| Role | Compound | PubChem CID | CAS / ChEMBL | Key Structural Delta vs. `CHEMBL21841` | MW / XLogP / HBD / TPSA | Sourcing / Availability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **`CHEMBL21841`** | `9977253` | `CHEMBL21841` | `1-Me-quinolin-2-one`, `3-F`-phenoxymethyl, `4-OH`-THP | `383.4` / `2.4` / `1` / `59.0` | Catalog / literature benchmark |
| **Analog 1 (Close MMP)** | **ZD-2138** (`ICI-D2138`) | `132306` | CAS `140841-32-3` / `CHEMBL20403` | `4-OH → 4-OMe` on THP (caps sole HBD; adds methyl steric bulk) | `397.4` / `2.9` / `0` / `48.0` | **Purchasable** (Sigma-Aldrich, MCE, TargetMol) |
| **Analog 2 (Close MMP)** | **ZM 230487** (`ICI-230487`) | `132998` | CAS `155944-23-3` / `CHEMBL459236` | `4-OH → 4-OMe` + `N1-Me → N1-Et` on quinolin-2-one | `411.5` / `3.3` / `0` / `48.0` | **Purchasable** (BOC Sciences / PubChem vendors) |
| **Analog 3 (HBD-Swap Hop)** | **CJ-13610** | `9821945` | CAS `179420-17-8` / `CHEMBL195309` | `4-OH → 4-CONH2` (retains HBD on THP); `4-(2-Me-imidazol-1-yl)Ph-S-` head/linker | `393.5` / `3.2` / `1` / `95.4` | **Purchasable** (MCE, DC Chemicals, Chemtronica) |
| **Analog 4 (Regioisomer Hop)** | **PF-4191834** | `24986635` | CAS `1029317-21-2` | `4-OH → 4-CONH2` on THP; `4-(1-Me-pyrazol-5-yl)Ph-S-` matched pair to CJ-13610 | `393.5` / `3.0` / `1` / `95.4` | **Purchasable** (Sigma-Aldrich, TargetMol, MCE) |
| **Analog 5 (Head-Group Comparator)** | **ZM-211965** (`ICI-211965`) | `164272` | — | `1-Me-quinolin-2-one → naphthalene` (removes lactam HBA); `4-OH-THP → 1-OMe-1-(thiazol-2-yl)propyl` | `389.5` / `5.8` / `0` / `59.6` | **Purchasable** (MCE) |
| **Negative Control (Matched HBD Knockout)** | **4-Deoxy-`CHEMBL21841`** | `44275549` | — | `4-OH → 4-H` on THP (steric-neutral deletion of sole H-bond donor) | `367.4` / `3.5` / `0` / `38.8` | Custom 1-step deoxygenation MMP *(use **ZD-2138** `132306` as immediate off-the-shelf HBD-knockout control)* |

### Verified Analog SMILES
- **ZD-2138 (`132306`)**: `CN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F`
- **ZM 230487 (`132998`)**: `CCN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F`
- **CJ-13610 (`9821945`)**: `CC1=NC=CN1C2=CC=C(C=C2)SC3=CC=CC(=C3)C4(CCOCC4)C(=O)N`
- **PF-4191834 (`24986635`)**: `CN1C(=CC=N1)C2=CC=C(C=C2)SC3=CC=CC(=C3)C4(CCOCC4)C(=O)N`
- **ZM-211965 (`164272`)**: `CCC(C1=CC(=CC=C1)OCC2=CC3=CC=CC=C3C=C2)(C4=NC=CS4)OC`
- **4-Deoxy-`CHEMBL21841` (`44275549`)**: `CN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4CCOCC4)F`

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **THP `4-OH` H-Bond Donor Cliff (`GLU629_A` / `SER626_A` / `GLN624_A`)**:
   - `CHEMBL21841` contains **only one H-bond donor (`HBD = 1`)**—the tertiary `4-OH` on the tetrahydropyran ring—which is positioned to anchor into the polar `GLU629_A` carboxylate / `SER626_A` / `GLN624_A` triad, while the `1-methylquinolin-2(1H)-one` lactam carbonyl accepts H-bonds from `ARG578_A` / `ALA227_A`–`ALA228_A` and π-stacks with `PHE575_A`.
   - **Prediction**: Deleting (`4-Deoxy`, CID `44275549`) or O-methylating (`ZD-2138`, CID `132306`) the `4-OH` drops `HBD` from `1 → 0`, breaking the polar anchor at `GLU629_A`/`SER626_A` and producing a **≥10–30× NLRP3 potency cliff** (further exacerbated by `-OMe` steric clash in `ZD-2138`).
2. **NLRP3-vs-5-LOX Selectivity Inversion Test**:
   - In the legacy 5-LOX (`CHEMBL215`) series, `4-OMe` (`ZD-2138`) maximizes 5-LOX potency whereas `4-OH` (`CHEMBL21841`) is attenuated (`IC50 = 1100 nM`).
   - **Prediction**: Testing `CHEMBL21841` alongside `ZD-2138` (`132306`) in both NLRP3 (IL-1β / ATPase) and 5-LOX assays will reveal **divergent SAR**: `4-OH` favors NLRP3 (`GLU629_A` H-bond) while weakening 5-LOX activity, giving a direct path to decouple NLRP3 inhibition from leukotriene pharmacology.
3. **Quinolin-2-one Lactam & `N1`-Alkyl Vector (`ILE411_A` / `MET661_A` / `PHE575_A` / `ARG578_A`)**:
   - Comparing `ZD-2138` (`N1-Me`) vs. `ZM 230487` (`N1-Et`) probes the steric boundary around `ILE411_A`/`MET661_A` (`N1-Et` predicted neutral or ≥3× worse if tight).
   - Comparing `CJ-13610` / `PF-4191834` (retain `4-CONH2` HBD on THP, swap lactam for imidazole/pyrazole) vs. `ZM-211965` (naphthalene lacks lactam `C=O` HBA and lacks `4-OH` HBD) deconvolutes whether the `4-HBD` THP warhead alone rescues NLRP3 affinity when the `1-methylquinolin-2-one` head is replaced.

## 4. Recommended Assay Cascade
1. **Primary**: NLRP3 NACHT ATPase biochemical assay + LPS/nigericin THP-1/BMDM IL-1β release (`CHEMBL21841` vs. `ZD-2138`, `ZM 230487`, `CJ-13610`, `PF-4191834`, `ZM-211965`, and `4-Deoxy-CHEMBL21841`).
2. **Counter-screen**: Cell-free 5-LOX (`ALOX5`) activity + LDH cytotoxicity to verify target engagement without off-target 5-LOX dominance.