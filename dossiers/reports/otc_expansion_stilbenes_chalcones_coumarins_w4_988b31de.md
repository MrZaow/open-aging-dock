<!-- task_key=otc_expansion:stilbenes_chalcones_coumarins:w4 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OpenAgingLab Tier 11 `otc_expansion` — Stilbenes, Chalcones & Edible Coumarins (Wave 4)

## Scope & Constraint Verification
- **Task Key**: `otc_expansion:stilbenes_chalcones_coumarins:w4`
- **Theme**: Dietary stilbenes, chalcones & edible coumarins (`pterostilbene`, `xanthohumol`, `umbelliferone` scaffold family). Note: parent umbelliferone (MW 162.14 Da) falls below the 180 Da floor and is represented here by its edible >180 Da derivatives (`auraptene`, `scopoletin`, `scopolin`, `osthole`, `isofraxidin`).
- **Curated Count**: 15 verified edible/OTC phytobioactives and safe microbial metabolites (5 stilbenes/dihydrostilbenes, 5 chalcones/dihydrochalcones, 5 edible coumarins).
- **Chemical Filters Verified via PubChem PUG REST**:
  - **MW range**: 192.17 – 436.40 Da (all strictly within 180–560 Da).
  - **Rotatable bonds (RotB)**: 1 – 7 (all strictly <= 9).
  - **Allowed elements**: `{C, H, O}` only (subset of `{C, H, N, O, S, P, F, Cl, Br, I}`).
  - **PAINS / Exclusions**: 0 PAINS alerts; excluded catechol-bearing polyphenols (e.g., piceatannol, fraxetin), furanocoumarins with potent CYP3A4 mechanism-based inhibition (e.g., bergamottin), industrial dyes, plasticizers, and metal complexes.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| trans-Resveratrol | 445154 | C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O)O)O | Red grape skin, peanuts, *Polygonum cuspidatum* OTC supplement | High intestinal absorption (~70%) but low free plasma bioavailability (<1–2%) due to rapid phase II glucuronidation and sulfation; enterohepatic recirculation prolongs exposure. |
| Pterostilbene | 5281727 | COC1=CC(=CC(=C1)/C=C/C2=CC=C(C=C2)O)OC | Blueberries, *Pterocarpus marsupium*, OTC longevity supplement | 3,5-Dimethoxy substitution increases lipophilicity and slows phase II conjugation, yielding ~4x higher oral bioavailability (~80% in preclinical models) and longer half-life than resveratrol. |
| Polydatin (Piceid) | 5281718 | C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O)O | Grape juice, cocoa, *Polygonum cuspidatum* OTC extract | Absorbed via SGLT1 and hydrolyzed by intestinal/microbial beta-glucosidases to resveratrol; improves aqueous solubility and delays peak clearance relative to free aglycone. |
| Oxyresveratrol | 5281717 | C1=CC(=C(C=C1O)O)/C=C/C2=CC(=CC(=C2)O)O | White mulberry (*Morus alba*) fruit/twigs, *Artocarpus* | Rapidly absorbed across enterocytes via passive diffusion; ~50% oral bioavailability in rodents with glucuronide/sulfate conjugates as main circulating species. |
| Dihydroresveratrol | 185914 | C1=CC(=CC=C1CCC2=CC(=CC(=C2)O)O)O | Endogenous gut-microbiota metabolite of dietary resveratrol | Formed in the colon by *Slackia equolifaciens* / *Adlercreutzia*; well absorbed in distal gut and circulates primarily as glucuronide/sulfate conjugates. |
| Xanthohumol | 639665 | CC(=CCC1=C(C(=C(C=C1O)OC)C(=O)/C=C/C2=CC=C(C=C2)O)O)C | Hops (*Humulus lupulus*) cones, beer, OTC hops extract | Moderate absorption limited by low aqueous solubility and extensive UGT/SULT conjugation; gut microbiota converts a fraction to isoxanthohumol and 8-prenylnaringenin. |
| Phloretin | 4788 | C1=CC(=CC=C1CCC(=O)C2=C(C=C(C=C2O)O)O)O | Apple peel, pear, strawberry, apple polyphenol extracts | Aglycone dihydrochalcone with good passive membrane permeability; rapidly glucuronidated in intestinal wall and liver after oral intake. |
| Phlorizin | 6072 | C1=CC(=CC=C1CCC(=O)C2=C(C=C(C=C2O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O)O)O | Apple peel, unripe apple (*Malus domestica*) OTC extract | Acts locally in the gut lumen as a competitive SGLT1/SGLT2 inhibitor; partially deglycosylated by LPH/microbiota to phloretin prior to systemic portal absorption. |
| Isoliquiritigenin | 638278 | C1=CC(=CC=C1/C=C/C(=O)C2=C(C=C(C=C2)O)O)O | Licorice root (*Glycyrrhiza glabra*), shallot, bean sprouts | Rapid oral absorption with partial cyclization to liquiritigenin; undergoes hepatic glucuronidation and biliary excretion with moderate systemic exposure. |
| Cardamonin | 641785 | COC1=CC(=CC(=C1C(=O)/C=C/C2=CC=CC=C2)O)O | Cardamom (*Elettaria* / *Alpinia katsumadai*) spice | Lipophilic 2'-hydroxy-6'-methoxychalcone with good passive Caco-2 permeability; low-to-moderate oral bioavailability due to CYP1A2/UGT first-pass metabolism. |
| Scopoletin | 5280460 | COC1=C(C=C2C(=C1)C=CC(=O)O2)O | Chicory root, noni (*Morinda citrifolia*) juice, oats, chamomile | Small polar coumarin (MW 192.17) with rapid oral absorption and short plasma half-life; cleared mainly via 7-O-glucuronidation and renal excretion. |
| Scopolin | 439514 | COC1=C(C=C2C(=C1)C=CC(=O)O2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O | Chicory, chamomile, sweet potato, *Scopolia* dietary sources | Hydrophilic scopoletin 7-O-glucoside; hydrolyzed in the GI tract by intestinal beta-glucosidases to release bioavailable scopoletin. |
| Auraptene | 1550607 | CC(=CCC/C(=C/COC1=CC2=C(C=C1)C=CC(=O)O2)/C)C | Citrus peels (grapefruit, Seville orange, yuzu), citrus extracts | Prenylated 7-geranyloxyumbelliferone with high lipophilicity; absorbed via lymphatic/lipid-micellar pathways and converted to 7-ethoxy/umbelliferone metabolites. |
| Osthole | 10228 | CC(=CCC1=C(C=CC2=C1OC(=O)C=C2)OC)C | *Cnidium monnieri* fruit OTC supplement, edible *Angelica* | Rapidly absorbed after oral dosing (Tmax ~0.5–1 h) with good BBB/tissue penetration; extensively metabolized by CYP3A4/CYP2C and demethylated/hydroxylated. |
| Isofraxidin | 5318565 | COC1=C(C(=C2C(=C1)C=CC(=O)O2)OC)O | Siberian ginseng (*Eleutherococcus senticosus*) OTC root, chamomile | Rapid oral absorption with good bioavailability relative to larger glycosides; undergoes phase II glucuronidation/sulfation with moderate systemic exposure. |

## Verification Summary
All 15 entries satisfy `MW in [180, 560]`, `RotB <= 9`, `{C,H,N,O,S,P,F,Cl,Br,I}` elemental purity, `pains_count = 0` (catechol-free / non-reactive scaffolds), and verified PubChem CIDs + isomeric SMILES. Ready for orchestrator ingestion.