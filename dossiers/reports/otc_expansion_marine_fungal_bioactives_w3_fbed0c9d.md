<!-- task_key=otc_expansion:marine_fungal_bioactives:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `marine_fungal_bioactives` (Wave 3)

**Focus:** Lion's Mane Cyathane/Meroterpenoid Bioactives & Brown Seaweed Phlorotannins
**Theme:** Edible mushroom / marine algae bioactives (ergothioneine, fucoidan small molecules, hericenones)
- **Verified Count:** 14 / 12-14 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 250.21-498.40), `RotB <= 9` (observed 1-7), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES (`formal charge = 0`), zero Wave 1+2 or cross-wave overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Erinacine D | 9912965 | `CCOC1CC2C3=C(CCC3(CCC2(C(C=C1C=O)OC4C(C(C(CO4)O)O)O)C)C)C(C)C` | 478.63 | 6 | 0 | Hericium erinaceus (Lion's mane) mycelium cyathane-xyloside diterpenoid; OTC extracts | Lipophilic diterpene glycoside; absorbed in small intestine and distributes to peripheral/CNS tissues. |
| Erinacine E | 73082498 | `CC(C)C1=C2C3CC=C4C5C(C3(CCC2(CC1)C)C)OC6C5(C(C(C4O)(CO6)O)O)O` | 432.56 | 1 | 0 | Hericium erinaceus (Lion's mane) mycelium cyathane-xyloside diterpenoid | Orally absorbed tricyclic cyathane; promotes NGF/BDNF signaling with moderate hepatic clearance. |
| Erinacine G | 10552092 | `CC(C)C(=O)CC[C@@]1(CC[C@@]2([C@@H](C1=O)CC=C3[C@@H]4[C@@H]2OC5C4(C(C(C3O)(CO5)O)O)O)C)C` | 464.56 | 4 | 0 | Hericium erinaceus (Lion's mane) mycelium cyathane diterpenoid | Polar polyhydroxylated cyathane; moderate passive gut permeability and renal/biliary elimination. |
| Erinacine I | 165365826 | `CC(C)C1=C2[C@H]3C[C@@H]4C=C([C@]([C@@]3(CC[C@]2(CC1)C)C)(O4)O)COC(=O)C` | 360.49 | 3 | 0 | Hericium erinaceus (Lion's mane) mycelium cyathane diterpenoid aglycone | Lower MW aglycone with higher lipophilicity and improved passive intestinal/BBB permeation. |
| Hericenone J | 44588895 | `CC(=CCC/C(=C/CC1=C(C=C2COC(=O)C2=C1O)OC)/C)C` | 316.40 | 6 | 0 | Hericium erinaceus (Lion's mane) fruiting body prenylated meroterpenoid | Prenylated resorcinol-phthalide; micellar lipid absorption with hepatic phase I/II metabolism. |
| Erinacerin A | 11524866 | `CC(=CC(=O)CC1(CCC2=C(C=C3C(=C2O1)CN(C3=O)CCC4=CC=CC=C4)OC)C)C` | 433.55 | 7 | 0 | Hericium erinaceus (Lion's mane) fruiting body isoindolinone alkaloid | Neutral aromatic isoindolinone; moderate oral bioavailability and hepatic CYP oxidation. |
| Corallocin A | 132524618 | `C/C(=C\CC1=C(C=C2C(=C1O)COC2=O)OC)/CC/C=C(\C)/C(=O)O` | 346.38 | 7 | 0 | Hericium coralloides / Hericium erinaceus fruiting body meroterpenoid | Amphipathic carboxylated meroterpenoid; absorbed in upper GI and glucuronidated. |
| 2-Phloroeckol | 5320532 | `C1=C(C=C(C=C1O)OC2=C(C=C(C3=C2OC4=C(C=C(C=C4O3)O)O)O)OC5=C(C=C(C=C5O)O)O)O` | 496.38 | 4 | 0 | Ecklonia cava & Ecklonia stolonifera edible brown seaweed phlorotannin | Polyphenolic dibenzo-p-dioxin phlorotannin; absorbed partially and circulates as sulfate/glucuronide. |
| Fucophlorethol A | 14020569 | `C1=C(C=C(C(=C1O)C2=C(C=C(C=C2O)OC3=C(C=C(C=C3O)O)O)O)O)O` | 374.30 | 3 | 0 | Fucus vesiculosus & brown kelp edible seaweed phlorotannin trimer | Moderate-MW brown algal polyphenol; undergoes intestinal and hepatic phase II conjugation. |
| Triphlorethol A | 23427055 | `C1=C(C=C(C=C1O)OC2=C(C=C(C=C2O)OC3=C(C=C(C=C3O)O)O)O)O` | 374.30 | 4 | 0 | Ecklonia cava & Eisenia bicyclis edible brown seaweed phlorotannin | Hydrophilic phlorotannin trimer; upper/colonic absorption with extensive glucuronidation. |
| Diphlorethol | 14020558 | `C1=C(C=C(C=C1O)OC2=C(C=C(C=C2O)O)O)O` | 250.21 | 2 | 0 | Fucus & Ecklonia edible brown seaweed phlorotannin dimer | Low-MW phlorotannin dimer with superior passive gut permeability versus high-MW polymers. |
| Difucol | 433697 | `C1=C(C=C(C(=C1O)C2=C(C=C(C=C2O)O)O)O)O` | 250.21 | 1 | 0 | Fucus vesiculosus edible brown seaweed biphenyl phlorotannin dimer | Compact biphenyl hexol (MW 250 Da); rapidly absorbed and excreted as phase II conjugates. |
| Trifucol | 71401226 | `C1=C(C=C(C(=C1O)C2=C(C(=C(C=C2O)O)C3=C(C=C(C=C3O)O)O)O)O)O` | 374.30 | 2 | 0 | Fucus vesiculosus edible brown seaweed phlorotannin trimer | Oligomeric fucophlorethol; absorbed in small intestine and colon after partial microbial cleavage. |
| Tetrafucol A | 71308278 | `C1=C(C=C(C(=C1O)C2=C(C(=C(C=C2O)O)C3=C(C=C(C(=C3O)C4=C(C=C(C=C4O)O)O)O)O)O)O)O` | 498.40 | 3 | 0 | Fucus vesiculosus edible brown seaweed phlorotannin tetramer | Tetrameric phlorotannin near upper Lipinski MW boundary; slow colonic absorption and conjugation. |