<!-- task_key=sar_panel:15pgdh_AI_DES_fbdd1794 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `HI-AZETIDINE-ACID` (`15pgdh_AI_DES_fbdd1794`)

### 1. Candidate & Binding-Pocket Context
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)
- **Parent Design:** `HI-AZETIDINE-ACID` (`O=C(c1cc2c(O)cccc2[nH]1)N1CC(Cc2ccc(C(=O)O)cc2)C1`; consensus docking `-10.111 kcal/mol`, `md_verdict: null`)
- **Novelty Check:** Exact SMILES returned `404 PUGREST.NotFound` in PubChem and zero exact hits in ChEMBL, confirming `AI_DES_fbdd1794` is a novel AI-designed `4-hydroxy-1H-indole-2-carbonyl` / `3-(4-carboxybenzyl)azetidine` hybrid. *(Note: the 2 pre-fetched ClinicalTrials.gov records `NCT00267267` and `NCT02227784` are terminated CETP cholesterol trials unrelated to 15-PGDH.)*
- **Pocket Architecture (`15-PGDH`):** Docking places the ligand across two complementary sub-sites:
  1. **Polar H-bond / catalytic-lid anchor (`GLN148_A`, `GLN147_A`, `ASN95_A`, `GLY184_A`):** engages the `4-hydroxy-1H-indole-2-carbonyl` warhead (indole `N1-H` donor, `C4-OH` phenolic donor/acceptor, and tertiary amide `C=O` acceptor).
  2. **Lipophilic substrate channel (`LEU139_A`, `ALA140_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `MET213_A`):** sandwiches the central azetidine/benzyl spacer and directs the terminal `4-COOH` toward solvent/polar rim contacts.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All 6 compounds are verified in PubChem (`Chemical Vendors = true`) with exact CIDs, CAS registry numbers, and canonical connectivity SMILES:

| Role | Compound Name | PubChem CID | CAS | ChEMBL ID | Connectivity SMILES | MW / XLogP / TPSA (Å²) | Structural Perturbation vs. Parent |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Analog 1** *(Phenol regioisomer)* | `(4-benzylpiperidin-1-yl)-(6-hydroxy-1H-indol-2-yl)methanone` | `9797767` | `420135-92-8` | `CHEMBL333936` | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=C(N3)C=C(C=C4)O` | `334.4` / `4.2` / `56.3` | Shifts indole `-OH` (`C4 -> C6`), expands azetidine -> piperidine, deletes terminal `4-COOH` |
| **Analog 2** *(Des-hydroxy matched pair)* | `(4-benzylpiperidin-1-yl)-(1H-indol-2-yl)methanone` | `9204502` | `919735-30-1` | `CHEMBL476625` | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4N3` | `318.4` / `4.9` / `36.1` | Matched des-OH pair to `9797767` (`4-OH -> H`), probing indole `-OH` H-bond energy |
| **Analog 3** *(Indole C5-F bioisostere)* | `(4-benzylpiperidin-1-yl)-(5-fluoro-1H-indol-2-yl)methanone` | `4901362` | `420136-82-9` | — | `C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=C(N3)C=CC(=C4)F` | `336.4` / `4.6` / `36.1` | Replaces phenolic `-OH` H-bond donor with non-donating `5-F` inductive/packing probe |
| **Analog 4** *(Linker aza-scan)* | `(4-benzylpiperazin-1-yl)-(1H-indol-2-yl)methanone` | `5230237` | `41717-13-9` | `CHEMBL476624` | `C1CN(CCN1CC2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4N3` | `319.4` / `3.5` / `39.3` | `CH -> N` swap at piperidine C4 (`XLogP` `-1.4` units), probing polarity tolerance in `ILE190`/`ILE194`/`MET213` channel |
| **Analog 5** *(Truncated acid probe)* | `1-(1H-indole-2-carbonyl)pyrrolidine-3-carboxylic acid` | `63006049` | `1285592-97-3` | — | `C1CN(CC1C(=O)O)C(=O)C2=CC3=CC=CC=C3N2` | `258.27` / `1.5` / `73.4` | Retains `1H-indole-2-carbonyl` + `-COOH` on 5-membered pyrrolidine, deleting benzyl hydrophobic spacer |
| **Negative Control** *(Polar block + steric clash)* | `(4-benzylpiperazin-1-yl)-(1-methylindol-2-yl)methanone` | `45493877` | `1190283-20-5` | — | `CN1C2=CC=CC=C2C=C1C(=O)N3CCN(CC3)CC4=CC=CC=C4` | `333.4` / `3.2` / `28.5` | Matched `N1-Me` to `5230237`: ablates indole `N-H` donor, twists amide dihedral, and clashes with `GLY184_A`/`ALA140_A`/`LEU139_A` |

---

### 3. Testable SAR Hypothesis & Potency-Cliff Predictions

**Core Hypothesis:** High-affinity 15-PGDH engagement of `HI-AZETIDINE-ACID` (`-10.111 kcal/mol`) requires a **bidentate polar anchor at the indole-2-carbonyl headgroup** (`N1-H` + correctly positioned `-OH` interacting with `GLN148_A` / `GLN147_A` / `ASN95_A`) coupled to **uninterrupted hydrophobic packing** along the `LEU139_A`/`ALA140_A`/`ILE190_A`/`ILE194_A`/`ILE210_A`/`MET213_A` tunnel. Removing the indole `N1-H` donor or perturbing the `C4-OH` vector induces a sharp potency cliff (`>10–50×` loss in `IC50`).

1. **Indole `N1-H` Donor Cliff (`CID 5230237` vs. Negative Control `CID 45493877`):**
   - *Prediction:* `N1`-methylation (`CID 45493877`) ablates the `N1-H···O` hydrogen bond to `GLN148_A`/`ASN95_A` and forces an out-of-plane twist between the indole ring and the C2-amide carbonyl (`C=O`), causing a steric clash against the `LEU139_A`/`ALA140_A`/`GLY184_A` wall. `CID 45493877` is predicted to be **inactive (`IC50 > 50–100 µM`, `ΔTm < 0.5 °C`)** relative to `CID 5230237`.
2. **Phenolic `-OH` Regiochemistry & H-Bond Requirement (`CID 9797767` vs. `CID 9204502` vs. `CID 4901362`):**
   - *Prediction:* If `C4-OH` in the parent forms an essential H-bond with `GLN148_A`/`GLN147_A`, shifting `-OH` to `C6` (`CID 9797767`) will partially alter potency (`2–10×` shift depending on pocket hydration), whereas deleting `-OH` (`CID 9204502`) or replacing it with non-donating `5-F` (`CID 4901362`) will expose the exact energetic penalty (`~1.5–2.5 kcal/mol`, `~10–30×` `IC50` drop) of losing the phenolic H-bond.
3. **Hydrophobic Channel vs. Terminal Carboxylate Contribution (`CID 9204502` vs. `CID 5230237` vs. `CID 63006049`):**
   - *Prediction:* Swapping the lipophilic piperidine C4 for a more polar piperazine `N4` (`CID 5230237`, `XLogP 3.5` vs `4.9`) tests desolvation penalties inside the `ILE190_A`/`ILE194_A`/`ILE210_A`/`MET213_A` cluster; a `>5×` loss for `5230237` vs `9204502` confirms an obligate hydrophobic tunnel. Conversely, if `CID 63006049` (which keeps `-COOH` but deletes the benzyl ring) loses activity (`IC50 > 50 µM`), it proves the benzyl aromatic ring—not the carboxylate alone—drives productive `ILE190`/`ILE194`/`MET213` engagement.

**Experimental Assay Plan:** Profile all 6 analogs in a 10-point 15-PGDH biochemical NADH-fluorescence inhibition assay (`IC50`) alongside differential scanning fluorimetry (`ΔTm` ± `NAD+`), using `CID 45493877` as the matched negative control to validate target-specific SAR prior to synthesizing the exact AI-designed azetidine-benzoic acid (`AI_DES_fbdd1794`).