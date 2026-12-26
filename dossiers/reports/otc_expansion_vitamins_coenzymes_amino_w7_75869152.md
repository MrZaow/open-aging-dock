<!-- task_key=otc_expansion:vitamins_coenzymes_amino:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Wave 7 OTC Expansion — `vitamins_coenzymes_amino`

## 1. Constraint & Quality Audit

All **15** curated molecules are edible OTC supplements, provitamin vitamers, active coenzymes, non-standard amino acids, or food-derived peptides chosen for **Wave 7 novelty** (excluding staples such as ascorbic acid, niacinamide, glycine, taurine, creatine, or L-theanine). Industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, toxins, and heavy-metal complexes are excluded.

- **MW (`180–560 Da`):** 15/15 pass (`188.23–456.30 Da`)
- **RotB (`<= 9`):** 15/15 pass (`2–8` PubChem; `4–8` ChEMBL/RDKit where indexed)
- **Elements (`{C,H,N,O,S,P,F,Cl,Br,I}`):** 15/15 pass (`{C,H,N,O,S,P}` only; single component, net charge `0`, zero metal salts)
- **Stereochemistry:** 15/15 fully defined (`atomchiraldefcount == atomchiralcount`)
- **PAINS (`= 0`):** 15/15 pass manual Baell & Holloway PAINS A/B/C audit (no quinones, catechols, rhodanines, toxoflavins, hydrazones, azo dyes, Michael acceptors, or Mannich bases). ChEMBL `compound_structural_alert` serves BMS/Dundee/Glaxo/Inpharmatica/LINT/MLSMR/SureChEMBL only (verified via positive control on `CHEMBL50`/`CHEMBL140`): VPP (`CHEMBL190414`) is `CLEAN` across all 7 sets; non-PAINS functional alerts appear only for physiological active groups (FMN isoalloxazine, PLP aldehyde, free thiols in D-pantetheine/NACET/GGC, zwitterionic quaternary N in ergothioneine/PLC).
- **API note:** PubChem PUG REST returned HTTP `429`; CIDs, formulas, MWs, RotBs, charges, and exact isomeric SMILES were live-verified via NCBI Entrez PubChem (`db=pccompound`).

## 2. Curated Compound Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Flavin mononucleotide (FMN) | 643976 | CC1=CC2=C(C=C1C)N(C3=NC(=O)NC(=O)C3=N2)C[C@@H]([C@@H]([C@@H](COP(=O)(O)O)O)O)O | OTC B-complex ("R5P"); dairy, liver, yeast | Gut-hydrolyzed to riboflavin for `SLC52A2` (`Q9HAB3`) uptake; max single oral riboflavin absorption 27 mg/adult, `t1/2,abs` 1.1 h (PMID:8604671); re-phosphorylated via `RFK` (`Q969G6`) (PMID:30680745). |
| Pyridoxal 5'-phosphate (PLP) | 1051 | CC1=NC=C(C(=C1O)C=O)COP(=O)(O)O | OTC active B6 vitamer; meat, fortified foods | Intestinal ALP cleaves phosphate to pyridoxal prior to absorption; re-phosphorylated by `PDXK` (`O00764`) (PMID:42033348). Albumin-bound in plasma; hP2X3R (`P56373`) `IC50` 8.7 uM (PMID:41094718). |
| Ascorbyl 2-glucoside (AA-2G) | 54693473 | C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)OC2=C([C@H](OC2=O)[C@H](CO)O)O)O)O)O)O | OTC stabilized vitamin C vitamer; food additive (JP) | C2-O-alpha-glucosyl protects enediol from oxidation; intestinal alpha-glucosidase liberates L-ascorbic acid for sustained uptake (PMID:9786648; PMID:37288751; PMID:32240226). |
| Calcifediol (25-hydroxyvitamin D3) | 5283731 | C[C@H](CCCC(C)(C)O)[C@H]1CC[C@@H]\2[C@@]1(CCC/C2=C\C=C/3\C[C@H](CCC3=C)O)C | OTC D3 vitamer (`d.velop`); EFSA Novel Food | Polar; bypasses hepatic CYP2R1 hydroxylation. EFSA conversion factor 2.5x vs D3 (PMID:37560437; PMID:38273990). Heavily DBP/albumin-bound `VDR` (`P11473`) precursor. |
| D-Pantetheine | 439322 | CC(C)(CO)[C@H](C(=O)NCCC(=O)NCCS)O | CoA precursor; OTC pantethine monomer; organ foods | Cleaved by intestinal/plasma pantetheinase (`VNN1`, `Km` 4.6 uM) to pantothenate + cysteamine; pantothenate `Tmax` 2.5 h, `t1/2` 28 h; parent undetectable (PMID:4056044; PMID:25110001). |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Mushrooms (shiitake/oyster); OTC & EFSA Novel Food | Active uptake via ETT/OCTN1 (`SLC22A4`, `Q9H015`) into RBCs, whole blood, and brain; <4% urinary excretion in humans (PMID:27488221; PMID:34958679; PMID:34978075). |
| L-Homoarginine | 9085 | C(CCN=C(N)N)C[C@@H](C(=O)O)N | Legume/endogenous non-proteinogenic amino acid | 125 mg QD x 4 wk: `Tmax` 1 h, basal 2.87 uM, delta `Cmax` +8.74 uM (single) / +17.3 uM (4 wk), `AUC0-24h` 63.5 / 225 uM*h (PMID:27434056). `ARG1` (`P05089`) substrate (PMID:35352207). |
| S-Allylmercaptocysteine (SAMC) | 9794159 | C=CCSSC[C@@H](C(=O)O)N | Aged garlic extract (*Allium sativum*, OTC) | Rapid oral absorption and mixed-disulfide cleavage (rat plasma `t1/2` <5 min; PMID:29522082). Oral 200 mg/kg hepatoprotective in mice (PMID:11755151; PMID:24333688). |
| N-Acetyl-L-cysteine ethyl ester (NACET) | 148861 | CCOC(=O)[C@H](CS)NC(=O)C | OTC lipophilic NAC ester prodrug | High permeability (`aLogP` -0.02); low plasma reflects rapid cell trapping to NAC/Cys + H2S, boosting brain GSH (PMID:23000913) and `KEAP1` (`Q14145`)/NRF2 (PMID:41205411). |
| Propionyl-L-carnitine (PLC) | 188824 | CCC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C | Endogenous acylcarnitine; OTC vascular cofactor | Oral MMX-PLC 500-1000 mg raises human plasma PLC up to 2.6x baseline and L-carnitine 1.2-1.3x (PMID:21810044; NCT02786069; PMID:19178874). |
| L-Anserine | 112072 | CN1C=NC=C1C[C@@H](C(=O)O)NC(=O)CCN | Poultry/bonito extract; OTC imidazole dipeptide | `SLC15A1` (`P46059`) substrate; more resistant than carnosine to `CNDP1` (`Q96KN2`), though serum CN1 still limits primate tissue exposure (PMID:30226473; PMID:41901174). |
| Gamma-L-glutamyl-L-cysteine (GGC) | 123938 | C(CC(=O)N[C@@H](CS)C(=O)O)[C@@H](C(=O)O)N | OTC dipeptide (`Glyteine`); GSH precursor | Bypasses GCL to feed `GSS` (`P48637`). Oral 2 g boosts human lymphocyte GSH +53+/-47% at 90 min; `Tmax` 3 h, `Cmax` 2-3x basal, `t1/2` 2-3 h (PMID:28131081; PMID:30326393). |
| L-Alanyl-L-glutamine (Ala-Gln) | 123935 | C[C@@H](C(=O)N[C@@H](CCC(=O)N)C(=O)O)N | OTC stabilized dipeptide (`Sustamine`) | Stable `SLC15A1` substrate hydrolyzed to Ala + Gln. Oral 20 g bolus raises plasma Gln +794+/-107 uM (intermittent +398+/-61 uM); omeprazole-insensitive, `p`=0.79 (PMID:10720166). |
| L-Prolyl-L-hydroxyproline (Pro-Hyp) | 11902893 | C1C[C@H](NC1)C(=O)N2C[C@@H](C[C@H]2C(=O)O)O | Hydrolyzed collagen / gelatin OTC supplements | Peptidase-resistant iminodipeptide. Oral 9.4-23 g gelatin hydrolysate yields peptide-Hyp `Cmax` 20-60 uM at 1-2 h, half-peak at 4 h, Pro-Hyp dominant (PMID:16076145; PMID:25417748). |
| L-Valyl-L-prolyl-L-proline (VPP) | 9818200 | CC(C)[C@@H](C(=O)N1CCC[C@H]1C(=O)N2CCC[C@H]2C(=O)O)N | Fermented dairy / casein OTC lactotripeptide | Pro-Pro motif resists proteolysis; `SLC15A1` `Ki` 100 uM (`CHEMBL4605`), `SLC15A2` `Ki` 23 uM, ACE `IC50` 9.0 uM (`P12821`, `CHEMBL4074`). Low oral `Cmax` yields mixed BP RCTs (PMID:18086944). |

## 3. Physicochemical & ChEMBL Cross-Check

| Compound | ChEMBL_ID | Formula | MW | RotB (PC/ChEMBL) | aLogP | PSA | Chiral |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FMN | `CHEMBL1201794` | C17H21N4O9P | 456.30 | 7/7 | -1.61 | 208.09 | 3/3 |
| PLP | `CHEMBL82202` | C8H10NO6P | 247.14 | 4/4 | 0.52 | 116.95 | 0/0 |
| AA-2G | `CHEMBL2011961` | C12H18O11 | 338.26 | 5/5 | -4.15 | 186.37 | 7/7 |
| Calcifediol | `CHEMBL1040` | C27H44O2 | 400.60 | 6/6 | 6.73 | 40.46 | 5/5 |
| D-Pantetheine | `CHEMBL1738861` | C11H22N2O4S | 278.37 | 8/8 | -1.08 | 98.66 | 1/1 |
| L-Ergothioneine | `CHEMBL5209630` | C9H15N3O2S | 229.30 | 3/4 | -0.56 | 71.71 | 1/1 |
| L-Homoarginine | `CHEMBL589752` | C7H16N4O2 | 188.23 | 6/6 | -0.95 | 125.22 | 1/1 |
| SAMC | Not indexed | C6H11NO2S2 | 193.30 | 6/- | - | - | 1/1 |
| NACET | `CHEMBL5435500` | C7H13NO3S | 191.25 | 5/4 | -0.02 | 55.40 | 1/1 |
| PLC | `CHEMBL3392074` | C10H19NO4 | 217.26 | 6/6 | -0.85 | 66.43 | 1/1 |
| L-Anserine | `CHEMBL448301` | C10H16N4O3 | 240.26 | 6/6 | -1.12 | 110.24 | 1/1 |
| GGC | `CHEMBL460831` | C8H14N2O5S | 250.27 | 7/7 | -1.32 | 129.72 | 2/2 |
| Ala-Gln | `CHEMBL3707366` | C8H15N3O4 | 217.22 | 6/6 | -1.83 | 135.51 | 2/2 |
| Pro-Hyp | Not indexed | C10H16N2O4 | 228.24 | 2/- | - | - | 3/3 |
| VPP | `CHEMBL190414` | C15H25N3O4 | 311.38 | 4/4 | 0.04 | 103.94 | 3/3 |

## 4. Free-Concentration (`Cmax,u` vs `IC50`/`Ki`) & Translational PK

- **VPP (`CHEMBL190414`):** At 14 mg in 250 mL intestinal fluid (`PMID:18086944`), luminal `[S] = 0.014/(311.38*0.25) = 179.8 uM`, exceeding `SLC15A1` (`P46059`) `Ki = 100 uM` (`[S]/Ki ≈ 1.8`). Systemically, nutritional oral doses yield sub-nM to low-nM plasma `Cmax` (`aLogP = 0.04`, assumed `fu ≈ 0.8–1.0`), so `Cmax,u / ACE IC50 (9.0 uM, CHEMBL4074) << 0.01` — explaining null office-SBP results in `PMID:18086944` and confirming 600 uM HepG2 assays (`PMID:38011324`) exceed systemic exposure.
- **L-Homoarginine (`CHEMBL589752`):** 125 mg QD x 4 wk (`PMID:27434056`) yields total `Cmax ≈ 20.2 uM` (`2.87 + 17.3`). Assuming low binding (`aLogP = -0.95`, `fu ≈ 0.8–1.0`), `Cmax,u ≈ 16–20 uM` (clean vs ChEMBL counter-screens `IC50 > 5.0 uM` at `CHEMBL5979`/`CHEMBL5573`; active study `NCT03558776`).
- **PLP (`CHEMBL82202`):** Antagonizes hP2X3R (`P56373`) at `IC50 = 8.7 uM` (`PMID:41094718`). Gut ALP cleavage plus >95% plasma albumin binding (`fu < 0.05`) keeps nutritional `Cmax,u << 8.7 uM` (`Cmax,u/IC50 << 0.1`), separating OTC repletion from arterial P2X3R blockade.
- **Pro-Hyp (`CID:11902893`):** Oral gelatin hydrolysate (`9.4–23 g`, `PMID:16076145`) delivers `Cmax = 20–60 uM` peptide-bound Hyp at 1–2 h (Pro-Hyp major), attaining genuine tens-of-micromolar exposure unlike low-dose VPP.

## 5. Clinical & Safety Summary

- **Prodrugs vs intact carriers:** Score `FMN`, `AA-2G`, `D-pantetheine`, `SAMC`, and `NACET` by liberated active metabolites/intracellular thiol pools rather than parent `AUC`; `L-ergothioneine` persists intact via `SLC22A4` (`NCT06487546`), and `GGC` elevates lymphocyte GSH directly (`PMID:28131081`).
- **Safety boundaries:** Monitor cumulative vitamin D/hypercalciuria for `calcifediol` (`PMID:37560437`), sensory neuropathy at chronic mega-dose B6 (`PLP`), and mild GI intolerance at multi-gram peptide loads (`Ala-Gln`, `GGC`).