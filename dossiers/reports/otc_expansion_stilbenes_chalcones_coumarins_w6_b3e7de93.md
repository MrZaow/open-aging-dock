<!-- task_key=otc_expansion:stilbenes_chalcones_coumarins:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion — Dietary Stilbenes, Chalcones & Edible Coumarins (Wave 6)

**Task:** `otc_expansion:stilbenes_chalcones_coumarins:w6`  
**Theme:** Dietary stilbenes, chalcones & edible coumarins (`pterostilbene`, `xanthohumol`, `umbelliferone` derivatives)

## Verification Summary
- **Count:** 15 curated edible phytobioactives / OTC supplements (5 stilbenes, 5 chalcones/dihydrochalcones, 5 edible coumarins).
- **Physicochemical Filters (PubChem PUG REST verified):**
  - **MW range:** 192.17–436.40 Da (within 180–560 Da; note that free umbelliferone aglycone at 162.14 Da falls below 180 Da and is represented via its dietary 7-O-substituted derivatives **Auraptene** and **Skimmin**).
  - **Rotatable bonds:** 1–8 (all `<= 9`).
  - **Elements:** Strictly `C, H, O` (no metals, industrial dyes, or plasticizers).
  - **Structural hygiene:** Free of catechols, hydroquinones, furanocoumarin phototoxins, and PAINS alerts.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Pterostilbene | 5281727 | `COC1=CC(=CC(=C1)/C=C/C2=CC=C(C=C2)O)OC` | Blueberries (*Vaccinium* spp.), grapes, OTC supplements | Dimethoxylated resveratrol analog with higher lipophilicity, slower first-pass conjugation, and markedly higher oral bioavailability than resveratrol. |
| trans-Resveratrol | 445154 | `C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O)O)O` | Red grape skin, peanuts, *Reynoutria japonica* OTC supplements | High passive intestinal absorption (~70%) but low systemic free bioavailability (<1%) due to rapid first-pass glucuronidation and sulfation. |
| Polydatin (Piceid) | 5281718 | `C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O)O` | Grape juice, peanuts, *Reynoutria japonica* OTC supplements | Absorbed via SGLT1 or deglycosylated by intestinal beta-glucosidases to resveratrol, providing sustained exposure and improved chemical stability. |
| Oxyresveratrol | 5281717 | `C1=CC(=C(C=C1O)O)/C=C/C2=CC(=CC(=C2)O)O` | White mulberry (*Morus alba*) fruit/twigs, jackfruit, OTC extracts | Greater aqueous solubility than resveratrol with rapid oral absorption, though subject to hepatic phase II glucuronidation and sulfation. |
| Isorhapontigenin | 5318650 | `COC1=C(C=CC(=C1)/C=C/C2=CC(=CC(=C2)O)O)O` | Wine grapes, rhubarb, melinjo seeds (*Gnetum gnemon*) | 3'-O-methylation slows hepatic clearance, yielding ~2–3-fold higher oral bioavailability than resveratrol in preclinical models. |
| Xanthohumol | 639665 | `CC(=CCC1=C(C(=C(C=C1O)OC)C(=O)/C=C/C2=CC=C(C=C2)O)O)C` | Hops (*Humulus lupulus*), beer, standardized hop OTC supplements | Low unformulated oral bioavailability due to poor water solubility and partial conversion to isoxanthohumol; lipid matrices improve uptake. |
| Xanthoangelol | 643007 | `CC(=CCC/C(=C/CC1=C(C=CC(=C1O)C(=O)/C=C/C2=CC=C(C=C2)O)O)/C)C` | Ashitaba (*Angelica keiskei*) edible leaves, tea, OTC powders | Lipophilic geranylated chalcone absorbed via passive diffusion with improved uptake when co-ingested with dietary fats. |
| Isoliquiritigenin | 638278 | `C1=CC(=CC=C1/C=C/C(=O)C2=C(C=C(C=C2)O)O)O` | Licorice root (*Glycyrrhiza* spp.) teas and OTC extracts | Rapidly absorbed in the upper GI tract; undergoes extensive first-pass glucuronidation and partial cyclization to liquiritigenin. |
| Phloretin | 4788 | `C1=CC(=CC=C1CCC(=O)C2=C(C=C(C=C2O)O)O)O` | Apples (*Malus domestica*, peel), apple pomace OTC polyphenols | Dihydrochalcone aglycone absorbed efficiently via passive diffusion and rapidly conjugated by UGT/SULT enzymes. |
| Phlorizin | 6072 | `C1=CC(=CC=C1CCC(=O)C2=C(C=C(C=C2O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O)O)O` | Apple peel, unripe apples, cider, OTC apple-peel extracts | Low intact oral absorption; acts locally on luminal SGLT1/SGLT2 and is hydrolyzed by lactase-phlorizin hydrolase to phloretin. |
| Auraptene | 1550607 | `CC(=CCC/C(=C/COC1=CC2=C(C=C1)C=CC(=O)O2)/C)C` | Citrus peels and juices (*Citrus paradisi*, *C. hassaku*, orange) | Lipophilic 7-geranyloxycoumarin (umbelliferone derivative) with improved membrane permeability over umbelliferone; absorbed with dietary fats. |
| Scopoletin | 5280460 | `COC1=C(C=C2C(=C1)C=CC(=O)O2)O` | Noni fruit (*Morinda citrifolia*), chicory, chamomile tea, oats | Rapid oral absorption with moderate bioavailability, undergoing hepatic glucuronidation/sulfation and renal clearance. |
| Osthole | 10228 | `CC(=CCC1=C(C=CC2=C1OC(=O)C=C2)OC)C` | *Cnidium monnieri* fruit, *Angelica pubescens*, OTC extracts | Rapidly absorbed orally with low-to-moderate bioavailability (~10–20% unformulated) due to low solubility and CYP/UGT first-pass metabolism. |
| Isofraxidin | 5318565 | `COC1=C(C(=C2C(=C1)C=CC(=O)O2)OC)O` | Siberian ginseng (*Eleutherococcus senticosus*), celery, herbal teas | Rapidly absorbed with relatively high oral bioavailability (~50–70% in rodent PK) and broad tissue distribution. |
| Skimmin | 99693 | `C1=CC(=CC2=C1C=CC(=O)O2)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O` | Citrus spp., *Hydrangea paniculata*, botanical extracts | Water-soluble umbelliferone 7-O-beta-D-glucoside prodrug hydrolyzed by gut beta-glucosidases to release bioavailable umbelliferone. |