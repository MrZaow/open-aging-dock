<!-- task_key=otc_expansion:terpenoids_carotenoids:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 OTC Expansion — `terpenoids_carotenoids` (Wave 7)

## 1. Summary & Verification
Fifteen novel, non-redundant edible/OTC compounds (9 diverse triterpenoids across ursane, oleanane, 11-keto-boswellic, lanostane, dammarane & limonoid scaffolds; 3 carotenoid/apocarotenoid-pathway bioactives; 2 sesquiterpenoids; 1 labdane diterpenoid) avoiding wave 1–6 baselines (`ursolic acid`, `oleanolic acid`, `astaxanthin`, `lutein`, `lycopene`). All 15 passed live **PubChem PUG REST** verification (batch CID query, HTTP 200) plus exact `InChIKey` cross-matching in **ChEMBL** & **UniChem** (`MW 196.24–528.80`, `RotB 0–8`, elements `C,H,O` only, zero dyes/plasticizers/heavy metals, `PAINS=0` by manual med-chem & SMILES review; RDKit absent locally).

## 2. Curated Wave-7 Compounds

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Corosolic acid | 6918774 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | Banaba leaf OTC; loquat | 10 mg PO lowers 90-min OGTT glucose (PMID:16549220); poor solubility (XLogP 6.4), lipidic meal aids uptake. |
| Maslinic acid | 73659 | C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H](C3(C)C)O)O)C | Olive pomace / EVOO; hawthorn | EVOO triterpene (389 mg/kg fortified oil, PMID:27770787); low F%; tissue accumulation on chronic intake (PMID:22816768). |
| Asiatic acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | *Centella asiatica* leaf OTC | Phase 1 ECa 233 (250-500 mg PO): active acid > glycoside; 2x Cmax scaling (PMID:30699457). |
| Uvaol | 92802 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)CO | EVOO, rosemary, thyme | Neutral ursane diol (TPSA 40.5, XLogP 7.4); dissolution-limited uptake in olive lipids (PMID:19513002). |
| 11-Keto-beta-boswellic acid | 9847548 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC(=O)[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@H]([C@]5(C)C(=O)O)O)C)C)[C@@H]2[C@H]1C)C)C | *Boswellia serrata* resin OTC | 333 mg SLBSP PO: Cmax 23.83 ng/mL (50.6 nM), Tmax 2.3 h (PMID:34412175); lecithin boosts uptake (PMID:27765357). |
| Ganoderic acid A | 471002 | C[C@H](CC(=O)C[C@@H](C)C(=O)O)[C@H]1C[C@@H]([C@@]2([C@@]1(CC(=O)C3=C2[C@H](C[C@@H]4[C@@]3(CCC(=O)C4(C)C)C)O)C)C)O | Reishi (*Ganoderma lucidum*) OTC | 3 g extract PO (fasted): Tmax ~30 min, t1/2 <40 min; food cuts Cmax, keeps AUC (PMID:22577465). |
| Pachymic acid | 5484385 | CC(C)C(=C)CC[C@H]([C@H]1[C@@H](C[C@@]2([C@@]1(CCC3=C2CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)OC(=O)C)C)C)C)O)C(=O)O | *Wolfiporia cocos* (Poria) OTC | Lipophilic lanostane (XLogP 7.2); rat PO t1/2 4.96 h, AUC 1466.9 ng*h/mL (PMID:26328488). |
| Limonin | 179651 | C[C@@]12CC[C@H]3[C@]([C@@]14[C@H](O4)C(=O)O[C@H]2C5=COC=C5)(C(=O)C[C@@H]6[C@@]37COC(=O)C[C@@H]7OC6(C)C)C | Citrus fruit/peel/juice | 0.25-2.0 g glucoside PO: human Cmax 1.74-5.27 nM, Tmax 6 h; benign (PMID:12822961). |
| 20(S)-Protopanaxadiol | 11213350 | CC(=CCC[C@@](C)([C@H]1CC[C@@]2([C@@H]1[C@@H](C[C@H]3[C@]2(CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)O)C)O)C | *Panax ginseng* gut aglycone | Low solubility (XLogP 7.2); nanocrystals raise rat oral Cmax & brain AUC (PMID:26680316). |
| Crocetin | 5281232 | C/C(=C\C=C\C=C(\C=C\C=C(\C(=O)O)/C)/C)/C=C/C=C(/C(=O)O)\C | Saffron (*Crocus sativus*) OTC | 7.5-22.5 mg PO: Cmax 100.9-279.7 ng/mL (307-852 nM), Tmax 4-4.8 h, t1/2 6.1-7.5 h (PMID:21112749). |
| (+)-Abscisic acid | 5280896 | CC1=CC(=O)CC([C@]1(/C=C/C(=C\C(=O)O)/C)O)(C)C | Dwarf peach, fig, avocado | 0.5-0.85 ug/kg PO lowers human PPG/insulin (PMID:26243865); 3-mo RCT lowers HbA1c (PMID:32987917). |
| Loliolide | 100332 | C[C@@]12C[C@H](CC(C1=CC(=O)O2)(C)C)O | Wakame/*Sargassum*, tea, *Bacopa* | Rigid C11 lactone (RotB 0, XLogP 1.0); good passive permeability; Nrf2/HO-1 (PMID:34071797). |
| beta-Caryophyllene | 5281515 | C/C/1=C\CCC(=C)[C@H]2CC([C@@H]2CC1)(C)C | Black pepper, clove (GRAS) | Neutral volatile (XLogP 4.4, TPSA 0); high first-pass; Phytosome tested (PMID:42029705). |
| Valerenic acid | 6440940 | C[C@@H]1CC[C@H](C2=C(CC[C@H]12)C)/C=C(\C)/C(=O)O | Valerian root OTC | 600 mg extract PO: Cmax 0.9-2.3 ng/mL (3.8-9.8 nM), Tmax 1-2 h, t1/2 1.1 h (PMID:16220575). |
| Forskolin | 47936 | CC(=O)O[C@H]1[C@H]([C@@H]2[C@]([C@H](CCC2(C)C)O)([C@@]3([C@@]1(O[C@@](CC3=O)(C)C=C)C)O)C)O | *Coleus forskohlii* root OTC | Polar labdane (TPSA 113, XLogP 1.0); first-pass limited; NCT01254006 completed. |

## 3. Physicochemical Audit (All Pass: MW 180–560, RotB <= 9, C/H/O, PAINS=0)

| Name | ChEMBL_ID | Formula | MW | RotB | XLogP | TPSA | HBD/HBA |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Corosolic acid | CHEMBL391533 | C30H48O4 | 472.70 | 1 | 6.4 | 77.8 | 3/4 |
| Maslinic acid | CHEMBL201515 | C30H48O4 | 472.70 | 1 | 6.5 | 77.8 | 3/4 |
| Asiatic acid | CHEMBL404313 | C30H48O5 | 488.70 | 2 | 5.7 | 98 | 4/5 |
| Uvaol | CHEMBL399873 | C30H50O2 | 442.70 | 1 | 7.4 | 40.5 | 2/2 |
| 11-Keto-beta-boswellic acid | CHEMBL437964 | C30H46O4 | 470.70 | 1 | 7.2 | 74.6 | 2/4 |
| Ganoderic acid A | CHEMBL602899 | C30H44O7 | 516.70 | 6 | 2.2 | 129 | 3/7 |
| Pachymic acid | CHEMBL468034 | C33H52O5 | 528.80 | 8 | 7.2 | 83.8 | 2/5 |
| Limonin | CHEMBL517449 | C26H30O8 | 470.50 | 1 | 1.8 | 105 | 0/8 |
| 20(S)-Protopanaxadiol | CHEMBL375563 | C30H52O3 | 460.70 | 4 | 7.2 | 60.7 | 3/3 |
| Crocetin | CHEMBL464792 | C20H24O4 | 328.40 | 8 | 5.4 | 74.6 | 2/4 |
| (+)-Abscisic acid | CHEMBL288040 | C15H20O4 | 264.32 | 3 | 1.6 | 74.6 | 2/4 |
| Loliolide | CHEMBL227113 | C11H16O3 | 196.24 | 0 | 1 | 46.5 | 1/3 |
| beta-Caryophyllene | CHEMBL445740 | C15H24 | 204.35 | 0 | 4.4 | 0 | 0/0 |
| Valerenic acid | CHEMBL1545045 | C15H22O2 | 234.33 | 2 | 3.2 | 37.3 | 1/2 |
| Forskolin | CHEMBL52606 | C22H34O7 | 410.50 | 3 | 1 | 113 | 3/7 |

*Structural alert notes:* Hindered cyclic enones occur in **11-keto-beta-boswellic acid**, **ganoderic acid A**, and **(+)-abscisic acid** (non-PAINS). **Limonin** bears a furan + hindered C14,15-epoxide (human tolerance verified to 2 g glucoside, PMID:12822961). **Corosolic acid** selectively inhibits `11b-HSD1` (not `11b-HSD2`, avoiding licorice pseudoaldosteronism).

## 4. Oral PK & Free-Concentration Math (`Cmax,u` vs `IC50`/`Ki`/`EC50`)

Conversions use `nM = (ng/mL / MW) * 1000`. Assumed `fu` values (`*`) are conservative estimates for lipophilic scaffolds pending human PPB reports; `**` marks total `Cmax` needed for `Cmax,u = target potency`.

| Compound | Dose / Ref | Total `Cmax` (nM) | `fu`* | `Cmax,u` (nM) | Human Target Potency | `Cmax,u/Pot.` |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| Crocetin | 7.5-22.5 mg (PMID:21112749) | 307-852 | 0.05 | 15.4-42.6 | C20 apocarotenoid; t1/2 6.1-7.5 h | Best PK |
| KBA | 333 mg SLBSP (PMID:34412175) | 50.6 | 0.01 | 0.51 | 5-LOX (`CHEMBL215`) & mPGES-1 (`CHEMBL5658`) IC50=3,000 nM (`CHEMBL437964`) | 0.00017 |
| Valerenic acid | 600 mg valerian (PMID:16220575) | 3.8-9.8 | 0.10 | 0.38-0.98 | GABA-A EC50=12,600 nM; RXR-b EC50=5,000 nM (`CHEMBL1545045`) | 0.00008 |
| Limonin | 0.25-2 g glucoside (PMID:12822961) | 1.74-5.27 | 0.30 | 0.52-1.58 | P-gp IC50=19,140 nM; CYP3A4 Ki=23,200 nM (`CHEMBL517449`) | >3,600x DDI margin |
| b-Caryophyllene | Benchmark | Req 15,500** | 0.01 | 155** | CB2 Ki=155 nM (PMID:18574142; 150 nM `CHEMBL445740`); PPARa EC50=9,580 nM | 3.17 ug/mL tot |
| Forskolin | Benchmark | Req 205** | 0.20 | 41** | ADCY1 entry IC50=41 nM; ADCY8 EC50=93.7 nM (`CHEMBL52606`) | 84.2 ng/mL tot |
| Corosolic acid | Benchmark | Req 81,000** | 0.01 | 810** | 11b-HSD1 (`CHEMBL4235`) IC50=810 nM; PTP1B IC50=5,490 nM (`CHEMBL391533`) | Local GI/liver |
| Maslinic acid | Benchmark | Req 63,000** | 0.01 | 630** | AKR1B10 (`CHEMBL5983`) IC50=630 nM; PTP1B IC50=5,930 nM (`CHEMBL201515`) | Local GI/liver |
| Uvaol | Benchmark | Req 250,000** | 0.01 | 2,500** | PTP1B (`CHEMBL335`) Ki=2,500 nM (`CHEMBL399873`) | Tissue-driven |

**Key Translational Insights:** (1) **Crocetin** beats C40 carotenoids via chain truncation (`MW 328.40`, `RotB 8`), yielding dose-proportional systemic levels up to `852 nM` (PMID:21112749). (2) In the same SLBSP trial, **KBA** outperformed `AKBA` (`23.83 ng/mL` / `50.6 nM` vs `8.04 ng/mL` / `15.7 nM`; PMID:34412175), justifying KBA selection. (3) **(+)-Abscisic acid** uniquely engages endogenous LANCL1/2 hormone signaling (PMID:36834900) at microgram doses (`0.5-0.85 ug/kg`, PMID:26243865; HbA1c RCT, PMID:32987917). (4) Lipophilic triterpenes (`XLogP 5.7-7.4`) rely on repeat-dose tissue accumulation (PMID:22816768, PMID:30699457) or lecithin/nanocrystal/Phytosome formulation (PMID:27765357, PMID:26680316, PMID:42029705); **ganoderic acid A** clears fast (`t1/2 <40 min`, unaffected by vitamin C, PMID:27747224). Verified ClinicalTrials.gov entries: `NCT03813914` (corosolic), `NCT02520739` (maslinic/EVOO), `NCT06472791` (*Centella* older adults), `NCT04378920` (liposomal crocetin), `NCT04722354` (ABA), `NCT02011789` (limonin), `NCT01254006` (forskolin).

## 5. Excluded Theme Reference Audit (PubChem PUG REST)

| Compound | CID | MW | RotB | XLogP | Reason Excluded |
| :--- | :--- | :---: | :---: | :---: | :--- |
| Astaxanthin | 5281224 | 596.80 | 10 | 10.3 | Fails `MW<=560` & `RotB<=9` |
| Lutein | 5281243 | 568.90 | 10 | 11.0 | Fails `MW<=560` & `RotB<=9` |
| beta-Cryptoxanthin | 5281235 | 552.90 | 10 | 12.3 | Fails `RotB<=9` |
| Lycopene | 446925 | 536.90 | 16 | 15.6 | Fails `RotB<=9` |
| Retinyl palmitate | 5280531 | 524.90 | 21 | 13.6 | Fails `RotB<=9` |
| Celastrol | 122724 | 450.60 | 1 | 5.9 | Safety: reactive quinone methide / hepatotoxicity (PMID:40287703) |
| Carnosic acid | 65126 | 332.40 | 2 | 4.9 | PAINS: `catechol_A` ortho-diphenol motif |