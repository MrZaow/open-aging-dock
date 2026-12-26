<!-- task_key=otc_expansion:traditional_longevity_botanicals:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# Tier 11 OTC Expansion — `traditional_longevity_botanicals` (Wave 7)

## 1. Sourcing & Gate Verification
Fifteen **edible, non-redundant Wave 7** botanicals span **boswellic acids/frankincense**, **gingerols/Zingiberaceae**, and **curcuminoids/turmeric**, plus **black pepper, licorice, sesame, rosemary/sage, and citrus peel (*Chenpi*)**. Industrial dyes (C.I./FD&C/D&C), plasticizers, toxins, and heavy metals are excluded (C, H, N, O only).

All 15 passed **PubChem PUG REST** (`MW` 194.23–512.70 Da; `RotB` 0–8 ≤ 9; isomeric `SMILES`) and **ChEMBL `compound_structural_alert`** screening (`PAINS = 0`; local RDKit unavailable, ChEMBL `PAINS` validated vs thymoquinone [`CHEMBL1672002`, `quinone_A(370)`] and rhodanine [`CHEMBL224633`, `rhod_sat_A(33)`]). Six entries (`Galangin`, `Kaempferide`, `Glabridin`, `Sesamin`, `Cirsimaritin`, `Nobiletin`) carry **0/0 alerts** across all ChEMBL sets. Wave-7 design resolves earlier-wave liabilities: `4-gingerol` (`RotB 8`) replaces `6-gingerol` (`RotB 10`, fails gate); `cyclocurcumin` avoids curcumin's (`CHEMBL140`) bis-enone/beta-diketone alerts; `cirsimaritin` eliminates rosemary catechols; `tetrahydropiperine` removes piperine's dienamide.

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| 3-O-Acetyl-11-keto-beta-boswellic acid | 11168203 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)OC(=O)C)C)C)[C@@H]2[C@H]1C)C)C | *Boswellia serrata* resin | Poor native F (XLogP 7.2); SLBSP 333 mg: Cmax 8.04 ng/mL (15.7 nM), Tmax 1.5 h, t1/2 6.8 h, AUC 136.7 ng*h/mL (PMID:34412175); micellar rel. F up to 4,291% (PMID:39033725). |
| 11-Keto-beta-boswellic acid | 9847548 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C | *Boswellia serrata* resin | Poor native F; SLBSP 333 mg: Cmax 23.83 ng/mL (50.6 nM), Tmax 2.3 h, t1/2 2.45 h, AUC 165.7 ng*h/mL (PMID:34412175) vs 2004 HPLC 2.72 uM (PMID:15070181); phase-1 cleared (PMID:27305832). |
| beta-Boswellic acid | 168928 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C | *Boswellia serrata* resin | Dissolution-limited (XLogP 8.3); phospholipid/Pluronic F127 boosts solubility 54x (PMID:23013292); micellar dosing elevates Cmax & AUC0-48 (PMID:39033725). |
| Incensole acetate | 53386731 | C/C/1=C\CC/C(=C/C[C@@]2(CC[C@@](O2)([C@H](CC1)OC(=O)C)C)C(C)C)/C | *Boswellia carterii/sacra* | Neutral ester (XLogP 4.7, TPSA 35.5); human oral PK absent; possible hydrolysis to incensole (TRPV3/STAT3 active, PMID:27352042); lipid co-dosing favored. |
| 4-Gingerol | 46901319 | CCC[C@@H](CC(=O)CCC1=CC(=C(C=C1)O)OC)O | *Zingiber officinale* rhizome | Shorter-chain [6]-gingerol homolog (RotB 8 vs 10, XLogP 1.4); major ginger juice phenolic (PMID:35204272); rapid absorption and phase-II conjugation expected. |
| Zingerone | 31211 | CC(=O)CCC1=CC(=C(C=C1)O)OC | *Zingiber officinale* (cooked) | High solubility (XLogP 0.8), no Michael acceptor; rat PO 30 mg/kg vs IV 3 mg/kg yields F < 2% via phase-II clearance (PMID:38904001). |
| Cyclocurcumin | 69879809 | COC1=C(C=CC(=C1)/C=C/C2=CC(=O)CC(O2)C3=CC(=C(C=C3)O)OC)O | *Curcuma longa* rhizome | Cyclic curcuminoid (RotB 5, TPSA 85.2); low solubility and oral F limit clinical use (PMID:38611731); undergoes trans-cis isomerization. |
| Curcumenol | 167812 | C[C@H]1CC[C@@H]2[C@]13CC(=C(C)C)[C@](O3)(C=C2C)O | *Curcuma longa/wenyujin* | Rigid sesquiterpene (RotB 0, TPSA 29.5, XLogP 2.2); passive permeability favorable; clinical PK unstudied, lipid carriers explored (PMID:38338400). |
| Galangin | 5281616 | C1=CC=C(C=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O | *Alpinia officinarum* | Rapid UGT conjugation to 3-O- and 7-O-glucuronides in rat plasma after 0.3 g/kg oral galangal extract (PMID:33777530); low free aglycone F. |
| Kaempferide | 5281666 | COC1=CC=C(C=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O | *Alpinia officinarum* | 4'-O-methylation slows conjugation and improves transport vs kaempferol (PMID:23311465, PMID:29174382); low aqueous solubility (XLogP 2.2). |
| Tetrahydropiperine | 581676 | C1CCN(CC1)C(=O)CCCCC2=CC3=C(C=C2)OCO3 | *Piper nigrum/longum* | Reduced piperamide (RotB 5, XLogP 3.2); OTC permeation/bioavailability enhancer (Cosmoperine); milder TRPV1 EC50 6.31 uM (PMID:20381363). |
| Glabridin | 124052 | CC1(C=CC2=C(O1)C=CC3=C2OC[C@H](C3)C4=C(C=C(C=C4)O)O)C | *Glycyrrhiza glabra* root | Lipophilic isoflavan (XLogP 3.9); low solubility/stability limit F (PMID:36647530, PMID:38852992); LC-MS/MS LLOQ 0.1 ng/mL (0.31 nM, PMID:16183339). |
| Sesamin | 72307 | C1[C@H]2[C@H](CO[C@@H]2C3=CC4=C(C=C3)OCO4)[C@H](O1)C5=CC6=C(C=C5)OCO6 | *Sesamum indicum* seed | Sulfates reach 5-10x parent Cmax in rats (PMID:30770184); blocks tocopherol catabolism at 2 uM (PMID:16008112); no diclofenac DDI (PMID:29503429). |
| Cirsimaritin | 188323 | COC1=C(C(=C2C(=C1)OC(=CC2=O)C3=CC=C(C=C3)O)O)OC | *Salvia rosmarinus/officinalis* | Di-O-methylated flavone (TPSA 85.2, RotB 3); avoids catechol alerts and slows conjugation; sparse quantitative PK (PMID:36139916). |
| Nobiletin | 72344 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC | *Citrus reticulata* peel | Pentamethoxyflavone (0 free OH, XLogP 3.0); resists direct O-glucuronidation; orally active in aged mice (PMID:31462679). |

## 2. Physchem, ChEMBL Alerts & Human Target Potency
| Name | ChEMBL | MW | RotB | XLogP | TPSA | Alerts | Key Target Potency (Verified) |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| AKBA | CHEMBL237111 | 512.70 | 3 | 7.2 | 80.7 | 0/2 | 5-LOX IC50 2.7 uM (PMID:10978197); mPGES-1 3.0 uM (PMID:24844534) |
| KBA | CHEMBL437964 | 470.70 | 1 | 7.2 | 74.6 | 0/1 | 5-LOX IC50 3.0 uM (PMID:10978197); mPGES-1 3.0 uM (PMID:24844534) |
| beta-BA | CHEMBL267225 | 456.70 | 1 | 8.3 | 57.5 | 0/1 | mPGES-1 IC50 5.0 uM (PMID:23013292); PREP 9.75 uM (PMID:15730241) |
| Incensole ac. | CHEMBL3979367 | 348.50 | 3 | 4.7 | 35.5 | 0/2 | Brain TRPV3 agonist (PMID:18492727, PMID:27352042) |
| 4-Gingerol | CHEMBL3883439 | 266.33 | 8 | 1.4 | 66.8 | 0/2 | Ginger vanilloid; hepatoprotective (PMID:35204272) |
| Zingerone | CHEMBL25894 | 194.23 | 4 | 0.8 | 46.5 | 0/1 | Ginger vanilloid; rat F < 2% (PMID:38904001) |
| Cyclocurcumin | CHEMBL4098368 | 368.40 | 5 | 3.0 | 85.2 | 0/1 | CYP19A1 IC50 4.43 uM (PMID:39746524) |
| Curcumenol | CHEMBL2007486 | 234.33 | 0 | 2.2 | 29.5 | 0/1 | KDM6B/succinate OA axis (PMID:39126921) |
| Galangin | CHEMBL309490 | 270.24 | 1 | 2.3 | 87.0 | 0/0 | CYP1B1 IC50 3.0 nM (PMID:28458135); AChE 12 nM |
| Kaempferide | CHEMBL40919 | 300.26 | 2 | 2.2 | 96.2 | 0/0 | CYP1B1 IC50 6.0 nM (PMID:17544277); CYP1A1 88 nM (PMID:20696580) |
| THP | CHEMBL332479 | 289.40 | 5 | 3.2 | 38.8 | 0/1 | TRPV1 EC50 6.31 uM (PMID:20381363) |
| Glabridin | CHEMBL480477 | 324.40 | 1 | 3.9 | 58.9 | 0/0 | Tyrosinase IC50 90 nM (PMID:28140583); CYP3A4 Ki 7.0 uM (PMID:16248836) |
| Sesamin | CHEMBL252915 | 354.40 | 2 | 2.7 | 55.4 | 0/0 | TRPM8 IC50 9.78 uM (PMID:39571458); CYP4F2 ~2 uM (PMID:16008112) |
| Cirsimaritin | CHEMBL348436 | 314.29 | 3 | 2.0 | 85.2 | 0/0 | A3 receptor Ki 1.72 uM (PMID:8576921) |
| Nobiletin | CHEMBL76447 | 402.40 | 7 | 3.0 | 81.7 | 0/0 | ABCG2 IC50 4.4 uM (PMID:21354800); ROR/MRC (PMID:31462679) |

*Alerts = ChEMBL PAINS / Total alerts (`beta-BA` = beta-Boswellic acid, `THP` = Tetrahydropiperine). Formulas all C,H,O except `THP` (C17H23NO3).*

## 3. Free-Concentration (`Cmax,u`) vs `IC50`/`Ki` Math
- **AKBA (SLBSP 333 mg PO; PMID:34412175)**: `Cmax = 8.04 ng/mL / 512.70 = 15.68 nM`. Against 5-LOX (`2,700 nM`, PMID:10978197), total `Cmax/IC50 = 0.0058` (**172x below**). At illustrative `fu = 0.01` (`XLogP 7.2` acid), `Cmax,u = 0.16 nM` (**17,218x below**; `3,444x` at `fu = 0.05`). Even a 42.9x micellar gain (PMID:39033725, `rel. F 4,291%`) gives projected `Cmax,total ~ 673 nM` (`Cmax,u ~ 6.7 nM` at `fu = 0.01`), still ~400x below 5-LOX `IC50`—pointing to GI/tissue loading, multi-acid synergy, and non-5-LOX targets.
- **KBA (SLBSP 333 mg PO; PMID:34412175)**: `Cmax = 23.83 ng/mL / 470.70 = 50.63 nM` (**59x below** 5-LOX/mPGES-1 `3,000 nM`; `Cmax,u = 0.51 nM` at `fu = 0.01`, **5,926x below**). An older HPLC study (PMID:15070181) reported `2.72 uM` (`1,280 ng/mL`, **53.7x higher** than validated LC-MS/MS), highlighting critical assay/matrix sensitivity.
- **Glabridin**: Inside its validated human LC-MS/MS window (`0.1–50 ng/mL`, LLOQ `0.31 nM`, PMID:16183339), `10 ng/mL` = `30.83 nM`. At illustrative `fu = 0.05`, `Cmax,u = 1.54 nM` (**58x below** tyrosinase `90 nM`; **4,542x below** CYP3A4 `Ki 7,000 nM`, PMID:16248836), indicating low systemic CYP3A4 DDI risk vs gut lumen.
- **Exceptions**: `Galangin`/`Kaempferide` hit human CYP1B1 at **3.0/6.0 nM**—plausibly engaged even after UGT conjugation (PMID:33777530)—whereas `zingerone` (`F < 2%`, PMID:38904001) and `sesamin` (sulfates `5–10x` parent, PMID:30770184) act primarily via metabolites/GI routes.

## 4. Safety, DDI & Clinical Context
- **Trials (`ClinicalTrials.gov`)**: Boswellia/AKBA/KBA (`NCT04487964`, `NCT07349264`, `NCT03924596`), ginger (`NCT07212907`), sesamin (`NCT05678439`, `NCT01982734`), citrus flavonoids (`NCT06680635`).
- **Safety/DDI**: Monitor **CYP1B1/1A1** (`galangin`, `kaempferide`), **CYP3A4/P-gp** (`glabridin`, PMID:36647530), **ABCG2** (`nobiletin`, PMID:21354800), and **CYP19A1** (`cyclocurcumin`, `IC50 4.43 uM`, PMID:39746524). Purified `glabridin` avoids glycyrrhizin-linked 11beta-HSD2 pseudoaldosteronism. Lipid/micellar delivery (PMID:23013292, PMID:39033725) is optimal for `XLogP >= 3` actives.