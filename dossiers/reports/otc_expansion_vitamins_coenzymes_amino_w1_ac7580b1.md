<!-- task_key=otc_expansion:vitamins_coenzymes_amino:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

## OTC Atlas Wave 1 — `vitamins_coenzymes_amino`

**Theme description:** Vitamins, vitamers, coenzymes, non-standard amino acids & peptides available OTC
**Verified count:** 14 compounds (constraints: edible/OTC only, no industrial dyes/metals/plasticizers, MW 180-560, RotB <= 9, RDKit PAINS = 0, single neutral non-salt SMILES).

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Retinol | 445354 | `CC1=C(C(CCC1)(C)C)/C=C/C(=C/C=C/C(=C/CO)/C)/C` | 286.46 | 5 | 0 | Liver, dairy, fish oil (preformed Vitamin A); OTC Vitamin A softgels | High oral absorption (70-90%) via micellar incorporation and chylomicron lymphatic transport. |
| Cholecalciferol | 5280795 | `C[C@H](CCCC(C)C)[C@H]1CC[C@@H]\2[C@@]1(CCC/C2=C\C=C/3\C[C@H](CCC3=C)O)C` | 384.65 | 6 | 0 | Fatty fish, lanolin-derived Vitamin D3; OTC softgels/drops | Well absorbed in lipid vehicles (~75-80%); hydroxylated in liver to 25(OH)D3 (calcifediol), long t1/2. |
| Riboflavin | 493570 | `CC1=CC2=C(C=C1C)N(C3=NC(=O)NC(=O)C3=N2)C[C@@H]([C@@H]([C@@H](CO)O)O)O` | 376.37 | 5 | 0 | Dairy, eggs, leafy greens (Vitamin B2); OTC B-complex tablets | Absorbed in proximal small intestine via saturable RFVT3 carrier (~27 mg single-dose cap); converted to FMN/FAD. |
| Riboflavin 5'-monophosphate | 643976 | `CC1=CC2=C(C=C1C)N(C3=NC(=O)NC(=O)C3=N2)C[C@@H]([C@@H]([C@@H](COP(=O)(O)O)O)O)O` | 456.35 | 7 | 0 | Activated Vitamin B2 coenzyme (FMN); OTC active B-complex supplements | Dephosphorylated in gut lumen to riboflavin for RFVT uptake, then re-phosphorylated intracellularly to FMN/FAD. |
| Pyridoxal 5'-phosphate | 1051 | `CC1=NC=C(C(=C1O)C=O)COP(=O)(O)O` | 247.14 | 4 | 0 | Active Vitamin B6 coenzyme (P5P); OTC P5P capsules | Hydrolyzed by intestinal alkaline phosphatase to pyridoxal, absorbed passively, and re-phosphorylated in liver/tissues. |
| Pantothenic acid | 6613 | `CC(C)(CO)[C@H](C(=O)NCCC(=O)O)O` | 219.24 | 6 | 0 | Whole grains, eggs, meat (Vitamin B5); OTC calcium/free pantothenic acid | Absorbed via SMVT (SLC5A6) transporter (~50% bioavailability); precursor for Coenzyme A biosynthesis. |
| Biotin | 171548 | `C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2` | 244.32 | 5 | 0 | Egg yolk, liver, nuts (Vitamin B7); OTC high-dose hair/metabolic tablets | Near-complete (~100%) oral absorption via SMVT (SLC5A6) across physiological and pharmacological OTC doses. |
| Levomefolic acid | 135398561 | `CN1[C@H](CNC2=C1C(=O)NC(=N2)N)CNC3=CC=C(C=C3)C(=O)N[C@@H](CCC(=O)O)C(=O)O` | 459.46 | 9 | 0 | Reduced active folate vitamer (L-5-MTHF); OTC methylated folate capsules | High oral bioavailability (~80-90%); bypasses DHFR/MTHFR polymorphisms and enters circulation directly as 5-MTHF. |
| Lipoic acid | 6112 | `C1CSS[C@@H]1CCCCC(=O)O` | 206.33 | 5 | 0 | Spinach, broccoli, organ meats (ALA cofactor); OTC alpha-lipoic acid capsules | Rapidly absorbed (~30-40% bioavailability, Tmax ~30-60 min); food reduces absorption, short t1/2 ~30 min. |
| Delta-tocotrienol | 5282350 | `CC1=CC(=CC2=C1O[C@](CC2)(C)CC/C=C(\C)/CC/C=C(\C)/CCC=C(C)C)O` | 396.62 | 9 | 0 | Annatto seed (Bixa orellana), palm fruit; OTC annatto tocotrienol softgels | Shorter unsaturated isoprenoid tail gives faster cellular uptake than tocopherols; micellar absorption requires dietary fat. |
| N-Acetyl-L-tyrosine | 68310 | `CC(=O)N[C@@H](CC1=CC=C(C=C1)O)C(=O)O` | 223.23 | 4 | 0 | Acetylated non-standard tyrosine derivative; OTC NALT cognitive powders/capsules | Water-soluble oral precursor; partially deacetylated in kidneys/liver to L-tyrosine, remainder excreted unchanged. |
| Selenomethionine | 15103 | `C[Se]CCC(C(=O)O)N` | 196.11 | 4 | 0 | Brazil nuts, selenized yeast (seleno-amino acid); OTC organic selenium tablets | High oral absorption (>90%) via neutral amino acid transporters; incorporated nonspecifically into tissue proteins. |
| Se-Methylselenocysteine | 147004 | `C[Se]C[C@@H](C(=O)O)N` | 182.08 | 3 | 0 | Garlic, broccoli, Astragalus bisulcatus; OTC Se-methylselenocysteine capsules | Well absorbed orally; cleaved directly by beta-lyase to methylselenol without nonspecific protein incorporation. |
| L-Alanyl-L-glutamine | 123935 | `C[C@@H](C(=O)N[C@@H](CCC(=O)N)C(=O)O)N` | 217.22 | 6 | 0 | Synthetic food-grade dipeptide (Sustamine); OTC hydration/recovery powders | Highly stable and water-soluble; absorbed intact via intestinal PEPT1 transporter with higher plasma Gln peak than free Gln. |

### Exclusion & Filtering Log

- Menaquinone-4 (CID 5282367): excluded by RotB=11 (> 9 limit) and RDKit PAINS (`quinone_A(370)`).
- Pyrroloquinoline quinone (CID 1024): excluded by RDKit PAINS (`imine_one_A(321)`, `quinone_D(2)`).
- Alpha-tocopherol (CID 14985): excluded by RotB=12 (> 9 limit).
- Delta-tocopherol (CID 92094): excluded by RotB=12 (> 9 limit).
- Benfotiamine (CID 3032771): excluded by RotB=10 (> 9 limit).
- Pantethine (CID 452306): excluded by RotB=19 (> 9 limit).
- Glycyl-L-histidyl-L-lysine (CID 73587): excluded by RotB=11 (> 9 limit).