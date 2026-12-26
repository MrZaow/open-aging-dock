<!-- task_key=otc_expansion:adaptogens_herbal_alkaloids:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 — Wave 7 OTC Expansion (`adaptogens_herbal_alkaloids`)

## 1. Scope & Hard-Constraint QA
Curated **15 edible/OTC adaptogen & longevity phytobioactives** across *Withania somnifera* (3), *Rhodiola rosea* (2), berberine-class protoberberines (6), and *Astragalus membranaceus* (4). For wave >= 7 non-redundancy, basic early-wave scaffolds (berberine, withaferin A, salidroside, astragaloside IV) are superseded by prodrugs, microbiota metabolites, true root alkaloids, regioisomers, and bioavailable aglycones.

**Live audit (NCBI `pccompound` + ChEMBL REST):**
- **15/15 PASS:** MW `184.24–490.70 Da` (`180–560`), RotB `0–7` (`<=9`), `covalentunitcount=1`, elements strictly `{C,H,N,O}`, 100% defined chiral centers.
- **Stereo/tautomer corrections:** Used true beta-D-glucoside **Rosavin** `CID 9823887` (`CAS 84954-92-7`), rejecting epimer `CID 6440755`; used canonical quaternary **Jatrorrhizine** `CID 72323` (`CAS 3621-38-3`), rejecting quinone-methide tautomer `CID 101593005`.
- **Exclusions:** Zero industrial dyes (C.I./FD&C/D&C), plasticizers, heavy metals, cyanogens, azo/nitro/rhodanine, quinones, or catechols (*calycosin*/*jatrorrhizine* contain *o*-methoxyphenol guaiacols, not catechols).

## 2. Verified Compound Table

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :---: | :--- | :--- | :--- |
| Withanolide A | 11294368 | `CC1=C(C(=O)O[C@H](C1)[C@@](C)([C@H]2CC[C@@H]3[C@@]2(CC[C@H]4[C@H]3[C@H]5[C@H](O5)[C@@]6([C@@]4(C(=O)C=CC6)C)O)C)O)C` | Withania somnifera root (ashwagandha) | Rat 500 mg/kg WSE: Cmax=7.283±3.341 ng/mL, Tmax=0.333 h (PMID:35268576); human WS-35 boosted total withanolide Cmax 5.62x & t1/2 5.18x (PMID:38144272). |
| Withasomnine | 442877 | `C1CC2=C(C=NN2C1)C3=CC=CC=C3` | Withania somnifera root (pyrazole alkaloid) | Neutral CNS-friendly (TPSA 17.8 A2, XLogP 2.2); passive absorption likely. Human LC-MS/MS PK uncharacterized (data gap). |
| Anaferine | 443143 | `C1CCN[C@H](C1)CC(=O)C[C@H]2CCCCN2` | Withania somnifera root (bis-piperidyl) | Dibasic ketone (TPSA 41.1 A2, XLogP 0.8); ionized gastric pH, jejunal uptake predicted. Absolute F% uncharacterized (data gap). |
| Rosin | 5280656 | `C1=CC=C(C=C1)/C=C/CO[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O` | Rhodiola rosea root (monosaccharide) | TPSA 99.4 A2, XLogP -0.1; more permeable than rosavin. Hydrolyzed by beta-glucosidase; human Cmax sparse (PMID:43174863). |
| Rosavin | 9823887 | `C1[C@@H]([C@@H]([C@H]([C@@H](O1)OC[C@@H]2[C@H]([C@@H]([C@H]([C@@H](O2)OC/C=C/C3=CC=CC=C3)O)O)O)O)O)O` | Rhodiola rosea root (disaccharide) | TPSA 158 A2, XLogP -2.0, HBD 6; poor passive uptake, delayed gut-flora deglycosylation (PMID:43174863, PMID:33103257). |
| Dihydroberberine | 10217 | `COC1=C(C2=C(C=C1)C=C3C4=CC5=C(C=C4CCN3C2)OCO5)OC` | Reduced prodrug of Berberis/Coptis BBR | Neutral (TPSA 40.2 A2); oxidized to BBR in enterocytes. Human 100 mg DHB: Cmax=3.76±1.4 vs 0.4±0.17 ng/mL for 500 mg BBR (9.4x, p=0.005; PMID:35010998). |
| Oxyberberine | 11066 | `COC1=C(C2=C(C=C1)C=C3C4=CC5=C(C=C4CCN3C2=O)OCO5)OC` | Gut-flora metabolite of berberine | Neutral 8-oxo lactam (TPSA 57.2 A2, XLogP 2.9); avoids quaternary charge, absorbed and protein-bound (PMID:31863867, PMID:33524788). |
| Palmatine | 19009 | `COC1=C(C2=C[N+]3=C(C=C2C=C1)C4=CC(=C(C=C4CC3)OC)OC)OC` | Phellodendron/Coptis/Berberis | Quaternary (q=+1, P-gp substrate). Rat 60 mg/kg alk. PO: F=10.98%, Cmax=0.91 mg/L, Tmax=35.2 min, t1/2=187 min (PMID:29098836). |
| Coptisine | 72322 | `C1C[N+]2=C(C=C3C=CC4=C(C3=C2)OCO4)C5=CC6=C(C=C51)OCO6` | Coptis chinensis / Berberis spp. | Rigid quaternary (RotB=0). Rat 50 mg/kg PO: F=8.9%, t1/2=0.71 h; IV crosses BBB slowly cleared; 17 metabolites (PMID:26228628). |
| Epiberberine | 160876 | `COC1=C(C=C2C(=C1)CC[N+]3=C2C=C4C=CC5=C(C4=C3)OCO5)OC` | Coptis chinensis rhizome | BBR regioisomer (q=+1, TPSA 40.8 A2). Low single-digit F, P-gp efflux, CYP demethylation, multi-peak matrix PK (PMID:33152460, PMID:43201960). |
| Jatrorrhizine | 72323 | `COC1=C(C2=C[N+]3=C(C=C2C=C1)C4=CC(=C(C=C4CC3)O)OC)OC` | Coptis/Berberis/Fibraurea | Guaiacol quaternary (q=+1, TPSA 51.8 A2). Rat 60 mg/kg alk. PO: F=43.90%, Cmax=0.70 mg/L, Tmax=47.8 min, t1/2=105.6 min (PMID:29098836). |
| Cycloastragenol | 13943286 | `C[C@]12CC[C@@]34C[C@@]35CC[C@@H](C([C@@H]5[C@H](C[C@H]4[C@@]1(C[C@@H]([C@@H]2[C@]6(CC[C@H](O6)C(C)(C)O)C)O)C)O)(C)C)O` | Astragalus membranaceus aglycone | Low aq. solubility (XLogP 4.4). Rat 10 mg/kg PO: F=25.70%, enterohepatic recirculation, Phase I/biliary clearance (PMID:27412909). |
| Formononetin | 5280378 | `COC1=CC=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O` | Astragalus membranaceus / red clover | Passive Caco-2 diffusion (TPSA 55.8 A2). Rat F=21.8% (ononin metabolite effective 21.7%), colonic uptake, glucuronidated (PMID:29504397). |
| Calycosin | 5280448 | `COC1=C(C=C(C=C1)C2=COC3=C(C2=O)C=CC(=C3)O)O` | Astragalus membranaceus root | Guaiacol isoflavone (BCS IV, TPSA 76 A2). Low free parent F; high intestinal/hepatic glucuronidation (PMID:33346681, PMID:42008873). |
| Isomucronulatol | 10380176 | `COC1=C(C(=C(C=C1)[C@H]2CC3=C(C=C(C=C3)O)OC2)O)OC` | Astragalus membranaceus root | (3R)-isoflavan (TPSA 68.2 A2, XLogP 2.9, RotB=3); good passive profile. Absolute F% uncharacterized (data gap; PMID:42611424). |

## 3. Quantitative Oral PK & Free-Concentration (`Cmax,u`) Math
Illustrative `fu` values are labeled where human PPB is unreported; `Cmax`, `F%`, and `IC50`/`Kd`/`Ki` are live-verified.

| Entry (`Source`) | Dose (Species) | `Cmax` (`ng/mL` / `nM`) | `fu` | `Cmax,u` (`nM`) | Potency Ref. | `Cmax,u/IC50` |
| :--- | :--- | :---: | :---: | :---: | :--- | :---: |
| BBR ex-DHB (`PMID:35010998`) | 100 mg PO×4 (Hu) | 3.76 / 11.18 | 0.10 | 1.12 | 1,000 nM AMPK ref. | 0.0011 |
| BBR ex-DHB (`PMID:35010998`) | 200 mg PO×4 (Hu) | 12.00 / 35.68 | 0.10 | 3.57 | 1,000 nM AMPK ref. | 0.0036 |
| BBR ex-BBR (`PMID:35010998`) | 500 mg PO×4 (Hu) | 0.40 / 1.19 | 0.10 | 0.12 | 1,000 nM AMPK ref. | 0.0001 |
| Palmatine (`PMID:29098836`) | 60 mg/kg alk. (Rat) | 910 / 2,582 | 0.20 | 516.5 | p300 `IC50=1,050 nM` | 0.49 |
| Palmatine (`PMID:29098836`) | 60 mg/kg alk. (Rat) | 910 / 2,582 | 0.20 | 516.5 | hAChE `IC50=1,700 nM` | 0.30 |
| Palmatine (`PMID:29098836`) | 60 mg/kg alk. (Rat) | 910 / 2,582 | 0.20 | 516.5 | AChE `36.6 uM` (`PMID:26760241`) | 0.014 |
| Withanolide A (`PMID:35268576`) | 500 mg/kg WSE (Rat) | 7.283 / 15.48 | 0.10 | 1.55 | ~1,000 nM neurite ref. | 0.0015 |

**Translational takeaway:** DHB raises human plasma BBR `Cmax` **9.4×** and `AUC0-120` **6.7×** (`284.4±115.9` vs `42.3±17.6 ng/mL×120 min`, *p*=0.04; `PMID:35010998`, `NCT05021341`, `NCT06202157`), yet systemic `Cmax,u` stays low-nM. In vivo activity likely derives from portal/hepatic extraction, enterocyte AMPK, microbiota conversion to **oxyberberine** (`PMID:31863867`, `PMID:33524788`), and P-gp inhibition in botanical matrices. High-dose rat palmatine reaches `Cmax,u/IC50` ~0.30–0.49 for **p300 HAT** (`CHEMBL3784`) and **hAChE** (`CHEMBL220`), though OTC human doses yield lower systemic levels.

## 4. Target Pharmacology, SAR & Clinical Notes
- **Epigenetic protoberberines (ChEMBL):** **Epiberberine** (`CHEMBL1197637`) inhibits **LSD1/KDM1A** (`CHEMBL6136`, `IC50=140 nM`, 4 records); **Palmatine** (`CHEMBL206106`) inhibits **p300** (`IC50=1,050 nM`), **hAChE** (`IC50=1,700 nM`), **LSD1** (`12,230 nM`); **Coptisine** (`CHEMBL362071`) binds Bcl2 **G4-DNA** (`CHEMBL3832742`, `Kd=350 nM`; KRAS `1,130 nM`).
- **Astragalus longevity axis:** **Cycloastragenol** (`CHEMBL4171632`) activates telomerase in human CD8+ T cells (`PMID:18981163`) and neurons/keratinocytes (`PMID:25095809`; `NCT02530255`, *n*=48, completed); **Formononetin** (`CHEMBL242341`) inhibits **HDAC6** (`CHEMBL1865`, `IC50=287.9 nM`) and binds **Bcl-2** (`CHEMBL4860`, `Ki=10 nM`); **Calycosin** (`CHEMBL241608`) binds **HMGB1** (`CHEMBL2311236`, `Kd=120 nM`, SPR); **Isomucronulatol** (`CHEMBL6170972`) attenuates hepatic senescence in D-gal mice via GSK-3β acetylation (`PMID:42611424`).
- **Ashwagandha & Rhodiola SAR:** **Withanolide A** (`CHEMBL445041`) drives neurite outgrowth (`PMID:15711595`). Its cyclic C2–C3 enone and C5–C6 β-epoxide are non-PAINS natural motifs (flagged only in strict Brenk filters; saturated comparator *2,3-dihydrowithaferin A*, `CID 15411208`, removes the A-ring enone). **Withasomnine** (`CID 442877`) and **anaferine** (`CID 443143`) add true root alkaloid diversity (`PMID:26306935`, `PMID:37410676`, `PMID:36762693`). **Rosin** (`CHEMBL4175856`) protects SH-SY5Y cells (`EC50=21 uM`, `CHEMBL614910`).

## 5. Safety, DDI & Gaps
- **HILI:** Rare ashwagandha cholestatic/mixed liver injury requires RUCAM vigilance (`PMID:42367407`, `PMID:42529606`).
- **DDIs:** Protoberberines inhibit **CYP2D6/3A4/2C9** & **P-gp** (`PMID:42653808`, `PMID:31051209`, `PMID:42398618`); caution with narrow-index drugs and pregnancy/neonates.
- **Phytoestrogens & PK gaps:** Monitor *formononetin/calycosin/isomucronulatol* in hormone-sensitive states; prioritize Caco-2/PPB/human micro-PK for *withasomnine*, *anaferine*, *rosin*, *rosavin*, *oxyberberine*, *epiberberine*, and *isomucronulatol*.

## 6. Verified IDs
`PMID:35010998`, `PMID:42398618`, `PMID:42653808`, `PMID:31863867`, `PMID:33524788`, `PMID:29098836`, `PMID:26228628`, `PMID:26760241`, `PMID:31051209`, `PMID:33152460`, `PMID:43201960`, `PMID:38144272`, `PMID:35268576`, `PMID:15711595`, `PMID:42367407`, `PMID:42529606`, `PMID:26306935`, `PMID:37410676`, `PMID:36762693`, `PMID:43174863`, `PMID:33103257`, `PMID:27412909`, `PMID:18981163`, `PMID:25095809`, `PMID:29504397`, `PMID:33346681`, `PMID:42008873`, `PMID:42611424`, `NCT05021341`, `NCT06202157`, `NCT02530255`.