<!-- task_key=otc_expansion:endogenous_human_metabolites:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Wave 6: Endogenous Human Metabolites (`otc_expansion:endogenous_human_metabolites:w6`)

## Curated & PubChem-Verified Molecules (n = 15)

All 15 compounds were verified against PubChem PUG REST for `CID`, isomeric `SMILES`, `MolecularWeight` (range `187.28–424.31 Da`, within `180–560 Da`), `RotatableBondCount` (range `3–8`, all `<= 9`), and organic-only elemental composition (`{C,H,N,O,S,P}`). No industrial dyes, plasticizers, packaging additives, heavy-metal complexes, or PAINS-suspect motifs are included.

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Nicotinamide riboside | 439924 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O)C(=O)N | OTC NAD+ precursor supplement; trace in milk and yeast | Absorbed via ENT transporters and converted to NMN/NAD+ in liver and blood; partial gut cleavage to nicotinamide |
| Nicotinamide mononucleotide | 14180 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)[O-])O)O)C(=O)N | OTC NAD+ precursor supplement; trace in edamame, broccoli, and human tissues | De-phosphorylated to NR or transported via Slc12a8 in small intestine; rapidly elevates blood NAD+ metabolites |
| L-Tryptophan | 6305 | C1=CC=C2C(=C1)C(=CN2)C[C@@H](C(=O)O)N | Dietary essential amino acid (dairy, poultry, oats) and OTC supplement | High oral bioavailability via intestinal LAT/B0AT1 transporters; feeds de novo kynurenine-to-NAD+ synthesis |
| Citric acid | 311 | C(C(=O)O)C(CC(=O)O)(C(=O)O)O | Citrus fruits, endogenous TCA cycle intermediate, GRAS OTC excipient/supplement | Rapidly absorbed across small intestine via NaDC1/monocarboxylate pathways and oxidized in the TCA cycle |
| Isocitric acid | 1198 | C(C(C(C(=O)O)O)C(=O)O)C(=O)O | Blackberries, citrus fruits, and endogenous TCA cycle metabolite | Water-soluble tricarboxylate absorbed in upper GI tract; directly enters cytosolic/mitochondrial IDH redox flux |
| Acetyl-L-carnitine | 7045767 | CC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C | Endogenous mitochondrial metabolite and widely used OTC supplement | Carrier-mediated OCTN2 intestinal uptake (~15–20% oral bioavailability); crosses blood-brain barrier to supply acetyl-CoA |
| Propionyl-L-carnitine | 188824 | CCC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C | Endogenous acylcarnitine and OTC cardiovascular/mitochondrial supplement | Absorbed via OCTN2; supplies propionyl-CoA for anaplerotic TCA entry at succinyl-CoA |
| S-Adenosylmethionine | 34755 | C[S+](CC[C@@H](C(=O)[O-])N)C[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Endogenous universal methyl/aminopropyl donor and OTC supplement | Low unformulated oral bioavailability (<5%) due to first-pass hepatic clearance; enteric-coated forms improve systemic AUC |
| 5'-Methylthioadenosine | 439176 | CSC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Endogenous polyamine synthesis byproduct and methionine-salvage intermediate | Orally active nucleoside analogue cleared via MTAP to adenine and methylthioribose-1-phosphate |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Endogenous SSAT polyamine intermediate found in human milk and fermented foods | Water-soluble polyamine derivative absorbed in the small intestine and interconverted within cellular polyamine pools |
| (R)-alpha-Lipoic acid | 6112 | C1CSS[C@@H]1CCCCC(=O)O | Endogenous mitochondrial PDH/alpha-KGDH cofactor and OTC supplement | Rapid oral absorption (~30–40% bioavailability, higher fasted) with rapid hepatic reduction to dihydrolipoic acid |
| Riboflavin | 493570 | CC1=CC2=C(C=C1C)N(C3=NC(=O)NC(=O)C3=N2)C[C@@H]([C@@H]([C@@H](CO)O)O)O | Vitamin B2 (eggs, dairy, fortified foods) and OTC supplement | Saturable RFVT3-mediated active uptake in proximal small intestine; converted to FMN and FAD cofactors |
| Pantothenic acid | 6613 | CC(C)(CO)[C@H](C(=O)NCCC(=O)O)O | Vitamin B5 (meat, whole grains, legumes) and OTC supplement | Absorbed via SMVT (SLC5A6) in small intestine (~40–60% dietary bioavailability); phosphorylated into Coenzyme A |
| Biotin | 171548 | C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2 | Vitamin B7 (egg yolk, nuts, organ meats) and OTC supplement | Near-complete oral absorption (>95% at pharmacological doses) via SMVT; cofactor for pyruvate carboxylase TCA anaplerosis |
| Thiamine pyrophosphate | 5431 | CC1=C(SC=[N+]1CC2=CN=C(N=C2N)C)CCOP(=O)(O)OP(=O)(O)[O-] | Active Vitamin B1 coenzyme (organ meats, yeast) and OTC cocarboxylase metabolite | Hydrolyzed by intestinal phosphatases to free thiamine for THTR1/2 uptake, then re-phosphorylated intracellularly for PDH/alpha-KGDH |

## Constraint Compliance Summary

- **Theme alignment**: Covers NAD+ salvage/de novo intermediates (`Nicotinamide riboside`, `Nicotinamide mononucleotide`, `L-Tryptophan`), TCA/anaplerotic intermediates (`Citric acid`, `Isocitric acid`, `Acetyl-L-carnitine`, `Propionyl-L-carnitine`), polyamine/methionine-salvage intermediates (`S-Adenosylmethionine`, `5'-Methylthioadenosine`, `N1-Acetylspermidine`), and essential mitochondrial/metabolic cofactors (`(R)-alpha-Lipoic acid`, `Riboflavin`, `Pantothenic acid`, `Biotin`, `Thiamine pyrophosphate`).
- **Physicochemical & structural bounds**:
  - `MolecularWeight`: `187.28` (`N1-Acetylspermidine`) to `424.31` (`Thiamine pyrophosphate`), all inside `180–560 Da`.
  - `RotatableBondCount`: `3` to `8`, all `<= 9`.
  - Elements restricted to `{C,H,N,O,S,P}` (no heavy metals, mineral salts, dyes, or plasticizers).
  - Structural triage: excluded `Pyrroloquinoline quinone` (ortho-quinone PAINS risk), `Spermine` (`RotB = 11`), and `Citicoline` (`RotB = 10`).