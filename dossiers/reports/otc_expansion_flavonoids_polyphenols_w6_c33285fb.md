<!-- task_key=otc_expansion:flavonoids_polyphenols:w6 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-flash) -->

# Tier 11 OTC Expansion — `flavonoids_polyphenols` (Wave 6)

Curated 15 edible dietary polyphenols, OTC supplements, and safe gut-derived metabolites spanning flavones, flavonols, flavanones, isoflavones, isoflavans, polymethoxyflavones, flavan-3-ols (catechin class), and anthocyanidins.

## Verification Summary
- **PubChem PUG REST Verification**: All 15 entries verified directly via PubChem PUG REST (`CID`, `MolecularWeight`, `RotatableBondCount`, `MolecularFormula`, and isomeric `SMILES`).
- **Physicochemical & Structural Filters**:
  - Molecular Weight: `242.27 – 416.40 Da` (strictly within `180–560 Da`).
  - Rotatable Bonds: `1 – 7` (strictly `<= 9`).
  - Allowed Elements: `{C, H, O}` only (subset of `{C, H, N, O, S, P, F, Cl, Br, I}`), single-component organic structures without heavy metals or inorganic counterions.
  - Safety & PAINS Exclusion: All industrial dyes, plasticizers, packaging additives, toxins, heavy-metal complexes, and ortho-catechol/pyrogallol PAINS motifs excluded.

## Curated Molecule Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Apigenin | 5280443 | `C1=CC(=CC=C1C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Parsley, chamomile (*Matricaria recutita*), celery; OTC chamomile/apigenin extract | Low aqueous solubility; absorbed via passive/carrier-mediated intestinal transport with extensive Phase II glucuronidation and sulfation. |
| Kaempferol | 5280863 | `C1=CC(=CC=C1C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O` | Kale, spinach, capers, green tea; dietary flavonol supplement | Absorbed in small intestine after glycoside hydrolysis (LPH/SGLT1); undergoes extensive hepatic glucuronidation and sulfation. |
| Genistein | 5280961 | `C1=CC(=CC=C1C2=COC3=CC(=CC(=C3C2=O)O)O)O` | Soybeans (*Glycine max*), red clover; OTC soy isoflavone supplement | Moderate oral bioavailability after deglycosylation of genistin by gut beta-glucosidases; exhibits enterohepatic recirculation. |
| Daidzein | 5281708 | `C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3)O)O` | Soybeans, kudzu root; OTC soy isoflavone complex | Rapidly absorbed following daidzin hydrolysis; metabolized in the colon by gut microbiota to (S)-equol in equol producers. |
| (S)-Equol | 91469 | `C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O` | Endogenous gut microbial metabolite of daidzein; OTC menopause supplement | High oral bioavailability (>80% in humans) and longer plasma half-life than daidzein; circulates primarily as glucuronide/sulfate conjugates. |
| Naringenin | 439246 | `C1[C@H](OC2=CC(=CC(=C2C1=O)O)O)C3=CC=C(C=C3)O` | Grapefruit, sweet orange, tomatoes; OTC citrus bioflavonoid | Absorbed after colonic microbial cleavage of naringin; inhibits intestinal CYP3A4/OATP transporters and undergoes Phase II glucuronidation. |
| Hesperetin | 72281 | `COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Sweet oranges, lemons (*Citrus sinensis*); OTC citrus bioflavonoid | Liberated in the colon from hesperidin rutinoside prior to absorption; Tmax ~5-7 h mainly as glucuronide and sulfate conjugates. |
| Chrysin | 5281607 | `C1=CC=C(C=C1)C2=CC(=O)C3=C(C=C(C=C3O2)O)O` | Honey, propolis, passionflower (*Passiflora caerulea*); OTC flavone supplement | Low oral bioavailability due to rapid intestinal UGT1A1/SULT1A1 conjugation and apical MRP2/BCRP efflux. |
| Biochanin A | 5280373 | `COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O` | Red clover (*Trifolium pratense*), chickpeas; OTC red clover extract | Lipophilic O-methylated isoflavone absorbed in the small intestine; partially O-demethylated by hepatic CYP450s to genistein. |
| Formononetin | 5280378 | `COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O` | Red clover (*Trifolium pratense*), astragalus; OTC isoflavone extract | Good intestinal permeability; undergoes hepatic O-demethylation to daidzein and extensive Phase II glucuronidation. |
| Diosmetin | 5281612 | `COC1=C(C=C(C=C1)C2=CC(=O)C3=C(C=C(C=C3O2)O)O)O` | Citrus peels, rosemary; active aglycone of OTC diosmin | Absorbed slowly following microbial deglycosylation of diosmin; prolonged plasma half-life via enterohepatic glucuronide recycling. |
| Nobiletin | 72344 | `COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC` | Tangerine/mandarin peel (*Citrus reticulata*); OTC citrus polymethoxyflavone | Permethoxylated scaffold resists rapid Phase II conjugation, conferring higher oral absorption and tissue penetration than hydroxylated flavones. |
| Puerarin | 5281807 | `C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)CO)O)O)O)O)O` | Kudzu root (*Pueraria montana* var. *lobata*); OTC kudzu isoflavone | C-glycoside resistant to intestinal beta-glucosidases; absorbed intact with modest oral bioavailability (~5-10%) via passive/SGLT transport. |
| Afzelechin | 442154 | `C1[C@@H]([C@H](OC2=CC(=CC(=C21)O)O)C3=CC=C(C=C3)O)O` | Strawberries, green tea, *Bergenia* / *Acacia* dietary extracts; flavan-3-ol catechin analogue | Absorbed in the upper GI tract with Phase II methylation/glucuronidation and colonic ring-fission into phenolic acids. |
| Malvidin | 159287 | `COC1=CC(=CC(=C1O)OC)C2=[O+]C3=CC(=CC(=C3C=C2O)O)O` | Blueberries, red grapes (*Vitis vinifera*), red wine; OTC anthocyanin extract | Low intact systemic bioavailability (<1-2% as glycosides); rapidly degrades and metabolizes in the colon to syringic acid and phenolic conjugates. |