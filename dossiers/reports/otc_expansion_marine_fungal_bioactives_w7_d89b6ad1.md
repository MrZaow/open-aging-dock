<!-- task_key=otc_expansion:marine_fungal_bioactives:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# Tier 11 OTC Expansion: `marine_fungal_bioactives` (Wave 7)

## 1. Scope & Verification
15 edible/OTC small molecules (8 mushroom, 7 macroalgae; 13 genera) covering ergothioneine, fucoidan small molecules, and hericenones. Live-verified via PubChem PUG REST (`MW` 180-560, `RotB <= 9`, `{C,H,N,O,S,P,F,Cl,Br,I}` only) and ChEMBL InChIKey match; dyes (`C.I./FD&C/D&C`), plasticizers, toxins, and metal complexes excluded. `CID 14161397` is IUPAC-verified `24(S)-saringosterol` (`5S`; `CID 14161396` is `24(R)` despite synonym noise); cyclic `4-O-sulfo-alpha-L-fucopyranose` (`CID 23404590`, `RotB` 2) was picked over its open-chain tautomer (`CID 23594652`, `RotB` 6).

## 2. Verified Compound Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Porcini/oyster/shiitake; EFSA/OTC | Active OCTN1/SLC22A4 uptake (EC50 40.0 uM, CHEMBL5209630); <4% urinary loss, crosses BBB (PMID:15795384, PMID:27488221, PMID:27134772). |
| Eritadenine | 159961 | C1=NC(=C2C(=N1)N(C=N2)C[C@H]([C@H](C(=O)O)O)O)N | Shiitake (*Lentinula edodes*) | Polar zwitterion (XLogP -1.8, TPSA 147); oral rat activity at 50 mg/kg diet lowers cholesterol; choline prevents steatosis (PMID:7643248). |
| Cordycepin | 6303 | C1[C@H](O[C@H]([C@@H]1O)N2C=NC3=C(N=CN=C32)N)CO | *Cordyceps militaris*; OTC | Rapid ADA deamination (~30 min blood decline); low unformulated oral t1/2 & F% unless ADA-inhibited (PMID:20302371, PMID:37329165). |
| Erinacine A | 10410568 | CC(C)C1=C2C3=CC=C(C[C@@H]([C@@]3(CC[C@]2(CC1)C)C)O[C@H]4[C@@H]([C@H]([C@@H](CO4)O)O)O)C=O | *Hericium erinaceus* mycelium; OTC | Rat oral F=24.39%, brain peak 8 h, unbound Kp,uu~1 (PMID:34361662); pig IV T1/2b 20.85 min, CSF 5.26 ug/L (PMID:39315194). |
| Erinacine S | 127047879 | CC(C)C1=C2[C@H]3CCC4=C(C(=O)[C@]5(CO[C@@H]6[C@]5([C@H]4[C@@H]([C@@]3(CC[C@]2(CC1)C)C)O6)O)O)O | *Hericium erinaceus* mycelium; OTC | Rat oral F=15.13%, brain peak 8 h; 0.1% unchanged excreted in 24 h (PMID:31022946). |
| Hericenone A | 11782478 | CC(=CC(=O)C/C(=C/CC1=C(C=C2C(=C1O)COC2=O)OC)/C)C | *Hericium erinaceus* fruiting body | Lipophilic phthalide (MW 330.4, XLogP 3.6, TPSA 72.8); passive uptake favorable; human PK unreported. |
| Ganoderic acid A | 471002 | C[C@H](CC(=O)C[C@@H](C)C(=O)O)[C@H]1C[C@@H]([C@@]2([C@@]1(CC(=O)C3=C2[C@H](C[C@@H]4[C@@]3(CCC(=O)C4(C)C)C)O)C)C)O | Reishi (*Ganoderma lucidum*); OTC | Rat oral Tmax 0.15 h, t1/2 2.46 h, F=8.68%, brain perm. 2.96% (PMID:28346885). |
| Inotodiol | 44422314 | C[C@@H]([C@H]1CC[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)C)[C@@H](CC=C(C)C)O | Chaga (*Inonotus obliquus*); OTC | Very lipophilic (XLogP 7.8, TPSA 40.5); lipid-dependent oral uptake; safe repeat oral dosing in mice (PMID:35897881). |
| 4-O-Sulfo-alpha-L-fucopyranose | 23404590 | C[C@H]1[C@H]([C@H]([C@@H]([C@@H](O1)O)O)O)OS(=O)(=O)O | Brown seaweed fucoidan monomer | Cyclic sulfate monomer (RotB 2, XLogP -2.5); avoids ~91 kDa fucoidan size barrier, subject to anionic permeability/sulfatases (PMID:37979755). |
| D-Mannuronic acid | 439630 | [C@@H]1([C@@H]([C@H](OC([C@H]1O)O)C(=O)O)O)O | Brown seaweed alginate monomer (M2000) | Hydrophilic uronic acid (MW 194.1, RotB 1); rat LD50 4.6 g/kg, NOAEL >=1,250 mg/kg/d (PMID:26584020); Phase I-III safe (PMID:31880246). |
| Fucosterol | 5281328 | C/C=C(\CC[C@@H](C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C)/C(C)C | Wakame/kombu/hijiki (*Undaria*, *Sargassum*) | Poorly absorbed: rat oral F=0.74% (PMID:34981527), lymphatic uptake <2% (PMID:2468730); mainly fecal excretion. |
| 24(S)-Saringosterol | 14161397 | C[C@H](CC[C@@](C=C)(C(C)C)O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C | *Sargassum fusiforme* (hijiki) | Oral 20 mg/kg/d x 10 wk prevents cognitive decline & Iba1 in AD mice without hepatic steatosis (PMID:33801706). |
| Loliolide | 100332 | C[C@@]12C[C@H](CC(C1=CC(=O)O2)(C)C)O | *Codium*/*Undaria*/*Sargassum* (fucoxanthin catabolite) | Rigid compact lactone (MW 196.2, RotB 0, XLogP 1.0, TPSA 46.5); ideal passive/BBB profile; human PK pending. |
| Eckol | 145937 | C1=C(C=C(C=C1O)OC2=C(C=C(C3=C2OC4=C(C=C(C=C4O3)O)O)O)O)O | *Ecklonia cava*/*Eisenia bicyclis*; OTC | Phlorotannin trimer (MW 372.3, RotB 2); human GI studies show glucuronide/sulfate conjugates dominate plasma (PMID:26879487). |
| Porphyra-334 | 6857486 | C[C@@H]([C@H](C(=O)O)NC1=C(C(=NCC(=O)O)CC(C1)(CO)O)OC)O | Nori (*Porphyra*/*Pyropia* spp.); OTC | Zwitterionic photostable MAA (MW 346.3, RotB 8, XLogP -1.8, TPSA 169); polarity limits passive permeation; human PK pending. |

## 3. Physicochemical & Structural Alert Audit
| Name | Formula | MW | RotB | XLogP | TPSA | HBD/HBA | ChEMBL |
| :--- | :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| L-Ergothioneine | C9H15N3O2S | 229.30 | 3 | 0.3 | 96.3 | 2/3 | CHEMBL5209630 |
| Eritadenine | C9H11N5O4 | 253.22 | 4 | -1.8 | 147.0 | 4/8 | CHEMBL1095280 |
| Cordycepin | C10H13N5O3 | 251.24 | 2 | -1.2 | 119.0 | 3/7 | CHEMBL305686 |
| Erinacine A | C25H36O6 | 432.50 | 4 | 2.0 | 96.2 | 3/6 | CHEMBL3797576 |
| Erinacine S | C25H34O6 | 430.50 | 1 | 1.9 | 96.2 | 3/6 | CHEMBL3798067 |
| Hericenone A | C19H22O5 | 330.40 | 6 | 3.6 | 72.8 | 1/5 | - |
| Ganoderic acid A | C30H44O7 | 516.70 | 6 | 2.2 | 129.0 | 3/7 | CHEMBL602899 |
| Inotodiol | C30H50O2 | 442.70 | 4 | 7.8 | 40.5 | 2/2 | CHEMBL449088 |
| 4-O-Sulfo-a-L-fucopyranose | C6H12O8S | 244.22 | 2 | -2.5 | 142.0 | 4/8 | - |
| D-Mannuronic acid | C6H10O7 | 194.14 | 1 | -2.3 | 127.0 | 5/7 | - |
| Fucosterol | C29H48O | 412.70 | 5 | 8.9 | 20.2 | 1/1 | CHEMBL519971 |
| 24(S)-Saringosterol | C29H48O2 | 428.70 | 6 | 7.4 | 40.5 | 2/2 | CHEMBL489548 |
| Loliolide | C11H16O3 | 196.24 | 0 | 1.0 | 46.5 | 1/3 | CHEMBL227113 |
| Eckol | C18H12O9 | 372.30 | 2 | 2.5 | 149.0 | 6/9 | CHEMBL471187 |
| Porphyra-334 | C14H22N2O8 | 346.33 | 8 | -1.8 | 169.0 | 6/10 | - |

**PAINS Check:** RDKit unavailable locally; all 15 SMILES audited vs. Baell & Holloway (2010) PAINS classes (0 catechols, pyrogallols, hydroquinones, quinones, rhodanines, azo/nitro, peroxides, or Mannich bases). `Eckol` has only *meta*-1,3-diphenols. Note: `Erinacine A` has an alpha,beta-unsaturated aldehyde (non-PAINS, possible Brenk flag); aldehyde-free `Erinacine S` (`RotB` 1) complements it.

## 4. PK/PD & Free-Concentration Rationale (`Cmax,u` vs. `IC50`/`Ki`/`Kd`)
- **L-Ergothioneine** (`CHEMBL5209630`): hOCTN1 `EC50` **40.0 uM** (9.17 ug/mL); <4% renal loss (PMID:27488221, PMID:29371632); EFSA `NOAEL` 800 mg/kg/d, adult MOE 611 (PMID:32625352). In n=3,236 (21.4 y), lower CAD (HR 0.85), CV (HR 0.79), and total mortality (HR 0.86; PMID:31672783). Trials: `NCT03641404` (PMID:39544014), `NCT06487546`, PMID:38887673.
- **Eritadenine** (`CHEMBL1095280`): Reversible SAHH `IC50` **7 nM** (1.77 ng/mL; PMID:11741948) and **30.0 nM** (7.60 ng/mL rat; ChEMBL). Human `Cmax` unreported; illustrative 10 nM free hepatic exposure yields `Cmax,u/IC50` **0.33-1.43x** (PMID:7643248).
- **Erinacine A** (`CHEMBL3797576`): Rat oral `F`=**24.39%**, `Kp,uu`~1 (PMID:34361662); pig 5 mg/kg IV `AUC0-inf` 43.60 mg*min/L (100.8 uM*min), `CL` 0.11 L/min*kg, `Vd` 4.24 L/kg, `T1/2b` 20.85 min; CSF `Cmax` **5.26 ug/L (12.16 nM)**, brain **77.45 ug/L (179.08 nM)** (PMID:39315194). Mild AD RCT `NCT04065061`: 5.25 mg/d (PMID:32581767).
- **Ganoderic acid A** (`CHEMBL602899`): hTNF-alpha `Kd` **8.53 nM** (4.41 ng/mL). Rat `F`=**8.68%**, `Tmax` 0.15 h, `t1/2` 2.46 h, brain perm. **2.96%** (PMID:28346885). Reaching `Cmax,u >= 4.41 ng/mL` needs ~22 ng/mL total (at illustrative `fu`=0.20).
- **Eckol** (`CHEMBL471187`): hBACE1 `IC50` **7.67 uM** (2.86 ug/mL; ChEMBL) / **12.20 uM**, `Ki` **13.9 uM** (4.54 ug/mL; PMID:20462757); hAChE `IC50` **10.03 uM** (3.73 ug/mL). **PK-PD gap:** Phase-II conjugates dominate human plasma (PMID:26879487), so free aglycone rarely hits multi-uM `IC50`; activity likely reflects Nrf2/HO-1 (PMID:19931411) or gut lumen. Backup: dioxinodehydroeckol (`CID 10429214`, `CHEMBL559870`, BACE1 `IC50` 5.35 uM / `Ki` 8.0 uM); trial `NCT04335045`.
- **Fucosterol / 24(S)-Saringosterol:** Fucosterol (`CHEMBL519971`) binds BACE1 (-10.1 kcal/mol, PMID:26825629) yet rat `F`=**0.74%** (PMID:34981527), limiting action to luminal cholesterol blockade (-41%, PMID:2468730). 24(S)-Saringosterol (`CHEMBL489548`) selectively activates LXRbeta (14.4x vs 3.81x LXRalpha; PMID:24927286), lowers ApoE-/- plaques (PMID:34564147), and protects cognition at 20 mg/kg/d (PMID:33801706); PTP1B `IC50` 41.7 uM (17.88 ug/mL) is unachievable systemically.
- **Fucoidan-class / other:** Rat 150 mg/kg oral `Cmax`: **59.3 ug/mL** (10.78 uM intact) for 5.5 kDa `Dfuc2` vs **41.1 ug/mL** (0.45 uM) for 90.8 kDa fucoidan at 2 h (PMID:37979755); human ELISA confirms 6-9 h uptake (PMID:20139614, PMID:29332904). `Loliolide` blocks 6-OHDA/NF-kB (PMID:33672866); `Porphyra-334` antagonizes Keap1-Nrf2 (PMID:30071261, PMID:24946848).

## 5. Key Exclusions
- **Elem/MW/RotB:** Selenoneine (`139031146`, Se), hericenones C-E (`15658905`-`07`, MW 570.8-598.9, RotB 24-26; NGF-inactive, PMID:18758067), ganoderic acid F (`23247895`, 570.7), dieckol (`3008868`, 742.5), phlorofucofuroeckol A (`130976`, 602.5), fucoxanthin (`5281239`, 658.9/RotB 12), astaxanthin (`5281224`, 596.8/RotB 10), sargachromenol (`10455044`, RotB 10).
- **PAINS/stereo:** Sargahydroquinoic acid (`10202734`, RotB 12 + hydroquinone), hispidin (`54685921`, catechol), bifuhalol (`314874`, pyrogallol), diphlorethohydroxycarmalol (`16075395`, catechol), 24(R)-saringosterol (`14161396`, weaker epimer).