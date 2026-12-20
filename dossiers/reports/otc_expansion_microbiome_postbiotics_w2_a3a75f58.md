<!-- task_key=otc_expansion:microbiome_postbiotics:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `microbiome_postbiotics` (Wave 2)

**Theme:** Human gut microbiome postbiotics, urolithins, short-chain/indole metabolites & bile-acid derivatives

- **Verified Count:** 15 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 182.17-515.70), `RotB <= 9` (observed 1-7), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1 or cross-theme overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Enterodiol | 115089 | `C1=CC(=CC(=C1)O)C[C@@H](CO)[C@@H](CC2=CC(=CC=C2)O)CO` | 302.40 | 7 | 0 | Flaxseed & sesame lignan gut microbial postbiotic (Bacteroides/Clostridium) | Absorbed in distal gut; undergoes phase II glucuronidation and enterohepatic cycling. |
| Lithocholic acid | 9903 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC[C@H]4[C@@]3(CC[C@H](C4)O)C)C` | 376.60 | 4 | 0 | Gut bacterial 7-alpha-dehydroxylated secondary bile acid | Low-to-moderate colonic absorption; sulfated in liver and excreted via bile. |
| 7-Ketolithocholic acid | 444262 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2C(=O)C[C@H]4[C@@]3(CC[C@H](C4)O)C)C` | 390.60 | 4 | 0 | Gut microbial 7-alpha-HSDH bile acid intermediate (UDCA precursor) | Well absorbed in small intestine; reduced hepatically/microbially to CDCA and UDCA. |
| 3-Oxolithocholic acid | 5283906 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC[C@H]4[C@@]3(CCC(=O)C4)C)C` | 374.60 | 4 | 0 | Gut microbial 3-oxo secondary bile acid (Th17/RORgt modulator) | Absorbed across intestinal epithelium; enters portal circulation and undergoes hepatic reduction/conjugation. |
| Glycocholic acid | 10140 | `C[C@H](CCC(=O)NCC(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2[C@@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)O)C` | 465.60 | 6 | 0 | Glycine-conjugated primary bile acid in human enterohepatic pool | Actively absorbed in terminal ileum via ASBT; high enterohepatic recirculation. |
| Glycodeoxycholic acid | 3035026 | `C[C@H](CCC(=O)NCC(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2CC[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 449.60 | 6 | 0 | Glycine-conjugated secondary bile acid (microbial DCA conjugate) | Efficiently absorbed via ileal ASBT; circulates in bile acid pool. |
| Taurocholic acid | 6675 | `C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2[C@@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)O)C` | 515.70 | 7 | 0 | Taurine-conjugated primary bile acid (microbiome BSH substrate) | Actively transported in distal ileum via ASBT; deconjugated in colon by gut bacteria. |
| Taurodeoxycholic acid | 2733768 | `C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1([C@H](C[C@H]3[C@H]2CC[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 499.70 | 7 | 0 | Taurine-conjugated secondary bile acid (TDCA) | Absorbed via ASBT in ileum; undergoes enterohepatic recycling with low renal loss. |
| Hyocholic acid | 92805 | `C[C@H](CCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@@H]([C@@H]([C@H]4[C@@]3(CC[C@H](C4)O)C)O)O)C` | 408.60 | 4 | 0 | Microbiome-regulated 6-alpha-hydroxylated bile acid (GLP-1/metabolic postbiotic) | Well absorbed in small intestine; circulates predominantly as glycine/taurine conjugates. |
| Indole-3-pyruvic acid | 803 | `C1=CC=C2C(=C1)C(=CN2)CC(=O)C(=O)O` | 203.19 | 3 | 0 | Gut microbial tryptophan transamination postbiotic (AHR agonist) | Absorbed in gut mucosa; rapidly converted to downstream indole metabolites or conjugated. |
| Indole-3-acrylic acid | 5375048 | `C1=CC=C2C(=C1)C(=CN2)/C=C/C(=O)O` | 187.19 | 2 | 0 | Peptostreptococcus russellii tryptophan postbiotic | Absorbed across colonic epithelium; activates mucosal NRF2/AHR barrier pathways. |
| Kynurenic acid | 3845 | `C1=CC=C2C(=C1)C(=O)C=C(N2)C(=O)O` | 189.17 | 1 | 0 | Gut microbiome-modulated tryptophan-kynurenine metabolite (GPR35/AHR) | Moderately absorbed orally; excreted unchanged via renal organic anion transporters. |
| 3-(4-Hydroxyphenyl)lactic acid | 9378 | `C1=CC(=CC=C1CC(C(=O)O)O)O` | 182.17 | 3 | 0 | Lactobacillus & Bifidobacterium tyrosine/polyphenol postbiotic | Readily absorbed in small intestine via monocarboxylate transporters; renal clearance. |
| O-Desmethylangolensin | 89472 | `CC(C1=CC=C(C=C1)O)C(=O)C2=C(C=C(C=C2)O)O` | 258.27 | 3 | 0 | Gut bacterial soy daidzein postbiotic (Eubacterium/Clostridium) | Well absorbed in colon; circulates predominantly as glucuronide and sulfate conjugates. |
| 8-Prenylnaringenin | 480764 | `CC(=CCC1=C2C(=C(C=C1O)O)C(=O)C[C@H](O2)C3=CC=C(C=C3)O)C` | 340.40 | 3 | 0 | Gut microbial Eubacterium limosum postbiotic from hops isoxanthohumol | High oral permeability; undergoes hepatic glucuronidation with enterohepatic recirculation. |