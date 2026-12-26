<!-- task_key=otc_expansion:otc_topical_oral_repurposing:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Tier 11 `otc_expansion` — Wave 6 (`otc_topical_oral_repurposing`)

## Scope & Validation Summary
- **Theme:** Non-prescription OTC pharmacy actives & topical/oral cosmeceuticals with human safety history (`otc_topical_oral_repurposing`)
- **Verified Count:** 15 molecules (minimum required: 10)
- **Physicochemical & Structural Filters (PubChem PUG REST verified):**
  - Molecular weight range: `188.22 – 488.70` g/mol (constraint: `180 – 560`)
  - Rotatable bonds: `1 – 8` (constraint: `<= 9`)
  - Element set: strictly `{C, H, N, O, S, P}` (subset of `{C,H,N,O,S,P,F,Cl,Br,I}`)
  - Exclusions: zero industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, toxins, heavy-metal complexes, or PAINS motifs (`pains_count = 0`).

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Azelaic acid | 2266 | `C(CCCC(=O)O)CCCC(=O)O` | Whole grains (wheat, rye, barley); OTC 10–15% topical dermatological active | Rapidly absorbed orally (~60% urinary excretion unchanged, remainder via beta-oxidation); short plasma half-life (~45 min oral). |
| Acetyl-L-carnitine | 7045767 | `CC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C` | Endogenous metabolite; OTC oral supplement & topical skin-energizing cosmeceutical | Active Na+-dependent intestinal absorption (OCTN2) with ~15–20% oral bioavailability; crosses blood-brain barrier and enters mitochondrial pool. |
| Dexpanthenol | 131204 | `CC(C)(CO)[C@H](C(=O)NCCCO)O` | Provitamin B5; OTC oral supplement & topical skin-barrier restorative (cream/ointment) | Well absorbed orally and rapidly oxidized via alcohol dehydrogenase to pantothenic acid (Vitamin B5) for CoA synthesis. |
| N-Acetyl-D-glucosamine | 439174 | `CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O` | Endogenous amino sugar; OTC oral joint/skin supplement & topical cosmeceutical | Absorbed intact in small intestine without significant GI distress; serves as direct precursor for endogenous hyaluronan and glycosaminoglycan synthesis. |
| (-)-alpha-Bisabolol | 442343 | `CC1=CC[C@H](CC1)[C@](C)(CCC=C(C)C)O` | German chamomile (*Matricaria recutita*) essential oil (GRAS); OTC topical soothing active | Lipophilic sesquiterpene alcohol absorbed orally and via dermal lipid pathways; metabolized via hydroxylation and glucuronidation. |
| L-Carnosine | 439224 | `C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN` | Endogenous skeletal-muscle/brain dipeptide (meat/fish); OTC oral & topical anti-glycation active | Transported across intestinal brush border via PEPT1; rapidly hydrolyzed in human plasma by serum carnosinase (CNDP1) into beta-alanine and L-histidine. |
| Melatonin | 896 | `CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC` | Endogenous pineal indoleamine; OTC oral sleep supplement & topical scalp/skin antioxidant | Rapid oral absorption (Tmax ~30–60 min) with ~15% bioavailability due to hepatic CYP1A2 first-pass 6-hydroxylation and sulfation/glucuronidation. |
| Biotin | 171548 | `C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2` | Vitamin B7 (egg yolk, legumes, nuts); OTC oral & topical hair/skin/nail cosmeceutical | Near-complete oral bioavailability via SMVT (SLC5A6) active transport at pharmacological OTC doses; excreted primarily unchanged and as bisnorbiotin in urine. |
| Bakuchiol | 5468522 | `CC(=CCC[C@@](C)(C=C)/C=C/C1=CC=C(C=C1)O)C` | *Psoralea corylifolia* (babchi) seed meroterpene; oral phytobioactive & topical retinol-alternative | Lipophilic meroterpene with enhanced oral uptake when formulated with dietary lipids; undergoes hepatic phase II glucuronidation and sulfation. |
| Retinol | 445354 | `CC1=C(C(CCC1)(C)C)/C=C/C(=C/C=C/C(=C/CO)/C)/C` | Vitamin A (animal foods / provitamin A carotenoids); OTC oral & topical anti-aging gold standard | Micellar intestinal absorption (~70–90% with dietary fat), esterified in enterocytes to retinyl esters, transported in chylomicrons, and stored in hepatic stellate cells. |
| Hesperetin | 72281 | `COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Citrus flavanone aglycone (from sweet orange/hesperidin); OTC oral vascular & topical cosmeceutical | Directly absorbed in small intestine (faster than glycoside hesperidin, which requires colonic microbiota cleavage); circulates mainly as glucuronide/sulfate conjugates. |
| Beta-nicotinamide mononucleotide | 14180 | `C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)[O-])O)O)C(=O)N` | Endogenous NAD+ intermediate (edamame, broccoli, avocado); OTC oral & topical longevity active | Rapidly elevates whole-blood NAD+ in human oral trials via Slc12a8 uptake and/or extracellular dephosphorylation to nicotinamide riboside prior to cellular uptake. |
| Beta-boswellic acid | 168928 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C` | *Boswellia serrata* (frankincense) resin triterpenoid; OTC oral joint & topical soothing active | Highly lipophilic pentacyclic triterpene whose oral bioavailability increases substantially (3–5x) when co-administered with a high-fat meal or phospholipid complex. |
| Silibinin | 31553 | `COC1=C(C=CC(=C1)[C@@H]2[C@H](OC3=C(O2)C=C(C=C3)[C@@H]4[C@H](C(=O)C5=C(C=C(C=C5O4)O)O)O)CO)O` | Milk thistle (*Silybum marianum*) seed flavonolignan; OTC oral hepatoprotective & topical photoprotectant | Limited aqueous solubility (~20–50% oral absorption; improved with phytosome/phosphatidylcholine complexes), extensive enterohepatic circulation, and biliary excretion as conjugates. |
| Asiatic acid | 119034 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | *Centella asiatica* (gotu kola) triterpenoid; oral botanical & topical wound/collagen cosmeceutical | Modest oral absorption as free aglycone (enhanced via asiaticoside microbiota deglycosylation or lipid carriers); undergoes hepatic glucuronidation and fecal elimination. |