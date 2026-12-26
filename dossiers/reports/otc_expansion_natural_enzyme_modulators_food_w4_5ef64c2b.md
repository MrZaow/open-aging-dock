<!-- task_key=otc_expansion:natural_enzyme_modulators_food:w4 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Tier 11 OTC Expansion — `natural_enzyme_modulators_food` (Wave 4)

## Scope & Verification Summary
- **Theme**: Lesser-explored GRAS flavor/aroma & botanical enzyme modulators excluding industrial dyes or plasticizers.
- **Verification**: All 14 molecules were queried and verified against PubChem PUG REST for exact `CID`, `MolecularWeight`, `RotatableBondCount`, `MolecularFormula`, and isomeric `SMILES`.
- **Constraint Compliance**:
  - **Edible / OTC Status**: All 14 entries are FEMA GRAS food flavor/aroma substances (`3166`, `3124`, `3410`, `3794`, `4666`, `2469`) or recognized dietary/OTC botanical bioactives.
  - **Exclusions**: Zero industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, or heavy-metal complexes; zero catechol/quinone/rhodanine PAINS motifs.
  - **Physicochemical Bounds**: MW range `194.23–402.40` (within `180–560`), RotB range `0–7` (within `≤ 9`), organic elements `{C, H, O}` only.

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| --- | --- | --- | --- | --- |
| Nootkatone | 1268142 | C[C@@H]1CC(=O)C=C2[C@]1(C[C@@H](CC2)C(=C)C)C | Grapefruit peel / Citrus paradisi (FEMA GRAS 3166 flavor) | Lipophilic sesquiterpene ketone (MW 218.33, RotB 1); dissolution-limited GI uptake, hepatic CYP metabolism; AMPK activator and CYP modulator. |
| Zingerone | 31211 | CC(=O)CCC1=CC(=C(C=C1)O)OC | Cooked ginger rhizome / Zingiber officinale (FEMA GRAS 3124 flavor) | Low-MW phenylbutanone (MW 194.23, RotB 4); rapid GI absorption offset by extensive first-pass glucuronidation/sulfation; AMPK/SIRT1 modulator. |
| Methyl jasmonate | 5281929 | CC/C=C\C[C@@H]1[C@H](CCC1=O)CC(=O)OC | Jasmine tea & floral botanical aroma (FEMA GRAS 3410 flavor) | Volatile oxylipin ester (MW 224.30, RotB 6); rapidly hydrolyzed by GI/plasma esterases to jasmonic acid and conjugated; metabolic enzyme modulator. |
| Sclareolide | 929262 | C[C@]12CCCC([C@@H]1CC[C@@]3([C@@H]2CC(=O)O3)C)(C)C | Clary sage / Salvia sclarea (FEMA GRAS 3794 flavor; OTC supplement) | Rigid sesquiterpene lactone (MW 250.38, RotB 0); membrane-permeable, limited by low aqueous solubility and CYP oxidation; cAMP/lipolysis modulator. |
| Alpha-Bisabolol | 1549992 | CC1=CC[C@@H](CC1)[C@@](C)(CCC=C(C)C)O | Chamomile / Matricaria recutita (FEMA GRAS 4666 flavor) | Lipophilic sesquiterpene alcohol (MW 222.37, RotB 4); lipid-enhanced GI absorption, cleared via hepatic allylic oxidation; COX/LOX modulator. |
| Eugenyl acetate | 7136 | CC(=O)OC1=C(C=C(C=C1)CC=C)OC | Clove bud & allspice / Syzygium aromaticum (FEMA GRAS 2469 flavor) | Phenylpropanoid ester (MW 206.24, RotB 5); rapidly deacetylated by GI/plasma esterases to eugenol then glucuronidated; CYP/COX modulator. |
| Nobiletin | 72344 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC | Tangerine & aged citrus peel / Citrus reticulata (dietary/OTC) | Permethoxylated flavone (MW 402.40, RotB 7); resists direct glucuronidation, low solubility limits oral bioavailability, hepatic CYP O-demethylation; PDE/AMPK/CYP modulator. |
| Tangeretin | 68077 | COC1=CC=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC | Mandarin & tangerine peel / Citrus tangerina (dietary/OTC) | Polymethoxyflavone (MW 372.40, RotB 6); higher metabolic stability than polyhydroxyflavones, CYP O-demethylation clearance; CYP/PDE modulator. |
| Sinensetin | 145659 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(C(=C(C=C3O2)OC)OC)OC)OC | Sweet orange peel / Citrus sinensis & Orthosiphon (dietary/OTC) | Polymethoxyflavone (MW 372.40, RotB 6); passive transcellular GI uptake limited by poor water solubility, hepatic CYP demethylation; AMPK/PDE modulator. |
| Osthole | 10228 | CC(=CCC1=C(C=CC2=C1OC(=O)C=C2)OC)C | Cnidium monnieri, Angelica & citrus peel (OTC botanical) | Prenylated coumarin (MW 244.28, RotB 3); rapid permeation but low oral bioavailability from poor solubility and first-pass CYP clearance; AMPK/PDE/CYP modulator. |
| Imperatorin | 10212 | CC(=CCOC1=C2C(=CC3=C1OC=C3)C=CC(=O)O2)C | Parsnip, bergamot & Angelica dahurica (dietary/botanical) | Furanocoumarin (MW 270.28, RotB 3); hydrophobic, dissolution-limited GI uptake and extensive hepatic CYP clearance; potent CYP3A4/CYP1A2 inhibitor. |
| Sesamin | 72307 | C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6 | Sesame seed & oil / Sesamum indicum (dietary/OTC lignan) | Rigid furofuran lignan (MW 354.40, RotB 2); low aqueous solubility, metabolized via hepatic CYP methylenedioxy cleavage; CYP3A4 and desaturase modulator. |
| Honokiol | 72303 | C=CCC1=CC(=C(C=C1)O)C2=CC(=C(C=C2)O)CC=C | Magnolia officinalis bark extract (OTC supplement) | Biphenol neolignan (MW 266.30, RotB 5); low oral bioavailability via poor solubility and rapid first-pass UGT/SULT conjugation; AMPK/PDE/CYP modulator. |
| Kaempferide | 5281666 | COC1=CC=C(C=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O | Lesser galangal rhizome / Alpinia officinarum (spice/OTC) | O-methylated flavonol (MW 300.26, RotB 2); moderate permeability limited by low solubility and rapid hepatic UGT/SULT and CYP metabolism; CYP/lipase modulator. |