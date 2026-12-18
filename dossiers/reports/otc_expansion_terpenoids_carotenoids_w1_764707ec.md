<!-- task_key=otc_expansion:terpenoids_carotenoids:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

## OTC Atlas Wave 1 — `terpenoids_carotenoids`

**Theme description:** Food-grade terpenoids, triterpenoids, monoterpenes & carotenoids (ursolic, astaxanthin, celastrol analogs)
**Verified count:** 14 compounds (constraints: edible/OTC only, no industrial dyes/metals/plasticizers, MW 180-560, RotB <= 9, RDKit PAINS = 0, single neutral non-salt SMILES).

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Ursolic acid | 64945 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | 456.71 | 1 | 0 | Apple peel, rosemary, holy basil, sage; OTC ursolic acid capsules | Low aqueous solubility (BCS IV); oral bioavailability enhanced when co-administered with dietary lipids. |
| Oleanolic acid | 10494 | `C[C@]12CC[C@@H](C([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)C)(C)C)O` | 456.71 | 1 | 0 | Olive leaves, grape skin, hawthorn; OTC botanical triterpenoid extracts | Poor water solubility and low oral bioavailability (~1-5%); improved with micronized or lipid-based formulations. |
| Betulinic acid | 64971 | `CC(=C)[C@@H]1CC[C@]2([C@H]1[C@H]3CC[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)C(=O)O` | 456.71 | 2 | 0 | White birch bark (Betula pendula), chaga mushroom; OTC chaga/birch extracts | Low oral bioavailability due to poor solubility; high plasma protein binding and slow clearance. |
| Maslinic acid | 73659 | `C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H](C3(C)C)O)O)C` | 472.71 | 1 | 0 | Olive fruit skin and olive pomace; OTC olive triterpene extracts | Absorbed in small intestine (~5-10% bioavailability); undergoes minimal first-pass phase I modification. |
| Corosolic acid | 6918774 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | 472.71 | 1 | 0 | Lagerstroemia speciosa (Banaba) leaf; OTC blood-glucose support capsules | Lipophilic pentacyclic triterpene; absorbed passively with Tmax ~1-2 h and modest systemic exposure. |
| Asiatic acid | 119034 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | 488.71 | 2 | 0 | Centella asiatica (gotu kola) aerial parts; OTC standardized gotu kola extracts | Aglycone of asiaticoside; shows faster and higher oral absorption than glycosylated asiaticoside. |
| Acetyl-11-keto-beta-boswellic acid | 11168203 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)OC(=O)C)C)C)[C@@H]2[C@H]1C)C)C` | 512.73 | 2 | 0 | Boswellia serrata (frankincense) oleoresin; OTC standardized Boswellia capsules | Low fasting bioavailability; absorption increases ~3-5x when taken with a high-fat meal. |
| 18beta-Glycyrrhetinic acid | 10114 | `C[C@]12CC[C@](C[C@H]1C3=CC(=O)[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)(C)C(=O)O` | 470.69 | 1 | 0 | Glycyrrhiza glabra (licorice) root aglycone; OTC deglycyrrhizinated/standardized extracts | Formed by gut bacterial hydrolysis of glycyrrhizin; well absorbed with long t1/2 (~10-20 h) via enterohepatic cycling. |
| Crocetin | 5281232 | `C/C(=C\C=C\C=C(\C=C\C=C(\C(=O)O)/C)/C)/C=C/C=C(/C(=O)O)\C` | 328.41 | 8 | 0 | Crocus sativus (saffron) stigma carotenoid aglycone; OTC saffron/crocetin capsules | Rapidly absorbed intact across intestinal mucosa (Tmax ~1-4 h), faster and more bioavailable than crocin glycosides. |
| Picrocrocin | 130796 | `CC1=C(C(C[C@@H](C1)O[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O)(C)C)C=O` | 330.38 | 4 | 0 | Crocus sativus (saffron) monoterpene glycoside; OTC saffron stigma extracts | Water-soluble monoterpene glycoside; partially hydrolyzed to safranal during GI transit. |
| Forskolin | 47936 | `CC(=O)O[C@H]1[C@H]([C@@H]2[C@]([C@H](CCC2(C)C)O)([C@@]3([C@@]1(O[C@@](CC3=O)(C)C=C)C)O)C)O` | 410.51 | 2 | 0 | Coleus forskohlii root labdane diterpene; OTC forskolin metabolic capsules | Moderate oral absorption (~20-40%); metabolized in liver with plasma t1/2 ~4-6 h. |
| Beta-caryophyllene | 5281515 | `C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C` | 204.36 | 0 | 0 | Black pepper, clove oil, oregano, hops; OTC food-grade GRAS terpene/softgels | Lipophilic bicyclic sesquiterpene; rapidly absorbed, high first-pass hepatic oxidation to caryophyllene oxide. |
| Bisabolol | 1549992 | `CC1=CC[C@@H](CC1)[C@@](C)(CCC=C(C)C)O` | 222.37 | 4 | 0 | Matricaria chamomilla (German chamomile) oil; OTC food/chamomile softgels | Lipophilic sesquiterpene alcohol; well absorbed orally in lipid vehicles and extensively metabolized. |
| Beta-sitosterol | 222284 | `CC[C@H](CC[C@@H](C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C)C(C)C` | 414.72 | 6 | 0 | Vegetable oils, nuts, saw palmetto, pine phytosterols; OTC phytosterol softgels | Low net intestinal absorption (~5%) via NPC1L1/ABCG5-8 efflux; acts both luminally and systemically. |

### Exclusion & Filtering Log

- Beta-carotene (CID 5280489): excluded by RotB=10 (> 9 limit).
- Lycopene (CID 446925): excluded by RotB=16 (> 9 limit).
- Beta-cryptoxanthin (CID 5281235): excluded by RotB=10 (> 9 limit).
- Geranylgeraniol (CID 5281365): excluded by RotB=10 (> 9 limit).
- Carnosic acid (CID 65126): excluded by RDKit PAINS (`catechol_A(92)`).
- Carnosol (CID 442009): excluded by RDKit PAINS (`catechol_A(92)`).