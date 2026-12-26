<!-- task_key=otc_expansion:fermented_food_bioactives:w2 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Curated OTC & Dietary Bioactives: Fermented Foods, Tea, Coffee & Cocoa

This batch curates **14 edible dietary bioactives, OTC supplements, and safe endogenous/microbial metabolites** matching the `fermented_food_bioactives` theme (fermented soy/cocoa/ellagitannin postbiotics, tea/coffee/cocoa purine alkaloids and non-catechol polyphenols/phenolic metabolites, and safe acetylated spermidine analogs). Every entry was verified via PubChem PUG REST to be a single-component neutral organic molecule (`{C, H, N, O}`), with `180 <= MW <= 560`, `RotatableBondCount <= 9`, and zero catechol/pyrogallol/PAINS-alert substructures. Prototype compounds falling outside the physicochemical bounds (e.g., Theaflavin CID 135403798 at MW 564.5 > 560, and Spermine CID 1103 at RotB 11 > 9) were excluded in favor of compliant analogs.

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Fermented soy/cheese/sake and endogenous human polyamine metabolite | Rapidly absorbed orally via intestinal polyamine transport with systemic acetylation/deacetylation cycling |
| N8-Acetylspermidine | 123689 | CC(=O)NCCCCNCCCN | Fermented foods and safe endogenous spermidine analog | Orally bioavailable monoacetylated spermidine isomer with lower net basicity and clean renal clearance |
| N1,N8-Diacetylspermidine | 389613 | CC(=O)NCCCCNCCCNC(=O)C | Endogenous diacetylated spermidine metabolite in fermented diets | Neutral bis-amide analog with passive membrane permeability and stable oral transit |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Coffee beans, tea leaves, cacao, and OTC alertness supplements | Near-complete (~99%) rapid oral absorption peaking at 30-60 min with hepatic CYP1A2 clearance |
| Theobromine | 5429 | CN1C=NC2=C1C(=O)NC(=O)N2C | Cacao/dark chocolate, tea, and OTC cardiovascular/mood supplements | High oral bioavailability with prolonged plasma half-life (~6-8 h) compared to caffeine |
| Theacrine | 75324 | CN1C2=C(N(C1=O)C)N(C(=O)N(C2=O)C)C | Camellia kucha tea leaves and OTC nootropic supplements | Smooth oral absorption with low tachyphylaxis and extended systemic half-life (~16-26 h) |
| Methylliberine | 15872156 | CN1C2=C(N=C(N(C2=O)C)OC)N(C1=O)C | Coffee/kucha tea purine alkaloid and OTC supplement (Dynamine) | Fast-onset oral absorption (~15-30 min Tmax) and shorter half-life than theacrine |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Gut/fermented pomegranate and tea ellagitannin postbiotic (OTC) | Absorbed post-fermentation as glucuronide/sulfate conjugates with robust enterohepatic circulation |
| Genistein | 5280961 | C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O | Fermented soy (miso, tempeh, natto) and OTC isoflavone supplements | Aglycone form shows superior intestinal passive uptake vs glycoside, with extensive UGT conjugation |
| Daidzein | 5281708 | C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O | Fermented soy (miso, tempeh, natto) and dietary isoflavone extracts | Well absorbed in aglycone form from fermented foods; serves as precursor to equol |
| Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy metabolite and OTC S-equol supplements | High oral bioavailability (~80%) with lower plasma protein binding and longer half-life than daidzein |
| Kaempferol | 5280863 | C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O | Green/black tea flavonol and OTC antioxidant supplements | Absorbed in small intestine via passive diffusion and OATP-mediated uptake as phase II conjugates |
| Dihydroferulic acid | 14340 | COC1=C(C=CC(=C1)CCC(=O)O)O | Coffee chlorogenic acid microbial metabolite and fermented grains | High colonic and upper-GI permeability with clean systemic circulation as sulfate/glucuronide forms |
| Cyclo(His-Pro) | 449094 | C1C[C@H]2C(=O)N[C@H](C(=O)N2C1)CC3=CN=CN3 | Roasted/fermented cocoa, fermented foods, and OTC supplements | Protease-resistant cyclic dipeptide with intact oral absorption and blood-brain barrier penetration |