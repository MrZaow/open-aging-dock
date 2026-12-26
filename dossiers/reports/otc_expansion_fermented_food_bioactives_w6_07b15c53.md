<!-- task_key=otc_expansion:fermented_food_bioactives:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Batch: `fermented_food_bioactives` (Wave 6)

## Curation Summary
- **Theme:** Fermented food & tea/coffee/cocoa small molecules (`theaflavins`, `spermidine/spermine-safe analogs`, `trigonelline` and postbiotic/dietary analogs)
- **Verified Count:** 15 edible / OTC molecules
- **Constraint Compliance (PubChem PUG REST verified):**
  - **MW Range (`180–560 Da`):** `180.16–270.24 Da`
  - **Rotatable Bonds (`<= 9`):** `0–8`
  - **Elements:** Organic `{C, H, N, O}` only (no heavy metals, salts, dyes, or plasticizers)
  - **PAINS Alerts (`0`):** Excluded catechol/pyrogallol/benzotropolone scaffolds (e.g., catechins, chlorogenic acid, epitheaflagallin) to maintain `pains_count = 0`
- **Boundary-Screened Theme Reference Compounds (Excluded by Strict Filters):**
  - *Trigonelline* (`MW 137.14 < 180`), *L-Theanine* (`MW 174.20 < 180`), and *Spermidine* (`CID 1102`, `MW 145.25 < 180`) fall below the 180 Da floor.
  - *Spermine* (`CID 1103`, `RotB 11 > 9`) and *N1-Acetylspermine* (`CID 916`, `RotB 12 > 9`) exceed the rotatable bond limit; therefore, the theme-matched *N1-acetylspermidine* (`CID 496`, `RotB 8`) and *N8-acetylspermidine* (`CID 123689`, `RotB 8`) analogs are included instead.
  - *Theaflavin* (`CID 135403798`, `MW 564.50 > 560`) exceeds the upper MW bound, and *Epitheaflagallin* (`CID 21637544`, `MW 400.30`) carries an ortho-dihydroxy/pyrogallol motif; tea/cocoa purine alkaloids and postbiotic polyphenols (e.g., *Theacrine*, *Methylliberine*, *Urolithin A*, *Syringic acid*) represent the compliant tea/cocoa/fermentation chemical space.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Roasted coffee, tea (*Camellia sinensis*), cocoa, OTC | Rapid, near-complete (~99%) GI absorption; Tmax ~30-60 min; hepatic CYP1A2 metabolism. |
| Theobromine | 5429 | CN1C=NC2=C1C(=O)NC(=O)N2C | Cocoa beans (*Theobroma cacao*), dark chocolate, tea, OTC | Well absorbed orally (~95% bioavailability) with slower clearance and longer half-life (~6-10 h) than caffeine. |
| Theacrine | 75324 | CN1C2=C(N(C1=O)C)N(C(=O)N(C2=O)C)C | Kucha tea (*Camellia assamica* var. *kucha*), OTC (TeaCrine) | Good oral bioavailability (~60-70% in humans/preclinical models); prolonged half-life (~16-26 h) without tolerance buildup. |
| Methylliberine | 15872156 | CN1C2=C(N=C(N(C2=O)C)OC)N(C1=O)C | *Coffea* spp. & Kucha tea, OTC (Dynamine) | Rapid oral absorption (Tmax ~0.8-1.5 h) with shorter elimination half-life than theacrine. |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Fermented foods (natto, aged cheese, sake); endogenous spermidine analog | Polar polyamine derivative absorbed via intestinal polyamine transporters; acetylated form reduces non-specific amine reactivity. |
| N8-Acetylspermidine | 123689 | CC(=O)NCCCCNCCCN | Gut-fermented & endogenous spermidine analog | Absorbed in the upper GI tract; circulates as a stable, transportable acetylated polyamine pool. |
| Cyclo(L-Phe-L-Pro) | 443440 | C1C[C@H]2C(=O)N[C@H](C(=O)N2C1)CC3=CC=CC=C3 | Roasted cocoa, coffee, *Lactobacillus*-fermented sourdough & dairy | Protease-resistant cyclic dipeptide (diketopiperazine); passive transcellular & PepT-assisted intestinal permeability. |
| Cyclo(L-Leu-L-Pro) | 7074739 | CC(C)C[C@H]1C(=O)N2CCC[C@H]2C(=O)N1 | Fermented sake, miso, soy sauce, roasted coffee | Lipophilic diketopiperazine resistant to GI peptidases; good oral passive membrane permeation. |
| Cyclo(L-His-L-Pro) | 449094 | C1C[C@H]2C(=O)N[C@H](C(=O)N2C1)CC3=CN=CN3 | Fermented cocoa, dairy, fish hydrolysates, OTC | Acid- and peptidase-stable cyclic dipeptide; crosses intestinal and blood-brain barriers after oral dosing. |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Gut-fermented metabolite of tea/pomegranate ellagitannins, OTC | High passive permeability; undergoes extensive phase II glucuronidation/sulfation with enterohepatic recirculation. |
| (S)-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy (tempeh/natto) & gut microbial daidzein metabolite, OTC | Rapid oral absorption (Tmax ~1-2 h), higher free fraction and bioavailability than parent isoflavones; circulates largely conjugated. |
| Genistein | 5280961 | C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O | Fermented soy (natto, miso, tempeh), OTC | Aglycone form (enriched by fermentation) is absorbed directly across enterocytes, followed by UGT/SULT conjugation. |
| trans-Ferulic acid | 445858 | COC1=C(C=CC(=C1)/C=C/C(=O)O)O | Coffee, fermented grains, rice bran, koji, OTC | Rapid gastric/small-intestinal absorption via MCT transporters; peak plasma levels in ~0.5-1 h as free and conjugated forms. |
| Dihydroferulic acid | 14340 | COC1=C(C=CC(=C1)CCC(=O)O)O | Colonic fermentation metabolite of coffee chlorogenic acids | High aqueous solubility and colonic absorption via monocarboxylate transporters; prolonged plasma exposure after coffee intake. |
| Syringic acid | 10742 | COC1=CC(=CC(=C1O)OC)C(=O)O | Fermented tea (Pu-erh, kombucha), red wine, vinegar | Rapidly absorbed from GI tract with low efflux liability; excreted as free acid and glucuronide/sulfate conjugates. |