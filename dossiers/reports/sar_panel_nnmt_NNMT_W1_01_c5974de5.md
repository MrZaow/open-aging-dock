<!-- task_key=sar_panel:nnmt_NNMT_W1_01 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Panel: `NNMT_W1_01` (Nicotinamide *N*-methyltransferase)

### 1. Parent Design & Binding Site Context
- **Candidate:** `NNMT_W1_01` (`6-chloro-2-methyl-1H-indole-3-carboxamide`)
- **SMILES:** `Cc1[nH]c2cc(Cl)ccc2c1C(=O)N` *(novel AI-designed molecule; absent from PubChem and ChEMBL exact match)*
- **Consensus Docking Score:** `-8.832 kcal/mol`
- **Active-Site Residues:** `TYR20_A`, `LEU164_A`, `ASP167_A`, `ALA168_A`, `ALA198_A`, `SER201_A`, `TYR203_A`, `TYR204_A`, `SER213_A`, `ALA247_A`
- **Pharmacophore Mapping:** The `3-carboxamide` mimics the nicotinamide warhead, engaging the polar subpocket around `ASP167_A`, `SER201_A`, and `SER213_A`, while the indole core stacks with `TYR20_A` / `TYR203_A` / `TYR204_A` and projects the `2-methyl` and `6-chloro` substituents into the hydrophobic shelf (`LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`).

---

### 2. Verified Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Compound (IUPAC) | PubChem CID | CAS | SMILES | MW / XLogP | HBD / HBA | Verified Commercial Vendors | Structural Delta & SAR Probe |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| **Parent** | `6-chloro-2-methyl-1H-indole-3-carboxamide` (`NNMT_W1_01`) | *Novel (not indexed)* | — | `Cc1[nH]c2cc(Cl)ccc2c1C(=O)N` | — | — | Custom / AI Design | Reference hit (`-8.832 kcal/mol`) |
| **Analog 1** (Des-Cl MMP) | `2-methyl-1H-indole-3-carboxamide` | **12415229** | `67242-60-8` | `CC1=C(C2=CC=CC=C2N1)C(=O)N` | 174.20 / 1.3 | 2 / 1 | eMolecules, AstaTech, Key Organics/BIONET, AA BLOCKS, AbaChemScene, Fisher Sci | `6-Cl -> H`; isolates hydrophobic/steric gain of the C6 chlorine |
| **Analog 2** (C5-F Swap) | `5-fluoro-2-methyl-1H-indole-3-carboxamide` | **65335221** | *Not indexed* | `CC1=C(C2=C(N1)C=CC(=C2)F)C(=O)N` | 192.19 / 1.4 | 2 / 2 | AKos Consulting & Solutions | `6-Cl -> 5-F`; tests C5 vs C6 halogen vector & size/electronics tolerance |
| **Analog 3** (Minimal Core) | `1H-indole-3-carboxamide` | **2192542** | `1670-85-5` | `C1=CC=C2C(=C1)C(=CN2)C(=O)N` | 160.17 / 1.3 | 2 / 1 | Sigma-Aldrich/ChemScene, abcr GmbH, Santa Cruz Biotech, Key Organics | `6-Cl, 2-Me -> H, H`; paired with CID 12415229, quantifies C2-methyl contribution |
| **Analog 4** (N1-Me Core) | `1-methyl-1H-indole-3-carboxamide` | **823187** | `118959-44-7` | `CN1C=C(C2=CC=CC=C21)C(=O)N` | 174.20 / 1.1 | 1 / 1 | Sigma-Aldrich/ChemScene, Tebubio, Novus Chemstrength | `N1-H -> N1-Me` on core; tests whether indole N-H HBD is required |
| **Analog 5** (2° Amide) | `N-methyl-1H-indole-3-carboxamide` | **13068482** | `85729-23-3` | `CNC(=O)C1=CNC2=CC=CC=C21` | 174.20 / 1.7 | 2 / 1 | Apollo Scientific (via Sigma-Aldrich, eMolecules, Cymit Química) | `CONH2 -> CONHMe` on core; probes mono-N-methyl steric tolerance near `SER201_A`/`SER213_A` |
| **Negative Control** | `methyl 6-chloro-2-methyl-1H-indole-3-carboxylate` | **57443356** | *Not indexed* | `CC1=C(C2=C(N1)C=C(C=C2)Cl)C(=O)OC` | 223.65 / 2.9 | 1 / 2 | eNovation Chemicals, CATO Research Chemicals, Debye Scientific, BLD Pharm, CHIRALEN | `CONH2 -> COOCH3` on exact parent core; abolishes amide HBD & clashes in amide subpocket |

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Amide Warhead Anchoring — Negative Control `CID 57443356` vs `NNMT_W1_01`):**
   Replacing the primary `3-carboxamide` (`-CONH2`) with the exact-core methyl ester (`CID 57443356`, `-COOCH3`) eliminates both amide `-NH2` hydrogen-bond donors (`HBD` drops from 2 to 1, `TPSA` drops to `42.1 Å²`) and introduces steric bulk (`-OCH3`) into the tight nicotinamide-amide subpocket formed by `ASP167_A`, `SER201_A`, and `SER213_A` adjacent to `TYR20_A`. **Prediction:** `CID 57443356` will suffer a sharp potency cliff (`>= 10- to 100-fold` loss of NNMT inhibition / negligible activity at top concentration), confirming that specific primary-amide H-bonding—rather than nonspecific hydrophobic burial of the 6-chloro-2-methylindole core—drives `NNMT_W1_01` binding.

2. **Secondary Polar Vector Check (`CID 13068482` and `CID 823187` vs `CID 2192542`):**
   - Comparing `CID 13068482` (`CONHMe`) to `CID 2192542` (`CONH2`) tests whether the amide subpocket tolerates a single N-methyl exit vector toward `SER201_A`/`SER213_A`. Retention of partial activity in `CID 13068482` identifies an accessible growth vector; complete loss indicates a tightly enclosed `-NH2` bidentate clamp.
   - Comparing `CID 823187` (`N1-Me`) to `CID 2192542` (`N1-H`) resolves whether the indole `N1-H` makes an obligatory polar interaction or faces solvent/hydrophobic space; if `CID 823187` retains activity, `N1` is validated for future linker/solubility elaboration.

3. **Hydrophobic Shelf & Halogen Vector Deconvolution (`CID 12415229`, `CID 65335221`, `CID 2192542`):**
   - Comparing `NNMT_W1_01` to its exact des-chloro pair `CID 12415229` quantifies the binding energy gain from the `6-Cl` substituent against `LEU164_A`/`ALA168_A`/`ALA198_A`/`ALA247_A`.
   - Comparing `CID 12415229` (`2-Me`) to `CID 2192542` (`2-H`) measures the combined hydrophobic contact and C3-carboxamide torsional pre-organization imparted by the C2-methyl group.
   - `CID 65335221` (`5-F, 2-Me`) tests whether moving halogenation from C6 to C5 preserves activity near `TYR203_A`/`TYR204_A`.

---

### 4. Recommended Experimental Sequence
1. **Tier 1 (Cliff & Core Validation):** Assay `CID 57443356` (negative control), `CID 12415229` (des-chloro MMP), and `CID 2192542` (core) in parallel with synthesized `NNMT_W1_01` (or as pre-synthesis SAR baseline) in a biochemical NNMT methyltransferase activity assay (e.g., SAH-coupled / LC-MS) at 10–100 µM followed by 8-point IC50 curves.
2. **Tier 2 (Vector Mapping):** Run `CID 65335221`, `CID 823187`, and `CID 13068482` to map C5 vs C6 halogenation, `N1` substitution tolerance, and amide `N`-methylation limits prior to committing to custom C6/C2 analog synthesis.