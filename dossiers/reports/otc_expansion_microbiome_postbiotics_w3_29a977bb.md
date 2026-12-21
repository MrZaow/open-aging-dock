<!-- task_key=otc_expansion:microbiome_postbiotics:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `microbiome_postbiotics` (Wave 3)

**Sub-focus:** Urolithin, Isoflavone/Equol, Stilbene & Lignan Microbial Postbiotics

- **Verified Count:** 14 / 12-14 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 214.26-418.40), `RotB <= 9` (observed 0-7), `formal_charge = 0`, `PAINS = 0`, single neutral non-salt SMILES, zero Wave 1+2 or cross-wave overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Urolithin M7 | 53647525 | `C1=CC2=C(C=C1O)OC(=O)C3=C2C(=CC(=C3)O)O` | 244.20 | 0 | 0 | Ellagitannin/pomegranate gut postbiotic (Gordonibacter/Ellagibacter trihydroxyurolithin) | Absorbed in distal colon; undergoes hepatic/enterocytic glucuronidation and sulfation. |
| 8-O-Methylurolithin A | 5731430 | `COC1=CC2=C(C=C1)C3=C(C=C(C=C3)O)OC2=O` | 242.23 | 1 | 0 | Methylated urolithin A gut/hepatic ellagitannin metabolite (3-hydroxy-8-methoxyurolithin) | Higher lipophilicity than urolithin A; circulates in plasma and biliary conjugates. |
| Urolithin A 3-O-glucuronide | 102579638 | `C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)C(=O)O)O)O)O` | 404.33 | 3 | 0 | Principal circulating human postbiotic conjugate after pomegranate/walnut ellagitannin intake | Dominant systemic plasma form (~uM peak); deconjugated locally at inflamed tissues via beta-glucuronidase. |
| Urolithin B glucuronide | 101495881 | `C1=CC=C2C(=C1)C3=C(C=C(C=C3)O[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)C(=O)O)O)O)O)OC2=O` | 388.33 | 3 | 0 | Circulating human postbiotic conjugate of gut microbial urolithin B | Reaches sustained systemic exposure via enterohepatic recirculation; excreted renally. |
| Dihydrodaidzein | 176907 | `C1C(C(=O)C2=C(O1)C=C(C=C2)O)C3=CC=C(C=C3)O` | 256.26 | 1 | 0 | Soy isoflavone daidzein gut reduction intermediate (Slackia/Adlercreutzia/Eggerthella) | Well absorbed in small intestine and colon; serves as direct microbial precursor to equol. |
| Dihydrogenistein | 9838356 | `C1C(C(=O)C2=C(C=C(C=C2O1)O)O)C3=CC=C(C=C3)O` | 272.26 | 1 | 0 | Soy isoflavone genistein gut microbial hydrogenation postbiotic | Absorbed in lower GI tract; circulates primarily as phase II glucuronide and sulfate conjugates. |
| Dihydroglycitein | 101101166 | `COC1=C(C=C2C(=C1)C(=O)C(CO2)C3=CC=C(C=C3)O)O` | 286.28 | 2 | 0 | Fermented soy glycitein gut bacterial reduction postbiotic | Moderate intestinal absorption; further O-demethylated or conjugated hepatically. |
| Tetrahydrodaidzein | 129651510 | `C1CC2=C(C(COC2=CC1=O)C3=CC=C(C=C3)O)O` | 258.27 | 1 | 0 | Gut bacterial dihydrodaidzein reduction intermediate en route to S-equol | Formed anaerobically in colon; absorbed across mucosa and cleared via glucuronidation. |
| 6'-Hydroxy-O-desmethylangolensin | 20601635 | `CC(C1=CC=C(C=C1)O)C(=O)C2=C(C=C(C=C2O)O)O` | 274.27 | 3 | 0 | Colonic C-ring cleavage postbiotic of dietary soy genistein | Formed in distal gut microbiota; absorbed and excreted mainly as urinary glucuronides. |
| Equol 7-O-glucuronide | 29979359 | `C1[C@H](COC2=C1C=CC(=C2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)C(=O)O)O)O)O)C4=CC=C(C=C4)O` | 418.40 | 4 | 0 | Principal circulating human phase II metabolite of microbial S-equol | Accounts for >90% of systemic plasma equol species; undergoes enterohepatic cycling. |
| Dihydroresveratrol | 185914 | `C1=CC(=CC=C1CCC2=CC(=CC(=C2)O)O)O` | 230.26 | 3 | 0 | Grape/red-wine resveratrol gut bacterial postbiotic (Slackia equolifaciens, Adlercreutzia) | Often exceeds parent resveratrol in human plasma; absorbed in colon and glucuronidated. |
| Lunularin | 181511 | `C1=CC(=CC(=C1)O)CCC2=CC=C(C=C2)O` | 214.26 | 3 | 0 | Gut microbial dehydroxylated dihydroresveratrol postbiotic (bibenzyl metabolite) | Major late-phase human urinary/plasma resveratrol metabolite formed in distal colon. |
| 7-Hydroxyenterolactone | 44559496 | `C1[C@@H]([C@H](C(=O)O1)[C@H](C2=CC(=CC=C2)O)O)CC3=CC(=CC=C3)O` | 314.34 | 4 | 0 | Spruce/flaxseed 7-hydroxymatairesinol gut bacterial lignan postbiotic | Absorbed in colon; circulates as glucuronide/sulfate conjugates with ~24 h persistence. |
| alpha,beta-Dihydroxanthohumol | 10450920 | `CC(=CCC1=C(C(=C(C=C1O)OC)C(=O)CCC2=CC=C(C=C2)O)O)C` | 356.42 | 7 | 0 | Hops chalcone xanthohumol gut microbial reduction postbiotic (Eubacterium ramulus) | Improved metabolic stability vs parent chalcone; absorbed in gut and conjugated hepatically. |