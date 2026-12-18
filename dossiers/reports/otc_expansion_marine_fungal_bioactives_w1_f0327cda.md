<!-- task_key=otc_expansion:marine_fungal_bioactives:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `marine_fungal_bioactives` (Wave 1)

**Theme:** Edible mushroom / marine algae bioactives (ergothioneine, fucoidan small molecules, hericenones)

- **Verified Count:** 14 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 182.17-528.77), `RotB <= 9` (observed 2-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Ergothioneine | 5351619 | `C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-]` | 229.30 | 4 | 0 | Edible mushrooms (lion's mane, oyster, porcini) / OTC longevity amino acid | Specifically absorbed via OCTN1 (SLC22A4) transporter; long tissue half-life (~30 days). |
| Hericenone B | 14482559 | `CC(=CC(=O)C/C(=C/CC1=C(C=C2CN(C(=O)C2=C1O)CCC3=CC=CC=C3)OC)/C)C` | 433.55 | 9 | 0 | Hericium erinaceus (Lion's mane) fruiting body meroterpenoid | Lipophilic mushroom bioactive; enhanced oral uptake when taken with dietary lipids. |
| Erinacine A | 10410568 | `CC(C)C1=C2C3=CC=C(C[C@@H]([C@@]3(CC[C@]2(CC1)C)C)O[C@H]4[C@@H]([C@H]([C@@H](CO4)O)O)O)C=O` | 432.56 | 4 | 0 | Hericium erinaceus mycelium cyathane diterpenoid | Orally bioavailable diterpenoid; crosses the blood-brain barrier in PK studies. |
| Erinacine C | 10252378 | `CC(C)C1=C2[C@H]3CC=C([C@@H]4[C@@H]([C@@]3(CC[C@]2(CC1)C)C)O[C@H]5[C@H](O4)[C@H]([C@@H](CO5)O)O)CO` | 434.57 | 2 | 0 | Hericium erinaceus mycelium cyathane diterpenoid | Moderately lipophilic diterpene; crosses blood-brain barrier after oral dosing. |
| Cordycepin | 6303 | `C1[C@H](O[C@H]([C@@H]1O)N2C=NC3=C(N=CN=C32)N)CO` | 251.25 | 2 | 0 | Cordyceps militaris edible medicinal mushroom nucleoside | Rapidly absorbed orally; quickly deaminated by adenosine deaminase unless co-formulated. |
| Adenosine | 60961 | `C1=NC(=C2C(=N1)N(C=N2)[C@H]3[C@@H]([C@@H]([C@H](O3)CO)O)O)N` | 267.25 | 2 | 0 | Cordyceps & Ganoderma edible mushroom purine nucleoside | Absorbed via intestinal nucleoside transporters; rapid cellular uptake and metabolism. |
| Ganoderic acid A | 471002 | `C[C@H](CC(=O)C[C@@H](C)C(=O)O)[C@H]1C[C@@H]([C@@]2([C@@]1(CC(=O)C3=C2[C@H](C[C@@H]4[C@@]3(CCC(=O)C4(C)C)C)O)C)C)O` | 516.68 | 6 | 0 | Ganoderma lucidum (Reishi) mushroom triterpenoid | Oral bioavailability ~10-20%; absorbed in small intestine and metabolized by CYP3A4. |
| Lucidenic acid A | 14109375 | `C[C@H](CCC(=O)O)[C@H]1CC(=O)[C@@]2([C@@]1(CC(=O)C3=C2[C@H](C[C@@H]4[C@@]3(CCC(=O)C4(C)C)C)O)C)C` | 458.60 | 4 | 0 | Ganoderma lucidum (Reishi) C27 nortriterpenoid | Absorbed orally; higher polarity improves aqueous dispersion vs C30 ganoderic acids. |
| Fucosterol | 5281328 | `C/C=C(\CC[C@@H](C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C)/C(C)C` | 412.70 | 5 | 0 | Edible brown seaweed (wakame, Sargassum, Ecklonia) phytosterol | Absorbed via NPC1L1 sterol transporter along with dietary lipids. |
| Eckol | 145937 | `C1=C(C=C(C=C1O)OC2=C(C=C(C3=C2OC4=C(C=C(C=C4O3)O)O)O)O)O` | 372.29 | 2 | 0 | Ecklonia cava edible brown algae phlorotannin | Absorbed in small intestine; circulates primarily as sulfate and glucuronide conjugates. |
| Inotodiol | 44422314 | `C[C@@H]([C@H]1CC[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)C)[C@@H](CC=C(C)C)O` | 442.73 | 4 | 0 | Inonotus obliquus (Chaga) edible mushroom lanostane triterpenoid | Lipophilic triterpenoid; oral absorption enhanced in lipid/micellar vehicles. |
| Pachymic acid | 5484385 | `CC(C)C(=C)CC[C@H]([C@H]1[C@@H](C[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)OC(=O)C)C)C)C)O)C(=O)O` | 528.77 | 7 | 0 | Wolfiporia extensa (Poria cocos / Fu Ling) edible mushroom triterpenoid | Moderately lipophilic lanostane; absorbed in small intestine and CYP-metabolized. |
| Ergosterol | 444679 | `C[C@H](/C=C/[C@H](C)C(C)C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3C2=CC=C4[C@@]3(CC[C@@H](C4)O)C)C` | 396.66 | 4 | 0 | Edible mushrooms (shiitake, maitake, button) provitamin D2 sterol | Absorbed partially via intestinal sterol micelles; UV-converted to ergocalciferol. |
| Mannitol | 6251 | `C([C@H]([C@H]([C@@H]([C@@H](CO)O)O)O)O)O` | 182.17 | 5 | 0 | Edible brown kelp (Laminaria) & button mushroom polyol | Partial small-intestinal absorption (~20%); osmotic activity in distal lumen. |