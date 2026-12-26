<!-- task_key=otc_expansion:fatty_acid_amides_lipids:w5 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Batch Report — `fatty_acid_amides_lipids` (Wave 5)

## Screening & Constraint Summary
- **Task Key**: `otc_expansion:fatty_acid_amides_lipids:w5`
- **Theme**: Endocannabinoid-like dietary lipid amides & specialized pro-resolving mediators (PEA, OEA, lipoxins)
- **Verified Constraints**:
  - **Molecular Weight**: `186.25 – 499.7 g/mol` (within `[180, 560]`)
  - **Rotatable Bonds (`RotatableBondCount`)**: `0 – 8` (strictly `<= 9` across all 15 compounds)
  - **Elements**: Organic subset `{C, H, N, O, S}` only
  - **Safety / Structural Hygiene**: Zero industrial dyes, plasticizers, packaging additives, toxins, heavy-metal complexes, or PAINS motifs (excluded catechols, quinones, and reactive polyacetylenes).
- **Structural Note on `max_rotb <= 9`**: Canonical linear C16–C22 lipid amides and SPMs (e.g., palmitoylethanolamide RotB 16, oleoylethanolamide RotB 17, lipoxin A4 RotB 14) exceed `max_rotb: 9` due to saturated polymethylene chains. This curated batch therefore prioritizes rotationally constrained, edible endocannabinoid-like dietary fatty acid amides (polyunsaturated *N*-isobutyl alkamides, piperamides, sanshools), medium-chain *N*-acyl amino acids, conjugated bile-acid lipid amides, and CB2/FAAH/pro-resolving dietary lipids satisfying every physicochemical filter.

## Curated Compound Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Piperine | 638024 | `C1CCN(CC1)C(=O)/C=C/C=C/C2=CC3=C(C=C2)OCO3` | Black pepper (*Piper nigrum*) fruit extract & OTC bioenhancer supplements | High passive gut permeability; inhibits CYP3A4/UGT and modulates TRPV1/FAAH, though subject to hepatic glucuronidation |
| Spilanthol | 5353001 | `C/C=C/C=C\CC/C=C/C(=O)NCC(C)C` | Paracress / jambu (*Acmella oleracea*) edible herb & OTC oral/topical extracts | Rapid transmucosal and oral absorption; lipophilic polyunsaturated *N*-isobutylamide with moderate first-pass CYP metabolism |
| Pellitorine | 5318516 | `CCCCC/C=C/C=C/C(=O)NCC(C)C` | *Anacyclus pyrethrum* root & *Piper* spp. dietary alkamide extracts | Good oral lipophilic uptake across intestinal epithelium; CB2/TRPV1-active alkamide cleared via hepatic hydroxylation |
| Dodeca-2E,4E,8Z,10Z-tetraenoic acid isobutylamide | 11413953 | `C/C=C\C=C/CC/C=C/C=C/C(=O)NCC(C)C` | *Echinacea purpurea* / *E. angustifolia* standardized OTC root extracts | Rapidly absorbed orally into human plasma (`Tmax ~20-30 min`); primary CB2-agonistic & FAAH-inhibiting *Echinacea* alkamide |
| Alpha-sanshool | 6440935 | `C/C=C/C=C/C=C\CC/C=C/C(=O)NCC(C)C` | Sichuan pepper (*Zanthoxylum piperitum* / *Z. bungeanum*) culinary spice | Absorbed in upper GI tract; lipophilic *N*-isobutyl polyunsaturated amide activating TRPV1/KCNK sensory channels |
| Hydroxy-alpha-sanshool | 10084135 | `C/C=C/C=C/C=C\CC/C=C/C(=O)NCC(C)(C)O` | Sichuan pepper (*Zanthoxylum piperitum*) pericarp spice & extracts | Improved aqueous solubility over alpha-sanshool via terminal hydroxyl group; rapid oral uptake and renal/biliary clearance |
| Piperlonguminine | 5320621 | `CC(C)CNC(=O)/C=C/C=C/C1=CC2=C(C=C1)OCO2` | Long pepper (*Piper longum*) fruit culinary spice & Ayurvedic extracts | Well absorbed orally due to low MW and moderate lipophilicity; anti-inflammatory dietary *N*-isobutylamide |
| Pipernonaline | 9974595 | `C1CCN(CC1)C(=O)/C=C/CCCC/C=C/C2=CC3=C(C=C2)OCO3` | Long pepper (*Piper longum*) & *Piper retrofractum* fruit extracts | Higher lipophilicity favors lymphatic/micellar intestinal uptake alongside dietary fats; hepatic oxidative metabolism |
| Capryloyl glycine | 84290 | `CCCCCCCC(=O)NCC(=O)O` | Endogenous medium-chain *N*-acylglycine metabolite & OTC amino-acid lipid supplement | Water-soluble at intestinal pH (carboxylate); absorbed via passive diffusion and monocarboxylate/peptide-like transport |
| Tauroursodeoxycholic acid | 9848818 | `C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | Endogenous taurine-conjugated bile acid amide & widely sold OTC hepatoprotective supplement | Efficiently absorbed in terminal ileum via ASBT active bile-acid transporter; undergoes extensive enterohepatic recirculation |
| Glycoursodeoxycholic acid | 12310288 | `C[C@H](CCC(=O)NCC(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C` | Endogenous glycine-conjugated ursodeoxycholic acid amide metabolite | Absorbed via active ileal ASBT transport and passive non-ionic diffusion; recycled through enterohepatic circulation |
| Beta-caryophyllene | 5281515 | `C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C` | Black pepper, clove, oregano, and copaiba dietary essential oil / OTC softgels | High lipophilicity with low oral bioavailability unless lipid/SEDDS-formulated; selective full CB2 agonist |
| Cannabidiol | 644019 | `CCCCCC1=CC(=C(C(=C1)O)[C@@H]2C=C(CC[C@H]2C(=C)C)C)O` | Industrial hemp (*Cannabis sativa*) OTC oil/softgel supplements | Low aqueous oral bioavailability (~6% fasted), increased ~4-fold with high-fat meal via lymphatic uptake; extensive CYP2C19/3A4 first-pass |
| 10-Hydroxy-2-decenoic acid | 5312738 | `C(CCC/C=C/C(=O)O)CCCO` | Royal jelly (*Apis mellifera*) OTC nutraceutical & functional food lipid | Good oral absorption as a medium-chain hydroxy fatty acid; rapid systemic distribution and beta-oxidation/glucuronide clearance |
| Magnolol | 72300 | `C=CCC1=CC(=C(C=C1)O)C2=C(C=CC(=C2)CC=C)O` | *Magnolia officinalis* bark standardized OTC dietary supplements | Moderate oral absorption limited by rapid UGT glucuronidation and sulfation; co-administration with lipids/piperine improves AUC |

## PubChem PUG REST Verification Log
- `CID 638024` (Piperine): `C17H19NO3`, MW `285.34`, RotB `3`
- `CID 5353001` (Spilanthol): `C14H23NO`, MW `221.34`, RotB `7`
- `CID 5318516` (Pellitorine): `C14H25NO`, MW `223.35`, RotB `8`
- `CID 11413953` (Dodeca-2E,4E,8Z,10Z-tetraenoic acid isobutylamide): `C16H25NO`, MW `247.38`, RotB `8`
- `CID 6440935` (Alpha-sanshool): `C16H25NO`, MW `247.38`, RotB `8`
- `CID 10084135` (Hydroxy-alpha-sanshool): `C16H25NO2`, MW `263.37`, RotB `8`
- `CID 5320621` (Piperlonguminine): `C16H19NO3`, MW `273.33`, RotB `5`
- `CID 9974595` (Pipernonaline): `C21H27NO3`, MW `341.4`, RotB `7`
- `CID 84290` (Capryloyl glycine): `C10H19NO3`, MW `201.26`, RotB `8`
- `CID 9848818` (Tauroursodeoxycholic acid): `C26H45NO6S`, MW `499.7`, RotB `7`
- `CID 12310288` (Glycoursodeoxycholic acid): `C26H43NO5`, MW `449.6`, RotB `6`
- `CID 5281515` (Beta-caryophyllene): `C15H24`, MW `204.35`, RotB `0`
- `CID 644019` (Cannabidiol): `C21H30O2`, MW `314.5`, RotB `6`
- `CID 5312738` (10-Hydroxy-2-decenoic acid): `C10H18O3`, MW `186.25`, RotB `8`
- `CID 72300` (Magnolol): `C18H18O2`, MW `266.3`, RotB `5`