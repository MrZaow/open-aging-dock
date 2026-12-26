<!-- task_key=sar_panel:rock2_BROAD_00479 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — Aticaprant (`rock2_BROAD_00479`) vs. ROCK2

## 1. Parent Reference Summary
- **Candidate:** Aticaprant (`LY-2456302`, `JNJ-67953964`, `CERC-501`) — PubChem CID `44129648`, CAS `1174130-61-0`
- **SMILES:** `CC1=CC(=CC(=C1)[C@@H]2CCCN2CC3=CC=C(C=C3)OC4=C(C=C(C=C4)C(=O)N)F)C`
- **Physicochemical Profile:** MW `418.5`, XLogP `5.0`, HBD `1`, HBA `4`, Rotatable Bonds `6`
- **ROCK2 Binding Context:** Consensus docking `-10.569 kcal/mol` (`STABLE_BINDER`); clinical status Phase 2/3 (e.g., `NCT02641028`, `NCT06514742`, `NCT04791332`).
- **Contacting ROCK2 Residues:** P-loop / glycine-rich loop (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `GLY104_A`), adenine hydrophobic core (`ALA119_A`), and catalytic/activation-segment residues (`ASP218_A`, `ALA231_A`, `ASP232_A`).

---

## 2. Purchasable Matched SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Name / Code | PubChem CID | CAS | Structural Delta vs. Aticaprant | MW / XLogP / HBD / HBA | Verified Suppliers |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **Aticaprant** (`LY-2456302`) | `44129648` | `1174130-61-0` | `(2S)`-2-(3,5-diMePh)-pyrrolidine + 3-F-4-phenoxybenzamide | `418.5` / `5.0` / `1` / `4` | Clinical/research reference |
| **Analog 1** | **LY2444296** (`FP3FBZ`) | `56655502` | `1346133-11-6` | `(2S)`-3,5-dimethylphenyl → `(2S)`-3-fluorophenyl | `408.4` / `4.4` / `1` / `5` | MedChemExpress (`HY-135230`), Sigma-Aldrich (`SML2452`), Enamine |
| **Analog 2** | **LY2459989** | `134819873` | `2254067-61-1` | `(2S)`-3,5-dimethylphenyl → `(2S)`-pyridin-3-yl | `391.4` / `3.2` / `1` / `5` | Specialized PET/reference vendors |
| **Analog 3** | **LY2795050** | `56851583` | `1346133-08-1` | `(2S)`-3,5-dimethylphenyl → `(2S)`-pyridin-3-yl **and** `3-F` → `3-Cl` on benzamide | `407.9` / `3.7` / `1` / `4` | MedChemExpress (`HY-15708`), Cayman Chemical, BOC Sciences (`B0084-474497`) |
| **Analog 4** | **(R/S)-Aticaprant** (racemate) | `44256416` | `1174130-60-9` | Racemic `(2R/S)` at pyrrolidine C2 | `418.5` / `5.0` / `1` / `4` | abcr GmbH, ChemicalBook catalog vendors |
| **Analog 5** | **(R)-Aticaprant** (distomer) | `56851586` | `1174130-62-1` | `(2S)` → `(2R)` stereoinversion at pyrrolidine C2 | `418.5` / `5.0` / `1` / `4` | abcr GmbH, ChemicalBook catalog vendors |
| **Neg. Control** | **`N-[(2-F-Ph)methyl]-N-Me-4-phenoxybenzamide`** | `4844974` | `852825-78-6` | Removes terminal `-C(=O)NH2` HBD & basic pyrrolidine; caps amide as `N-Me` tertiary amide (`HBD=0`) | `335.4` / `4.5` / `0` / `3` | AKos (`AKOS033968916`), Enamine (`Z26577791`), screening vendors |

### Verified Canonical/Isomeric SMILES
- **CID `56655502` (LY2444296):** `C1C[C@H](N(C1)CC2=CC=C(C=C2)OC3=C(C=C(C=C3)C(=O)N)F)C4=CC(=CC=C4)F`
- **CID `134819873` (LY2459989):** `C1C[C@H](N(C1)CC2=CC=C(C=C2)OC3=C(C=C(C=C3)C(=O)N)F)C4=CN=CC=C4`
- **CID `56851583` (LY2795050):** `C1C[C@H](N(C1)CC2=CC=C(C=C2)OC3=C(C=C(C=C3)C(=O)N)Cl)C4=CN=CC=C4`
- **CID `44256416` ((R/S)-Aticaprant):** `CC1=CC(=CC(=C1)C2CCCN2CC3=CC=C(C=C3)OC4=C(C=C(C=C4)C(=O)N)F)C`
- **CID `56851586` ((R)-Aticaprant):** `CC1=CC(=CC(=C1)[C@H]2CCCN2CC3=CC=C(C=C3)OC4=C(C=C(C=C4)C(=O)N)F)C`
- **CID `4844974` (Neg. Control):** `CN(CC1=CC=CC=C1F)C(=O)C2=CC=C(C=C2)OC3=CC=CC=C3`

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Catalytic Acidic Clamp (`ASP218_A`, `ASP232_A`):**
   - Aticaprant's terminal **3-fluoro-4-phenoxybenzamide** (`-C(=O)NH2`, `HBD=1`) and protonatable pyrrolidine amine provide the critical polar/electrostatic anchor engaging the catalytic acidic pair **`ASP218_A` / `ASP232_A`** and the P-loop (`GLY99_A`–`GLY104_A`).
   - **Prediction (Negative Control CID `4844974`):** Removing the primary `-C(=O)NH2` donor and basic pyrrolidine nitrogen (`HBD=0`, tertiary `N-methyl` amide) while preserving the 4-phenoxybenzamide hydrophobic scaffold (`XLogP 4.5`) will trigger a **>30–100× potency cliff** (loss of ROCK2 biochemical inhibition) by breaking the required H-bond/salt-bridge network with `ASP218_A`/`ASP232_A`.

2. **Chiral Subpocket Complementarity (`ILE98_A`, `ALA119_A`, `ALA231_A`):**
   - The `(2S)`-3,5-dimethylphenylpyrrolidine moiety projects a rigid hydrophobic vector into the P-loop/adenine hydrophobic subsite (`ILE98_A`, `ALA119_A`, `ALA231_A`).
   - **Prediction (`CID 56851586` vs. `CID 44256416` vs. `CID 44129648`):** Stereoinversion to **`(R)`-Aticaprant (`CID 56851586`)** will clash with or fail to occupy the hydrophobic floor (`ALA119_A`/`ALA231_A`), causing a **>10-fold potency drop**, whereas racemic `(R/S)`-Aticaprant (`CID 44256416`) will show ~2-fold higher IC50 relative to pure `(S)`-Aticaprant.

3. **Hydrophobic-to-Polar Vector & Ortho-Halogen Tuning (`LY2444296`, `LY2459989`, `LY2795050`):**
   - Replacing the lipophilic 3,5-dimethylphenyl (`XLogP 5.0`) with **3-fluorophenyl (`LY2444296`, `XLogP 4.4`)** or **3-pyridinyl (`LY2459989`, `XLogP 3.2`)** decouples desolvation/non-specific lipophilic binding from true pocket engagement; a sharp loss for `LY2459989` (>10× vs. `LY2444296`) indicates strict hydrophobic packing at `ALA119_A`/`ILE98_A`, whereas retained/improved potency indicates a productive polar contact with `ARG100_A` or P-loop backbone.
   - Comparing the matched pair **`LY2459989` (`3-F`) vs. `LY2795050` (`3-Cl`)** directly probes steric/dihedral tolerance of the benzamide warhead in the `ASP218_A`/`ASP232_A` subpocket.

---

## 4. Recommended Assay Execution Order
1. **Tier 1 Dose-Response (10-pt ROCK2 biochemical kinase assay, ATP at $K_m$):** Test `Aticaprant (44129648)`, `LY2444296 (56655502)`, `LY2795050 (56851583)`, `(R)-Aticaprant (56851586)`, and `CID 4844974` in parallel to validate the dual stereochemical + HBD potency cliffs.
2. **Tier 2 Fine SAR:** Add `LY2459989 (134819873)` and `(R/S)-Aticaprant (44256416)` if `LY2795050` retains <1 µM ROCK2 activity, to deconvolute the `3-Cl` vs. `3-F` benzamide and 3-pyridyl contributions.