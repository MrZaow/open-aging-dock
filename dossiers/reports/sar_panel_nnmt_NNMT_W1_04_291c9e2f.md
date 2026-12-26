<!-- task_key=sar_panel:nnmt_NNMT_W1_04 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `NNMT_W1_04` (Nicotinamide N-methyltransferase)

## 1. Parent Candidate Summary
- **Candidate ID:** `nnmt_NNMT_W1_04` (`NNMT_W1_04`)
- **Chemical Name (IUPAC):** 6-methoxy-2-methyl-1H-indole-3-carboxamide
- **SMILES:** `COc1ccc2c(C(=O)N)c(C)[nH]c2c1`
- **PubChem Status:** Novel AI-designed structure (`CID=0` / not indexed in PubChem)
- **Consensus Docking Score:** `-8.736 kcal/mol` (`md_verdict: null`)
- **Binding Pocket Residues:** `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR203_A`, `TYR204_A`, `SER213_A`, `ALA247_A`

---

## 2. Matched SAR Analog & Negative-Control Panel

All 5 close analogs and the primary matched negative control have verified PubChem CIDs; 5 of 6 have verified CAS numbers and confirmed commercial availability from catalog vendors (Sigma-Aldrich, Fisher Scientific, Enamine, Ambeed, BLDPharm).

| Role | Compound Name | PubChem CID | CAS Number | Structural Delta vs. `NNMT_W1_04` | Pocket Probe / Expected SAR Vector |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | 6-methoxy-2-methyl-1H-indole-3-carboxamide | *Novel (not in PubChem)* | — | Reference (`COc1ccc2c(C(=O)N)c(C)[nH]c2c1`) | Anchors nicotinamide site (`ASP197_A`, `SER201_A`/`SER213_A`) + `TYR204_A` $\pi$-stack + `LEU164_A`/`ALA168_A` hydrophobic fit |
| **Analog 1** *(Close)* | 5-methoxy-2-methyl-1H-indole-3-carboxamide | `24160159` | — | **6-OMe → 5-OMe** regioisomer (MW 204.22, XLogP 1.3, HBD 2, HBA 2, TPSA 68.1) | Tests steric/dipolar vector of the aryl methoxy in the `ALA168_A`/`LEU164_A`/`ALA247_A` subpocket |
| **Analog 2** *(Close)* | 2-methyl-1H-indole-3-carboxamide | `12415229` | `67242-60-8` | **Des-6-OMe** (removes C6-methoxy; MW 174.20; Sigma-Aldrich / Fisher / Enamine) | Isolates $\Delta\Delta G$ of 6-OMe hydrophobic contact and indole $\pi$-electron enrichment for `TYR204_A` stacking |
| **Analog 3** *(Close)* | 1H-indole-3-carboxamide | `2192542` | `1670-85-5` | **Des-6-OMe, des-2-Me** minimal core (Sigma-Aldrich) | Paired with CID `12415229` to isolate C2-methyl contribution (hydrophobic cleft + amide torsional pre-organization) |
| **Analog 4** *(Close)* | *N*-methyl-1H-indole-3-carboxamide | `13068482` | `85729-23-3` | **3-CONH2 → 3-CONHMe** + des-6-OMe, des-2-Me (Sigma-Aldrich) | Removes one primary amide HBD; probes bidentate H-bonding to `ASP197_A` / `SER201_A` / `SER213_A` |
| **Analog 5** *(Close)* | 1-methyl-1H-indole-3-carboxamide | `4192972` | `118959-44-7` | **N1-H → N1-Me** + des-6-OMe, des-2-Me (Sigma-Aldrich) | Blocks indole N1–H H-bond donor (`ASP167_A` / `ASP197_A` contact) while retaining intact `-CONH2` |
| **Negative Control** | 2-methyl-1H-indole-3-carboxylic acid | `3159671` | `63176-44-3` | **3-CONH2 → 3-COOH** + des-6-OMe (Sigma-Aldrich) | **Abolishes nicotinamide-mimetic amide H-bond donors and introduces anionic carboxylate repulsion vs. `ASP197_A`/`ASP167_A`** |

*(Optional secondary custom/library negative control: **6-methoxy-1,2-dimethylindole-3-carboxamide**, PubChem CID `71165672`, SMILES `CC1=C(C2=C(N1C)C=C(C=C2)OC)C(=O)N`, MW 218.25, HBD 1, TPSA 57.3 — exact N1-Me matched pair of `NNMT_W1_04`.)*

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Warhead & H-Bond Network — `ASP197_A`, `SER201_A`, `SER213_A`):**
   - In human NNMT, `ASP197_A` is catalytically essential near the nicotinamide amide moiety, while `SER201_A` and `SER213_A` sit within the active-site cap loop (`TYR203_A`–`SER212`) forming a polar recognition network.
   - **Prediction:** `NNMT_W1_04` relies on its neutral primary 3-carboxamide (`-CONH2`) as a nicotinamide mimetic. Replacing `-CONH2` with `-COOH` (**CID `3159671`, Negative Control**) is predicted to produce a **>50–100-fold potency cliff (complete loss of inhibition up to 100 µM)** due to loss of both amide NH donors and electrostatic repulsion with `ASP197_A` / `ASP167_A`.
   - Mono-methylation of the amide (**CID `13068482` vs. CID `2192542`**) will test whether *both* amide protons are required for bidentate bridging (`ASP197_A` + `SER201_A`/`SER213_A`) or if a single secondary amide NH suffices (predicted 5–20-fold drop if both donors are engaged).

2. **Indole N1–H Donor vs. `TYR204_A` $\pi$–$\pi$ Stacking (`ASP167_A`, `TYR204_A`):**
   - `TYR204_A` and `LEU164_A` form the apolar aromatic clamp that $\pi$-stacks with nicotinamide-competitive ligands, while `ASP167_A` lines the substrate pocket.
   - **Prediction:** If the indole N1–H donates a productive H-bond to `ASP167_A` (or `ASP197_A`), N1-methylation (**CID `4192972` vs. CID `2192542`**; and optionally **CID `71165672` vs. `NNMT_W1_04`**) will trigger a **>10–30-fold potency cliff** via H-bond loss and steric clash at the N1 face.

3. **Substituent & Torsional Fine-Tuning (`LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`):**
   - **C2-Methyl effect (`12415229` vs. `2192542`):** The C2-Me group occupies the small hydrophobic region (`ALA198_A`/`ALA247_A`) and sterically twists the 3-carboxamide slightly out of the indole plane to align with `ASP197_A`/`SER201_A`; removing C2-Me is predicted to reduce potency ~3–10-fold.
   - **6-OMe vs. 5-OMe regioisomerism (`24160159` vs. `12415229`):** Moving or deleting the 6-OMe probes whether the methoxy oxygen forms a directional contact or steric fit near `ALA168_A`/`LEU164_A`; a >5-fold difference between 5-OMe (`24160159`) and des-OMe (`12415229`) would confirm a specific subpocket vector guiding follow-up synthesis around C6.

4. **Recommended Experimental Validation:**
   - Profile all 6 purchasable compounds (10-point dose–response, 0.1–100 µM) in a recombinant human NNMT biochemical methyltransferase assay (monitoring SAH formation or 1-methylnicotinamide readout at $K_m$ nicotinamide and SAM), confirming competitive mode via $K_m$ shift / DSF thermal-shift orthogonally.