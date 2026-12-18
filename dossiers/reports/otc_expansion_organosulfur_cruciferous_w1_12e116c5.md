<!-- task_key=otc_expansion:organosulfur_cruciferous:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `organosulfur_cruciferous` (Wave 1)

**Theme:** Cruciferous & allium organosulfur food bioactives (sulforaphane, allicin, indole-3-carbinol stable analogs)

- **Verified Count:** 14 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 191.32-448.48), `RotB <= 9` (observed 2-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Glucoraphanin | 9548634 | `CS(=O)CCCC/C(=N\OS(=O)(=O)O)/S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 437.51 | 9 | 0 | Broccoli seed & sprout OTC glucosinolate supplement | Converted by gut microbiota or co-administered myrosinase to sulforaphane; partial intact uptake. |
| Glucoiberin | 656543 | `CS(=O)CCCC(=NOS(=O)(=O)O)S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 423.49 | 8 | 0 | Broccoli, cabbage & cauliflower glucosinolate | Hydrolyzed by plant myrosinase or gut microbiota to bioactive iberin. |
| Glucoerucin | 656539 | `CSCCCCC(=NOS(=O)(=O)O)S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 421.52 | 9 | 0 | Arugula (rocket) & broccoli seed glucosinolate | Converted by myrosinase/gut bacteria to erucin; interconverts with glucoraphanin. |
| Glucobrassicin | 656506 | `C1=CC=C2C(=C1)C(=CN2)CC(=NOS(=O)(=O)O)S[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O` | 448.48 | 6 | 0 | Cruciferous vegetable indole glucosinolate | Hydrolyzed in gut by myrosinase/microbiota to indole-3-carbinol. |
| Gluconasturtiin | 656555 | `C1=CC=C(C=C1)CCC(=NOS(=O)(=O)O)S[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O` | 423.47 | 7 | 0 | Watercress (Nasturtium officinale) phenethyl glucosinolate | Hydrolyzed in GI tract to bioactive phenethyl isothiocyanate. |
| Sinigrin | 6911854 | `C=CC/C(=N\OS(=O)(=O)O)/S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 359.38 | 6 | 0 | Black mustard, Brussels sprouts & wasabi glucosinolate | Hydrolyzed by myrosinase/gut flora to allyl isothiocyanate. |
| 3,3'-Diindolylmethane | 3071 | `C1=CC=C2C(=C1)C(=CN2)CC3=CNC4=CC=CC=C43` | 246.31 | 2 | 0 | Acid-condensation dimer of broccoli indole-3-carbinol (DIM OTC) | Low water solubility; microencapsulated OTC formulations achieve reliable oral uptake. |
| Ascorbigen | 3081416 | `C1[C@@H]([C@@H]2[C@](O1)(C(C(=O)O2)(CC3=CNC4=CC=CC=C43)O)O)O` | 305.29 | 2 | 0 | Fermented cabbage (sauerkraut) & brassica ascorbate-indole adduct | Hydrolyzed slowly in GI tract to release indole-3-carbinol and ascorbate. |
| Alyssin | 206035 | `CS(=O)CCCCCN=C=S` | 191.32 | 6 | 0 | Cruciferous brassica 5-methylsulfinylpentyl isothiocyanate | Lipophilic isothiocyanate; well absorbed orally and conjugated with glutathione. |
| 6-Methylsulfinylhexyl isothiocyanate | 9815648 | `CS(=O)CCCCCCN=C=S` | 205.35 | 7 | 0 | Japanese wasabi (Wasabia japonica) rhizome bioactive (6-MSITC) | Rapidly absorbed orally; metabolized and excreted via mercapturic acid pathway. |
| Erysolin | 3080557 | `CS(=O)(=O)CCCCN=C=S` | 193.29 | 5 | 0 | Cruciferous mustard (Erysimum) sulfonyl isothiocyanate | Absorbed orally; forms reversible glutathione and N-acetylcysteine conjugates. |
| S-Allylmercaptocysteine | 9794159 | `C=CCSSC[C@@H](C(=O)O)N` | 193.29 | 6 | 0 | Aged garlic extract (AGE) water-soluble organosulfur compound | Well absorbed orally; enters hepatic portal circulation and reduces to allyl mercaptan. |
| Ajoene | 5386591 | `C=CCSS/C=C/CS(=O)CC=C` | 234.41 | 8 | 0 | Oil-macerated garlic (Allium sativum) organosulfur compound | Lipophilic; absorbed in lipid phase and converted to mixed cellular disulfides. |
| R-Alpha-lipoic acid | 6112 | `C1CSS[C@@H]1CCCCC(=O)O` | 206.33 | 5 | 0 | Spinach, broccoli & OTC natural dithiolane antioxidant | Rapid oral absorption (~30-40%, higher as Na-R-ALA); peak plasma at 30-60 min. |