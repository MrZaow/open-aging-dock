<!-- task_key=otc_expansion:flavonoids_polyphenols:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 OTC Expansion — Wave 7: `flavonoids_polyphenols`

## 1. Selection Rationale & PAINS-Free Filter
This **15-molecule** Wave-7 panel expands `otc_atlas` across all requested subclasses—polymethoxy-/methoxyflavones, O-methylated flavonols, isoflavones (incl. C-/O-glucosides & chiral `(S)-equol`), flavan-3-ol `(+)-afzelechin`, and non-catechol anthocyanidins (`pelargonidin`, `malvidin`)—excluding Wave 1–6 staples (quercetin, kaempferol, apigenin, luteolin, EGCG, catechin, epicatechin, genistein, daidzein, fisetin, naringenin, hesperetin). Classical *o*-dihydroxy (**catechol**) and pyrogallol polyphenols fail RDKit `catechol_A` PAINS filters; every compound below avoids catechol/pyrogallol motifs and carries **0 PAINS alerts** in ChEMBL `compound_structural_alert` (**12/15 have 0 alerts total**). Zero industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, toxins, salts, or heavy metals are present. Elements: `{C,H,O}` only; MW **242.27–430.40 Da** (180–560); RotB **1–7** (≤9).

## 2. Curated Wave-7 Compound Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Nobiletin | 72344 | COC1=C(C=C(C=C1)C2=CC(=O)C3=C(O2)C(=C(C(=C3OC)OC)OC)OC)OC | *Citrus* peel (PMF extract) | High PAMPA perm.; rat 50 mg/kg PO: plasma Cmax 1.78 µg/mL (4.42 µM), brain 4.20 µg/mL (10.44 µM), Tmax 1 h, t1/2 1.80/11.42 h (PMID:21888953); ~10× tangeretin AUC (PMID:21133365). |
| Sudachitin | 12443122 | COC1=C(C=CC(=C1)C2=CC(=O)C3=C(C(=C(C(=C3O2)OC)O)OC)O)O | *Citrus sudachi* peel | 12-wk human RCT (4.9 mg/d, n=41) lowered visceral:subcutaneous fat ratio (PMID:34401059); mouse 5 mg/kg PO drove mitochondrial biogenesis (PMID:25114710); human Cmax/F% pending. |
| Wogonin | 5281703 | COC1=C(C=C(C2=C1OC(=CC2=O)C3=CC=CC=C3)O)O | *Scutellaria baicalensis* root tea/OTC | Rat 100 mg/kg i.g.: Cmax 300 ng/mL (1.06 µM), Tmax 28 min, F=1.10%, i.v. t1/2 ~14 min, PPB >90% (fu <0.10) (PMID:24786691). |
| Isorhamnetin | 5281654 | COC1=C(C=CC(=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O | Sea buckthorn, onion, almond; 3'-OMe quercetin | Human 612 mg Hypericum PO: dual peaks 7.6 ng/mL (24.0 nM, 1.53 h) & 9.0 ng/mL (28.5 nM, 6.42 h), AUC0-inf 98.0 ng·h/mL, t1/2 4.45 h (PMID:15727160). |
| Tamarixetin | 5281699 | COC1=C(C=C(C=C1)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O)O | Onion, red wine; 4'-OMe quercetin | Rat PO F=20.3±12.4% (PMID:31885660); ethanol shifts intestinal quercetin to O-methylated metabolites (PMID:16444288). |
| Syringetin | 5281953 | COC1=CC(=CC(=C1O)OC)C2=C(C(=O)C3=C(C=C(C=C3O2)O)O)O | Red grapes, wine (3-O-glucoside, PMID:17263504) | 3',5'-diOMe myricetin (no pyrogallol); pure-compound human Cmax/F% lacking; extensive phase-II conjugation expected (PMID:36501187). |
| Rhamnocitrin | 5320946 | COC1=CC(=C2C(=C1)OC(=C(C2=O)O)C3=CC=C(C=C3)O)O | *Astragalus complanatus*, *Rhamnus*/berries | Rat PK validated (PMID:27325683); 5 mg/kg PO active in PCOS fibrosis rats (PMID:35663203); pure human F% pending. |
| Biochanin A | 5280373 | COC1=CC=C(C=C1)C2=COC3=CC(=CC(=C3C2=O)O)O | Red clover, chickpea, peanut (OTC) | Rat PO (5–50 mg/kg): F<4%, enterohepatic recycling, rat plasma fu=1.5% (0.015) (PMID:17025260); quercetin+EGCG raise AUC (PMID:17970592). |
| (S)-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy / daidzein metabolite (SE5-OH) | Human 10–30 mg SE5-OH PO: dose-proportional, t1/2=8 h, %f(e,u)=82% independent of producer status (PMID:19776178; PMID:19710188). |
| Calycosin | 5280448 | COC1=C(C=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O)O | *Astragalus membranaceus* root/tea, red clover | Low aglycone solubility/PK; nanoliposomes boost rat AUC0-t 2.26× to 927.39±124.91 µg·h/L (PMID:34120609; review PMID:33346681). |
| Puerarin | 5281807 | C1=CC(=CC=C1C2=COC3=C(C2=O)C=CC(=C3[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)CO)O)O)O)O)O | Kudzu root (*Pueraria lobata*) food/OTC | Rat 5–10 mg/kg PO: Cmax 140–230 µg/L (0.34–0.55 µM), Tmax ≤1 h, F≈7% (PMID:29801513); 525.8 nm nanocrystals lift F to 21.44% (PMID:24120729). |
| Ononin | 442813 | COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O[C@H]4[C@@H]([C@H]([C@@H]([C@H](O4)CO)O)O)O | Red clover, chickpea, *Astragalus* | Rat PO: intact F=7.3%, effective F=21.7% incl. formononetin (21.8%); MRP2 substrate, not P-gp (PMID:29504397). |
| (+)-Afzelechin | 442154 | C1[C@@H]([C@H](OC2=CC(=CC(=C21)O)O)C3=CC=C(C=C3)O)O | Legumes, rhubarb (LAR monomer, PMID:12788945) | Non-catechol 4'-OH flavan-3-ol; active in mouse PM2.5 injury (PMID:38148560); epimer i.v./i.p. Cmax 10.6/6.0 µg/mL, t1/2 7.0/12.6 min (PMID:25108364). |
| Pelargonidin | 440832 | C1=CC(=CC=C1C2=[O+]C3=CC(=CC(=C3C=C2O)O)O)O | Strawberries, radishes (anthocyanidin) | Human 200 g strawberries (222 µmol Pg3G): Pg-glucuronide Cmax 274±24 nmol/L (74.3 ng/mL eq.), Tmax 1.1 h (2.4 h w/ cream, PMID:18211024); rat Pg3G F=0.28–0.31% (PMID:34139848; PMID:23256460). |
| Malvidin | 159287 | COC1=CC(=CC(=C1O)OC)C2=[O+]C3=CC(=CC(=C3C=C2O)O)O | Red grapes, wine, blueberries (anthocyanidin) | Human 500 mL wine/grape juice (68/117 mg M3G): AUC 288±127 / 662±210 nmol·h/L, dose-linear, very low F (PMID:11697443); BCRP substrate/inhibitor (PMID:19922539). |

## 3. Physicochemical, Alert & ChEMBL Potency Matrix

| Name | CAS | ChEMBL | Formula | MW | RotB | TPSA | XLogP | Q | Alerts (PAINS=0) | Top Human Target (`CHEMBL`/PMID) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| Nobiletin | 478-01-3 | CHEMBL76447 | C21H22O8 | 402.40 | 7 | 81.7 | 3.0 | 0 | 0 | ABCG2 IC50 4,400 nM (CHEMBL5393) |
| Sudachitin | 4281-28-1 | CHEMBL479233 | C18H16O8 | 360.30 | 4 | 115 | 2.6 | 0 | 0 | Mitochondrial (PMID:25114710) |
| Wogonin | 632-85-9 | CHEMBL16171 | C16H12O5 | 284.26 | 2 | 76.0 | 3.0 | 0 | 0 | CDK9/cycT1 IC50 190 nM (CHEMBL2111389) |
| Isorhamnetin | 480-19-3 | CHEMBL379064 | C16H12O7 | 316.26 | 2 | 116 | 1.9 | 0 | 0 | CA7 Ki 4.4 nM (CHEMBL2326); CYP1B1 17 nM |
| Tamarixetin | 603-61-2 | CHEMBL226034 | C16H12O7 | 316.26 | 2 | 116 | 1.9 | 0 | 0 | CYP1B1 IC50 20 nM (CHEMBL4878); 1A1 120 nM |
| Syringetin | 4423-37-4 | CHEMBL489142 | C17H14O8 | 346.30 | 3 | 126 | 1.8 | 0 | 0 | Monocyte IC50 2,100 nM (CHEMBL614076) |
| Rhamnocitrin | 569-92-6 | CHEMBL442289 | C16H12O6 | 300.26 | 2 | 96.2 | 2.2 | 0 | 0 | MAO-A IC50 51 nM (CHEMBL1951) |
| Biochanin A | 491-80-5 | CHEMBL131921 | C16H12O5 | 284.26 | 2 | 76.0 | 3.0 | 0 | 0 | CYP19A1 IC50 10.2 nM (CHEMBL1978); CA12 52.5 nM |
| (S)-Equol | 531-95-3 | CHEMBL198877 | C15H14O3 | 242.27 | 1 | 49.7 | 3.0 | 0 | 0 | ERβ Ki 16 nM, β/α 13× (PMID:15018930) |
| Calycosin | 20575-57-9 | CHEMBL241608 | C16H12O5 | 284.26 | 2 | 76.0 | 2.4 | 0 | 0 | PI3K/Akt/GPR30 (PMID:33346681) |
| Puerarin | 3681-99-0 | CHEMBL486386 | C21H20O9 | 416.40 | 3 | 157 | 0.0 | 0 | 0 | CA7 Ki 452.6 nM (CHEMBL2326); CA12 515 nM |
| Ononin | 486-62-4 | CHEMBL465980 | C22H22O9 | 430.40 | 5 | 135 | 1.0 | 0 | 1 (`acetal`) | Formononetin prodrug (PMID:29504397) |
| (+)-Afzelechin | 2545-00-8 | CHEMBL3437595 | C15H14O5 | 274.27 | 1 | 90.2 | 0.7 | 0 | 0 | TLR4/NF-κB (PMID:38148560) |
| Pelargonidin | 7690-51-9 | CHEMBL1197905 | C15H11O5+ | 271.24 | 1 | 81.9 | N/A | +1 | 2 (`oxonium`) | AhR / BCRP (PMID:19922539) |
| Malvidin | 10463-84-0 | CHEMBL255753 | C17H15O7+ | 331.30 | 3 | 100 | N/A | +1 | 2 (`oxonium`) | BCRP sub./inh. (PMID:19922539) |

*Alert note:* `acetal` = β-D-glucoside bond (ononin); `charged O`/`oxonium` = native berry/wine flavylium cation (1 covalent unit, no counterion).

## 4. Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`) & Safety
- **Nobiletin:** Rat Cmax 4,424 nM (total/ABCG2 IC50 = **1.01×**). With illustrative PMF `fu=0.01–0.10`, systemic `Cmax,u=44–442 nM` (**0.01–0.10×** `4,400 nM`); gut-lumen BCRP inhibition is plausible, systemic is sub-IC50 (PMID:21888953).
- **Wogonin:** Rat Cmax 1,055 nM & **measured PPB >90%** (`fu<0.10`, PMID:24786691) → **`Cmax,u<106 nM`** vs CDK9 `IC50=190 nM` (`<0.56×`, PMID:21776020).
- **Isorhamnetin:** Human Cmax 28.5 nM (PMID:15727160); total/CA7 `Ki 4.4 nM` = **6.47×**, total/CYP1B1 `17 nM` = **1.67×**; illustrative `fu=0.05` → `Cmax,u≈1.42 nM` (**0.32×** CA7, **0.08×** CYP1B1).
- **Biochanin A:** **Measured rat `fu=0.015`** (PMID:17025260). Reaching `Cmax,u=CYP19A1 IC50 (10.2 nM)` requires total Cmax **680 nM (193.3 ng/mL)** (**3,500 nM / 994.9 ng/mL** for CA12 `Ki=52.5 nM`); `F<4%` mandates efflux/UGT co-inhibition (PMID:17970592).
- **Puerarin:** Rat Cmax 336–552 nM (`F≈7%`, PMID:29801513); total/CA7 `452.6 nM` = **0.74–1.22×** (CA12 `515 nM`: **0.65–1.07×**); nanocrystals raise `F` to 21.44% (PMID:24120729).
- **(S)-Equol vs Anthocyanidins:** `(S)-Equol` shows 82% human recovery, t1/2=8 h, selective ERβ `Ki=16 nM` (13× vs ERα, PMID:15018930; functional ChEMBL `IC50=5,571 nM`). Pelargonidin (`F=0.28%`) & malvidin act mainly via gut/BCRP & phenolic-acid catabolites.
- **DDI & Safety:** Screen CYP1A1/1B1 (isorhamnetin 17–56 nM, tamarixetin 20–120 nM), CYP19A1 (biochanin A 10.2 nM), MAO-A (rhamnocitrin 51 nM), and BCRP/MRP2 substrates.
- **Verification Note:** `pubchem.ncbi.nlm.nih.gov/rest/pug` returned HTTP 429 on this shared IP; all PubChem CIDs, MW, RotB, formulas, CAS, TPSA, XLogP, and isomeric SMILES were live-verified via NCBI `eutils.ncbi.nlm.nih.gov` `pccompound` and exact-InChIKey matched (15/15) against ChEMBL REST API.