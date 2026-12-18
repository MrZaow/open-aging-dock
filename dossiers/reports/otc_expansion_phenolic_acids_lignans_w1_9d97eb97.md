<!-- task_key=otc_expansion:phenolic_acids_lignans:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `phenolic_acids_lignans` (Wave 1)

**Theme:** Dietary phenolic acids, hydroxycinnamates & flax/sesame lignans (rosmarinic, chlorogenic, sesamin)

- **Verified Count:** 14 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 194.19-432.51), `RotB <= 9` (observed 2-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| Ferulic acid | 445858 | `COC1=C(C=CC(=C1)/C=C/C(=O)O)O` | 194.19 | 3 | 0 | Rice bran, whole oats, wheat & coffee hydroxycinnamate | High oral bioavailability (~50-70%); absorbed in upper GI tract as free acid/glucuronide. |
| Sinapic acid | 10743 | `COC1=CC(=CC(=C1O)OC)C=CC(=O)O` | 224.21 | 4 | 0 | Canola/rapeseed, mustard, broccoli & whole grains | Absorbed in small intestine via monocarboxylate transporters; phase II conjugated. |
| Syringic acid | 10742 | `COC1=CC(=CC(=C1O)OC)C(=O)O` | 198.17 | 3 | 0 | Olives, dates, red wine & acai berry phenolic acid | Well absorbed orally; O-methylation confers improved metabolic stability vs gallic acid. |
| 3,4-Dimethoxycinnamic acid | 717531 | `COC1=C(C=C(C=C1)/C=C/C(=O)O)OC` | 208.21 | 4 | 0 | Roasted coffee & botanical hydroxycinnamate | High passive intestinal permeability and favorable oral bioavailability. |
| Sesamin | 72307 | `C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6` | 354.36 | 2 | 0 | Sesame seeds (Sesamum indicum) & sesame oil furofuran lignan | Lipophilic lignan; absorbed via lymphatics and converted to hepatic catechol metabolites. |
| Sesamolin | 101746 | `C1[C@H]2[C@H](CO[C@@H]2OC3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6` | 370.36 | 3 | 0 | Sesame seed & sesame oil furofuran lignan | Absorbed with dietary fats; metabolized by gut flora and CYP enzymes. |
| Matairesinol | 119205 | `COC1=C(C=CC(=C1)C[C@H]2COC(=O)[C@@H]2CC3=CC(=C(C=C3)O)OC)O` | 358.39 | 6 | 0 | Flaxseed, sesame & whole-grain rye dibenzylbutyrolactone lignan | Absorbed in intestine and converted by gut microbiota to enterolactone. |
| Secoisolariciresinol | 65373 | `COC1=C(C=CC(=C1)C[C@@H](CO)[C@@H](CC2=CC(=C(C=C2)O)OC)CO)O` | 362.42 | 9 | 0 | Flaxseed (Linum usitatissimum) primary lignan aglycone | Absorbed in distal gut; metabolized by microbiota to enterodiol and enterolactone. |
| Pinoresinol | 73399 | `COC1=C(C=CC(=C1)[C@@H]2[C@H]3CO[C@@H]([C@H]3CO2)C4=CC(=C(C=C4)O)OC)O` | 358.39 | 4 | 0 | Extra-virgin olive oil & sesame seed furofuran lignan | Moderate oral absorption; metabolized to enterolignans and glucuronides. |
| Honokiol | 72303 | `C=CCC1=CC(=C(C=C1)O)C2=CC(=C(C=C2)O)CC=C` | 266.34 | 5 | 0 | Magnolia officinalis bark OTC biphenol neolignan | Good oral absorption and BBB penetration; undergoes phase II glucuronidation. |
| Magnolol | 72300 | `C=CCC1=CC(=C(C=C1)O)C2=C(C=CC(=C2)CC=C)O` | 266.34 | 5 | 0 | Magnolia officinalis bark OTC biphenol neolignan | Absorbed orally; circulates predominantly as magnolol glucuronides. |
| Schisandrin | 3001664 | `C[C@H]1CC2=CC(=C(C(=C2C3=C(C(=C(C=C3C[C@]1(C)O)OC)OC)OC)OC)OC)OC` | 432.51 | 6 | 0 | Schisandra chinensis (Wu Wei Zi) edible berry lignan | Rapidly absorbed orally; high hepatic and brain tissue distribution. |
| Gomisin A | 15608605 | `C[C@H]1CC2=CC3=C(C(=C2C4=C(C(=C(C=C4C[C@@]1(C)O)OC)OC)OC)OC)OCO3` | 416.47 | 4 | 0 | Schisandra chinensis berry dibenzocyclooctadiene lignan | Orally bioavailable; reaches peak plasma concentration within ~1 hour. |
| Pterostilbene | 5281727 | `COC1=CC(=CC(=C1)/C=C/C2=CC=C(C=C2)O)OC` | 256.30 | 4 | 0 | Blueberries & OTC dimethoxylated stilbenoid | High oral bioavailability (~80%), exceeding resveratrol due to 3,5-dimethoxy protection. |