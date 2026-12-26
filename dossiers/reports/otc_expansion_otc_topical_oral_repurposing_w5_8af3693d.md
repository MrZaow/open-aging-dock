<!-- task_key=otc_expansion:otc_topical_oral_repurposing:w5 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Wave 5 — `otc_topical_oral_repurposing`

## Curation & Verification Summary
- **Task Key**: `otc_expansion:otc_topical_oral_repurposing:w5`
- **Theme**: Non-prescription OTC pharmacy actives & topical/oral cosmeceuticals with human safety history
- **Verified Compounds**: 15 (minimum required: 10; target: 12–15)
- **Property Compliance (PubChem PUG REST)**:
  - **Molecular Weight range**: `188.22 – 488.70 g/mol` (constraint: `180 – 560`)
  - **Rotatable Bonds range**: `0 – 8` (constraint: `<= 9`)
  - **Elemental Composition**: Strictly `{C, H, N, O, S}` (subset of `{C,H,N,O,S,P,F,Cl,Br,I}`)
  - **Exclusions**: Zero industrial dyes, plasticizers, packaging additives, toxins, or heavy-metal complexes; catechol/quinone/rhodanine PAINS motifs excluded.

## Curated Molecule Batch

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dexpanthenol | 131204 | CC(C)(CO)[C@H](C(=O)NCCCO)O | OTC topical skin/mucosa provitamin B5 & oral supplement | Rapidly absorbed orally and oxidized to pantothenic acid (vitamin B5); high renal clearance of excess. |
| Azelaic acid | 2266 | C(CCCC(=O)O)CCCC(=O)O | Wheat/barley/rye dicarboxylic acid & OTC topical rosacea/acne active | Well absorbed orally (~60% bioavailable); undergoes partial beta-oxidation and urinary excretion unchanged. |
| L-Carnosine | 439224 | C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN | Dietary meat dipeptide, OTC oral supplement & topical anti-glycation active | Absorbed intact via intestinal PEPT1 transporter; rapidly hydrolyzed in human plasma by serum carnosinase (CNDP1). |
| N-Acetyl-D-glucosamine | 439174 | CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O | Endogenous amino sugar, OTC joint/gut supplement & topical barrier active | Orally absorbed in the small intestine; incorporated into glycosaminoglycan and hyaluronan synthesis pathways. |
| Biotin | 171548 | C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2 | Essential vitamin B7 OTC oral supplement & topical hair/nail active | Near-complete oral bioavailability via intestinal sodium-dependent multivitamin transporter (SMVT). |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Coffee/tea methylxanthine, OTC oral stimulant & topical periorbital/scalp active | ~99% oral absorption with Tmax ~30–60 min; hepatically metabolized primarily via CYP1A2 to paraxanthine. |
| Melatonin | 896 | CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC | Endogenous indoleamine, OTC sleep supplement & topical photoprotectant | Rapidly absorbed orally (Tmax ~30–60 min) with low-to-moderate bioavailability (~15%) due to CYP1A2 first-pass metabolism. |
| Ascorbyl glucoside | 54693473 | C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)OC2=C([C@H](OC2=O)[C@H](CO)O)O)O)O)O)O | Stabilized vitamin C derivative (food/oral supplement & topical brightener) | Hydrolyzed by intestinal/tissue alpha-glucosidases to release free L-ascorbic acid for SVCT1-mediated uptake. |
| Asiatic acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Edible *Centella asiatica* triterpenoid & topical collagen-repair active | Lipophilic triterpene with modest aqueous solubility; absorbed orally after asiaticoside deglycosylation and excreted mainly via bile. |
| Ursolic acid | 64945 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Apple peel / rosemary phytobioactive & topical barrier/elastin cosmeceutical | Low intrinsic aqueous solubility limits oral bioavailability; lipid co-administration improves intestinal lymphatic/portal uptake. |
| (-)-alpha-Bisabolol | 442343 | CC1=CC[C@H](CC1)[C@](C)(CCC=C(C)C)O | Edible chamomile GRAS sesquiterpene alcohol & OTC soothing active | Lipophilic terpene absorbed orally with dietary lipids; undergoes hepatic oxidation and glucuronidation. |
| Naringenin | 439246 | C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O | Citrus (grapefruit/orange) flavanone & oral/topical antioxidant active | Absorbed orally following gut deglycosylation of naringin; circulates mainly as glucuronide and sulfate conjugates. |
| Hesperetin | 72281 | COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O | Citrus flavanone aglycone & oral/topical microcirculation cosmeceutical | Released from hesperidin by colonic microbiota; absorbed and rapidly conjugated via UGT/SULT enzymes with ~5–7 h half-life. |
| Silibinin | 31553 | COC1=C(C=CC(=C1)[C@@H]2[C@H](OC3=C(O2)C=C(C=C3)[C@@H]4[C@H](C(=O)C5=C(C=C(C=C5O4)O)O)O)CO)O | Edible milk thistle (*Silybum marianum*) flavonolignan & topical photoprotectant | Modest oral bioavailability due to low solubility and rapid hepatic glucuronidation; improved by phospholipid/phytosome complexes. |
| Cholecalciferol | 5280795 | C[C@H](CCCC(C)C)[C@H]1CC[C@@H]\2[C@@]1(CCC/C2=C\C=C/3\C[C@H](CCC3=C)O)C | Essential vitamin D3 OTC oral supplement & topical epidermal active | Absorbed orally via bile-salt micelles and chylomicron lymphatics (enhanced with dietary fat); 25-hydroxylated in liver. |

## Property Verification Table (PubChem PUG REST)

| Name | PubChem CID | Formula | MW (g/mol) | RotB |
| :--- | :--- | :--- | :--- | :--- |
| Dexpanthenol | 131204 | C9H19NO4 | 205.25 | 6 |
| Azelaic acid | 2266 | C9H16O4 | 188.22 | 8 |
| L-Carnosine | 439224 | C9H14N4O3 | 226.23 | 6 |
| N-Acetyl-D-glucosamine | 439174 | C8H15NO6 | 221.21 | 2 |
| Biotin | 171548 | C10H16N2O3S | 244.31 | 5 |
| Caffeine | 2519 | C8H10N4O2 | 194.19 | 0 |
| Melatonin | 896 | C13H16N2O2 | 232.28 | 4 |
| Ascorbyl glucoside | 54693473 | C12H18O11 | 338.26 | 5 |
| Asiatic acid | 119034 | C30H48O5 | 488.70 | 2 |
| Ursolic acid | 64945 | C30H48O3 | 456.70 | 1 |
| (-)-alpha-Bisabolol | 442343 | C15H26O | 222.37 | 4 |
| Naringenin | 439246 | C15H12O5 | 272.25 | 1 |
| Hesperetin | 72281 | C16H14O6 | 302.28 | 2 |
| Silibinin | 31553 | C25H22O10 | 482.40 | 4 |
| Cholecalciferol | 5280795 | C27H44O | 384.60 | 6 |