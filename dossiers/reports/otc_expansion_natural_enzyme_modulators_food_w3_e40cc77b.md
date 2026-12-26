<!-- task_key=otc_expansion:natural_enzyme_modulators_food:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OpenAgingLab Tier 11 OTC Expansion — Wave 3 (`natural_enzyme_modulators_food`)

## Scope & Compliance Summary
- **Task Key:** `otc_expansion:natural_enzyme_modulators_food:w3`
- **Theme:** Lesser-explored GRAS flavor/aroma & botanical enzyme modulators excluding industrial dyes or plasticizers
- **Verified Count:** 15 edible/OTC molecules (minimum required: 10)
- **Physicochemical & Safety Filters (PubChem PUG REST verified):**
  - **MW range:** 194.23–456.70 g/mol (constraint: 180–560)
  - **Rotatable bonds (RotB):** 0–7 (constraint: <= 9)
  - **Elemental composition:** Strictly organic C, H, O (within `{C,H,N,O,S,P,F,Cl,Br,I}`)
  - **Exclusions:** Zero industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, heavy-metal complexes, or PAINS-liable catechol/quinone/rhodanine/chalcone scaffolds

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Nootkatone | 1268142 | C[C@@H]1CC(=O)C=C2[C@]1(C[C@@H](CC2)C(=C)C)C | Grapefruit (*Citrus paradisi*) peel aroma; FEMA GRAS 3166 | Lipophilic sesquiterpene ketone (MW 218.33, RotB 1); activates AMPK and modulates AChE/PDE signaling; low water solubility and rapid phase II hepatic metabolism; cyclodextrin complexes improve dissolution. |
| Sclareolide | 929262 | C[C@]12CCCC([C@@H]1CC[C@@]3([C@@H]2CC(=O)O3)C)(C)C | Clary sage (*Salvia sclarea*) essential oil aroma; FEMA GRAS 3794 | Compact diterpene lactone (MW 250.38, RotB 0); modulates lipolytic/AMPK pathways; lipophilic and poorly water-soluble with rapid first-pass clearance after oral dosing. |
| Zingerone | 31211 | CC(=O)CCC1=CC(=C(C=C1)O)OC | Cooked ginger (*Zingiber officinale*) aroma; FEMA GRAS 3124 | Phenolic ketone (MW 194.23, RotB 4); modulates alpha-glucosidase, NF-kB, and AMPK; rapidly absorbed orally but undergoes extensive intestinal/hepatic glucuronidation and sulfation (SMEDDS formulations boost exposure). |
| Alpha-Bisabolol | 1549992 | CC1=CC[C@@H](CC1)[C@@](C)(CCC=C(C)C)O | German chamomile (*Matricaria chamomilla*) floral tea/oil; FEMA GRAS 4666 | Sesquiterpene alcohol (MW 222.37, RotB 4); modulates COX/5-LOX and CYP2D6; high lipophilicity enables membrane permeation, though aqueous solubility limits unformulated oral absorption. |
| Beta-Eudesmol | 91457 | C[C@]12CCCC(=C)[C@@H]1C[C@@H](CC2)C(C)(C)O | Hop (*Humulus lupulus*) & *Atractylodes* botanical aroma | Oxygenated sesquiterpene (MW 222.37, RotB 1); modulates AChE, Na+/K+-ATPase, and TRPA1; lipophilic terpene that crosses biological membranes readily despite low water solubility. |
| Tangeretin | 68077 | COC1=CC=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC | Tangerine/mandarin (*Citrus reticulata*) peel flavor extract | Pentamethoxyflavone (MW 372.40, RotB 6); inhibits HMG-CoA reductase, BCRP, and P-gp; permethylation slows conjugation vs. free hydroxyl flavones, yielding ~27% oral bioavailability in rodents with Tmax ~3-5 h. |
| Nobiletin | 72344 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC | Sweet & bitter orange (*Citrus sinensis/aurantium*) peel | Hexamethoxyflavone (MW 402.40, RotB 7); modulates ROR circadian clock receptors, PDE4, and AChE; lipophilic O-methylated scaffold enhances intestinal permeability relative to polyhydroxylated flavones, undergoing hepatic O-demethylation. |
| Sinensetin | 145659 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(C(=C(C=C3O2)OC)OC)OC)OC | Valencia orange peel & *Orthosiphon aristatus* tea | Pentamethoxyflavone (MW 372.40, RotB 6); inhibits alpha-glucosidase, alpha-amylase, P-gp, and ABCG2; limited aqueous solubility and first-pass metabolism, yet orally active in metabolic/inflammatory models. |
| Diosmetin | 5281612 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O | Citrus peel & peppermint (*Mentha*) flavone aglycone | Flavone aglycone (MW 300.26, RotB 2); modulates COMT, CYP1A1/1B1, and aldose reductase; dietary diosmin is hydrolyzed by gut microbiota to diosmetin (Tmax ~2-3.5 h, t1/2 ~7-8 h via enterohepatic recycling). |
| Hesperetin | 72281 | COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O | Sweet orange & lemon (*Citrus*) flavanone aglycone | Flavanone aglycone (MW 302.28, RotB 2); inhibits alpha-glucosidase, aldose reductase, and HMG-CoA reductase; absorbed faster as aglycone than hesperidin glycoside (Tmax ~1-4 h), circulating mainly as glucuronides/sulfates. |
| Biochanin A | 5280373 | COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O | Red clover (*Trifolium pratense*) & chickpea sprout | 4'-O-methylated isoflavone (MW 284.26, RotB 2); dual inhibitor of intestinal P-gp and CYP3A4 plus FAAH and aromatase; low parent oral bioavailability (<4%) due to rapid phase II conjugation and demethylation to genistein with enterohepatic recycling. |
| Formononetin | 5280378 | COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O | Red clover, mung bean & licorice root | Methylated isoflavone (MW 268.26, RotB 2); modulates MAO-B, SIRT1, and PDE4; rapid oral absorption (Tmax ~0.5-1 h, t1/2 ~2 h) with ~21.8% absolute oral bioavailability in rats owing to higher membrane permeability than unmethylated analogs. |
| Sesamin | 72307 | C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6 | Sesame seed (*Sesamum indicum*) oil lignan | Furofuran lignan (MW 354.40, RotB 2); inhibits delta-5 desaturase, CYP4F2 (tocopherol-omega-hydroxylase), and P-gp; absorbed via GI tract with extensive hepatic conversion to catechol/enterolactone metabolites and broad liver/brain distribution. |
| Isoxanthohumol | 513197 | CC(=CCC1=C2C(=C(C=C1O)OC)C(=O)CC(O2)C3=CC=C(C=C3)O)C | Hop (*Humulus lupulus*) cones & beer prenylflavanone | Prenylated flavanone (MW 354.40, RotB 4); modulates aromatase (CYP19A1) and CYP1A2/1B1; ~4-5% parent oral bioavailability in rodents with multi-peak enterohepatic recycling and gut microbial O-demethylation to 8-prenylnaringenin. |
| Oleanolic acid | 10494 | C[C@]12CC[C@@H](C([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)C)(C)C)O | Olive (*Olea europaea*) pomace, clove & sage triterpenoid | Pentacyclic triterpenoid (MW 456.70, RotB 1); inhibits glycogen phosphorylase and PTP1B while activating TGR5; BCS Class IV compound with <1% unformulated oral bioavailability (~0.7% in rats) and first-pass CYP3A metabolism, markedly enhanced by lipid/phospholipid dispersions. |

## Verification Metrics
- **Minimum required:** 10 verified molecules | **Delivered:** 15 verified molecules.
- **Property Bounds:** All 15 satisfy `180 <= MW <= 560` (194.23 to 456.70) and `RotB <= 9` (0 to 7).
- **Chemical Space Purity:** All 15 contain only `{C, H, O}` and exclude industrial dyes, plasticizers, packaging additives, and heavy-metal complexes.