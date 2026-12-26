<!-- task_key=sar_panel:nnmt_CHEMBL104070 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `nnmt_CHEMBL104070` (NNMT)

## 1. Parent Scaffold & Structural Context
- **Candidate:** `CHEMBL104070` — `[3-(trifluoromethyl)phenyl]methylphosphonic acid`
- **Identifiers:** PubChem CID `9881235` | CAS `146780-09-8` | SMILES: `C1=CC(=CC(=C1)C(F)(F)F)CP(=O)(O)O`
- **Physicochemical Profile:** MW `240.12` (15 heavy atoms) | XLogP `1.1` | HBD `2` | HBA `6` | Rotatable bonds `2`
- **Known Bioactivity & Novelty:** Only 1 ChEMBL nM record (`CHEMBL2633`, Prostatic acid phosphatase, `IC50 = 88,000 nM`, `pChEMBL = 4.06`); `0` clinical trials; no NNMT activity reported in PubMed novelty check.
- **NNMT Pocket Context (`consensus_kcal = -9.094`):** Fragment-sized phosphonate anchored inside the NNMT active-site cavity (`TYR20_A`, `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR204_A`, `SER213_A`, `ALA247_A`). The `-CH2-P(=O)(OH)2` warhead is positioned to engage the polar H-bond/electrostatic cluster (`SER201_A`, `SER213_A`, `TYR204_A`, `TYR20_A`, flanking `ASP167_A`/`ASP197_A`), while the `meta-CF3`-aryl ring packs into the hydrophobic wall formed by `LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`, and the aromatic faces of `TYR20_A`/`TYR204_A`.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Analogs + 1 Negative Control)

| Role | Compound Name | PubChem CID | CAS | SMILES | Key Perturbation vs. Parent | Pocket Hypothesis Tested |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `[3-(trifluoromethyl)phenyl]methylphosphonic acid` | `9881235` | `146780-09-8` | `C1=CC(=CC(=C1)C(F)(F)F)CP(=O)(O)O` | Reference (`meta-CF3`, MW `240.12`, XLogP `1.1`) | Dual polar phosphonate anchor + `meta-CF3` hydrophobic/dipolar fit |
| **Analog 1 (Regioisomer)** | `[4-(trifluoromethyl)phenyl]methylphosphonic acid` | `15818094` | `146780-15-6` | `C1=CC(=CC=C1CP(=O)(O)O)C(F)(F)F` | `meta-CF3` → `para-CF3` (MW `240.12`, XLogP `0.8`) | Tests linear subpocket depth & steric clearance along `ALA168_A`/`ALA247_A` |
| **Analog 2 (Ortho Lock)** | `[2-(trifluoromethyl)phenyl]methylphosphonic acid` | `15818096` | `146780-16-7` | `C1=CC=C(C(=C1)CP(=O)(O)O)C(F)(F)F` | `meta-CF3` → `ortho-CF3` (C8H8F3O3P) | Tests benzylic `C-P` dihedral constraint & ortho clash near `TYR20_A`/`TYR204_A` |
| **Analog 3 (Halogen MMP)** | `(3-chlorophenyl)methylphosphonic acid` | `18981733` | `80395-11-5` | `C1=CC(=CC(=C1)Cl)CP(=O)(O)O` | `meta-CF3` → `meta-Cl` (MW `206.56`, XLogP `0.8`) | Retains EWG electronics & lipophilicity while probing smaller steric cone & loss of `F` multipolar contacts |
| **Analog 4 (EDG Steric MMP)** | `(3-methylphenyl)methylphosphonic acid` | `2773799` | `18945-65-8` | `CC1=CC(=CC=C1)CP(=O)(O)O` | `meta-CF3` → `meta-CH3` (MW `186.14`, XLogP `0.5`) | Separates `meta` hydrophobic volume from strong inductive withdrawal (`-CF3` vs `-CH3`) |
| **Analog 5 (Core Baseline)** | `Benzylphosphonic acid` | `81312` | `6881-57-8` | `C1=CC=C(C=C1)CP(=O)(O)O` | `meta-CF3` → `-H` (C7H9O3P) | Quantifies net `ΔΔG` contribution of the `3-CF3` substituent |
| **Negative Control** | `Diethyl {[3-(trifluoromethyl)phenyl]methyl}phosphonate` | `11162251` | `146780-08-7` | `CCOP(=O)(Cc1cccc(C(F)(F)F)c1)OCC` | `-P(=O)(OH)2` → `-P(=O)(OEt)2` (MW `296.22`) | **Blocks polar contacts & clashes:** caps both `-OH` donors/anionic oxygens and adds bulky ethoxy arms |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Phosphonate Polar Anchor vs. Diethyl Ester Negative Control `CID 11162251`):**
   - **Hypothesis:** Productive NNMT engagement is driven by the ionizable phosphonic acid headgroup forming a bidentate H-bond/electrostatic network with `SER201_A`, `SER213_A`, and `TYR204_A` (and/or `TYR20_A` adjacent to `ASP167_A`/`ASP197_A`). Capping both acidic hydroxyls as the diethyl phosphonate (`CID 11162251`) removes both H-bond donors (`HBD: 2 → 0`) and formal negative charge while introducing two ethoxy groups that sterically clash inside the polar subpocket.
   - **Falsifiable Prediction:** Parent `CID 9881235` will inhibit recombinant NNMT with measurable micromolar potency, whereas `CID 11162251` will exhibit a **>20- to 100-fold potency cliff** (flat up to top assay concentration, e.g., `>100 µM`) despite higher lipophilicity—ruling out non-specific hydrophobic aggregation.

2. **Hydrophobic Subpocket Vector & Electronics (`CID 15818094`, `CID 15818096`, `CID 18981733`, `CID 2773799`, `CID 81312`):**
   - **Regioisomeric Cliff (`para-CF3` `CID 15818094` vs. `ortho-CF3` `CID 15818096`):** The `meta-CF3` vector uniquely fits the hydrophobic cleft lined by `LEU164_A`, `ALA168_A`, `ALA198_A`, and `ALA247_A` without disturbing the benzylic phosphonate orientation. Shifting `-CF3` to `ortho` (`CID 15818096`) forces an out-of-plane twist of the `-CH2PO3H2` group and risks steric clash with `TYR20_A`/`TYR204_A`, predicting sharp potency loss; `para-CF3` (`CID 15818094`) directly tests axial pocket depth along `ALA168_A`/`ALA247_A`.
   - **Electronic vs. Hydrophobic Decomposition (`CID 18981733` vs. `CID 2773799` vs. `CID 81312`):**
     - If **benzylic phosphonate acidity (`pKa2`) / aryl electron-deficiency** (for $\pi$-stacking with `TYR20_A`/`TYR204_A`) dominates, `meta-Cl` (`CID 18981733`) will retain most of parent potency while `meta-CH3` (`CID 2773799`) and `des-CF3` (`CID 81312`) will drop sharply (`>= 5-10x`).
     - If **desolvation / space-filling hydrophobic contact** with `LEU164_A`/`ALA168_A`/`ALA198_A`/`ALA247_A` dominates, `CID 18981733` and `CID 2773799` will perform comparably and both outperform `CID 81312`.

---

## 4. Recommended Assay Execution
- **Primary Screen:** Recombinant human NNMT biochemical methyltransferase assay (SAM + nicotinamide substrate, SAH-detection TR-FRET/luminescence or LC-MS SAH readout) in 8–10 point dose-response (`0.1–200 µM`) with matched DMSO/buffer-pH control (`pH 7.4`) to keep phosphonate ionization state uniform.
- **Orthogonal Confirmation:** DSF (`ΔTm`) or SPR direct binding on active hits (`CID 9881235` vs. `CID 11162251`) to verify stoichiometric, non-aggregating target engagement prior to ester-prodrug or phosphonate-bioisostere expansion.