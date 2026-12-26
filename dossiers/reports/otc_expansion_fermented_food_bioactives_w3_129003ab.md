<!-- task_key=otc_expansion:fermented_food_bioactives:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Wave 3 — Fermented Food, Tea, Coffee & Cocoa Bioactives

## Curated & PubChem-Verified Batch (n = 15)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Coffee, tea, cocoa, OTC supplement | Rapid, nearly complete (~99%) oral absorption; Tmax ~30-60 min; CYP1A2 hepatic metabolism |
| Theobromine | 5429 | CN1C=NC2=C1C(=O)NC(=O)N2C | Cocoa (Theobroma cacao), tea, OTC supplement | Good oral bioavailability (~95%), slower absorption than caffeine (Tmax ~2-3 h), longer half-life (~6-8 h) |
| Theacrine | 75324 | CN1C2=C(N(C1=O)C)N(C(=O)N(C2=O)C)C | Kucha tea (Camellia assamica var. kucha), OTC nootropic | Orally bioavailable (~60-70% in human/preclinical PK), prolonged half-life (~16-26 h) without rapid tolerance |
| Methylliberine | 15872156 | CN1C2=C(N=C(N(C2=O)C)OC)N(C1=O)C | Coffea spp., Kucha tea, OTC supplement (Dynamine) | Rapidly absorbed orally with shorter half-life (~1-2 h) and fast onset relative to theacrine |
| Paraxanthine | 4687 | CN1C=NC2=C1C(=O)N(C(=O)N2)C | Primary coffee/caffeine metabolite, OTC supplement | High oral bioavailability, rapid systemic uptake, shorter half-life (~3-4 h) and cleaner clearance than caffeine |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Fermented soy/cheese & endogenous spermidine analog | Water-soluble, polar polyamine derivative; absorbed via intestinal polyamine/organic cation transport and rapidly interconverted |
| N8-Acetylspermidine | 123689 | CC(=O)NCCCCNCCCN | Fermented foods & endogenous spermidine analog | Polar acetylated polyamine analog; absorbed in upper GI and enters cellular polyamine acetylation/deacetylation pool |
| 5'-Methylthioadenosine | 439176 | CSC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Fermented yeast & endogenous polyamine-pathway metabolite | Orally active nucleoside salvage intermediate (formed during spermidine/spermine synthesis); enters methionine salvage pathway |
| Nicotinamide riboside | 439924 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O)C(=O)N | Fermented dairy/yeast NAD+ precursor, OTC supplement | Orally absorbed via ENT nucleoside transporters and partial gut cleavage to nicotinamide; elevates blood NAD+ |
| Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy daidzein postbiotic, OTC supplement | Superior oral bioavailability (~65-80%) and slower clearance than daidzein; circulates largely as glucuronide conjugates |
| Genistein | 5280961 | C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O | Fermented soy (natto, tempeh, miso), OTC supplement | Passive intestinal absorption of aglycone; extensive first-pass UGT glucuronidation/sulfation with enterohepatic recycling |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Fermented pomegranate/tea/walnut postbiotic, OTC supplement | Reliable oral absorption independent of gut metabotype when dosed directly; circulates mainly as Urolithin A-glucuronide |
| Indole-3-propionic acid | 3744 | C1=CC=C2C(=C1)C(=CN2)CCC(=O)O | Fermented food & gut microbial tryptophan metabolite | High passive oral permeability across GI mucosa and blood-brain barrier; minimal phase I metabolism |
| Hesperetin | 72281 | COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O | Fermented citrus/tea flavanone aglycone, OTC supplement | Better absorbed as aglycone than hesperidin glycoside; undergoes rapid intestinal glucuronidation and sulfation |
| Dihydroferulic acid | 14340 | COC1=C(C=CC(=C1)CCC(=O)O)O | Coffee chlorogenic acid fermentation metabolite | Well-absorbed monophenolic microbial metabolite in colon/small intestine with higher plasma persistence than parent chlorogenic acid |

## Physicochemical & Safety Verification Notes
- **PubChem PUG REST Verification**: All 15 molecules were queried directly against PubChem PUG REST (`MolecularWeight`, `RotatableBondCount`, `IsomericSMILES`). All satisfy `180 <= MW <= 560` (range `180.16` to `302.28`), `RotB <= 9` (range `0` to `8`), and contain exclusively organic elements (`C, H, N, O, S`).
- **Exclusion of Exemplars Outside Constraints**: Raw `Theaflavin` (CID 135403798, MW `564.50` > 560), `Spermine` (CID 1103, RotB `11` > 9), `Trigonelline` (MW `137.14` < 180), and `Menaquinone-4` (CID 5282367, RotB `11` > 9 + naphthoquinone motif) were excluded in favor of compliant analogs and co-bioactives from the same pathways/food matrices.
- **PAINS & Safety Screening**: Catechols/pyrogallols (e.g., epicatechin, EGCG, chlorogenic acid), quinones, heavy-metal complexes, industrial dyes, and plasticizers were excluded; all 15 selected structures are clean monophenols, non-catechol flavonoids/isoflavonoids, methylxanthines/methylurates, acetylated polyamines, nucleosides, or indole-propionates.