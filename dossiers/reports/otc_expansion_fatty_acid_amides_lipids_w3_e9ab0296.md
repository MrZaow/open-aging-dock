<!-- task_key=otc_expansion:fatty_acid_amides_lipids:w3 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OpenAgingLab Tier 11 `otc_expansion:fatty_acid_amides_lipids:w3`

## Screening Summary & Structural Filtering Note
- **Theme:** Endocannabinoid-like dietary lipid amides & specialized pro-resolving mediators (`fatty_acid_amides_lipids`, Wave 3).
- **PubChem PUG REST Constraints Verified:** Molecular weight `180–560 Da` (observed `186.25–305.40 Da`), rotatable bonds `RotB <= 9` (observed `3–9`), organic elements `{C,H,N,O,S,P,F,Cl,Br,I}` only, zero industrial dyes/plasticizers/heavy metals/PAINS alerts.
- **Conformer Constraint Finding:** Canonical long-chain N-acylethanolamines (PEA `CID 4671` RotB=16, OEA `CID 5283454` RotB=17, AEA `CID 5281969` RotB=16) and open-chain C20–C22 specialized pro-resolving mediators (Lipoxin A4 `CID 5280914` RotB=14, Resolvin D1 `CID 44251266` RotB=14, Maresin 1 `CID 60201795` RotB=14) exceed the `RotB <= 9` limit. Accordingly, this curated set selects 15 PubChem-verified conformationally constrained dietary fatty acid amides (Echinacea/Acmella/Zanthoxylum/Piper alkylamides, Maca macamides, Capsicum vanilloid amides), medium-chain N-acylethanolamides/N-acylglycines (C8–C9), and royal jelly pro-resolving oxylipin `10-HDA` that preserve CB2/FAAH/TRPV1/inflammation-resolution pharmacology within `RotB <= 9`.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dodeca-2E,4E,8Z,10E-tetraenoic acid isobutylamide | 6440539 | C/C=C/C=C\CC/C=C/C=C/C(=O)NCC(C)C | *Echinacea purpurea* / *E. angustifolia* OTC root extracts | Rapid oral mucosal & GI absorption (Tmax ~30-60 min); partial hepatic CYP450 first-pass metabolism; direct CB2 receptor agonist & anandamide reuptake modulator. |
| Dodeca-2E,4E,8Z,10Z-tetraenoic acid isobutylamide | 11413953 | C/C=C\C=C/CC/C=C/C=C/C(=O)NCC(C)C | *Echinacea purpurea* / *E. angustifolia* standardized OTC supplements | High intestinal permeability; co-occurs with 10E isomer in Echinacea tinctures/capsules; undergoes CYP-mediated N-dealkylation and epoxidation. |
| Spilanthol | 5353001 | C/C=C/C=C\CC/C=C/C(=O)NCC(C)C | *Acmella oleracea* (jambu / paracress edible herb & OTC extract) | Lipophilic C10 triene-isobutylamide with rapid oral/sublingual uptake and BBB penetration; modulates TRPV1, CB2, and cytokine resolution. |
| Pellitorine | 5318516 | CCCCC/C=C/C=C/C(=O)NCC(C)C | *Piper nigrum* (black pepper) & *Anacyclus pyrethrum* root | Passive transcellular GI absorption enhanced by dietary lipids; modulates TRPV1/FAAH-linked endocannabinoid signaling. |
| Alpha-sanshool | 6440935 | C/C=C/C=C/C=C\CC/C=C/C(=O)NCC(C)C | *Zanthoxylum piperitum* / *Z. bungeanum* (Sichuan/Sansho pepper) | Fast oral absorption (Tmax ~30-60 min), short plasma t1/2 (~1-2 h), hepatic hydroxylation/glucuronidation; TRPV1/TRPA1/KCNK sensory lipid amide. |
| Hydroxy-alpha-sanshool | 10084135 | C/C=C/C=C/C=C\CC/C=C/C(=O)NCC(C)(C)O | *Zanthoxylum bungeanum* / *Z. piperitum* culinary spice & OTC extract | Major circulating sanshool after oral intake; terminal hydroxyl improves aqueous dissolution; rapid systemic distribution & biliary/renal clearance. |
| Gamma-sanshool | 6440615 | C/C=C/C=C/C=C\CC/C=C/C=C/C(=O)NCC(C)C | *Zanthoxylum* spp. (Sichuan/Sansho pepper dietary spice) | Micellar bile-salt solubilization aids oral uptake of C14 tetraene-amide; hepatic CYP hydroxylation and phase II conjugation. |
| N-(2-Hydroxyethyl)octanamide | 559169 | CCCCCCCC(=O)NCCO | Endogenous mammalian medium-chain N-acylethanolamine (C8-NAE) | Amphiphilic short-chain PEA/OEA analog with higher aqueous solubility than C16 PEA; absorbed directly in GI tract and hydrolyzed by FAAH/NAAA. |
| N-(2-Hydroxyethyl)nonanamide | 14455154 | CCCCCCCCC(=O)NCCO | Endogenous / dietary-derived odd-chain N-acylethanolamine (C9-NAE) | Balanced lipophilicity supports oral absorption without specialized micronization; cleared by FAAH/NAAA into nonanoic acid and ethanolamine. |
| N-Octanoylglycine | 84290 | CCCCCCCC(=O)NCC(=O)O | Endogenous mammalian N-acylglycine lipoamino acid | Ionizable carboxylate increases GI solubility; absorbed via passive and monocarboxylate-assisted transport; partial intact renal excretion. |
| N-Nonanoylglycine | 10176752 | CCCCCCCCC(=O)NCC(=O)O | Endogenous medium-chain N-acylglycine metabolite | Amphiphilic lipoamino acid with favorable oral dissolution; resists rapid luminal esterase cleavage and clears via amidases/renal elimination. |
| N-Benzyloctanamide | 245677 | CCCCCCCC(=O)NCC1=CC=CC=C1 | *Lepidium meyenii* (Maca root food & OTC supplement; macamide) | Lipophilic benzylamide absorbed orally with food lipids; inhibits FAAH to elevate endogenous anandamide/PEA tone; hepatic hydroxylation. |
| Capsaicin | 1548943 | CC(C)/C=C/CCCCC(=O)NCC1=CC(=C(C=C1)O)OC | *Capsicum annuum* / *C. frutescens* (chili pepper & OTC capsules) | Rapidly absorbed (50-90%) in stomach & upper intestine; extensive hepatic CYP2E1/CYP2C9 first-pass metabolism; TRPV1-endocannabinoid crosstalk. |
| Piperine | 638024 | C1CCN(CC1)C(=O)/C=C/C=C/C2=CC3=C(C=C2)OCO3 | *Piper nigrum* / *Piper longum* (black pepper & BioPerine OTC extract) | Rigid conjugated amide (RotB=3) with high oral bioavailability; inhibits UGT/CYP3A4 and P-gp efflux, boosting co-ingested lipid PK. |
| 10-Hydroxy-2-decenoic acid | 5312738 | C(CCC/C=C/C(=O)O)CCCO | Royal jelly (*Apis mellifera* secretion, standardized OTC nutraceutical) | Water-dispersible medium-chain oxylipin rapidly absorbed in upper GI tract; inflammation-resolving lipid inhibiting TLR4/NF-kB & NLRP3 signaling. |

## Verification Summary (PubChem PUG REST)
- `6440539`: MW `247.38`, RotB `8`, `C16H25NO`
- `11413953`: MW `247.38`, RotB `8`, `C16H25NO`
- `5353001`: MW `221.34`, RotB `7`, `C14H23NO`
- `5318516`: MW `223.35`, RotB `8`, `C14H25NO`
- `6440935`: MW `247.38`, RotB `8`, `C16H25NO`
- `10084135`: MW `263.37`, RotB `8`, `C16H25NO2`
- `6440615`: MW `273.4`, RotB `9`, `C18H27NO`
- `559169`: MW `187.28`, RotB `8`, `C10H21NO2`
- `14455154`: MW `201.31`, RotB `9`, `C11H23NO2`
- `84290`: MW `201.26`, RotB `8`, `C10H19NO3`
- `10176752`: MW `215.29`, RotB `9`, `C11H21NO3`
- `245677`: MW `233.35`, RotB `8`, `C15H23NO`
- `1548943`: MW `305.4`, RotB `9`, `C18H27NO3`
- `638024`: MW `285.34`, RotB `3`, `C17H19NO3`
- `5312738`: MW `186.25`, RotB `8`, `C10H18O3`