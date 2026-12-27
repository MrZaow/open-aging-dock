<!-- task_key=otc_expansion:fatty_acid_amides_lipids:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 OTC Expansion — `fatty_acid_amides_lipids` (Wave 7)

## 1. Executive Summary & Constraint Audit

All **15 curated molecules** are edible dietary bioactives, OTC botanicals, or safe endogenous mammalian metabolites matching *"Endocannabinoid-like dietary lipid amides & specialized pro-resolving mediators"*. Every entry was live-verified via PubChem PUG REST (exact `CID`, formula, `MW`, `RotB`, isomeric `SMILES`) and passed: organic elements `{C,H,N,O}` only, `MW` `180–560`, `RotB <= 9`, no industrial dyes/plasticizers/heavy metals, and `PAINS = 0`.

**Structural finding (`RotB <= 9` gate):** Canonical long-chain linear endocannabinoids, NAEs, and SPMs fail `RotB <= 9` (12–17 rotatable bonds; Section 4). Rigidifying via **conjugated polyenes/diynes, pyrrolidine/bicyclic rings, aromatic headgroups, or C8 acyl truncation** yields **nanomolar CB2/TRPV1/PPARγ-active dietary chemotypes** across six classes.

## 2. Curated Wave 7 Screening Batch (n = 15)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dodeca-2E,4E,8Z,10Z-tetraenoic acid isobutylamide | 11413953 | C/C=C\C=C/CC/C=C/C=C/C(=O)NCC(C)C | *Echinacea purpurea* / *E. angustifolia* root OTC | Sum 10E/Z Cmax 10.88 ng/mL (Tmax 30 min, 2.5 mL EtOH ext.; PMID:15901750); 0.9 mg lozenge 8.88 ng/mL (Tmax 19 min, abs t1/2 6 min; PMID:18583121); tablet 0.22 ng/mL (PMID:18240099). |
| Dodeca-2E,4E,8Z,10E-tetraenoic acid isobutylamide | 6440539 | C/C=C/C=C\CC/C=C/C=C/C(=O)NCC(C)C | *Echinacea purpurea* / *E. angustifolia* root OTC | 10E isomer of A1 (MW 247.38, RotB 8, XLogP 4.2, TPSA 29.1). Rat 2.5 mg/kg PO brain Cmax 33.8–46.0 ng/g in 8 min (PMID:19399718); CB2-independent cytokine control (PMID:16547349). |
| (2E)-N-Isobutylundec-2-ene-8,10-diynamide | 5368482 | CC(C)CNC(=O)/C=C/CCCCC#CC#C | *Echinacea purpurea* / *E. angustifolia* root OTC | Lipophilic diyne (MW 231.33, RotB 8, XLogP 3.6, TPSA 29.1); rapid passive GI uptake expected. Monitor terminal alkyne for CYP MBI. |
| Spilanthol | 5353001 | C/C=C/C=C\CC/C=C/C(=O)NCC(C)C | *Acmella oleracea* (jambu herb / dental OTC) | Amphiphilic triene (MW 221.34, RotB 7, XLogP 3.6, TPSA 29.1); fast oromucosal & GI permeation; safe at 100 mg/kg/d extract in rats (PMID:37159592). |
| Pellitorine | 5318516 | CCCCC/C=C/C=C/C(=O)NCC(C)C | *Piper nigrum* / *P. longum* / *Anacyclus pyrethrum* | Caco-2 Papp 0.6–4.8e-5 cm/h; rat oral kel 0.3 h-1 (t1/2 ~2.3 h). Mouse BBB Kin 153 uL/(g*min), 97% parenchyma vs 3% capillary (PMID:27493960). |
| Hydroxy-alpha-sanshool | 10084135 | C/C=C/C=C/C=C\CC/C=C/C(=O)NCC(C)(C)O | *Zanthoxylum bungeanum* / *Z. piperitum* | Rapid rat PO uptake, nonspecific hPPB, strong CYP2C9/2D6 inhibition (PMID:38393195); low free BA boosted 4.6x by SA/CH liposomes (PMID:37514196). |
| Hydroxy-gamma-sanshool | 14135317 | C/C=C/C=C/C=C\CC/C=C/C=C/C(=O)NCC(C)(C)O | *Zanthoxylum bungeanum* / *Z. piperitum* | C18 pentaene (MW 289.40, RotB 9, XLogP 3.5, TPSA 49.3); lipid/liposome carrier advised to offset low sanshool BA & oxidation (PMID:37514196). |
| Retrofractamide A | 11012859 | CC(C)CNC(=O)/C=C/C=C/CC/C=C/C1=CC2=C(C=C1)OCO2 | *Piper retrofractum* / *P. longum* | RotB=8 guineensine analog (MW 327.40, XLogP 5.0, TPSA 47.6); favors lipid/SNEDDS delivery. Flag benzodioxole CYP3A4 MBI. |
| Piperlonguminine | 5320621 | CC(C)CNC(=O)/C=C/C=C/C1=CC2=C(C=C1)OCO2 | *Piper longum* / *P. nigrum* | Rapid rat PO uptake (alkaloid panel Tmax 0.50–0.81 h; PMID:42998619); hepatic Phase I/II clearance; benzodioxole CYP3A4 MBI flag. |
| Sarmentine | 6440616 | CCCCC/C=C/C=C/C(=O)N1CCCC1 | *Piper sarmentosum* (cha-plu) / *P. longum* | Rigid pyrrolidine amide (MW 221.34, RotB 6, XLogP 3.7, TPSA 20.3, HBD 0); passive GI/BBB uptake without benzodioxole MBI alert. |
| Nordihydrocapsaicin | 168836 | CC(C)CCCCCC(=O)NCC1=CC(=C(C=C1)O)OC | *Capsicum annuum* / *C. frutescens* | Less-pungent RotB=9 vanillylamide (MW 293.40, XLogP 3.9, TPSA 58.6); fast first-pass glucuronidation akin to capsaicin (t1/2 24.9 min; PMID:19260251). |
| N-Octanoylethanolamine | 559169 | CCCCCCCC(=O)NCCO | Endogenous lipid / trace dietary NAE (C8) | Higher aqueous solubility vs PEA (XLogP 1.9 vs 6.2; MW 187.28, RotB 8, TPSA 49.3); ADH3 (PMID:21144815) & FAAH clearance. |
| N-Octanoylglycine | 84290 | CCCCCCCC(=O)NCC(=O)O | Endogenous metabolite (MCAD / Gly-conj.) | Polar lipoamino acid (MW 201.26, RotB 8, XLogP 2.1, TPSA 66.4); anionic at pH 7.4, limiting CNS entry and driving renal excretion (PMID:37099696). |
| beta-Caryophyllene | 5281515 | C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C | Black pepper, clove, rosemary (GRAS) | Rigid bicyclic CB2 ligand (MW 204.35, RotB 0, XLogP 4.4, TPSA 0.0); volatile lipophile needing oil/emulsion carrier; active PO 5 mg/kg mice (PMID:18574142). |
| Falcarindiol | 5281148 | CCCCCCC/C=C\[C@@H](C#CC#C[C@@H](C=C)O)O | *Daucus carota* (carrot), celery, parsnip | C17 polyacetylenic oxylipin (MW 260.40, RotB 9, XLogP 4.4, TPSA 40.5); dietary fat aids uptake; internal diyne CYP/reactivity note. |

## 3. Audited ChEMBL Potency & Free-Concentration PK Math (`Cmax,u` vs `Ki`/`IC50`/`EC50`)

Original units and PMIDs were audited directly; `CHEMBL253973` (piperlonguminine TRPV1 `orig: 8.2 None`) was withheld as a curation ambiguity vs PMID:20381363.

| Compound (ChEMBL) | Audited Target Potency | PK & `Cmax,u` / Potency Math |
| :--- | :--- | :--- |
| 10Z-Tetraene A1 (`CHEMBL463546`) | hCB2 `Ki=57.0 nM`; hCB1 `6,210 nM` (109x; PMID:30816712, PMID:16547349) | Sum 10E/Z `Cmax=10.88 ng/mL` = **44.0 nM** (`MW 247.38`; PMID:15901750). `fu` unreported; at `fu=0.02/0.05/0.10`, upper-bound `Cmax,u=0.88/2.20/4.40 nM` -> **`Cmax,u/Ki=0.015/0.039/0.077`** (1.5–7.2% eq. occ.). Tablet `0.22 ng/mL` (0.89 nM; PMID:18240099) -> `<0.0016`. Rat brain `33.8–46.0 ng/g` (137–186 nM; PMID:19399718). |
| 10E-Tetraene (`CHEMBL463345`) | hCB2 `Ki=9,044 nM` (159x cliff vs 10Z; PMID:30816712) | At 44.0 nM total, `fu=0.10` (`Cmax,u=4.40 nM`) -> **`Cmax,u/Ki=0.00049`** (<0.05% occ.); effects are CB2-independent (PMID:16547349). |
| Undec-2E-ene-8,10-diynamide (`CHEMBL2287715`) | hCB1/CB2 `Ki>40,000 nM` (PMID:30816712) | Blocks LPS TNF-α/IL-1β/IL-12p70 at 5–500 nM CB2-independently (PMID:16547349). |
| Hydroxy-α-sanshool (`CHEMBL1084610`) | hCB2 `IC50=59.0 nM`; hCB1 `7,400 nM` (125x; PMID:24175626); hTRPV1 `1,100 nM`, hTRPA1 `6,600 nM` (PMID:20356305); KCNK3/9/18 (PMID:18568022) | Lower `XLogP 2.8` & nonspecific hPPB (PMID:38393195) favor higher `fu`, making CB2 ~19x more reachable than TRPV1 with liposomal delivery (4.6x BA; PMID:37514196). |
| Hydroxy-γ-sanshool (`CHEMBL3086846`) | hCB1 `IC50=184 nM`; hCB2 `197 nM` (PMID:24175626) | C16→C18 elongation flips CB2-selective α-sanshool to dual CB1/CB2 affinity (~125x shift). |
| Capsaicin bench. (`CHEMBL294199`) | rDRG TRPV1 `EC50=30–300 nM` (PMID:14741290, PMID:8360883) | 5 g *C. frutescens* PO (`n=12`): `Cmax=2.47 ng/mL` = **8.09 nM**, `t1/2 24.9 min` (PMID:19260251). At `fu=0.10` (`Cmax,u=0.81 nM`), **`Cmax,u/EC50=0.0027–0.027`** -> local GI TRPV1 dominates. |
| β-Caryophyllene (`CHEMBL445740`) | hCB2 `Ki=150 nM` (PMID:30096653; 155 nM PMID:18574142), cAMP `1,900 nM`, PPARα `9,580 nM` (PMID:33992930) | 50% CB2 occ. (`Cmax,u=150 nM`) needs **3,000–15,000 nM** (**0.61–3.07 µg/mL**) total plasma at `fu=0.01–0.05`. |
| Falcarindiol (`CHEMBL69018`) | hPPARγ `EC50=3,200 nM` (PMID:32129622); LPS-NO `4,400 nM` (PMID:9873511); rD1A `Ki=192 nM` (PMID:18166466) | `Cmax,u=3.2 µM` needs **8.3–41.7 µg/mL** total (`fu=0.02–0.10`) -> local enterocyte/colonic action dominates. |

**Translational note:** *Echinacea* clinical record `NCT02003651` (COMPLETED). For **N-Octanoylethanolamine**, C8 truncation removes FAAH inhibition (`<20%` at 100 µM vs PEA `pI50~5`; PMID:11498512).

## 4. Excluded Benchmarks & Safety/ADMET Guardrails

Live-verified exclusions (`RotB > 9` or toxicity): **PEA** (`CID:4671`, MW 299.50, `RotB=16`), **OEA** (`CID:5283454`, 325.50, `17`), **AEA** (`CID:5281969`, 347.50, `16`), **Lipoxin A4** (`CID:5280914`, 352.50, `14`), **Resolvin D1** (`CID:44251266`, 376.50, `14`), **15d-PGJ2** (`CID:5311211`, 316.40, `11`), **Guineensine** (`CID:6442405`, 383.50, `12`; replaced by Retrofractamide A; PMID:24412246, PMID:28942644), **Dihydrocapsaicin** (`CID:107982`, 307.40, `10`), and **CMPF** (`CID:123979`, 240.25, `RotB=6` — **safety exclusion**, uremic toxin triggering PIEZO1/eryptosis at 87 µM; PMID:39568068). **DDIs:** Benzodioxoles carry CYP3A4 MBI risk; HAS inhibits CYP2C9/2D6 (PMID:38393195); monitor terminal diyne `CID:5368482` and falcarindiol (LoVo `IC50 4.3 µM`, D1A `Ki 192 nM`). Zero dyes, phthalates, heavy metals, catechols, quinones, or azo/nitro PAINS.