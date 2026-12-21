<!-- task_key=otc_expansion:phenolic_acids_lignans:w4 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `phenolic_acids_lignans` (Wave 4)

**Theme:** Dietary phenolic acids, hydroxycinnamates, coumarins & flax/sesame/schisandra/magnolia lignans — Dietary coumarins, citrus furanocoumarins, Angelica pyranocoumarins & sweet-tea dihydroisocoumarins

- **Verified Count:** 14 / 12-14 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 192.17-372.42), `RotB <= 9` (observed 1-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1+2 or cross-wave overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Scopoletin | 5280460 | `COC1=C(C=C2C(=C1)C=CC(=O)O2)O` | 192.17 | 1 | 0 | Noni fruit (Morinda citrifolia), chicory & chamomile 7-hydroxy-6-methoxycoumarin | Rapid oral absorption (~1 h Tmax); undergoes hepatic glucuronidation and renal clearance. |
| Scopolin | 439514 | `COC1=C(C=C2C(=C1)C=CC(=O)O2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O` | 354.31 | 4 | 0 | Noni fruit, chicory & chamomile scopoletin 7-O-beta-D-glucoside | Hydrolyzed in small intestine/colon to aglycone scopoletin prior to systemic uptake. |
| Scoparone | 8417 | `COC1=C(C=C2C(=C1)C=CC(=O)O2)OC` | 206.20 | 2 | 0 | Artemisia capillaris herbal tea & citrus peel 6,7-dimethoxycoumarin | High oral bioavailability (~50-70%); metabolized via hepatic CYP O-demethylation. |
| Isofraxidin | 5318565 | `COC1=C(C(=C2C(=C1)C=CC(=O)O2)OC)O` | 222.20 | 2 | 0 | Eleutherococcus senticosus (Siberian ginseng) & celery coumarin | Rapidly absorbed orally (Tmax ~0.5-1 h); distributes to brain and peripheral tissues. |
| Limettin | 2775 | `COC1=CC2=C(C=CC(=O)O2)C(=C1)OC` | 206.20 | 2 | 0 | Lime, lemon & bergamot citrus peel 5,7-dimethoxycoumarin (citropten) | Lipophilic citrus coumarin; high passive gut permeability and hepatic CYP metabolism. |
| Osthole | 10228 | `CC(=CCC1=C(C=CC2=C1OC(=O)C=C2)OC)C` | 244.29 | 3 | 0 | Cnidium monnieri & Angelica pubescens OTC prenylcoumarin | Well absorbed across gut epithelium; lipid vehicles boost oral exposure and BBB entry. |
| Auraptene | 1550607 | `CC(=CCC/C(=C/COC1=CC2=C(C=C1)C=CC(=O)O2)/C)C` | 298.38 | 6 | 0 | Grapefruit & bitter orange peel 7-geranyloxycoumarin | Lipophilic citrus coumarin; absorbed in small intestine and accumulates in liver/adipose. |
| Umbelliprenin | 1781413 | `CC(=CCC/C(=C/CC/C(=C/COC1=CC2=C(C=C1)C=CC(=O)O2)/C)/C)C` | 366.50 | 9 | 0 | Ferula asafoetida culinary spice & celery farnesyloxycoumarin | Absorbed via intestinal micelles with dietary fats; hydrolyzed to umbelliferone. |
| Bergamottin | 5471349 | `CC(=CCC/C(=C/COC1=C2C=CC(=O)OC2=CC3=C1C=CO3)/C)C` | 338.40 | 6 | 0 | Grapefruit juice & bergamot oil dietary furanocoumarin | Absorbed in upper GI; potent intestinal CYP3A4 modulator oxidized to dihydroxy metabolites. |
| 6',7'-Dihydroxybergamottin | 6440498 | `C/C(=C\COC1=C2C=CC(=O)OC2=CC3=C1C=CO3)/CCC(C(C)(C)O)O` | 372.42 | 7 | 0 | Grapefruit juice (Citrus paradisi) polar furanocoumarin | Absorbed in proximal small intestine; acts locally on enterocyte CYP3A4 and P-gp. |
| Bergapten | 2355 | `COC1=C2C=CC(=O)OC2=CC3=C1C=CO3` | 216.19 | 1 | 0 | Bergamot, celery, parsnip & fig 5-methoxyfuranocoumarin | High oral absorption (>70%); extensively metabolized by hepatic CYP1A/CYP2A enzymes. |
| Imperatorin | 10212 | `CC(=CCOC1=C2C(=CC3=C1OC=C3)C=CC(=O)O2)C` | 270.28 | 3 | 0 | Angelica dahurica, fennel & parsley dietary furanocoumarin | Rapid oral uptake with moderate bioavailability; crosses blood-brain barrier. |
| Decursin | 442126 | `CC(=CC(=O)O[C@H]1CC2=C(C=C3C(=C2)C=CC(=O)O3)OC1(C)C)C` | 328.36 | 2 | 0 | Angelica gigas (Korean angelica) root OTC pyranocoumarin | Absorbed orally and rapidly hydrolyzed in liver/plasma to active decursinol. |
| Phyllodulcin | 146694 | `COC1=C(C=C(C=C1)[C@H]2CC3=C(C(=CC=C3)O)C(=O)O2)O` | 286.28 | 2 | 0 | Hydrangea macrophylla (Amacha sweet tea) dihydroisocoumarin | Converted in gut/liver to active aglycone forms; glucuronidated with biliary recycling. |