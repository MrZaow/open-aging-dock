<!-- task_key=otc_expansion:fermented_food_bioactives:w4 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Wave 4: Fermented Food & Tea/Coffee/Cocoa Bioactives

All 15 curated compounds were verified against PubChem PUG REST (CID, MolecularWeight 180–560, RotatableBondCount ≤ 9, organic elements `{C,H,N,O,S}` only, isomeric SMILES) and ChEMBL structural alerts (`PAINS = 0`).

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Coffee beans, tea leaves, cocoa; OTC nootropic | Rapid, ~99% oral absorption (Tmax 30–60 min); CYP1A2 hepatic demethylation. |
| Theobromine | 5429 | CN1C=NC2=C1C(=O)NC(=O)N2C | Cocoa/cacao beans, tea leaves; OTC extract | High oral bioavailability (>95%); slower clearance than caffeine (t1/2 ~6–8 h). |
| Theacrine | 75324 | CN1C2=C(N(C1=O)C)N(C(=O)N(C2=O)C)C | Kucha tea (*Camellia assamica* var. *kucha*); OTC TeaCrine | Well absorbed orally (~2 h Tmax); long half-life (~16–26 h) without tolerance buildup. |
| Paraxanthine | 4687 | CN1C=NC2=C1C(=O)N(C(=O)N2)C | *Coffea*/*Camellia* trace alkaloid & primary caffeine metabolite; OTC enfinity | High oral absorption; shorter half-life (~3–4 h) and lower anxiety liability than caffeine. |
| Kaempferol | 5280863 | C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O | Green/black tea, fermented soy; OTC flavonol | Moderate passive oral absorption; extensive UGT/SULT glucuronidation and sulfation. |
| Ferulic acid | 445858 | COC1=C(C=CC(=C1)/C=C/C(=O)O)O | Coffee, fermented rice bran/grains; OTC antioxidant | Rapid MCT-mediated upper GI absorption; circulates mainly as glucuronide/sulfate conjugates. |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Gut/fermentation ellagitannin metabolite (tea, pomegranate); OTC Mitopure | Lipophilic, orally bioavailable (Tmax ~6 h); phase II glucuronidation with enterohepatic recycling. |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Fermented mushrooms, tempeh, natto, koji; OTC supplement | Active OCTN1 (SLC22A4)-mediated intestinal uptake; long systemic retention (minimal urinary loss). |
| Genistein | 5280961 | C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O | Fermented soy (natto, miso, tempeh aglycone); OTC isoflavone | Aglycone form shows faster passive absorption than glycoside genistin; enterohepatic recycling. |
| Daidzein | 5281708 | C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O | Fermented soy (natto, miso, tempeh aglycone); OTC isoflavone | Well absorbed as aglycone; undergoes microbial reduction to dihydrodaidzein and equol. |
| (S)-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy / microbial daidzein metabolite; OTC Equelle | High oral bioavailability (~60–80%) bypassing gut-flora producer status; glucuronidated. |
| Indole-3-propionic acid | 3744 | C1=CC=C2C(=C1)C(=CN2)CCC(=O)O | Fermented food / commensal *C. sporogenes* tryptophan postbiotic | Rapid GI absorption across intestinal epithelium; crosses blood-brain barrier with minimal conjugation. |
| Indole-3-lactic acid | 92904 | C1=CC=C2C(=C1)C(=CN2)CC(C(=O)O)O | Fermented vegetables (kimchi), kefir, *Lactobacillus* postbiotic | Absorbed in small intestine via monocarboxylate/amino acid transport; active aryl hydrocarbon ligand. |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Fermented cheese, natto, miso; endogenous SSAT1 spermidine analog | Orally absorbed polyamine conjugate; avoids high-RotB (>9) flexibility of spermine while retaining cellular uptake. |
| Nicotinamide riboside | 439924 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O)C(=O)N | Fermented dairy/kefir, brewer's yeast; OTC NAD+ precursor (Niagen) | Absorbed intact via ENT nucleoside transporters and partial gut cleavage to nicotinamide; boosts blood NAD+. |

## Constraint & Filtering Notes
- **Physicochemical bounds verified (PubChem PUG REST)**: MW spans `180.16` (Theobromine, Paraxanthine) to `286.24` (Kaempferol), all within `[180, 560]`; RotB spans `0` to `8` (`N1-Acetylspermidine`), all `≤ 9`.
- **PAINS & Elemental Hygiene**: All 15 compounds have `0` PAINS alerts in ChEMBL (`CHEMBL113`, `CHEMBL1114`, `CHEMBL143715`, `CHEMBL1158`, `CHEMBL150`, `CHEMBL32749`, `CHEMBL1836264`, `CHEMBL5209630`, `CHEMBL44`, `CHEMBL8145`, `CHEMBL198877`, `CHEMBL207225`, `CHEMBL485011`, `CHEMBL176800`, `CHEMBL438497`) and contain only `{C, H, N, O, S}`.
- **Out-of-bounds exclusions**: Native trigonelline (CID 5570, MW 137.14) and spermidine (MW 145.25) fall below MW 180; spermine (CID 1103, RotB 11) and N1-acetylspermine (CID 916, RotB 12) exceed RotB 9; catechol-bearing tea polyphenols (e.g., epicatechin, chlorogenic acid, theaflavins) were excluded due to catechol PAINS/MW > 560 alerts.