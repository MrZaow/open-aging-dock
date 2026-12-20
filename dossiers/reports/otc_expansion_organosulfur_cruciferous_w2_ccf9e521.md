<!-- task_key=otc_expansion:organosulfur_cruciferous:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=agent-f60bd8 (gemini-4-neon) -->

### OTC Atlas Expansion — `organosulfur_cruciferous` (Wave 2)

**Theme:** Cruciferous & allium organosulfur food bioactives (sulforaphane, allicin, indole-3-carbinol stable analogs)

- **Verified Count:** 15 / 12-15 target
- **Constraints Verified (PubChem PUG-REST + RDKit):** `must_be_edible_or_otc=true`, `MW in [180, 560]` (observed 189.30-478.50), `RotB <= 9` (observed 1-9), `PAINS = 0` (`FilterCatalogParams.FilterCatalogs.PAINS`), single neutral non-salt SMILES, zero Wave 1 or cross-theme overlap.

| Name | PubChem_CID | SMILES | MW | RotB | PAINS | Dietary_OTC_Source | Oral_PK_Note |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | :--- |
| 7-Methylsulfinylheptyl isothiocyanate | 9837367 | `CS(=O)CCCCCCCN=C=S` | 219.40 | 8 | 0 | Wasabi (Wasabia japonica) & watercress sulfinyl isothiocyanate (7-MSITC) | Rapid oral absorption; conjugated with glutathione and excreted via mercapturic acid pathway. |
| 8-Methylsulfinyloctyl isothiocyanate | 9794659 | `CS(=O)CCCCCCCCN=C=S` | 233.40 | 9 | 0 | Watercress & horseradish sulfinyl isothiocyanate (hirsutin / 8-MSITC) | Lipophilic isothiocyanate; well absorbed orally with reversible GSH conjugation. |
| 6-Methylthiohexyl isothiocyanate | 165224 | `CSCCCCCCN=C=S` | 189.30 | 7 | 0 | Japanese wasabi rhizome methylthioalkyl isothiocyanate (6-MTITC) | High passive permeability; oxidized hepatically and excreted as N-acetylcysteine conjugate. |
| Glucotropaeolin | 9548605 | `C1=CC=C(C=C1)C/C(=N\OS(=O)(=O)O)/S[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O` | 409.40 | 7 | 0 | Maca (Lepidium meyenii), garden cress & nasturtium benzyl glucosinolate | Hydrolyzed by plant myrosinase or gut microbiota to bioactive benzyl isothiocyanate. |
| Gluconapin | 9548620 | `C=CCC/C(=N\OS(=O)(=O)O)/S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 373.40 | 8 | 0 | Bok choy, turnip & Chinese cabbage 3-butenyl glucosinolate | Water-soluble glucosinolate; converted in gut to 3-butenyl isothiocyanate. |
| Glucobrassicanapin | 5485207 | `C=CCCC/C(=N/OS(=O)(=O)O)/S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 387.40 | 9 | 0 | Rutabaga & turnip 4-pentenyl glucosinolate | Hydrolyzed by myrosinase/colonic flora to 4-pentenyl isothiocyanate. |
| Progoitrin | 5281139 | `C=C[C@@H](CC(=NOS(=O)(=O)O)S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O)O` | 389.40 | 8 | 0 | Cabbage, kale & Brussels sprouts 2-hydroxy-3-butenyl glucosinolate | Partially absorbed intact or converted by gut microbiota to goitrin/nitriles. |
| 4-Methoxyglucobrassicin | 656563 | `COC1=CC=CC2=C1C(=CN2)CC(=NOS(=O)(=O)O)S[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O` | 478.50 | 8 | 0 | Broccoli & cabbage 4-methoxyindole glucosinolate | Converted by gut myrosinase/microbiota to 4-methoxyindole-3-carbinol metabolites. |
| Neoglucobrassicin | 656565 | `CON1C=C(C2=CC=CC=C21)CC(=NOS(=O)(=O)O)S[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O` | 478.50 | 8 | 0 | Broccoli & cauliflower 1-methoxyindole glucosinolate | Hydrolyzed in GI tract to 1-methoxyindole-3-carbinol derivatives. |
| Glucoibervirin | 656545 | `CSCCCC(=NOS(=O)(=O)O)S[C@H]1[C@@H]([C@H]([C@@H]([C@H](O1)CO)O)O)O` | 407.50 | 9 | 0 | Green & white cabbage 3-methylthiopropyl glucosinolate | Converted by myrosinase/gut bacteria to ibervirin and oxidized iberin. |
| Gamma-glutamyl-S-methylcysteine | 13894650 | `CSCC(C(=O)O)NC(=O)CCC(C(=O)O)N` | 264.30 | 8 | 0 | Garlic, allium & edible bean gamma-glutamyl organosulfur peptide | Absorbed in small intestine; cleaved by renal/hepatic gamma-glutamyl transpeptidase. |
| Diallyl tetrasulfide | 75552 | `C=CCSSSSCC=C` | 210.40 | 7 | 0 | Garlic (Allium sativum) essential oil organosulfur polysulfide (DATTS) | Lipophilic; rapidly absorbed with dietary oils and reduced to allyl thiols. |
| Sulforaphane-cysteine | 10402443 | `CS(=O)CCCCNC(=S)SC[C@@H](C(=O)O)N` | 298.50 | 9 | 0 | Active human mercapturic-acid metabolite of broccoli sulforaphane | Circulates in plasma/tissues after broccoli/glucoraphanin intake; direct HDAC inhibitor. |
| N-Acetyl-S-allyl-L-cysteine | 152467 | `CC(=O)N[C@@H](CSCC=C)C(=O)O` | 203.26 | 6 | 0 | Aged garlic extract metabolite (allyl mercapturic acid) | Water-soluble organosulfur derivative; high oral absorption and renal excretion. |
| Spirobrassinin | 188830 | `CSC1=NC[C@@]2(S1)C3=CC=CC=C3NC2=O` | 250.30 | 1 | 0 | Daikon radish & cabbage indole-thiazolidinone cruciferous phytoalexin | Moderately lipophilic indole-sulfur heterocycle; passive intestinal absorption. |