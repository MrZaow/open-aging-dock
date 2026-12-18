<!-- task_key=otc_expansion:flavonoids_polyphenols:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

## OTC Atlas Wave 1 — `flavonoids_polyphenols`

**Theme description:** Dietary flavonoids, isoflavones, anthocyanins & catechins (edible plant polyphenols)
**Verified count:** 14 compounds (constraints: edible/OTC only, no industrial dyes/metals/plasticizers, MW 180-560, RotB <= 9, RDKit PAINS = 0, single neutral non-salt SMILES).

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Apigenin | 5280443 | `C1=CC(=CC=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O` | 270.24 | 1 | 0 | Parsley, chamomile, celery; OTC standardized chamomile/apigenin capsules | Low aqueous solubility; absorbed as aglycone/glycoside, rapid UGT/SULT conjugation, plasma t1/2 ~2-4 h. |
| Chrysin | 5281607 | `C1=CC=C(C=C1)C2=CC(=O)C3=C(C=C(C=C3O2)O)O` | 254.24 | 1 | 0 | Honey, propolis, Passiflora caerulea; OTC flavonoid capsules | Poor oral bioavailability (<5%) due to extensive intestinal/hepatic glucuronidation and sulfation. |
| Naringenin | 439246 | `C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O` | 272.26 | 1 | 0 | Grapefruit, oranges, citrus peel; OTC citrus bioflavonoid extracts | Better absorbed from aglycone than naringin glycoside; Cmax ~2-4 h, conjugated glucuronides predominate. |
| Hesperetin | 72281 | `COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O` | 302.28 | 2 | 0 | Sweet orange and lemon peel (aglycone of hesperidin); OTC citrus extracts | Microbial cleavage of hesperidin rutinoside limits rate; aglycone shows faster absorption and phase II conjugation. |
| Genistein | 5280961 | `C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O` | 270.24 | 1 | 0 | Soybeans, soy foods, kudzu; OTC soy isoflavone supplements | Moderate oral absorption (higher as aglycone); undergoes enterohepatic recirculation, t1/2 ~7-10 h. |
| Daidzein | 5281708 | `C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O` | 254.24 | 1 | 0 | Soybeans, red clover; OTC soy isoflavone blends | Absorbed in small intestine; gut microbiota convert a fraction to S-equol in equol-producers. |
| Biochanin A | 5280373 | `COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O` | 284.27 | 2 | 0 | Red clover (Trifolium pratense), chickpeas; OTC menopause/isoflavone extracts | Rapidly demethylated by CYP/microbiota to genistein in vivo; extensive first-pass glucuronidation. |
| Formononetin | 5280378 | `COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O` | 268.27 | 2 | 0 | Red clover, Astragalus membranaceus; OTC botanical extracts | Good passive permeability; O-demethylated in liver/gut to daidzein, conjugated as glucuronide/sulfate. |
| Kaempferol | 5280863 | `C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O` | 286.24 | 1 | 0 | Kale, broccoli, green tea, capers; OTC botanical polyphenol supplements | Modest oral bioavailability (~2-10%); absorbed via passive diffusion and efflux-limited, rapid phase II metabolism. |
| Galangin | 5281616 | `C1=CC=C(C=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O` | 270.24 | 1 | 0 | Alpinia officinarum (lesser galangal), propolis; OTC propolis extracts | Lipophilic flavonol with moderate permeability; undergoes extensive hepatic glucuronidation and sulfation. |
| Pinocembrin | 68071 | `C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=CC=C3` | 256.26 | 1 | 0 | Honey, propolis, Mexican oregano; OTC propolis formulations | Lipophilic flavanone with good passive gut/BBB permeability; rapidly cleared via glucuronidation. |
| Tangeretin | 68077 | `COC1=CC=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC` | 372.37 | 6 | 0 | Tangerine and mandarin peel; OTC polymethoxyflavone citrus extracts | Methylated hydroxyls block rapid conjugation, yielding higher metabolic stability and oral tissue distribution than unmethylated flavones. |
| Nobiletin | 72344 | `COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC` | 402.40 | 7 | 0 | Citrus depressa and tangerine peel; OTC polymethoxyflavone supplements | Polymethoxylation enhances membrane permeability and reduces first-pass glucuronidation; active CYP-demethylated metabolites. |
| Resveratrol | 445154 | `C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O)O)O` | 228.25 | 2 | 0 | Red grape skin, Polygonum cuspidatum root; OTC trans-resveratrol capsules | High oral absorption (~70%) but low parent bioavailability (<1%) due to rapid sulfate and glucuronide conjugation. |

### Exclusion & Filtering Log

- Quercetin (CID 5280343): excluded by RDKit PAINS (`catechol_A(92)`).
- Fisetin (CID 5281614): excluded by RDKit PAINS (`catechol_A(92)`).
- Epicatechin (CID 72276): excluded by RDKit PAINS (`catechol_A(92)`).
- Baicalein (CID 5281605): excluded by RDKit PAINS (`catechol_A(92)`).