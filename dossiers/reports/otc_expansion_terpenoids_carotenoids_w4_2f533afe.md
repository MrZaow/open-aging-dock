<!-- task_key=otc_expansion:terpenoids_carotenoids:w4 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OpenAgingLab Tier 11 OTC Expansion — Terpenoids, Triterpenoids, Monoterpenes & Carotenoids (Wave 4)

## Curation & Filtering Summary
- **Theme (`terpenoids_carotenoids`)**: Food-grade terpenoids, pentacyclic triterpenoids (ursolic acid and non-quinone-methide celastrol-scaffold analogs), monoterpenoids, sesquiterpenes, and dietary apocarotenoids/retinoids.
- **Physicochemical & Safety Compliance**: All 15 curated molecules were verified via PubChem PUG REST (`CID`, `MolecularFormula`, `MolecularWeight`, `RotatableBondCount`, and isomeric `SMILES`) and satisfy `180 <= MW <= 560` Da, `RotB <= 9`, pure organic `{C, H, O}` composition, and zero industrial dyes, plasticizers, heavy metals, or quinone-methide PAINS motifs.
- **Exclusion Note on C40 Carotenoids & Celastrol**: Full C40 carotenoids such as astaxanthin (CID `5281224`, MW `596.8`, RotB `10`) and beta-carotene (CID `5280489`, MW `536.9`, RotB `10`), as well as annatto bixin/norbixin (RotB `11`/`10`), exceed the `MW <= 560` and/or `RotB <= 9` bounds; dietary apocarotenoids/retinoids (crocetin, retinol, beta-ionone) satisfy all constraints cleanly. Celastrol itself is omitted due to its reactive quinone-methide alert, replaced by safe food-grade pentacyclic triterpenoid analogs.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Ursolic acid | 64945 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Apple peel, rosemary (*Salvia rosmarinus*), holy basil (*Ocimum tenuiflorum*) | Low aqueous solubility and high lipophilicity limit passive GI absorption; lipid/phospholipid or meal co-administration improves oral bioavailability. |
| Oleanolic acid | 10494 | C[C@]12CC[C@@H](C([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)C)(C)C)O | Olive leaf & olive pomace (*Olea europaea*), jujube fruit | BCS Class IV profile with dissolution-limited absorption and hepatic first-pass metabolism; micellar or lipid carriers enhance uptake. |
| Maslinic acid | 73659 | C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H](C3(C)C)O)O)C | Virgin olive oil, olive pomace, hawthorn fruit | Additional C2-hydroxyl improves polarity and oral plasma exposure relative to oleanolic acid while retaining lipophilic membrane permeation. |
| Corosolic acid | 6918774 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Banaba leaf (*Lagerstroemia speciosa*) OTC extract, loquat leaf | Moderately absorbed orally with rapid hepatic conjugation; standardized softgel/oil formulations improve systemic exposure. |
| Asiatic acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Gotu kola (*Centella asiatica*) standardized OTC leaf extract | Tri-hydroxylated ursane scaffold yields better GI solubility than ursolic acid; also formed in vivo via gut hydrolysis of asiaticoside. |
| Betulinic acid | 64971 | CC(=C)[C@@H]1CC[C@]2([C@H]1[C@H]3CC[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)C(=O)O | Chaga mushroom (*Inonotus obliquus*), white birch bark OTC extract | Very low aqueous solubility limits unformulated oral bioavailability; liposomal or cyclodextrin complexation substantially increases plasma levels. |
| beta-Boswellic acid | 168928 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C | Frankincense (*Boswellia serrata*) oleogum resin OTC supplement | High-fat meal co-ingestion increases oral absorption several-fold via bile-salt micellization; subject to extensive hepatic phase I/II clearance. |
| Lupeol | 259846 | CC(=C)[C@@H]1CC[C@]2([C@H]1[C@H]3CC[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)C | Mango pulp/peel, olive fruit, strawberry, dandelion | Strongly lipophilic triterpene alcohol; requires dietary lipids for chylomicron incorporation and lymphatic transport after oral dosing. |
| Crocetin | 5281232 | C/C(=C\C=C\C=C(\C=C\C=C(\C(=O)O)/C)/C)/C=C/C=C(/C(=O)O)\C | Saffron (*Crocus sativus*) stigma & gardenia fruit (aglycone of crocin) | Rapidly absorbed across the intestinal epithelium without requiring cleavage (unlike crocin glycosides), achieving prompt systemic Cmax. |
| Retinol | 445354 | CC1=C(C(CCC1)(C)C)/C=C/C(=C/C=C/C(=C/CO)/C)/C | Endogenous Vitamin A; liver, dairy, eggs, OTC softgels | Efficiently absorbed (70-90%) via mixed micelles in the small intestine, re-esterified to retinyl esters, and transported in chylomicrons. |
| beta-Ionone | 638014 | CC1=C(C(CCC1)(C)C)/C=C/C(=O)C | Carotenoid cleavage product in raspberries, tomatoes, black tea (GRAS) | Low MW and balanced lipophilicity enable rapid passive oral absorption followed by allylic hydroxylation and glucuronidation. |
| beta-Caryophyllene | 5281515 | C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C | Black pepper (*Piper nigrum*), clove bud, hops, oregano (FDA GRAS) | Highly lipophilic volatile sesquiterpene; absorbed rapidly orally when emulsified or oil-dissolved, with rapid hepatic oxidation to caryophyllene oxide. |
| alpha-Bisabolol | 1549992 | CC1=CC[C@@H](CC1)[C@@](C)(CCC=C(C)C)O | German chamomile (*Matricaria chamomilla*) flower oil/extract | Well absorbed through GI mucosa due to amphiphilic tertiary alcohol and low MW; undergoes hepatic oxidation and glucuronide excretion. |
| Bornyl acetate | 93009 | CC(=O)O[C@@H]1C[C@@H]2CC[C@]1(C2(C)C)C | Cardamom, rosemary, valerian root, pine needle (GRAS flavoring) | Rapidly absorbed orally and hydrolyzed by intestinal/plasma esterases to borneol, which undergoes rapid glucuronidation. |
| Loganin | 87691 | C[C@H]1[C@H](C[C@H]2[C@@H]1[C@@H](OC=C2C(=O)OC)O[C@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O | Cornelian cherry (*Cornus officinalis*), honeysuckle berry | Hydrophilic iridoid monoterpene glycoside; partially absorbed intact and partially deglycosylated by gut microbiota to loganetin prior to uptake. |

## Verification Metrics
- **Ursolic acid** (CID `64945`): `C30H48O3`, MW `456.7`, RotB `1`
- **Oleanolic acid** (CID `10494`): `C30H48O3`, MW `456.7`, RotB `1`
- **Maslinic acid** (CID `73659`): `C30H48O4`, MW `472.7`, RotB `1`
- **Corosolic acid** (CID `6918774`): `C30H48O4`, MW `472.7`, RotB `1`
- **Asiatic acid** (CID `119034`): `C30H48O5`, MW `488.7`, RotB `2`
- **Betulinic acid** (CID `64971`): `C30H48O3`, MW `456.7`, RotB `2`
- **beta-Boswellic acid** (CID `168928`): `C30H48O3`, MW `456.7`, RotB `1`
- **Lupeol** (CID `259846`): `C30H50O`, MW `426.7`, RotB `1`
- **Crocetin** (CID `5281232`): `C20H24O4`, MW `328.4`, RotB `8`
- **Retinol** (CID `445354`): `C20H30O`, MW `286.5`, RotB `5`
- **beta-Ionone** (CID `638014`): `C13H20O`, MW `192.3`, RotB `2`
- **beta-Caryophyllene** (CID `5281515`): `C15H24`, MW `204.35`, RotB `0`
- **alpha-Bisabolol** (CID `1549992`): `C15H26O`, MW `222.37`, RotB `4`
- **Bornyl acetate** (CID `93009`): `C12H20O2`, MW `196.29`, RotB `2`
- **Loganin** (CID `87691`): `C17H26O10`, MW `390.4`, RotB `5`