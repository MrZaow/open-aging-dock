<!-- task_key=otc_expansion:endogenous_human_metabolites:w8 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Wave 8 — Safe Endogenous Human Metabolites & Cofactors

**Task:** `otc_expansion:endogenous_human_metabolites:w8` | **Wave:** 8 | **Verdict:** `OTC_BATCH_READY`
**Gate Checks (PubChem PUG REST + ChEMBL InChIKey Exact Match):** 15/15 organic `{C,H,N,O,S,P}` only, MW `189.17–499.70` (`[180,560]`), `RotB` `1–8` (`<=9`), `PAINS = 0`. Zero dyes, plasticizers, or heavy metals.

## 1. Curated Metabolite Atlas (n = 15)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Nicotinic acid riboside (NaR) | 161233 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O)C(=O)[O-] | Endogenous liver metabolite; trace dairy/fermented foods; B3 precursor | Oral NaR boosts aged-mouse multi-organ NAD+ via renal NRK1 (`PMID:40315855`); human PK pending. |
| beta-Nicotinamide mononucleotide (NMN) | 14180 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)[O-])O)O)C(=O)N | Endogenous NAD+ precursor; broccoli, edamame, avocado; OTC | Safe <=900 mg/d x 60 d (n=80), boosts blood NAD+ (`PMID:36482258`); 250 mg/d elevates NAD+/NaMN (`PMID:35479740`, `PMID:35927255`). |
| Kynurenic acid (KYNA) | 3845 | C1=CC=C2C(=C1)C(=O)C=C(N2)C(=O)O | Endogenous Trp–NAD+ metabolite; propolis (9.6 nmol/g), honey (1.0–4.8), broccoli (2.2) | Absorbed GI→liver/kidney in rats (`PMID:18231708`); oral 25 mg/kg/d lowers SHR HR (`PMID:31807837`); low BBB entry. |
| (+)-D-threo-Isocitric acid | 5318532 | C([C@@H]([C@H](C(=O)O)O)C(=O)O)C(=O)O | Endogenous TCA intermediate (`CHEBI:151`); citrus, blackberries | Hydrophilic tri-acid (`XLogP -1.8`, `TPSA 132 A^2`); carrier-mediated gut uptake; human PK sparse (`PMID:8115279`). |
| Propionyl-L-carnitine (PLC) | 188824 | CCC(=O)O[C@H](CC(=O)[O-])C[N+](C)(C)C | Endogenous succinyl-CoA donor; meat/dairy; OTC (PLC/GPLC) | MMX oral 500–1,000 mg raises plasma PLC 2.6x via colon (`PMID:21810044`); restores UC beta-oxidation (`PMID:24646507`). |
| (R)-alpha-Lipoic acid (R-ALA) | 6112 | C1CSS[C@@H]1CCCCC(=O)O | Endogenous PDH/a-KGDH E2 cofactor; spinach, organ meats; OTC | `F~30%`, short `t1/2`, R-isomer superior (`PMID:31405030`, `PMID:18069903`); 600 mg rac-ALA: `Cmax 6.86 ug/mL`, `Tmax 50.8 min` (`PMID:22193379`). |
| Thiamine pyrophosphate (TPP) | 5431 | CC1=C(SC=[N+]1CC2=CN=C(N=C2N)C)CCOP(=O)(O)OP(=O)(O)[O-] | Endogenous PDH/a-KGDH B1 cofactor; whole grains, yeast; OTC | Gut phosphatases cleave TPP→thiamine (`PMID:15514058`); colon `SLC44A4` imports intact TPP (`Km 0.17 uM`, `PMID:24379411`). |
| S-Adenosyl-L-methionine (SAMe) | 34755 | C[S+](CC[C@@H](C(=O)[O-])N)C[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Endogenous methyl & polyamine dcSAM donor; enteric OTC | 1,000 mg enteric STD: `F 2.14–2.60%`, `Cmax 2.37–2.50 uM`, `Tmax 5.2–5.4 h`, `t1/2 6.1–6.3 h` (`PMID:19302903`); food cuts AUC 45% (`PMID:33317621`). |
| L-Ergothioneine (EGT) | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Dietary/retained thiol-thione; mushrooms; GRAS/EFSA OTC | `OCTN1` uptake, `<4%` urinary loss (`PMID:27488221`), sustained >48 h (`PMID:24168107`); safe 25 mg 3x/wk x 1 yr (`PMID:39544014`). |
| L-Anserine | 112072 | CN1C=NC=C1C[C@@H](C(=O)O)NC(=O)CCN | Endogenous methylated His dipeptide; poultry/bonito; OTC | More CN1-resistant than carnosine (`PMID:24566305`); 500 mg/d x 12 wk improved MCI MMSE (`PMID:33472172`). |
| Tauroursodeoxycholic acid (TUDCA) | 9848818 | C[C@H](CCC(=O)NCCS(=O)(=O)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2[C@H](C[C@H]4[C@@]3(CC[C@H](C4)O)C)O)C | Endogenous bile acid chaperone; OTC (`CHEMBL272427`, Phase 4) | Ileal ASBT uptake (`Ki 28 uM`) + enterohepatic recycling; 1.75–2 g/d x 6 wk lowered UC ER stress (`PMID:40236400`). |
| Choline alfoscerate (alpha-GPC) | 657272 | C[N+](C)(C)CCOP(=O)([O-])OC[C@@H](CO)O | Endogenous phospholipid/ACh intermediate; lecithin, milk; OTC | 1,200 mg fasted BE: baseline-adj. plasma choline `Cmax 0.365–0.380 ug/mL`, `Tmax 3.51–3.85 h`, `AUC 3.31–3.43 ug·h/mL` (`PMID:31040642`). |
| Uridine 5'-monophosphate (UMP) | 6030 | C1=CN(C(=O)NC1=O)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)O)O)O | Endogenous pyrimidine nucleotide; breast milk, yeast; OTC | Absorbed as uridine; 1 mmol/kg raised gerbil plasma uridine `6.6→32.7 uM` at 30 min (`PMID:16126180`, `PMID:17184749`). |
| D-Glucaro-1,4-lactone (1,4-GL) | 122306 | [C@H]1([C@H](C(=O)O[C@@H]1[C@@H](C(=O)O)O)O)O | Endogenous glucuronate metabolite; citrus/apples/crucifers; Ca-D-glucarate OTC | Oral dosing yields biliary/urinary excretion, suppresses beta-glucuronidase (`PMID:2925160`, `PMID:12197785`, `PMID:41485289`). |
| N-Acetylneuraminic acid (Neu5Ac) | 439197 | CC(=O)N[C@@H]1[C@H](CC(O[C@H]1[C@@H]([C@@H](CO)O)O)(C(=O)O)O)O | Endogenous sialic acid; human milk, bird's nest, GMP; GRAS/EFSA | Hydrophilic (`XLogP -3.5`, `TPSA 177 A^2`); 90-d rat NOEL `2,500 mg/kg/d` (`PMID:29574194`); gut-aging barrier rescue (`PMID:41880677`). |

## 2. ChEMBL Verification, Physicochemistry & Targets

| Compound | ChEMBL_ID | Formula | MW | RotB | TPSA | XLogP | PAINS | Verified Potency (`ChEMBL`/`PMID`) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| NaR | *not indexed* | `C11H13NO6` | 255.22 | 2 | 114 | -0.5 | 0 | Renal NRK1 substrate (`PMID:40315855`) |
| NMN | `CHEMBL610238` | `C11H15N2O8P` | 334.22 | 5 | 166 | -3.5 | 0 | NAD+ precursor; GDH `Ki >10 mM` |
| KYNA | `CHEMBL299155` | `C10H7NO3` | 189.17 | 1 | 66.4 | 1.3 | 0 | GPR35 agonist (`PMID:16754668`); NMDA1 `Ki 5.4 uM` (rat) |
| Isocitrate | `CHEMBL390356` | `C6H8O7` | 192.12 | 5 | 132 | -1.8 | 0 | IDH substrate; viral P4H `IC50 284 uM` |
| PLC | `CHEMBL3392074` | `C10H19NO4` | 217.26 | 6 | 66.4 | 0.9 | 0 | Succinyl-CoA anaplerosis (`PMID:24646507`) |
| R-ALA | `CHEMBL134342` | `C8H14O2S2` | 206.30 | 5 | 87.9 | 1.7 | 0 | Human TDP-43 `IC50 20.0 uM` |
| TPP | `CHEMBL1236235` | `C12H18N4O7P2S` | 424.31 | 8 | 200 | -1.2 | 0 | `SLC44A4` `Km 0.17 uM` (`PMID:24379411`) |
| SAMe | `CHEMBL1088977` | `C15H22N6O5S` | 398.40 | 6 | 186 | -2.8 | 0 | Human PNMT `Kd 4.8 uM`; PCMT1 `Ki 48 uM` |
| EGT | `CHEMBL5209630` | `C9H15N3O2S` | 229.30 | 3 | 96.3 | 0.3 | 0 | `SLC22A4` `EC50 40 uM`; MPST activator (`PMID:39965563`) |
| L-Anserine | `CHEMBL448301` | `C10H16N4O3` | 240.26 | 6 | 110 | -4.0 | 0 | p300-HAT `IC50 1,870 uM` (`PMID:38397020`) |
| TUDCA | `CHEMBL272427` | `C26H45NO6S` | 499.70 | 7 | 132 | 3.6 | 0 | PLA2 `Kd 10 uM`, ASBT `Ki 28 uM`, TGR5 `EC50 30 uM` |
| alpha-GPC | `CHEMBL1567463` | `C8H20NO6P` | 257.22 | 8 | 99.1 | -2.3 | 0 | Choline prodrug (`PMID:43052393`) |
| UMP | `CHEMBL214393` | `C9H13N2O9P` | 324.18 | 4 | 166 | -3.6 | 0 | AGO2 `Kd 15 uM`; UMPS `Ki 220 uM` |
| DGL | `CHEMBL1808316` | `C6H8O7` | 192.12 | 2 | 124 | -1.8 | 0 | Human beta-glucuronidase `IC50 45.8–48.4 uM` |
| Neu5Ac | `CHEMBL4280954` | `C11H19NO9` | 309.27 | 5 | 177 | -3.5 | 0 | Human NEU1–4 `IC50 >500 uM` |

*Non-PAINS HTS flags:* Dundee/BMS/MLSMR flag endogenous phosphates (NMN/TPP/UMP/alpha-GPC), sulfonium (SAMe), sulfonate (TUDCA), thiocarbonyl (EGT), tri-acid (isocitrate), and lactone ester (DGL); **zero PAINS alerts**.

## 3. Free-Concentration Math (`Cmax,u` vs Potency)

Despite high polarity (`TPSA >120 A^2`, `XLogP <0`), oral activity operates via **active transport** (OCTN1, ASBT, `SLC44A4`, ENT/CNT) or **prodrug cleavage** (UMP→uridine, alpha-GPC→choline, TPP→thiamine):
- **SAMe (1,000 mg enteric, `PMID:19302903`):** `Cmax 2.37–2.50 uM` (`F 2.14–2.60%`). Assuming polar upper bound `f_u ≈ 1.0`, `Cmax,u/Kd(PNMT 4.8 uM) = 0.49–0.52x`; `Cmax,u/Ki(PCMT1 48 uM) = 0.049–0.052x`. Effect relies on intracellular trapping, not plasma saturation; excess hepatic SAMe degrades to adenine (`PMID:35383287`), and food lowers AUC to 55% (`PMID:33317621`).
- **R-ALA (600 mg rac-ALA, `PMID:22193379`):** `Cmax 6.86 ug/mL = 33.3 uM` (`MW 206.30`). Upper-bound `f_u = 1.0` yields `Cmax,u/IC50(TDP-43 20.0 uM) = 1.67x`; with illustrative protein binding (`f_u = 0.10`), `Cmax,u ≈ 3.3 uM` (`0.17x`), matching transient redox signaling.
- **alpha-GPC (1,200 mg, `PMID:31040642`):** Baseline-adjusted plasma **choline** `Cmax = 0.365–0.380 ug/mL = 3.50–3.65 uM` (`MW 104.17`), confirming cleavage over intact alpha-GPC exposure.
- **L-Anserine (`p300-HAT IC50 1,870 uM`, `PMID:38397020`):** Systemic mM p300 inhibition is unlikely at 500 mg/d (`PMID:33472172`), favoring HClO/MPO scavenging or local accumulation.
- **Local/Transporter Concentrating:** `EGT` concentrates via `OCTN1` (`EC50 40 uM`) to activate mitochondrial `MPST` (`PMID:39965563`); `TUDCA` (`ASBT Ki 28 uM`, `TGR5 EC50 30 uM`) and `DGL` (`beta-glucuronidase IC50 45.8–48.4 uM`) reach mM luminal/biliary exposure; `TPP` saturates colonic `SLC44A4` (`Km 0.17 uM`).

## 4. Red-Team Exclusions

- **Filter Fails:** `Spermine` (`CID 1103`, `RotB 11`), `Argininosuccinic acid` (`CID 16950`, `RotB 10`), `Citicoline` (`CID 13804`, `RotB 10`), `Biocytin` (`CID 83814`, `RotB 11`) exceed `max_rotb = 9`; `spermidine` (`CID 1102`, `145.25 Da`), `(-)-carnitine` (`CID 10917`, `161.20 Da`), and `NAD+` (`CID 5893`, `664.4 Da`) fall outside `MW 180–560`.
- **Safety Exclusions:** `N1-acetylspermidine` (`CID 496`, `MW 187.28`, `RotB 8`) — hepatoma efflux promotes macrophage tumor immunosuppression (`PMID:40460833`). `5'-Methylthioadenosine` (`CID 439176`, `MW 297.34`, `RotB 3`) — extracellular MTA impairs T-cell immunity in `MTAP`-deficient cancers via PRMT5/adenosine (`PMID:37774699`).
- **Contaminants:** Zero industrial dyes, plasticizers, or heavy-metal complexes.