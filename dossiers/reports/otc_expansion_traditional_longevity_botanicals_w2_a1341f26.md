<!-- task_key=otc_expansion:traditional_longevity_botanicals:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `traditional_longevity_botanicals` (Wave 2)

**Theme:** Well-documented culinary spices & longevity botanicals (gingerols, curcuminoids, boswellic acids)

- **Verified Count:** 15 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 206.24-504.70), `RotB <= 9` (observed 1-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1 or cross-theme overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Demethoxycurcumin | 5469424 | `COC1=C(C=CC(=C1)/C=C/C(=O)CC(=O)/C=C/C2=CC=C(C=C2)O)O` | 338.40 | 7 | 0 | Turmeric (Curcuma longa) rhizome major curcuminoid | Higher aqueous stability than curcumin; rapid UGT conjugation, enhanced by piperine. |
| Ar-turmerone | 160512 | `CC1=CC=C(C=C1)[C@@H](C)CC(=O)C=C(C)C` | 216.32 | 4 | 0 | Turmeric (Curcuma longa) essential oil sesquiterpene ketone | Lipophilic; high oral/BBB permeability and enhances curcuminoid uptake. |
| 4-Gingerol | 46901319 | `CCC[C@@H](CC(=O)CCC1=CC(=C(C=C1)O)OC)O` | 266.33 | 8 | 0 | Fresh ginger (Zingiber officinale) rhizome phenolic ketone | Rapidly absorbed in upper GI; circulates primarily as glucuronide conjugates. |
| 4-Shogaol | 9794897 | `CCC/C=C/C(=O)CCC1=CC(=C(C=C1)O)OC` | 248.32 | 7 | 0 | Dried ginger (Zingiber officinale) dehydrated gingerol | High passive membrane permeability; rapid hepatic phase II metabolism. |
| alpha-Boswellic acid | 637234 | `C[C@@]12CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]1CC(CC2)(C)C)C` | 456.70 | 1 | 0 | Boswellia serrata (Indian frankincense) oleoresin oleanane triterpene | Lipophilic pentacyclic triterpene; oral bioavailability rises 3-4x with fatty meals. |
| 3-O-Acetyl-beta-boswellic acid | 11386458 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)OC(=O)C)C)C)[C@@H]2[C@H]1C)C)C` | 498.70 | 3 | 0 | Boswellia serrata standardized resin extract triterpenoid (beta-ABA) | Low fasted solubility; micellar/lipid formulations significantly enhance plasma AUC. |
| Withaferin A | 265237 | `CC1=C(C(=O)O[C@H](C1)[C@@H](C)[C@H]2CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3C[C@@H]5[C@]6([C@@]4(C(=O)C=C[C@@H]6O)C)O5)C)CO` | 470.60 | 3 | 0 | Ashwagandha (Withania somnifera) leaf/root steroidal lactone | Well absorbed orally (~30% bioavailability); crosses blood-brain barrier. |
| Withanolide B | 14236711 | `CC1=C(C(=O)O[C@H](C1)[C@@H](C)[C@H]2CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3[C@H]5[C@H](O5)[C@@]6([C@@]4(C(=O)C=CC6)C)O)C)C` | 454.60 | 2 | 0 | Ashwagandha (Withania somnifera) root withanolide | Lipophilic steroidal lactone; steady oral absorption and hepatic metabolism. |
| Madecassic acid | 73412 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(C[C@H]([C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)O)C)[C@@H]2[C@H]1C)C)C(=O)O` | 504.70 | 2 | 0 | Centella asiatica (Gotu kola) leaf triterpene aglycone | Higher intestinal permeation than madecassoside; crosses BBB and glucuronidated. |
| Protopanaxatriol | 11468733 | `CC(=CCC[C@@](C)([C@H]1CC[C@@]2([C@@H]1[C@@H](C[C@H]3[C@]2(C[C@@H]([C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)O)C)O)C)O)C` | 476.70 | 4 | 0 | Panax ginseng root dammarane triterpenoid aglycone (PPT) | Markedly higher oral absorption (~25-35%) than intact glycosylated Re/Rg1 ginsenosides. |
| Ginkgolide B | 11973122 | `C[C@@H]1C(=O)O[C@@H]2[C@]1([C@@]34C(=O)O[C@H]5[C@]3([C@@H]2O)[C@@]6([C@@H](C5)C(C)(C)C)[C@H](C(=O)O[C@H]6O4)O)O` | 424.40 | 1 | 0 | Ginkgo biloba leaf diterpene trilactone (OTC EGb 761) | High oral bioavailability (~80-90%); slow elimination t1/2 ~4-10 h. |
| Bilobalide | 73581 | `CC(C)(C)[C@@]1(C[C@H]2[C@@]3([C@]14[C@H](C(=O)O[C@H]4OC3=O)O)CC(=O)O2)O` | 326.30 | 1 | 0 | Ginkgo biloba leaf sesquiterpene trilactone (OTC EGb 761) | Well absorbed orally (~70% bioavailability); penetrates CNS with t1/2 ~2-3 h. |
| Nordihydrocapsaicin | 168836 | `CC(C)CCCCCC(=O)NCC1=CC(=C(C=C1)O)OC` | 293.40 | 9 | 0 | Chili pepper (Capsicum annuum) culinary capsaicinoid | Rapidly absorbed across gastric/intestinal mucosa; hepatic CYP oxidation. |
| Acetyleugenol | 7136 | `CC(=O)OC1=C(C=C(C=C1)CC=C)OC` | 206.24 | 5 | 0 | Clove bud (Syzygium aromaticum) culinary spice phenylpropanoid | Rapidly absorbed orally; deacetylated to eugenol and excreted as conjugates. |
| Andrographolide | 5318517 | `C[C@@]12CC[C@H]([C@@]([C@H]1CCC(=C)[C@H]2C/C=C/3\[C@@H](COC3=O)O)(C)CO)O` | 350.40 | 3 | 0 | Andrographis paniculata (King of Bitters) labdane diterpenoid | Absorbed in small intestine; P-gp efflux and rapid glucuronidation limit parent t1/2. |