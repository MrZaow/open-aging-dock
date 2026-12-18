<!-- task_key=otc_expansion:traditional_longevity_botanicals:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `traditional_longevity_botanicals` (Wave 1)

**Theme:** Well-documented culinary spices & longevity botanicals (gingerols, curcuminoids, boswellic acids)

- **Verified Count:** 14 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 194.23-512.73), `RotB <= 9` (observed 1-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| 6-Shogaol | 5281794 | `CCCCC/C=C/C(=O)CCC1=CC(=C(C=C1)O)OC` | 276.38 | 9 | 0 | Dried/steamed ginger rhizome (Zingiber officinale) bioactive | Higher membrane permeability than 6-gingerol; rapid hepatic glucuronidation. |
| Zingerone | 31211 | `CC(=O)CCC1=CC(=C(C=C1)O)OC` | 194.23 | 4 | 0 | Cooked/dried ginger rhizome phenolic ketone | Good oral bioavailability; rapid GI absorption and phase II conjugation. |
| Piperine | 638024 | `C1CCN(CC1)C(=O)/C=C/C=C/C2=CC3=C(C=C2)OCO3` | 285.34 | 3 | 0 | Black pepper (Piper nigrum) alkaloid & OTC bioenhancer | High oral absorption; inhibits CYP3A4/P-gp/UGT to enhance co-administered botanicals. |
| Capsaicin | 1548943 | `CC(C)/C=C/CCCCC(=O)NCC1=CC(=C(C=C1)O)OC` | 305.42 | 9 | 0 | Chili pepper (Capsicum annuum) vanilloid alkaloid | Rapidly absorbed in stomach and small intestine (~50-90%); extensively liver-metabolized. |
| Curcumin | 969516 | `COC1=C(C=CC(=C1)/C=C/C(=O)CC(=O)/C=C/C2=CC(=C(C=C2)O)OC)O` | 368.39 | 8 | 0 | Turmeric rhizome (Curcuma longa) primary curcuminoid | Low native bioavailability (~1%) due to rapid glucuronidation; enhanced by piperine/liposomes. |
| Bisdemethoxycurcumin | 5315472 | `C1=CC(=CC=C1/C=C/C(=O)CC(=O)/C=C/C2=CC=C(C=C2)O)O` | 308.33 | 6 | 0 | Turmeric rhizome minor curcuminoid | Greater chemical stability in neutral aqueous GI fluid than curcumin; phase II conjugated. |
| Boswellic acid | 168928 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C` | 456.71 | 1 | 0 | Boswellia serrata (Indian frankincense) resin triterpene | Lipophilic pentacyclic triterpene; oral absorption rises 3-4x with a fatty meal. |
| 11-Keto-beta-boswellic acid | 9847548 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C` | 470.69 | 1 | 0 | Boswellia serrata (KBA) active triterpenoid | Higher oral absorption than AKBA; crosses BBB and distributes to peripheral tissues. |
| Acetyl-11-keto-beta-boswellic acid | 11168203 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)OC(=O)C)C)C)[C@@H]2[C@H]1C)C)C` | 512.73 | 2 | 0 | Boswellia serrata (AKBA) standardized OTC extract | Low fasted bioavailability; substantially enhanced by phospholipid or high-fat meals. |
| Withanolide A | 11294368 | `CC1=C(C(=O)O[C@H](C1)[C@@](C)([C@H]2CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3[C@H]5[C@H](O5)[C@@]6([C@@]4(C(=O)C=CC6)C)O)C)O)C` | 470.61 | 2 | 0 | Ashwagandha (Withania somnifera) root steroidal lactone | Absorbed orally; crosses blood-brain barrier in rodent pharmacokinetic studies. |
| Asiatic acid | 119034 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | 488.71 | 2 | 0 | Centella asiatica (Gotu kola) triterpene aglycone | Absorbed in small intestine; crosses blood-brain barrier and clears via glucuronidation. |
| Protopanaxadiol | 9920281 | `CC(=CCC[C@](C)([C@H]1CC[C@@]2([C@@H]1[C@@H](C[C@H]3[C@]2(CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)O)C)O)C` | 460.74 | 4 | 0 | Gut-metabolized aglycone of Panax ginseng saponins | Substantially higher oral bioavailability (~30%) than parent glycosylated ginsenosides. |
| Salidroside | 159278 | `C1=CC(=CC=C1CCO[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O)O` | 300.31 | 5 | 0 | Rhodiola rosea root phenylethanoid glycoside | Good oral bioavailability (~30-50%); absorbed via SGLT1 and passive diffusion. |
| Cycloastragenol | 13943286 | `C[C@]12CC[C@@]34C[C@@]35CC[C@@H](C([C@@H]5[C@H](C[C@H]4[C@@]1(C[C@@H]([C@@H]2[C@]6(CC[C@H](O6)C(C)(C)O)C)O)C)O)(C)C)O` | 490.73 | 2 | 0 | Astragalus membranaceus triterpene aglycone (TA-65 OTC) | Lipophilic aglycone; markedly higher oral absorption than parent astragaloside IV. |