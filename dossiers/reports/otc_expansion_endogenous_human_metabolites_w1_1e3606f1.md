<!-- task_key=otc_expansion:endogenous_human_metabolites:w1 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

## OTC Atlas Wave 1 — `endogenous_human_metabolites`

**Theme description:** Safe endogenous human metabolites, NAD+/TCA/polyamine intermediates & cofactors
**Verified count:** 14 compounds (constraints: edible/OTC only, no industrial dyes/metals/plasticizers, MW 180-560, RotB <= 9, RDKit PAINS = 0, single neutral non-salt SMILES).

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Nicotinamide mononucleotide | 14180 | `C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)[O-])O)O)C(=O)N` | 334.22 | 5 | 0 | Endogenous NAD+ salvage intermediate; OTC beta-NMN capsules/sublingual powder | Orally bioavailable; absorbed intact via Slc12a8 or hydrolyzed to NR/nicotinamide, elevating blood NAD+ within hours. |
| Citric acid | 311 | `C(C(=O)O)C(CC(=O)O)(C(=O)O)O` | 192.12 | 5 | 0 | Endogenous TCA cycle metabolite, citrus fruits; OTC food acidulant and mineral blends | High oral absorption via NaDC transporters; rapidly metabolized in TCA cycle and excreted renally as urinary citrate. |
| Acetyl-L-carnitine | 7045767 | `CC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C` | 203.24 | 5 | 0 | Endogenous mitochondrial acylcarnitine; OTC ALCAR cognitive/metabolic capsules | Absorbed in small intestine via OCTN2 and passive diffusion (~15-20% oral bioavailability); crosses BBB. |
| L-Carnosine | 439224 | `C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN` | 226.24 | 6 | 0 | Endogenous skeletal muscle/brain dipeptide; OTC L-carnosine supplements | Absorbed via intestinal PEPT1 transporter; rapidly hydrolyzed in plasma by serum carnosinase (CNDP1). |
| Ergothioneine | 5351619 | `C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-]` | 229.30 | 4 | 0 | Endogenous/dietary thiol-histidine concentrated in RBCs/tissues (mushrooms); OTC L-ergothioneine | High oral absorption and tissue retention via dedicated OCTN1 (SLC22A4) transporter; long plasma t1/2. |
| Glutathione | 124886 | `C(CC(=O)N[C@@H](CS)C(=O)NCC(=O)O)[C@@H](C(=O)O)N` | 307.33 | 9 | 0 | Endogenous master tripeptide antioxidant (GSH); OTC liposomal/reduced glutathione | Partially cleaved by GGT in gut lumen; intact or liposomal/sublingual formulations raise tissue GSH stores. |
| Uridine | 6029 | `C1=CN(C(=O)NC1=O)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O` | 244.20 | 2 | 0 | Endogenous pyrimidine nucleoside (brewer's yeast, human milk); OTC uridine monophosphate/uridine | Absorbed via intestinal nucleoside transporters (CNT/ENT); first-pass hepatic catabolism limits systemic bioavailability (~7-10%). |
| Inosine | 135398641 | `C1=NC2=C(C(=O)N1)N=CN2[C@H]3[C@@H]([C@@H]([C@H](O3)CO)O)O` | 268.23 | 2 | 0 | Endogenous purine nucleoside; OTC sports/neuro-metabolic supplements | Absorbed via gut nucleoside transporters; rapidly metabolized via purine salvage/xanthine oxidase to uric acid. |
| L-alpha-Glycerylphosphorylcholine | 657272 | `C[N+](C)(C)CCOP(=O)([O-])OC[C@@H](CO)O` | 257.22 | 8 | 0 | Endogenous phospholipid/choline intermediate; OTC Alpha-GPC capsules | High oral bioavailability; crosses BBB and provides choline for acetylcholine and phosphatidylcholine synthesis. |
| Tauroursodeoxycholic acid | 9848818 | `C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | 499.71 | 7 | 0 | Endogenous taurine-conjugated secondary bile acid; OTC TUDCA capsules | Well absorbed in ileum via ASBT transporter; undergoes efficient enterohepatic recirculation. |
| Melatonin | 896 | `CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC` | 232.28 | 4 | 0 | Endogenous pineal indolamine hormone; OTC sleep/circadian tablets | Rapidly absorbed (Tmax ~30-60 min); variable oral bioavailability (~15%) due to hepatic CYP1A2 first-pass metabolism. |
| 5-Hydroxytryptophan | 144 | `C1=CC2=C(C=C1O)C(=CN2)CC(C(=O)O)N` | 220.23 | 3 | 0 | Endogenous serotonin precursor (Griffonia simplicifolia seed); OTC 5-HTP capsules | Well absorbed orally (~70% bioavailability); crosses BBB and is decarboxylated by AADC to serotonin. |
| N-Acetyl-D-glucosamine | 439174 | `CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O` | 221.21 | 2 | 0 | Endogenous hexosamine/glycosaminoglycan precursor; OTC NAG capsules | Moderately absorbed in small intestine (~20-30%); utilized directly in O-GlcNAcylation and proteoglycan synthesis. |
| Myo-inositol | 892 | `C1(C(C(C(C(C1O)O)O)O)O)O` | 180.16 | 0 | 0 | Endogenous cyclic polyol (second messenger precursor); OTC myo-inositol powder | High oral absorption via SMIT1/2 sodium-myo-inositol cotransporters; saturable uptake at multi-gram doses. |

### Exclusion & Filtering Log

- Spermine (CID 1103): excluded by RotB=11 (> 9 limit).
- Citicoline (CID 13804): excluded by RotB=10 (> 9 limit).
- S-Acetylglutathione (CID 9894372): excluded by RotB=10 (> 9 limit).
- D-Chiro-inositol: collapsed to generic CID 892 on PubChem name lookup; retained Myo-inositol (CID 892) as single non-duplicate entry.