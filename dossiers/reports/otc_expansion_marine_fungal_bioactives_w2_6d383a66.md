<!-- task_key=otc_expansion:marine_fungal_bioactives:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `marine_fungal_bioactives` (Wave 2)

**Theme:** Edible mushroom / marine algae bioactives (ergothioneine, fucoidan small molecules, hericenones)

- **Verified Count:** 15 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 196.24-516.70), `RotB <= 9` (observed 0-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1 or cross-theme overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Trehalose | 7427 | `C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O[C@@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O)O)O)O)O` | 342.30 | 4 | 0 | Edible mushrooms (shiitake, maitake, oyster) / OTC GRAS disaccharide | Partially hydrolyzed by intestinal trehalase (~0.5-1% intact uptake); slow glycemic curve. |
| Eritadenine | 159961 | `C1=NC(=C2C(=N1)N(C=N2)C[C@H]([C@H](C(=O)O)O)O)N` | 253.22 | 4 | 0 | Shiitake (Lentinula edodes) edible mushroom purine alkaloid | Absorbed in small intestine (~10-20%); modulates hepatic phospholipid methylation. |
| Hericenone A | 11782478 | `CC(=CC(=O)C/C(=C/CC1=C(C=C2C(=C1O)COC2=O)OC)/C)C` | 330.40 | 6 | 0 | Hericium erinaceus (Lion's mane) fruiting body meroterpenoid | Lipophilic fungal bioactive; oral absorption enhanced with dietary fats. |
| Hericerin | 102195678 | `CC(=CCC/C(=C/CC1=C(C=C2CN(C(=O)C2=C1O)CCC3=CC=CC=C3)OC)/C)C` | 419.60 | 9 | 0 | Hericium erinaceus (Lion's mane) fruiting body isoindolinone | Lipophilic; crosses intestinal barrier in micellar phase and distributes to CNS. |
| Erinacine B | 9980261 | `CC(C)C1=C2[C@H]3CC=C([C@@H]4[C@@H]([C@@]3(CC[C@]2(CC1)C)C)O[C@H]5[C@H](O4)[C@H]([C@@H](CO5)O)O)C=O` | 432.50 | 2 | 0 | Hericium erinaceus mycelium cyathane-xyloside diterpenoid | Orally absorbed diterpene; penetrates blood-brain barrier in preclinical PK. |
| Ganoderic acid B | 471003 | `C[C@H](CC(=O)C[C@@H](C)C(=O)O)[C@H]1CC(=O)[C@@]2([C@@]1(CC(=O)C3=C2[C@H](C[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)O)C)C` | 516.70 | 6 | 0 | Ganoderma lucidum (Reishi) mushroom lanostane triterpenoid | Moderate oral absorption (~10-15%); hepatic CYP metabolism and biliary excretion. |
| Ganoderic acid DM | 11784642 | `C[C@H](CC/C=C(\C)/C(=O)O)[C@H]1CC[C@@]2([C@@]1(CCC3=C2C(=O)C[C@@H]4[C@@]3(CCC(=O)C4(C)C)C)C)C` | 468.70 | 5 | 0 | Ganoderma lucidum (Reishi) mushroom triterpenoid | Lipophilic lanostane; improved oral uptake in lipid/standardized extract matrices. |
| Betulin | 72326 | `CC(=C)[C@@H]1CC[C@]2([C@H]1[C@H]3CC[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)CO` | 442.70 | 2 | 0 | Chaga mushroom (Inonotus obliquus) & birch bark lupane triterpene | Low aqueous solubility; micronized/lipid formulations boost oral bioavailability. |
| Trametenolic acid | 12309443 | `CC(=CCC[C@H]([C@H]1CC[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)C)C(=O)O)C` | 456.70 | 5 | 0 | Chaga & Poria cocos edible mushroom lanostane triterpenoid | Absorbed in small intestine; undergoes hepatic oxidation and glucuronidation. |
| 7-Phloroeckol | 10480940 | `C1=C(C=C(C=C1O)OC2=C(C=C(C3=C2OC4=C(C=C(C=C4O3)OC5=C(C=C(C=C5O)O)O)O)O)O)O` | 496.40 | 4 | 0 | Ecklonia cava edible brown seaweed phlorotannin | Absorbed in upper/lower GI; circulates primarily as phase II sulfate/glucuronide conjugates. |
| Dioxinodehydroeckol | 10429214 | `C1=C(C=C2C(=C1O)OC3=C(O2)C4=C(C(=C3)O)OC5=CC(=CC(=C5O4)O)O)O` | 370.30 | 0 | 0 | Ecklonia cava edible brown algae phlorotannin | Moderate passive gut permeability; rapid hepatic phase II conjugation. |
| Loliolide | 100332 | `C[C@@]12C[C@H](CC(C1=CC(=O)O2)(C)C)O` | 196.24 | 0 | 0 | Edible brown seaweed (Sargassum, Undaria wakame) monoterpene lactone | Low MW and favorable lipophilicity support rapid passive oral absorption. |
| Laminaribiose | 122350 | `C([C@@H]1[C@H]([C@@H]([C@H]([C@@H](O1)O[C@H]([C@H](C=O)O)[C@@H]([C@@H](CO)O)O)O)O)O)O` | 342.30 | 8 | 0 | Edible brown kelp (Laminaria) laminarin beta-1,3-disaccharide | Resistant to upper-GI digestion; fermented in colon and partially absorbed. |
| Porphyra-334 | 6857486 | `C[C@@H]([C@H](C(=O)O)NC1=C(C(=NCC(=O)O)CC(C1)(CO)O)OC)O` | 346.33 | 8 | 0 | Edible red seaweed (Porphyra / nori) mycosporine-like amino acid | Water-soluble zwitterionic MAA; absorbed via intestinal amino acid/peptide pathways. |
| Saringosterol | 14161394 | `C[C@H](CCC(C=C)(C(C)C)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C` | 428.70 | 6 | 0 | Edible brown algae (Sargassum fusiforme / hijiki) phytosterol | Absorbed via intestinal sterol micelles/NPC1L1; distributes to liver and brain. |