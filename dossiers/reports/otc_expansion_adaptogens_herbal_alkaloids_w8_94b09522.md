<!-- task_key=otc_expansion:adaptogens_herbal_alkaloids:w8 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# Tier 11 OTC Expansion — Wave 8: Adaptogen & Longevity Herbal Alkaloids

## 1. Curation & Screening Gates
This Wave 8 batch curates **15 non-redundant, edible OTC botanical phytobioactives**: **9 true N-alkaloids** (7 berberine-class protoberberines, 1 aporphine, 1 *Withania* pyrazole) plus **6 signature adaptogen/longevity bioactives** (*Withania* steroidal lactones, *Rhodiola* diglycosides, *Astragalus* aglycone/isoflavan). Early-wave incumbents (berberine parent, withaferin A, salidroside, astragaloside IV) serve strictly as PK benchmarks.

All 15 entries passed **PubChem PUG REST** checks: `MW` `184.24–490.70` (gate `180–560`), `RotB` `0–8` (gate `<=9`), organic elements `{C,H,N,O}` only, single-component verified isomeric SMILES, and zero industrial dyes, plasticizers, or heavy metals. Local RDKit is unavailable in this environment, so **PAINS=0** was verified by explicit SMILES inspection (no catechol, pyrogallol, hydroquinone, quinone, rhodanine, azo, hydrazine, nitro, or Mannich motifs; guaiacols in jatrorrhizine/magnoflorine/isomucronulatol and the aromatic pyrazole in withasomnine are non-PAINS). **Excluded:** demethyleneberberine (`CID 363209`, catechol PAINS), herbacetin (`CID 5280544`, 7,8-catechol), withaferin A (C4-OH–activated covalent Michael acceptor), astragaloside IV (`MW 785.0`), somniferine (`MW 608.7`), isopelletierine (`MW 141.2`), and toxins (swainsonine, sanguinarine, chelerythrine, conessine).

## 2. Verified Compound Table (Wave 8, n = 15)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Dihydroberberine | 10217 | COC1=C(C2=C(C=C1)C=C3C4=CC5=C(C=C4CCN3C2)OCO5)OC | Berberis/OTC (GlucoVantage) | Q=0; 5x gut abs vs BBR (PMID:26174047); human 100 mg Cmax 3.76 vs B500 0.40 ng/mL (PMID:35010998) |
| Oxyberberine | 11066 | COC1=C(C2=C(C=C1)C=C3C4=CC5=C(C=C4CCN3C2=O)OCO5)OC | Coptis/Berberis gut metabolite | Q=0 lactam; low sol, ASD boosts PO PK; protein-bound, TLR4/Nrf2 (PMID:33524788, 38942824) |
| Canadine | 34458 | COC1=C(C2=C(CC3C4=CC5=C(C=C4CCN3C2)OCO5)C=C1)OC | Hydrastis/Berberis/Corydalis | Q=0 3° amine; higher PO exp vs BBR (PMID:38369273); Kp,brain ~2-4 (PMID:25747988) |
| Palmatine | 19009 | COC1=C(C2=C[N+]3=C(C=C2C=C1)C4=CC(=C(C=C4CC3)OC)OC)OC | Phellodendron/Coptis/Berberis | Q=+1; low PO F%, UGT/SULT metab (PMID:31051209); p300 IC50=1.05 uM (PMID:33045661) |
| Jatrorrhizine | 72323 | COC1=C(C2=C[N+]3=C(C=C2C=C1)C4=CC(=C(C=C4CC3)O)OC)OC | Berberis/Coptis/Tinospora | Q=+1 guaiacol; CYP3A1/2 & 2D2/UGT (PMID:22344858); hCYP3A4 IC50=2.1 uM (PMID:17994701) |
| Coptisine | 72322 | C1C[N+]2=C(C=C3C=CC4=C(C3=C2)OCO4)C5=CC6=C(C=C51)OCO6 | Coptis chinensis (Huanglian) | Q=+1, RotB=0; rat F=8.9%, t1/2=0.71 h, BBB+ (PMID:26228628); Cmax 44-67 ng/mL (PMID:27957743) |
| Epiberberine | 160876 | COC1=C(C=C2C(=C1)CC[N+]3=C2C=C4C=CC5=C(C4=C3)OCO5)OC | Coptis chinensis regioisomer | Q=+1; rat PO F=14.46%, Tmax ~0.4 h (PMID:29343943); LSD1 IC50=140 nM (PMID:33581557) |
| Magnoflorine | 73337 | C[N+]1(CCC2=CC(=C(C3=C2[C@@H]1CC4=C3C(=C(C=C4)OC)O)O)OC)C | Tinospora/Phellodendron/Coptis | Q=+1 aporphine; low F%, rapid elim; BBR co-dose boosts exp (PMID:31911246) |
| Withasomnine | 442877 | C1CC2=C(C=NN2C1)C3=CC=CC=C3 | Withania somnifera root | Q=0 pyrazole, TPSA 17.8; high passive/BBB pred.; PO PK unquantified (PMID:26306935) |
| Withanolide A | 11294368 | CC1=C(C(=O)O[C@H](C1)[C@@](C)([C@H]2CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3[C@H]5[C@H](O5)[C@@]6([C@@]4(C(=O)C=CC6)C)O)C)O)C | Withania somnifera root OTC | Q=0; high PPB; rat 25 mg/kg PO Cmax 48.0 ng/mL (PMID:30284738); human 0.1-49.5 ng/mL (PMID:39599622) |
| Withanone | 21679027 | CC1=C(C(=O)O[C@H](C1)[C@@H](C)[C@]2(CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3[C@H]5[C@H](O5)[C@@]6([C@@]4(C(=O)C=CC6)C)O)C)O)C | Withania somnifera extract | Q=0; rat F<15%, saturable; Cmax 60.5/116.3/91.6 ng/mL at 10/20/40 mg/kg (PMID:39793220) |
| Rosavin | 9823887 | C1[C@@H]([C@@H]([C@H]([C@@H](O1)OC[C@@H]2[C@H]([C@@H]([C@H]([C@@H](O2)OC/C=C/C3=CC=CC=C3)O)O)O)O)O)O | Rhodiola rosea 3% std. OTC | Polar diglycoside (XLogP -2.0, TPSA 158); rat IV/PO LC-MS/MS PK (PMID:31094215) |
| Rosarin | 10320370 | C1=CC=C(C=C1)/C=C/CO[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO[C@H]3[C@@H]([C@H]([C@@H](O3)CO)O)O)O)O)O | Rhodiola rosea root | Polar furanoside isomer (XLogP -1.4, RotB=8); colonic deglyc. expected (PMID:28911692) |
| Cycloastragenol | 13943286 | C[C@]12CC[C@@]34C[C@@]35CC[C@@H](C([C@@H]5[C@H](C[C@H]4[C@@]1(C[C@@H]([C@@H]2[C@]6(CC[C@H](O6)C(C)(C)O)C)O)C)O)(C)C)O | Astragalus membranaceus (TA-65) | Q=0 aglycone; >AS-IV PO/cochlear exp (PMID:42654154); CYP3A4 TDI KI=3.54 uM (PMID:42107731) |
| Isomucronulatol | 602152 | COC1=C(C(=C(C=C1)C2CC3=C(C=C(C=C3)O)OC2)O)OC | Astragalus membranaceus root | Q=0 isoflavan (XLogP 2.9, TPSA 68.2); liver anti-aging GSK-3b/Wnt (PMID:42611424) |

*Quaternary ions (`Q=+1`) are PubChem parent single-component cations (OTC products deliver chloride/botanical salts).*

## 3. Oral PK, Free-Concentration Math (`Cmax,u` vs `IC50`/`Kd`/`Ki`) & SAR
Because exact human unbound fractions (`fu`) were absent from retrieved primary abstracts (BBR/oxyberberine: protein-bound, `PMID:33524788`; WA: high PPB, `PMID:30284738`), `Cmax,u` is bracketed at `fu=0.05–0.20` using `nM = (ng/mL × 1000) / MW`:

| Compound (Dose/Species/Ref) | `Cmax` (ng/mL) | Total (nM) | `Cmax,u` (`fu` 0.05–0.20) | Target Potency (ChEMBL) | `Cmax,u/Pot` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| DHB 100 mg → BBR (human, `PMID:35010998`) | 3.76 | 11.2 | 0.56–2.24 nM | Epi-BBR LSD1 `IC50`=140 nM (`CHEMBL1197637`) | 0.004–0.016× |
| DHB 200 mg → BBR (human, `PMID:35010998`) | 12.0 | 35.7 | 1.78–7.13 nM | BBR Complex I (cell µM, `PMID:18285556`) | <0.01× |
| BBR 500 mg ref (human, `PMID:35010998`) | 0.40 | 1.19 | 0.06–0.24 nM | `AUC` 42.3 vs D100 284.4 ng·min/mL | 9.4× lower |
| Coptisine 30 mg/kg PO (rat, `PMID:27957743`) | 44.15 | 137.8 | 6.89–27.6 nM | Bcl-2 G4 `Kd`=350 nM (`CHEMBL362071`) | 0.020–0.079× |
| Canadine 150 mg/kg/d (rat brain, `PMID:25747988`) | 6.97* | 20.5* | — (brain tot.) | TF `IC50`=8.35 / α1A `Ki`=1,122 nM (`CHEMBL275097`) | 2.46× / 0.018× |
| Withanolide A 25 mg/kg PO (rat, `PMID:30284738`) | 48.04 | 102.1 | 5.10–20.4 nM | NF-κB/IL6 `IC50`=50 µM (`CHEMBL445041`) | 0.0001–0.0004× |
| Withanolide A human max (`PMID:39599622`) | 49.5 | 105.2 | 5.26–21.0 nM | Human range 0.1–49.5 ng/mL | High extract Δ |
| Withanone 20 mg/kg PO (rat, `PMID:39793220`) | 116.3 | 247.1 | 12.4–49.4 nM | Mpro `IC50`=1,800 nM (`CHEMBL516703`) | 0.007–0.027× |

*\*Total brain homogenate ng/g (≈ nM), not unbound `Cu,brain`.*

- **Berberine-class SAR & microbiome axis:** Neutral **DHB** (`CHEMBL11848`) exhibits **5× gut absorption** (`PMID:26174047`) and **9.4× higher human `Cmax` / 6.7× AUC** (D100 vs B500; pilot `n=5`, baseline `p=0.006`, `NCT05021341`, `PMID:35010998`); UHPLC-HRMS (`NCT06202157`, `PMID:38891813`) shows DHB boosts metabolites while micellar BBR retains more parent. **Oxyberberine** (`CHEMBL11531`) needs amorphous dispersion to overcome poor solubility (`PMID:38942824`). Quaternary **epiberberine** (`F=14.46%`, `PMID:29343943`) potently inhibits **LSD1** (`IC50=140 nM`, `PMID:33581557`); **palmatine** (`CHEMBL206106`) hits **p300 HAT** (`1.05 µM`, `PMID:33045661`) and **hAChE** (`1.70 µM`, `PMID:30701972`); **coptisine** (`F=8.9%`, `t1/2=0.71 h`, `PMID:26228628`; note `PMID:27957743` lists `mg/L·h` AUC, likely a typo for `µg/L·h` given `F=0.52–1.87%`) binds Bcl-2 G4 DNA (`Kd=350 nM`, `PMID:39213483`).
- **Botanical PK disconnect:** Low systemic `Cmax,u` reflects first-pass extraction, efflux, and tissue enrichment (e.g., *Astragalus* calycosin hepatic/plasma 212×, `PMID:29111489`). **Withanolide glycosides** substantially raise human total-withanolide `AUC` (`WS-35`, `PMID:40792075`; `Zenroot`, `PMID:40748423`). **Cycloastragenol** (`CHEMBL4171632`, `NCT02530255`, `PMID:25095809`, `PMID:41601951`) bypasses `astragaloside IV` poor permeability for superior plasma/cochlear exposure (`PMID:42654154`). **Isomucronulatol** (`CHEMBL6170972`) lowers `SA-β-Gal`, `p21`, `p16`, and SASP by inhibiting GSK-3β acetylation (`PMID:42611424`). **Rosavin** (`CHEMBL1083511`) and **rosarin** (`TPSA=158`) lack quantitative human `Cmax`/`F%`, marking a Wave-8 PK gap.

## 4. Safety, DDI Liabilities & Priorities
- **CYP / P-gp DDIs:** **Cycloastragenol** causes **time-dependent CYP3A4 inhibition** (`IC50=13.40 µM`, non-competitive `Ki=6.61 µM`, `KI=3.54 µM`, `kinact=0.028/min`) plus competitive CYP2E1 (`Ki=7.56 µM`) and CYP2C19 (`Ki=8.91 µM`) inhibition in HLMs (`PMID:42107731`). **Jatrorrhizine** (`CHEMBL251055`) inhibits hCYP3A4 (`IC50=2.1 µM`, `PMID:17994701`), and **coptisine** alters CYP1A2/2C11/3A1/P-gp (`PMID:37144948`). Monitor narrow-index CYP3A4 drugs.
- **Structural / toxicity flags:** Withanolide A/withanone are **PAINS=0** but carry ring-A enone + 5β,6β-epoxide (Brenk mild electrophile alert; rare ashwagandha DILI vigilance). *Fibraurea* extract (BBR/palmatine/jatrorrhizine) had rat `LD50>5,000 mg/kg` (`PMID:41498108`), though palmatine shows DNA binding (`PMID:31051209`) and BBR-class alkaloids displace bilirubin from albumin (`PMID:8513024`, avoid in neonates/pregnancy). **Magnoflorine** (`CHEMBL235428`) is broadly non-cytotoxic (`PMID:31911246`).
- **Next steps:** Quantify human `fu,p` and HLM clearance for DHB, oxyberberine, epiberberine, withasomnine, rosarin, and isomucronulatol; prioritize DHB, epiberberine, cycloastragenol, and isomucronulatol for target-engagement and CYP-DDI counterscreens.