<!-- task_key=otc_expansion:phenolic_acids_lignans:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `phenolic_acids_lignans` (Wave 3)

**Theme:** Dietary phenolic acids, hydroxycinnamates, coumarins & flax/sesame/schisandra/magnolia lignans — Dietary phenolic acids, hydroxycinnamate esters, diferulates & oat/safflower/pepper phenolamides

- **Verified Count:** 14 / 12-14 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 182.17-386.36), `RotB <= 9` (observed 2-7), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1+2 or cross-wave overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Veratric acid | 7121 | `COC1=C(C=C(C=C1)C(=O)O)OC` | 182.17 | 3 | 0 | Whole grains, vanilla, fruits & culinary herbs (3,4-dimethoxybenzoic acid) | Well absorbed orally; O-methylation resists rapid conjugation and extends plasma residence. |
| 4-O-Methylgallic acid | 78016 | `COC1=C(C=C(C=C1O)C(=O)O)O` | 184.15 | 2 | 0 | Green/black tea & berry gallic acid dietary phase II metabolite | Water-soluble phenolic acid; absorbed in small intestine and excreted renally. |
| Dihydrosinapic acid | 84681 | `COC1=CC(=CC(=C1O)OC)CCC(=O)O` | 226.23 | 5 | 0 | Whole-grain & brassica gut microbial sinapic acid metabolite | Readily absorbed across colonic epithelium; circulates with higher stability than parent acid. |
| Methyl ferulate | 5357283 | `COC1=C(C=CC(=C1)/C=C/C(=O)OC)O` | 208.21 | 3 | 0 | Rice bran, propolis & cereal grain hydroxycinnamate methyl ester | Higher passive permeability than free ferulic acid; hydrolyzed by esterases in vivo. |
| Methyl sinapate | 5321318 | `COC1=CC(=CC(=C1O)OC)/C=C/C(=O)OC` | 238.24 | 4 | 0 | Rapeseed, mustard & brassica hydroxycinnamate ester | Lipophilic ester with favorable gut permeation; cleaved to sinapic acid in liver/plasma. |
| Coutaric acid | 57517924 | `C1=CC(=CC=C1/C=C/C(=O)O[C@H]([C@H](C(=O)O)O)C(=O)O)O` | 296.23 | 6 | 0 | Grapes (Vitis vinifera) & white wine p-coumaroyltartaric ester | Partially absorbed in upper GI; colonic microbiota cleave ester bond to release p-coumaric acid. |
| Fertaric acid | 22298372 | `COC1=C(C=CC(=C1)/C=C/C(=O)OC(C(C(=O)O)O)C(=O)O)O` | 326.26 | 7 | 0 | Grapes (Vitis vinifera) & wine feruloyltartaric hydroxycinnamate | Slow upper-GI uptake; hydrolyzed in colon to absorbable ferulic and dihydroferulic acids. |
| 4-O-Feruloylquinic acid | 10177048 | `COC1=C(C=CC(=C1)/C=C/C(=O)OC2[C@@H](CC(C[C@H]2O)(C(=O)O)O)O)O` | 368.34 | 5 | 0 | Green & roasted coffee bean (Coffea arabica) feruloylquinate | Partially absorbed intact in small intestine; cleaved in colon to ferulic acid metabolites. |
| 5,5'-Diferulic acid | 5281770 | `COC1=CC(=CC(=C1O)C2=C(C(=CC(=C2)/C=C/C(=O)O)OC)O)/C=C/C(=O)O` | 386.36 | 7 | 0 | Wheat bran, corn & oat bran cell-wall diferulate dimer | Released during cereal digestion/fermentation; absorbed in colon as free acid and conjugates. |
| Avenanthramide D | 6443019 | `C1=CC=C(C(=C1)C(=O)O)NC(=O)/C=C/C2=CC=C(C=C2)O` | 283.28 | 4 | 0 | Oat (Avena sativa) bran & whole-grain p-coumaroylanthranilate | Orally bioavailable (~2 h Tmax); circulates in plasma as free and glucuronide conjugates. |
| Avenanthramide E | 10245047 | `COC1=C(C=CC(=C1)/C=C/C(=O)NC2=CC=CC=C2C(=O)O)O` | 313.31 | 5 | 0 | Oat (Avena sativa) bran feruloylanthranilate phenolamide | Absorbed in small intestine; prolonged plasma persistence vs simple hydroxycinnamates. |
| N-trans-Feruloyltyramine | 5280537 | `COC1=C(C=CC(=C1)/C=C/C(=O)NCCC2=CC=C(C=C2)O)O` | 313.35 | 6 | 0 | Black pepper, goji berry, garlic & hemp seed phenolamide | Moderate oral absorption; metabolized via hepatic glucuronidation and sulfation. |
| N-trans-p-Coumaroyltyramine | 5372945 | `C1=CC(=CC=C1CCNC(=O)/C=C/C2=CC=C(C=C2)O)O` | 283.33 | 5 | 0 | Goji berry, barley & garlic hydroxycinnamoyl amide (paprazine) | Passive intestinal permeability; enters portal circulation and undergoes phase II conjugation. |
| N-Feruloylserotonin | 5969616 | `COC1=C(C=CC(=C1)/C=C/C(=O)NCCC2=CNC3=C2C=C(C=C3)O)O` | 352.39 | 6 | 0 | Safflower (Carthamus tinctorius) seed meal antioxidant phenolamide | Lipophilic indole-cinnamide; orally absorbed and penetrates peripheral/vascular tissues. |