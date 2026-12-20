<!-- task_key=otc_expansion:endogenous_human_metabolites:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

## OTC Atlas Wave 2 — `endogenous_human_metabolites`

**Theme description:** Safe endogenous human metabolites, NAD+/TCA/polyamine intermediates & cofactors
**Verified count:** 14 NEW compounds (constraints: edible/OTC only, zero Wave 1 overlap, no industrial dyes/metals/plasticizers, MW 180-560, RotB <= 9, RDKit PAINS = 0, single neutral non-salt SMILES).

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S-Adenosylhomocysteine | 439155 | `C1=NC(=C2C(=N1)N(C=N2)[C@H]3[C@@H]([C@@H]([C@H](O3)CSCC[C@@H](C(=O)O)N)O)O)N` | 384.41 | 7 | 0 | Endogenous human one-carbon/methylation cycle metabolite (SAH) | Absorbed in small intestine and rapidly cleaved by SAH hydrolase to adenosine and homocysteine. |
| Cytidine | 6175 | `C1=CN(C(=O)N=C1N)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O` | 243.22 | 2 | 0 | Endogenous human pyrimidine nucleoside; dietary/OTC CDP-choline precursor | Absorbed via intestinal CNT1/ENT nucleoside transporters; enters pyrimidine salvage pathway. |
| Guanosine | 135398635 | `C1=NC2=C(N1[C@H]3[C@@H]([C@@H]([C@H](O3)CO)O)O)N=C(NC2=O)N` | 283.24 | 2 | 0 | Endogenous human purine nucleoside; dietary yeast/meat nucleic acids | Absorbed via CNT2/ENT transporters; partially cleaved by PNP to guanine and salvaged. |
| Uridine 5'-monophosphate | 6030 | `C1=CN(C(=O)NC1=O)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)O)O)O` | 324.18 | 4 | 0 | Endogenous RNA/pyrimidine nucleotide; OTC UMP cognitive capsules | Dephosphorylated in gut brush border to uridine, absorbed via nucleoside carriers, elevates plasma uridine. |
| Inosine 5'-monophosphate | 135398640 | `C1=NC2=C(C(=O)N1)N=CN2[C@H]3[C@@H]([C@@H]([C@H](O3)COP(=O)(O)O)O)O` | 348.21 | 4 | 0 | Endogenous purine nucleotide (IMP); dietary yeast extract/umami nucleotide | Cleaved by intestinal 5'-nucleotidase to inosine before transport and purine salvage/catabolism. |
| Propionyl-L-carnitine | 188824 | `CCC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C` | 217.26 | 6 | 0 | Endogenous mitochondrial short-chain acylcarnitine; OTC PLC capsules | Absorbed in small intestine via OCTN2; higher endothelial/muscle uptake than free L-carnitine. |
| L-Anserine | 112072 | `CN1C=NC=C1C[C@@H](C(=O)O)NC(=O)CCN` | 240.26 | 6 | 0 | Endogenous skeletal muscle/poultry beta-alanyl-3-methylhistidine dipeptide; OTC | Absorbed intact via PEPT1; markedly more resistant to human serum carnosinase (CNDP1) than carnosine. |
| Homocarnosine | 10243361 | `C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCCN` | 240.26 | 7 | 0 | Endogenous human brain/CSF GABA-L-histidine dipeptide | Transported across intestinal/choroid plexus PEPT2 carriers; resistant to nonspecific peptidases. |
| N-Acetylneuraminic acid | 439197 | `CC(=O)N[C@@H]1[C@H](CC(O[C@H]1[C@@H]([C@@H](CO)O)O)(C(=O)O)O)O` | 309.27 | 5 | 0 | Endogenous human sialic acid (human milk/glycan core); OTC Neu5Ac | Well absorbed orally (~40-60% in neonates/adults); rapidly distributes to brain and epithelial glycans. |
| Isocitric acid | 1198 | `C(C(C(C(=O)O)O)C(=O)O)C(=O)O` | 192.12 | 5 | 0 | Endogenous TCA (Krebs) cycle tricarboxylic acid intermediate | Absorbed via intestinal NaDC1 dicarboxylate cotransporters and enters hepatic/renal TCA flux. |
| D-Glucuronic acid | 94715 | `[C@@H]1([C@@H]([C@H](OC([C@@H]1O)O)C(=O)O)O)O` | 194.14 | 1 | 0 | Endogenous hepatic phase II conjugation and GAG sugar precursor | Absorbed orally; utilized via glucuronate-xylulose pathway or excreted renally. |
| L-Kynurenine | 161166 | `C1=CC=C(C(=C1)C(=O)C[C@@H](C(=O)O)N)N` | 208.21 | 4 | 0 | Endogenous human tryptophan-to-NAD+ de novo pathway metabolite | Actively absorbed across gut and BBB via LAT1 (SLC7A5) large neutral amino acid transporter. |
| Phosphocreatine | 9548602 | `CN(CC(=O)O)/C(=N/P(=O)(O)O)/N` | 211.11 | 4 | 0 | Endogenous human skeletal muscle and brain high-energy phosphate buffer | Partially hydrolyzed in gut to creatine and phosphate; absorbed via SLC6A8 creatine transporter. |
| N1-Acetylspermidine | 496 | `CC(=O)NCCCNCCCCN` | 187.28 | 8 | 0 | Endogenous human polyamine acetylation/interconversion intermediate | Absorbed in small intestine via polyamine/OCT transporters; deacetylated by polyamine oxidase. |