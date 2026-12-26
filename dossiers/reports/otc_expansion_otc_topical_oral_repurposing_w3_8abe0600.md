<!-- task_key=otc_expansion:otc_topical_oral_repurposing:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Tier 11 OTC Expansion — `otc_topical_oral_repurposing` (Wave 3)

## Curation Summary
- **Task Key**: `otc_expansion:otc_topical_oral_repurposing:w3`
- **Theme**: Non-prescription OTC pharmacy actives & topical/oral cosmeceuticals with human safety history
- **Verified Compounds**: 15 edible OTC supplements, phytobioactives, and safe endogenous metabolites
- **Physicochemical & Safety Compliance**:
  - **MW Range**: `188.22–488.70` g/mol (within `180–560`)
  - **Rotatable Bonds**: `0–8` (all `<= 9`)
  - **Elemental Filter**: `{C, H, N, O, S}` only (no heavy metals, packaging additives, plasticizers, or industrial C.I./FD&C/D&C dyes)
  - **Structural Alert Screening**: Excluded catechol/quinone/rhodanine/azo/reactive-aldehyde PAINS motifs (`pains_count = 0` target)

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dexpanthenol | 131204 | `CC(C)(CO)[C@H](C(=O)NCCCO)O` | OTC topical panthenol / provitamin B5 pharmacy formulations & oral vitamin B5 precursors | MW 205.25, RotB 6. Readily absorbed orally and rapidly oxidized via alcohol/aldehyde dehydrogenases to endogenous D-pantothenic acid (Vitamin B5) for CoA synthesis. |
| Azelaic acid | 2266 | `C(CCCC(=O)O)CCCC(=O)O` | OTC topical acne/rosacea creams (10–15%) & dietary whole grains (wheat, rye, barley) | MW 188.22, RotB 8. Well absorbed orally (~60% bioavailability) with rapid plasma peak and dual urinary excretion plus hepatic beta-oxidation. |
| N-Acetyl-D-glucosamine | 439174 | `CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O` | OTC oral joint/gut supplement & topical barrier/brightening cosmeceutical; endogenous glycosaminoglycan precursor | MW 221.21, RotB 2. High water solubility; absorbed in the small intestine and utilized in endogenous hyaluronic acid and proteoglycan biosynthesis. |
| L-Ergothioneine | 5351619 | `C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-]` | Culinary mushrooms, oats, & GRAS/EFSA-authorized oral longevity and topical antioxidant cosmeceuticals | MW 229.3, RotB 3. Actively transported across intestinal epithelia and into tissues via the dedicated OCTN1 (`SLC22A4`) transporter with slow renal clearance. |
| Biotin | 171548 | `C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2` | OTC oral Vitamin B7 hair/skin/nail supplements, eggs/nuts, & topical scalp/skin serums | MW 244.31, RotB 5. High oral bioavailability at physiological and OTC doses via sodium-dependent multivitamin transporter (`SLC5A6`) active uptake. |
| Alpha-lipoic acid | 864 | `C1CSSC1CCCCC(=O)O` | Endogenous mitochondrial cofactor, spinach/organ meats, OTC oral antioxidant & topical anti-aging cosmeceutical | MW 206.3, RotB 5. Rapidly absorbed orally (~30% systemic bioavailability due to hepatic first-pass metabolism) and reduced intracellularly to dihydrolipoic acid. |
| L-Carnosine | 439224 | `C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN` | Endogenous skeletal muscle dipeptide, dietary poultry/beef, OTC oral & topical anti-glycation cosmeceutical | MW 226.23, RotB 6. Actively absorbed intact across enterocytes via `PEPT1` (`SLC15A1`) and hydrolyzed in plasma/tissues by serum carnosinase (`CNDP1`). |
| Melatonin | 896 | `CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC` | Endogenous pineal/dietary indoleamine, OTC oral sleep supplement & topical hair/skin antioxidant | MW 232.28, RotB 4. Rapid oral absorption (Tmax ~30–60 min) with ~15% oral bioavailability owing to extensive hepatic CYP1A2 first-pass 6-hydroxylation. |
| Trans-resveratrol | 445154 | `C1=CC(=CC=C1/C=C/C2=CC(=CC(=C2)O)O)O` | Red grape skin, *Polygonum cuspidatum*, OTC oral nutraceuticals & topical antioxidant serums | MW 228.24, RotB 2. High oral absorption (~70%) but low parent systemic bioavailability (<1%) due to rapid intestinal/hepatic glucuronidation and sulfation. |
| Pterostilbene | 5281727 | `COC1=CC(=CC(=C1)/C=C/C2=CC=C(C=C2)O)OC` | Blueberries, *Pterocarpus marsupium* heartwood, OTC oral supplements & topical brightening actives | MW 256.3, RotB 4. 3,5-Dimethoxy substitution confers higher lipophilicity, slower phase II conjugation, and substantially higher oral bioavailability than resveratrol. |
| Urolithin A | 5488186 | `C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O` | GRAS-affirmed postbiotic metabolite of dietary pomegranate/walnut ellagitannins; oral & topical mitophagy active | MW 228.2, RotB 0. Absorbed orally with measurable plasma exposure of parent and glucuronide/sulfate conjugates (half-life ~17–22 h in humans). |
| Apigenin | 5280443 | `C1=CC(=CC=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Chamomile flower, parsley, celery; OTC calming supplements & topical soothing cosmeceuticals | MW 270.24, RotB 1. Moderate passive intestinal permeability with enterohepatic recirculation of glucuronide and sulfate metabolites. |
| Naringenin | 439246 | `C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O` | Citrus fruits (grapefruit/orange aglycone); oral dietary supplements & topical UV-protective cosmeceuticals | MW 272.25, RotB 1. Absorbed in the small and large intestine following deglycosylation of naringin, circulating predominantly as phase II conjugates. |
| Asiatic acid | 119034 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | *Centella asiatica* (gotu kola) OTC topical barrier/scar-care creams & standardized oral extracts | MW 488.7, RotB 2. Lipophilic triterpenoid absorbed orally with enhanced exposure when co-administered with dietary lipids or standardized phospholipid formulations. |
| Ascorbyl glucoside | 54693473 | `C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)OC2=C([C@H](OC2=O)[C@H](CO)O)O)O)O)O)O` | Stabilized Vitamin C glucoside used in topical brightening cosmeceuticals & oral/food-grade ascorbate supplements | MW 338.26, RotB 5. Hydrolyzed by brush-border intestinal and cutaneous alpha-glucosidases to release bioavailable L-ascorbic acid via SVCT1/2 uptake. |