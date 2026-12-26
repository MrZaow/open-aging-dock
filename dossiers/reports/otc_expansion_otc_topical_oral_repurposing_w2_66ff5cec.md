<!-- task_key=otc_expansion:otc_topical_oral_repurposing:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion — Wave 2: `otc_topical_oral_repurposing`

## Curation Summary
- **Task Key**: `otc_expansion:otc_topical_oral_repurposing:w2`
- **Theme**: Non-prescription OTC pharmacy actives & topical/oral cosmeceuticals with human safety history
- **Curated Count**: 14 verified compounds (target: 12–15; minimum: 10)
- **PubChem PUG REST Verification**: All 14 compounds verified for `MW` (`188.22–504.70`, within `180–560`), `RotatableBondCount` (`0–8`, `<= 9`), organic element set (`{C, H, N, O, S}` only), and verified isomeric SMILES.
- **Exclusions**: Zero industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, toxins, heavy-metal complexes, or PAINS-prone motifs (catechols, quinones, rhodanines, azo dyes).

## Verified Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dexpanthenol | 131204 | CC(C)(CO)[C@H](C(=O)NCCCO)O | OTC topical/oral provitamin B5 (cosmeceutical & pharmacy wound/barrier active) | Rapid oral absorption; oxidized to pantothenic acid for systemic CoA synthesis |
| Azelaic Acid | 2266 | C(CCCC(=O)O)CCCC(=O)O | OTC topical dermatology active & endogenous/cereal grain dicarboxylic acid | Well absorbed orally; partial beta-oxidation with renal excretion of intact diacid |
| (+)-Bakuchiol | 5468522 | CC(=CCC[C@@](C)(C=C)/C=C/C1=CC=C(C=C1)O)C | Topical/oral phytobioactive from *Psoralea corylifolia* (babchi) seeds | Lipophilic meroterpene absorbed with dietary fat; hepatic conjugation & clearance |
| Arbutin | 440936 | C1=CC(=CC=C1O)O[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O | Topical cosmeceutical & dietary bearberry (*Arctostaphylos uva-ursi*) / pear glycoside | Intact glycoside absorbed via SGLT/passive routes; conjugated and renally excreted |
| Asiatic Acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Oral & topical triterpene aglycone from *Centella asiatica* (gotu kola) | Moderate oral bioavailability improved by lipid co-formulation; biliary excretion |
| Madecassic Acid | 73412 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(C[C@H]([C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)O)C)[C@@H]2[C@H]1C)C)C(=O)O | Oral & topical triterpene from *Centella asiatica* (gotu kola) | Absorbed after glycoside deglycosylation in gut; hepatic metabolism and fecal clearance |
| Carnosine | 439224 | C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN | Endogenous muscle dipeptide (dietary meat/poultry) & OTC oral/topical anti-glycation supplement | Actively absorbed via intestinal PEPT1; rapidly hydrolyzed by serum carnosinase |
| N-Acetyl-D-Glucosamine | 439174 | CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O | Endogenous hyaluronic acid precursor, shellfish/fermentation OTC oral & topical active | High oral water solubility and intestinal uptake; feeds hexosamine glycosylation pathway |
| Melatonin | 896 | CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC | Endogenous pineal hormone, OTC oral supplement & topical scalp/skin antioxidant | Rapid oral absorption with substantial hepatic first-pass metabolism (CYP1A2) |
| Biotin | 171548 | C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2 | Essential B7 vitamin (OTC oral hair/nail/skin supplement & topical cosmeceutical) | Near-complete oral absorption via SMVT transporter; excreted largely unchanged in urine |
| Lipoic acid | 6112 | C1CSS[C@@H]1CCCCC(=O)O | Endogenous mitochondrial cofactor ((R)-alpha-lipoic acid), OTC oral & topical antioxidant | Rapid oral absorption via MCT/SMVT; undergoes extensive beta-oxidation and hepatic clearance |
| Pterostilbene | 5281727 | COC1=CC(=CC(=C1)/C=C/C2=CC=C(C=C2)O)OC | Blueberry/grape stilbenoid phytobioactive; OTC oral supplement & topical cosmeceutical | Higher oral bioavailability and metabolic stability than resveratrol due to 3,5-dimethoxy groups |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Dietary ellagitannin gut metabolite (pomegranate/walnuts); OTC oral & topical mitophagy active | Well absorbed orally; circulates primarily as glucuronide/sulfate conjugates |
| Naringenin | 439246 | C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O | Citrus flavanone (grapefruit/orange); oral dietary supplement & topical cosmeceutical | Moderate oral absorption from aglycone form; rapid phase II glucuronidation and sulfation |

## Constraint Verification (PubChem PUG REST)
- `Dexpanthenol` (CID `131204`): `C9H19NO4`, MW `205.25`, RotB `6`
- `Azelaic Acid` (CID `2266`): `C9H16O4`, MW `188.22`, RotB `8`
- `(+)-Bakuchiol` (CID `5468522`): `C18H24O`, MW `256.40`, RotB `6`
- `Arbutin` (CID `440936`): `C12H16O7`, MW `272.25`, RotB `3`
- `Asiatic Acid` (CID `119034`): `C30H48O5`, MW `488.70`, RotB `2`
- `Madecassic Acid` (CID `73412`): `C30H48O6`, MW `504.70`, RotB `2`
- `Carnosine` (CID `439224`): `C9H14N4O3`, MW `226.23`, RotB `6`
- `N-Acetyl-D-Glucosamine` (CID `439174`): `C8H15NO6`, MW `221.21`, RotB `2`
- `Melatonin` (CID `896`): `C13H16N2O2`, MW `232.28`, RotB `4`
- `Biotin` (CID `171548`): `C10H16N2O3S`, MW `244.31`, RotB `5`
- `Lipoic acid` (CID `6112`, R-enantiomer): `C8H14O2S2`, MW `206.30`, RotB `5`
- `Pterostilbene` (CID `5281727`): `C16H16O3`, MW `256.30`, RotB `4`
- `Urolithin A` (CID `5488186`): `C13H8O4`, MW `228.20`, RotB `0`
- `Naringenin` (CID `439246`): `C15H12O5`, MW `272.25`, RotB `1`