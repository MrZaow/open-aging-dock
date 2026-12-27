<!-- task_key=otc_expansion:fermented_food_bioactives:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 `otc_expansion` — Wave 7: `fermented_food_bioactives`

## 1. Sourcing Summary & Verified Catalog (`n = 15`)
All 15 Wave 7 molecules are edible dietary bioactives, fermented-food microbial metabolites, or GRAS/OTC supplements spanning tea (*C. sinensis*/*kucha*), coffee (*C. arabica*/*C. liberica*), cocoa (*T. cacao*), fermented soy/fungi, and yeast polyamine/NAD+ pathways. Each passed live PubChem PUG REST verification (MW 180.16–398.40 Da, RotB 0–8, net Charge = 0, single-component, `{C,H,N,O,S}` only) and auditing against the RDKit Baell & Holloway (2010) PAINS catalog (`wehi_pains.csv`, 480 filters: 0 hits). No industrial dyes (C.I./FD&C/D&C), plasticizers, packaging additives, mycotoxins, or heavy metals are present.

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Theacrine | 75324 | CN1C2=C(N(C1=O)C)N(C(=O)N(C2=O)C)C | Kucha tea, *C. liberica*; OTC (*TeaCrine*) | Rapid Tmax <30 min; t1/2 = 21.00±7.55 h; caffeine boosts AUC without altering t1/2 (PMID:41323841, PMID:28875060). |
| Methylliberine | 15872156 | CN1C2=C(N=C(N(C2=O)C)OC)N(C1=O)C | Kucha tea, *C. liberica*; OTC (*Dynamine*) | Fasted Tmax <30 min, t1/2 = 1.15±0.12 h; high-fat meal lowers exposure (PMID:41323841, PMID:42370028, PMID:32829142). |
| Paraxanthine | 4687 | CN1C=NC2=C1C(=O)N(C(=O)N2)C | Coffee CYP1A2 metabolite; OTC (*enfinity*) | Hydrophilic (MW 180.16, XLogP -0.2); human 100–300 mg oral RCTs active (PMID:38745415, PMID:38725238). |
| N8-Acetylspermidine | 123689 | CC(=O)NCCCCNCCCN | Aged cheese, fermented soy; spermidine analog | Endogenous HDAC10 substrate; human plasma median 8.29–10.39 nM (PMID:32458724, PMID:40382147). |
| N-Feruloylputrescine | 5281796 | COC1=C(C=CC(=C1)/C=C/C(=O)NCCCCN)O | Coffee, fermented grains, citrus juice/peel | Luminal `cntA/B` inhibitor reducing TMA/TMAO without dysbiosis (PMID:38562057, PMID:29303038). |
| 5'-Methylthioadenosine | 439176 | CSC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Fermented yeast; polyamine byproduct | Polar (TPSA 145 A^2); rapid MTAP cleavage limits systemic parent (PMID:26912360). |
| S-Adenosyl-L-methionine | 34755 | C[S+](CC[C@@H](C(=O)[O-])N)C[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)O | Fermented yeast OTC; dcSAM polyamine donor | Paracellular Caco-2 Papp = 0.7×10^-6 cm/s (mannitol-like); enteric coat needed (PMID:15901349). |
| 5-O-Feruloylquinic acid | 10133609 | COC1=C(C=CC(=C1)/C=C/C(=O)O[C@@H]2C[C@](C[C@H]([C@@H]2O)O)(C(=O)O)O)O | Green/roasted/fermented coffee ester | Minor intact human plasma detection; low BBB flux; colonic catabolism (PMID:23313775, PMID:25380542). |
| Dihydroferulic acid | 14340 | COC1=C(C=CC(=C1)CCC(=O)O)O | Coffee hydroxycinnamate colonic catabolite | Late appearance (>6 h), persistent; total coffee recovery 40–70% (NCT03166540; PMID:23982107, PMID:34582552). |
| 5-(3'-Hydroxyphenyl)-gamma-valerolactone | 3028409 | C1CC(=O)OC1CC2=CC(=CC=C2)O | Tea & cocoa flavan-3-ol 5C-fission metabolite | Non-catechol (TPSA 46.5 A^2, XLogP 1.8); circulates as Phase II conjugates (PMID:31247980, PMID:29126853). |
| Epiafzelechin | 12309491 | C1[C@@H]([C@@H](OC2=CC(=CC(=C21)O)O)C3=CC=C(C=C3)O)O | Tea & cocoa 4'-OH flavan-3-ol | Mouse UPLC-MS/MS PK LLOQ 12.5 ng/mL; HMGCR/PCSK9/PPAR-alpha activity (PMID:25108364, PMID:41613269). |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Fermented mushrooms, tempeh, koji; GRAS OTC | Active OCTN1/SLC22A4 uptake, <4% renal loss; safe 25 mg/day to 1 yr (NCT03641404; PMID:27488221, PMID:39544014). |
| S-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Fermented soy/gut isoflavan; OTC (*SE5-OH*) | Oral 10 mg BID gives t1/2 = 7–10 h; selective ERbeta ligand (PMID:25692726, PMID:15018930). |
| Glycitein | 5317750 | COC1=C(C=C2C(=C1)C(=O)C(=CO2)C3=CC=C(C=C3)O)O | Fermented soy (miso, tempeh, natto) | Glycitin cleavage yields persistent glycitein with less biotransformation (PMID:11285356, PMID:41161188). |
| Nicotinic acid riboside | 161233 | C1=CC(=C[N+](=C1)[C@H]2[C@@H]([C@@H]([C@H](O2)CO)O)O)C(=O)[O-] | Fermented yeast/dairy NAD+ zwitterion | Oral NaR restores serum NAM & renal NAD+ via NRK1 in aged mice (PMID:40315855). |

## 2. Benchmark & PAINS/Safety Exclusions
| Excluded | PubChem_CID | MW | RotB | Gate Failure / Rationale |
| :--- | :--- | :--- | :--- | :--- |
| Trigonelline | 5570 | 137.14 | 0 | MW <180; replaced by zwitterionic **nicotinic acid riboside** (CID:161233). |
| Spermidine | 1102 | 145.25 | 7 | MW <180; covered by **N8-acetylspermidine**, **N-feruloylputrescine**, **5'-MTA**, **SAMe**. |
| Spermine | 1103 | 202.34 | 11 | RotB >9; replaced by lower-flexibility polyamine-axis analogs (RotB 3–8). |
| L-Theanine | 439378 | 174.20 | 5 | MW <180; tea covered by **theacrine**, **methylliberine**, **epiafzelechin**, **3'-OH-gamma-VL**. |
| Theaflavin | 135403798 | 564.50 | 2 | MW >560 + `catechol_A(92)` alert; replaced by non-catechol flavan-3-ol/lactone analogs. |
| Menaquinone-4 | 5282367 | 444.60 | 11 | RotB >9 + `quinone_A(370)` redox alert. |
| MTCA | 73530 | 230.26 | 1 | Fails `wehi_pains.csv` `indol_3yl_alk(461)` alert (2,3-substituted beta-carboline). |
| N-Feruloyltyramine | 5280537 | 313.30 | 6 | Deferred: ChEMBL_37 (`CHEMBL206555`) reports HepG2 MTT IC50 = 6.6 ug/mL (HepG2 2.2.15 = 1.9 ug/mL). |

Classic catechols (EGCG, chlorogenic acid, clovamide) fail `catechol_A(92)`, and PQQ fails `quinone_A(370)`; all were excluded. **L-Ergothioneine** adopts the resonance-stabilized **thione tautomer** (`N-C(=S)-N`), producing **0/480** `wehi_pains.csv` alerts (though broad Brenk filters may flag thiones).

## 3. ChEMBL_37 Target Potency & Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`)
Translational target engagement requires `Cmax,u = Cmax,total × fu`. Where human unbound fraction `fu` was absent from retrieved abstracts, illustrative sensitivity bounds are stated explicitly.

| Compound (ChEMBL ID) | Formula / XLogP / TPSA | Verified Affinity (`ChEMBL_37` / PubMed) | Free-Concentration Threshold Assessment |
| :--- | :--- | :--- | :--- |
| Paraxanthine (`CHEMBL1158`) | C7H8N4O2 / -0.2 / 67.2 | A1 `CHEMBL318` Ki = 21,000 nM; A2 `CHEMBL2094117` Ki = 32,000 nM | 0.5–1.0× A1 Ki needs 10.5–21.0 uM unbound (1.89–3.78 mg/L), plausible at 100–300 mg oral doses (PMID:38745415). |
| 5'-MTA (`CHEMBL277041`) | C11H15N5O3S / -0.3 / 145 | A1 `CHEMBL318` Ki = 150–240 nM; A3 `CHEMBL256` Ki = 680 nM; A2A `CHEMBL302` Ki = 1,130–1,180 nM | `Cmax,u/Ki >= 0.1` at A1 requires 15–24 nM (4.46–7.14 ng/mL); constrained by rapid MTAP phosphorolysis. |
| S-Equol (`CHEMBL198877`, Ph2) | C15H14O3 / 3.0 / 49.7 | ERbeta Ki = 16 nM (13× ERalpha, PMID:15018930); `CHEMBL242` IC50 = 5,571 nM | `Cmax,u/Ki = 1.0` at Ki = 16 nM needs 3.88 ng/mL free (`Cmax,total` >=160–800 nM at illustrative fu = 0.02–0.10), aligned with 10 mg BID (PMID:25692726). |
| Glycitein (`CHEMBL513024`) | C16H12O5 / 2.4 / 76.0 | Human HDAC6 `CHEMBL1865` IC50 = 675.5 nM | `Cmax,u/IC50 >= 0.1` requires 67.55 nM (19.20 ng/mL) free aglycone; Phase II conjugation is the key bottleneck. |
| SAMe (`CHEMBL1088977`, Ph3) | C15H22N6O5S / -2.8 / 186 | PNMT `CHEMBL4617` Kd = 4.8–11.0 uM; PCMT1 `CHEMBL4240` Ki = 48 uM; AMD1 `CHEMBL3808` Ki = 60 uM | Paracellular Papp = 0.7×10^-6 cm/s (PMID:15901349) restricts systemic `Cmax,u` below PNMT Kd without prodrug delivery. |
| L-Ergothioneine (`CHEMBL5209630`) | C9H15N3O2S / 0.3 / 96.3 | OCTN1/SLC22A4 `CHEMBL2073668` EC50 = 40,000 nM | A 25 mg dose (109 umol in 250 mL gut fluid) reaches ~436.1 uM (>10× EC50), explaining avid uptake & <4% renal loss (PMID:27488221). |
| DHFA (`CHEMBL387842`) & 3'-OH-gamma-VL | C10H12O4 / 0.7 / 66.8; C11H12O3 / 1.8 / 46.5 | Colonic metabolites; Phase II conjugates predominate | Mean 24 h coffee/cocoa levels are <100–200 nM (NCT03166540, PMID:34582552), refuting >10 uM direct-target claims (`Cmax,u/IC50 << 0.01`). |
| N-Feruloylputrescine (`CID:5281796`) | C14H20N2O3 / 1.0 / 84.6 | Gut microbial `cntA/B` & FMO3 suppression (PMID:38562057) | High luminal concentration bypasses low systemic `Cmax,u` limits for TMA/TMAO reduction. |

## 4. Oral PK Strategy & Safety Notes
- **Complementary methylurates:** Fast-cleared **methylliberine** (t1/2 = 1.15 h, food-sensitive) pairs with sustained **theacrine** (t1/2 = 21.00 h, AUC elevated by caffeine; PMID:41323841, PMID:28875060).
- **Carrier vs paracellular uptake:** **L-Ergothioneine** overcomes TPSA 96.3 A^2 via SLC22A4, whereas **SAMe** (TPSA 186 A^2) and **5'-MTA** (TPSA 145 A^2) show poor passive entry.
- **Microbiome bypass:** **S-Equol**, **DHFA**, **3'-OH-gamma-VL**, and **NaR** supply downstream effectors bypassing producer variability (~25–50% equol producers; PMID:25692726). Wave-8 runner-up **indole-3-lactic acid** (CID:92904, `CHEMBL485011`, MW 205.21, RotB 3, PMID:39471819) also passes all gates.
- **Clinical safety:** **Ergothioneine** (25 mg 3×/wk, 1 yr, NCT03641404, PMID:39544014) and **theacrine + caffeine** (125+150 mg, PMID:28875060) showed neutral hematologic/hepatic/hemodynamic profiles. Apply standard monitoring for **S-equol** (hormone-sensitive cohorts), **SAMe** (bipolar/SSRI caution), and stacked methylurates/paraxanthine with caffeine.