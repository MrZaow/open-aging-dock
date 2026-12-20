<!-- task_key=otc_expansion:phenolic_acids_lignans:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `phenolic_acids_lignans` (Wave 2)

**Theme:** Dietary phenolic acids, hydroxycinnamates & flax/sesame lignans (rosmarinic, chlorogenic, sesamin)

- **Verified Count:** 15 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 194.18-482.40), `RotB <= 9` (observed 2-7), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1 or cross-theme overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Isoferulic acid | 736186 | `COC1=C(C=C(C=C1)/C=C/C(=O)O)O` | 194.18 | 3 | 0 | Roasted coffee, propolis & Cimicifuga hydroxycinnamate | High oral absorption in upper GI; circulates as free acid and glucuronide/sulfate. |
| Dihydroferulic acid | 14340 | `COC1=C(C=CC(=C1)CCC(=O)O)O` | 196.20 | 4 | 0 | Whole-grain cereal & coffee colonic hydroxycinnamate metabolite | Rapidly absorbed in small intestine and colon; high systemic stability. |
| 3,4,5-Trimethoxycinnamic acid | 735755 | `COC1=CC(=CC(=C1OC)OC)/C=C/C(=O)O` | 238.24 | 5 | 0 | Botanical hydroxycinnamic acid (Polygala / culinary herbs) | O-methylation improves oral bioavailability and slows phase II conjugation. |
| 3,4,5-Trimethoxybenzoic acid | 8357 | `COC1=CC(=CC(=C1OC)OC)C(=O)O` | 212.20 | 4 | 0 | Eudesmic acid; red wine, Eucalyptus honey & Ginkgo phenolic acid | Well absorbed orally with favorable metabolic stability vs unmethylated gallic acid. |
| Ethyl ferulate | 736681 | `CCOC(=O)/C=C/C1=CC(=C(C=C1)O)OC` | 222.24 | 5 | 0 | Rice bran & cereal grain ferulic acid ester | Lipophilic ester with improved membrane permeation; hydrolyzed in vivo to ferulic acid. |
| Feruloylputrescine | 5281796 | `COC1=C(C=CC(=C1)/C=C/C(=O)NCCCCN)O` | 264.32 | 7 | 0 | Citrus (grapefruit, orange) & maize hydroxycinnamoyl phenolamide | Moderately water-soluble; absorbed in small intestine and cleared hepatically/renally. |
| Avenanthramide A | 5281157 | `C1=CC(=CC=C1/C=C/C(=O)NC2=C(C=C(C=C2)O)C(=O)O)O` | 299.28 | 4 | 0 | Oat (Avena sativa) bran & grain polyphenolic amide | Orally bioavailable (~2-4 h Tmax); circulates as free and glucuronidated forms. |
| Avenanthramide B | 10087955 | `COC1=C(C=CC(=C1)/C=C/C(=O)NC2=C(C=C(C=C2)O)C(=O)O)O` | 329.30 | 5 | 0 | Oat (Avena sativa) feruloylanthranilate phenolic amide | Absorbed in small intestine; higher plasma persistence than simple phenolic acids. |
| 3-O-Feruloylquinic acid | 9799386 | `COC1=C(C=CC(=C1)/C=C/C(=O)O[C@@H]2C[C@@](C[C@H]([C@H]2O)O)(C(=O)O)O)O` | 368.30 | 6 | 0 | Green & roasted coffee bean (Coffea arabica) feruloylquinate | Partially absorbed in upper GI; cleaved in colon to ferulic and dihydroferulic acids. |
| 3-O-p-Coumaroylquinic acid | 6441280 | `C1[C@H]([C@H]([C@@H](C[C@@]1(C(=O)O)O)OC(=O)/C=C/C2=CC=C(C=C2)O)O)O` | 338.31 | 5 | 0 | Apple, sweet cherry & coffee hydroxycinnamate ester | Absorbed partially intact; colonic microbiota release p-coumaric acid. |
| Silybin | 31553 | `COC1=C(C=CC(=C1)[C@@H]2[C@H](OC3=C(O2)C=C(C=C3)[C@@H]4[C@H](C(=O)C5=C(C=C(C=C5O4)O)O)O)CO)O` | 482.40 | 4 | 0 | Milk thistle (Silybum marianum) seed primary flavonolignan (OTC silymarin) | Low native solubility (~20-50% absorption); phospholipid complexes boost exposure 3-5x. |
| Sesaminol | 94672 | `C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3O)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6` | 370.40 | 2 | 0 | Sesame seed & sesame oil (Sesamum indicum) furofuran lignan | Lipophilic lignan; absorbed via chylomicrons/lymphatics and metabolized by CYP. |
| Lariciresinol | 332427 | `COC1=C(C=CC(=C1)C[C@H]2CO[C@@H]([C@H]2CO)C3=CC(=C(C=C3)O)OC)O` | 360.40 | 6 | 0 | Flaxseed, sesame, rye & brassica dietary lignan | Absorbed in small/large intestine; partially converted by gut flora to enterolignans. |
| Syringaresinol | 100067 | `COC1=CC(=CC(=C1O)OC)C2C3COC(C3CO2)C4=CC(=C(C(=C4)OC)O)OC` | 418.40 | 6 | 0 | Whole grains, olive oil & sesame furofuran lignan | Moderate oral absorption; metabolized via O-demethylation and glucuronidation. |
| 7-Hydroxymatairesinol | 44147426 | `COC1=C(C=CC(=C1)C[C@H]2[C@@H](COC2=O)C(C3=CC(=C(C=C3)O)OC)O)O` | 374.40 | 6 | 0 | Norway spruce (Picea abies) knotwood dietary lignan (OTC HMRlignan) | Well absorbed orally; converted in human gut to enterolactone with ~24 h sustained levels. |