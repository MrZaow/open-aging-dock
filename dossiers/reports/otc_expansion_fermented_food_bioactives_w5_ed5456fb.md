<!-- task_key=otc_expansion:fermented_food_bioactives:w5 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# OTC Expansion Wave 5: Fermented Food & Tea/Coffee/Cocoa Bioactives (`fermented_food_bioactives`)

## Screening & Constraint Verification Summary
- **PubChem PUG REST Verification**: All 15 curated molecules were verified directly via PubChem PUG REST (`MolecularWeight`, `RotatableBondCount`, `IsomericSMILES`/`CanonicalSMILES`, and `MolecularFormula`).
- **Physicochemical & Safety Compliance**:
  - **Molecular Weight**: `180.16–286.24 Da` (strictly within `180–560 Da`).
  - **Rotatable Bonds**: `0–8` (strictly `<= 9`).
  - **Elemental Purity**: Organic elements `{C, H, N, O, S}` only (no metals, heavy-metal complexes, industrial dyes, plasticizers, or packaging additives).
  - **PAINS Filtering**: Catechol/pyrogallol, quinone, and rhodanine/ene-heterocycle PAINS scaffolds were excluded by structural selection.
- **Excluded Theme Boundary Cases**:
  - `Spermine` (CID `1103`, MW `202.34`, `RotB = 11`), `N1-Acetylspermine` (CID `916`, MW `244.38`, `RotB = 12`), and `N1,N12-Diacetylspermine` (CID `132680`, MW `286.41`, `RotB = 13`) were excluded for exceeding `max_rotb = 9`; `N1-Acetylspermidine` and `N8-Acetylspermidine` (`MW = 187.28`, `RotB = 8`) were retained as compliant endogenous spermidine analogs.
  - Free trigonelline and free spermidine fall below the `180 Da` minimum MW floor, while theaflavin exceeds the `560 Da` ceiling and carries polyphenolic catechol/benzotropolone PAINS risk.

## Curated Molecule Batch (15 Verified Entries)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Caffeine | 2519 | CN1C=NC2=C1C(=O)N(C(=O)N2C)C | Coffee (*Coffea arabica*), black/green tea (*Camellia sinensis*), cocoa, OTC stimulant | Rapid, near-complete oral absorption (F ~99%, Tmax 30-60 min); hepatic CYP1A2 demethylation to paraxanthine, theobromine, and theophylline. |
| Theobromine | 5429 | CN1C=NC2=C1C(=O)NC(=O)N2C | Fermented cacao nibs (*Theobroma cacao*), dark chocolate, tea, OTC supplement | Well absorbed orally (F ~95%, Tmax 2-3 h) with slower clearance and longer half-life (~7-10 h) than caffeine; low CNS penetration relative to caffeine. |
| Paraxanthine | 4687 | CN1C=NC2=C1C(=O)N(C(=O)N2)C | Endogenous primary caffeine metabolite, trace in cacao/tea, OTC nootropic (enfinity) | High oral bioavailability with rapid GI uptake; ~4-5 h half-life and lower anxiogenic peripheral jitter than parent caffeine. |
| N1-Acetylspermidine | 496 | CC(=O)NCCCNCCCCN | Fermented soy (natto), aged cheese, endogenous polyamine salvage metabolite | Absorbed via intestinal polyamine/organic cation transport; undergoes SAT1/PAOX interconversion or renal excretion as a safe spermidine-axis analog. |
| N8-Acetylspermidine | 123689 | CC(=O)NCCCCNCCCN | Fermented dairy/aged cheese, endogenous nuclear-derived spermidine metabolite | Readily absorbed in the upper GI tract; deacetylated by HDAC10/polyamine deacetylases to replenish intracellular spermidine pools. |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Tempeh, fermented mushrooms, fermented grains, OTC longevity supplement (GRAS) | Active oral uptake via the specific OCTN1 (SLC22A4) transporter; high systemic retention and low urinary clearance (long tissue half-life). |
| Genistein | 5280961 | C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O | Fermented soy (natto, miso, tempeh; microbial deglycosylation of genistin), OTC supplement | Aglycone form from fermentation is absorbed faster than glycosides; extensive intestinal/hepatic glucuronidation and sulfation with enterohepatic recirculation. |
| Daidzein | 5281708 | C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O | Fermented soy (miso, tempeh, natto), OTC isoflavone supplement | Moderate-to-high oral absorption as fermented aglycone; undergoes UGT/SULT conjugation and gut microbial reduction to dihydrodaidzein and equol. |
| (S)-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Postbiotic fermented-soy metabolite, OTC menopause/metabolic supplement | Bypasses inter-individual gut producer variability; rapidly absorbed orally with higher free/unbound fraction than daidzein and predominantly glucuronidated clearance. |
| Kaempferol | 5280863 | C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O | Green/black/pu-erh tea (*Camellia sinensis*), cocoa, OTC polyphenol supplement | Low-to-moderate passive/carrier-mediated oral absorption; circulates largely as phase II glucuronide and sulfate conjugates (t1/2 ~3-4 h). |
| Apigenin | 5280443 | C1=CC(=CC=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O | Tea infusions, fermented herbal teas, OTC supplement | Moderate lipophilicity allows passive enterocyte uptake, limited by poor aqueous solubility and extensive first-pass UGT/SULT conjugation. |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Postbiotic from fermented ellagitannins (tea, pomegranate, oak-aged ferments), OTC supplement | Direct oral dosing yields predictable exposure (Tmax ~6 h, t1/2 ~17-22 h) independent of gut *Gordonibacter* metabotype; circulates as urolithin A glucuronide. |
| Ferulic acid | 445858 | COC1=C(C=CC(=C1)/C=C/C(=O)O)O | Coffee, fermented rice bran, miso, sake, black tea, OTC antioxidant supplement | Rapid, high oral absorption in stomach/small intestine via monocarboxylate transporters (MCT); fast plasma peak (~30 min) and glucuronide/sulfate conjugation. |
| Syringic acid | 10742 | COC1=CC(=CC(=C1O)OC)C(=O)O | Fermented tea (pu-erh), vinegar, wine, fermented olives | Well absorbed orally across the upper GI tract; eliminated predominantly via O-demethylation, glucuronidation, and renal excretion. |
| Indole-3-lactic acid | 92904 | C1=CC=C2C(=C1)C(=CN2)CC(C(=O)O)O | Lacto-fermented foods (kimchi, kefir, sauerkraut), *Bifidobacterium* postbiotic | Readily absorbed from the intestinal lumen into portal circulation; acts as an AHR/HCAR3-axis postbiotic with renal and hepatic clearance. |