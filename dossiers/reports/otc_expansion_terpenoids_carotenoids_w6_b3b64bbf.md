<!-- task_key=otc_expansion:terpenoids_carotenoids:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Tier 11 OTC Expansion — `terpenoids_carotenoids` (Wave 6)

## Curation & Physicochemical Screening Summary
- **Theme:** Food-grade terpenoids, triterpenoids, monoterpenes & carotenoids (ursolic, astaxanthin, celastrol analogs)
- **Verified batch size:** 15 molecules (minimum required: 10)
- **Verification source:** PubChem PUG REST (`CID`, `MolecularWeight`, `RotatableBondCount`, `MolecularFormula`, `SMILES` [isomeric])
- **Constraint compliance:**
  - Molecular Weight range: **192.3 – 512.7 Da** (target: `180–560`)
  - Rotatable Bonds: **0 – 8** (target: `<= 9`)
  - Elemental composition: **C, H, O only** (strictly within `{C,H,N,O,S,P,F,Cl,Br,I}`; zero heavy metals, salts, or industrial dyes)
  - Structural alerts: Excluded quinone-methide/catechol scaffolds (e.g., celastrol, carnosic acid) and oversized/high-RotB C40 carotenoids (lutein MW 568.9 / RotB 10, beta-cryptoxanthin MW 552.9 / RotB 10, capsanthin MW 584.9 / RotB 11) as well as E160e food colorants, substituting compliant dietary triterpenoid acids and cleavage apocarotenoids/retinoids.

## Curated OTC & Dietary Terpenoid / Carotenoid Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Ursolic acid | 64945 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Apple peel, rosemary leaf, holy basil, OTC capsules | MW 456.7, RotB 1; BCS Class IV lipophilic acid with low unformulated oral bioavailability, improved by lipid/phospholipid complexes or dietary fat. |
| Oleanolic acid | 10494 | C[C@]12CC[C@@H](C([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)C)(C)C)O | Olive pomace, olive leaf, grape skin, OTC extracts | MW 456.7, RotB 1; dissolution-limited passive GI absorption with first-pass hepatic conjugation; lipid-based formulations enhance exposure. |
| Corosolic acid | 6918774 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Banaba leaf (*Lagerstroemia speciosa*) OTC supplement, loquat leaf | MW 472.7, RotB 1; 2alpha-hydroxy ursolic analog with modestly higher polarity; best absorbed alongside meal lipids or softgel carriers. |
| Maslinic acid | 73659 | C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H](C3(C)C)O)O)C | Table olives, virgin olive pomace oil, hawthorn fruit | MW 472.7, RotB 1; 2alpha-hydroxy oleanolic isomer; passive small-intestinal uptake with low-to-moderate systemic oral bioavailability. |
| Asiatic acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Gotu kola (*Centella asiatica*) OTC extract | MW 488.7, RotB 2; trihydroxy ursane aglycone released from asiaticoside in the gut; exhibits measurable oral absorption and rapid glucuronidation. |
| Betulinic acid | 64971 | CC(=C)[C@@H]1CC[C@]2([C@H]1[C@H]3CC[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)C(=O)O | Chaga mushroom (*Inonotus obliquus*) OTC extract, jujube, white birch bark | MW 456.7, RotB 2; poorly water-soluble lupane triterpene acid; requires lipid dispersion or micronization for meaningful systemic oral uptake. |
| 3-Acetyl-11-keto-beta-boswellic acid | 11168203 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)OC(=O)C)C)C)[C@@H]2[C@H]1C)C)C | *Boswellia serrata* (frankincense) standardized OTC gum resin | MW 512.7, RotB 3; poor fasted oral absorption; high-fat meals or phospholipid phytosome delivery increase human plasma AUC several-fold. |
| 18beta-Glycyrrhetinic acid | 10114 | C[C@]12CC[C@](C[C@H]1C3=CC(=O)[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)(C)C(=O)O | Licorice root (*Glycyrrhiza glabra*) dietary extract | MW 470.7, RotB 1; colonic aglycone of dietary glycyrrhizin; well absorbed in lower GI tract with enterohepatic recirculation. |
| Crocetin | 5281232 | C/C(=C\C=C\C=C(\C=C\C=C(\C(=O)O)/C)/C)/C=C/C=C(/C(=O)O)\C | Saffron (*Crocus sativus*) stigma and gardenia OTC supplements | MW 328.4, RotB 8; amphiphilic dicarboxylic apocarotenoid formed from crocin; rapidly absorbed into portal blood without chylomicron packaging. |
| Retinol | 445354 | CC1=C(C(CCC1)(C)C)/C=C/C(=C/C=C/C(=C/CO)/C)/C | Vitamin A OTC softgels, cod liver oil, endogenous beta-carotene metabolite | MW 286.5, RotB 5; high lipid-assisted oral absorption (~70-90%) via enterocyte esterification and lymphatic chylomicron transport. |
| Beta-Ionone | 638014 | CC1=C(C(CCC1)(C)C)/C=C/C(=O)C | Tomatoes, raspberries, carrots, black tea (GRAS norisoprenoid) | MW 192.3, RotB 2; low-MW lipophilic apocarotenoid ketone; rapid passive intestinal diffusion followed by hepatic hydroxylation and glucuronidation. |
| Beta-Caryophyllene | 5281515 | C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C | Black pepper, clove, oregano, copaiba/hemp GRAS softgels | MW 204.35, RotB 0; rigid bicyclic sesquiterpene; rapidly absorbed when lipid-emulsified, with first-pass CYP oxidation limiting unformulated bioavailability. |
| Nootkatone | 1268142 | C[C@@H]1CC(=O)C=C2[C@]1(C[C@@H](CC2)C(=C)C)C | Grapefruit peel/juice GRAS flavoring and OTC supplement | MW 218.33, RotB 1; compact oxygenated sesquiterpenoid with good passive GI permeability and rapid Tmax (~0.5-1 h) before hepatic clearance. |
| Bornyl acetate | 93009 | CC(=O)O[C@@H]1C[C@@H]2CC[C@]1(C2(C)C)C | Rosemary, pine needle, valerian GRAS essential oil constituent | MW 196.29, RotB 2; lipophilic monoterpene ester; well absorbed passively and hydrolyzed by GI/hepatic esterases to borneol. |
| Paeoniflorin | 442534 | C[C@]12C[C@@]3([C@@H]4C[C@]1([C@@]4([C@H](O2)O3)COC(=O)C5=CC=CC=C5)O[C@H]6[C@@H]([C@H]([C@@H]([C@H](O6)CO)O)O)O)O | White peony root (*Paeonia lactiflora*) OTC extract | MW 480.5, RotB 7; hydrophilic monoterpene glycoside with low intact oral bioavailability (~2-4%) due to P-gp efflux and microbial gut hydrolysis. |