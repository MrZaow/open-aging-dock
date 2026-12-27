<!-- task_key=otc_expansion:otc_topical_oral_repurposing:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# Tier 11 OTC Expansion — `otc_topical_oral_repurposing` (Wave 7)

## 1. Scope & Compliance Gate
15 non-redundant OTC pharmacy actives, dermonutraceuticals, phytobioactives, and safe endogenous metabolites with dual topical/oral human safety history (zero C.I./FD&C/D&C dyes, plasticizers, packaging additives, toxins, or heavy metals). **PubChem PUG REST** + **RDKit** (`FilterCatalogs.PAINS`) confirm **15/15 strict pass**: elements `{C,H,N,O,S}`, `MW` **188.22–488.71 Da** (180–560), `RotB` **0–8** (≤9 on PubChem & RDKit), **`PAINS=0`** (**9/15** zero Brenk alerts).

## 2. Curated Wave-7 Compound Batch

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Azelaic acid | 2266 | C(CCCC(=O)O)CCCC(=O)O | Endogenous C9 diacid; cereals; 15% gel/20% cream | Topical BID ≥8 wk: plasma 42–63.1 ng/mL (0.22–0.34 µM) within endogenous vehicle 24.0–90.5 ng/mL; renal excretion unchanged (FDA `0b5ab22e-c78a-4429-9a76-a4ba2d11fcde`). Oral 10–15 g/d tolerated (PMID:6103442). |
| Dexpanthenol | 131204 | CC(C)(CO)[C@H](C(=O)NCCCO)O | OTC topical Bepanthen / oral B5 provitamin | Converted to pantothenic acid/CoA for barrier-lipid repair (PMID:19753737, PMID:28503966); modulates wound genes in vivo (PMID:22759998). |
| L-Ergothioneine | 5351619 | C[N+](C)(C)[C@@H](CC1=CNC(=S)N1)C(=O)[O-] | Edible mushrooms; oral & topical thione | Active SLC22A4/OCTN1 uptake (195 µL/min/mg; PMID:15795384), <4% urinary loss (PMID:27488221); 25 mg/d×7 d raises plasma, no TMAO spike (PMID:42510550). |
| Enoxolone | 10114 | C[C@]12CC[C@](C[C@H]1C3=CC(=O)[C@@H]4[C@]5(CC[C@@H](C([C@@H]5CC[C@]4([C@@]3(CC2)C)C)(C)C)O)C)(C)C(=O)O | Licorice aglycone; topical ≤2% & oral metabolite | Gut β-glucuronidase product of glycyrrhizin; tight HSA site-I binding, biliary excretion (PMID:16412649, PMID:17613133). |
| Asiatic acid | 119034 | C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O | *Centella asiatica* triterpene (Madecassol) | Lipophilic aglycone (XLogP 5.7) from gut glycoside cleavage; poor solubility limits human exposure (PMID:30233358, PMID:43039345). |
| Silibinin | 31553 | COC1=C(C=CC(=C1)[C@@H]2[C@H](OC3=C(O2)C=C(C=C3)[C@@H]4[C@H](C(=O)C5=C(C=C(C=C5O4)O)O)O)CO)O | Milk thistle flavonolignan; liver & skin | 130 mg silymarin RCT: micellar LMM Cmax 74.4–288.3 ng/mL (154–598 nM, 18.9×) vs STD 1.9–30.7 ng/mL (3.9–63.6 nM); Tmax 0.5 vs 2.5 h (PMID:40733088). |
| Glabridin | 124052 | CC1(C=CC2=C(O1)C=CC3=C2OC[C@H](C3)C4=C(C=C(C=C4)O)O)C | *G. glabra* isoflavan; brightener & oral LFO | Human LFO 300–1200 mg: Tmax ~4 h, t1/2 ~10 h, SS <2 wk (PMID:17634165). Rat 10 mg/kg PO Cmax 87 nM (std)/145 nM (LFO), t1/2 8.2–8.5 h (PMID:17934243). |
| Urolithin A | 5488186 | C1=CC2=C(C=C1O)C(=O)OC3=C2C=CC(=C3)O | Pomegranate/walnut postbiotic (Mitopure) | Oral 500–1000 mg/d safe/bioavailable 4 wk–4 mo (PMID:32694802, PMID:35050355); circulates mainly as conjugates vs active aglycone (PMID:42812264). |
| S-Equol | 91469 | C1[C@H](COC2=C1C=CC(=C2)O)C3=CC=C(C=C3)O | Soy daidzein `(3S)` postbiotic isoflavan | Oral t1/2 7–10 h (10 mg BID; PMID:25692726). Soy milk yields serum 10.3–139 nM (2.5–33.6 µg/L) in producers (PMID:16857839). |
| N-Acetyl-D-glucosamine | 439174 | CC(=O)N[C@@H]1[C@H]([C@@H]([C@H](OC1O)CO)O)O | Endogenous hyaluronan aminosugar; OTC | Polar neutral sugar (XLogP -1.7); chitin-free fermented oral OTC linked to glucosamine pool (PMID:40806074, PMID:40424515). |
| L-Carnosine | 439224 | C1=C(NC=N1)C[C@@H](C(=O)O)NC(=O)CCN | Endogenous β-Ala-L-His dipeptide | Cleaved by serum CNDP1 (PMID:16554972, PMID:41901174). Oral ≤10 g safe; Tmax <1 h, minimal >4 h; 5 g BID safe 4 wk (PMID:40647235). |
| alpha-Bisabolol | 1549992 | CC1=CC[C@@H](CC1)[C@@](C)(CCC=C(C)C)O | Chamomile GRAS flavorant; topical active | Lipophilic alcohol (XLogP 3.8, TPSA 20.2); FDA-permitted additive & permeation enhancer (PMID:14506058, PMID:35405982). |
| Salidroside | 159278 | C1=CC(=CC=C1CCO[C@H]2[C@@H]([C@H]([C@@H]([C@H](O2)CO)O)O)O)O | *Rhodiola rosea* phenylethanoid glycoside | Hydrophilic glycoside limits uptake (PMID:24573250); rat IV t1/2 ~1 h, Vd 2.0–2.6 L/kg, 53.7% urine 48 h; →tyrosol (PMID:24043591, PMID:43163833). |
| Hesperetin | 72281 | COC1=C(C=C(C=C1)[C@@H]2CC(=O)C3=C(C=C(C=C3O2)O)O)O | Citrus flavanone aglycone (non-catechol) | 135 mg PO fasted (n=6): Cmax 825.78±410.63 ng/mL (2,731.8 nM total), Tmax 4.0 h, t1/2 3.05 h, urine 3.26% (PMID:17047689); OJ 0.14–2.2 µM (PMID:43176240). |
| Phloretin | 4788 | C1=CC(=CC=C1CCC(=O)C2=C(C=C(C=C2O)O)O)O | Apple dihydrochalcone (phloridzin aglycone) | Rapid conjugation; AppleCOR (n=62): 24 h urine 0.1–6.94% (~70× variance), 74% glucuronide (PMID:37933196); topical UV protection (PMID:19146606). |

Stereochem verified: `Equol` `91469` = `(3S)`; `alpha-Bisabolol` `1549992` = `(2R,1'R)` levomenol.

## 3. Properties, Alerts & Human Targets

| Compound | MW | RotB | XLogP/TPSA | PAINS/Brenk | ChEMBL | Human Target / Potency (UniProt) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Azelaic acid | 188.22 | 8/8 | 1.6 / 74.6 | 0/1 | CHEMBL1238 | Ph4 topical; rosacea RCT (PMID:14623704) |
| Dexpanthenol | 205.25 | 6/6 | -0.9 / 89.8 | 0/1 | CHEMBL1200979 | Ph4; barrier repair (`NCT05699122`) |
| L-Ergothioneine | 229.30 | 3/4 | 0.3 / 96.3 | 0/2 | CHEMBL4303270 | SLC22A4 (`Q9H015`) substrate |
| Enoxolone | 470.69 | 1/1 | 6.4 / 74.6 | 0/0 | CHEMBL230006 | 11β-HSD2 (`P80365`) IC50 1.2 nM; 11β-HSD1 (`P28845`) 8.6 nM; OATP1B1 (`Q9Y6L6`) Ki 290 nM |
| Asiatic acid | 488.71 | 2/2 | 5.7 / 98.0 | 0/1 | CHEMBL404313 | AKR1B10 / GABA-A IC50 5.9 µM |
| Silibinin | 482.44 | 4/4 | 2.4 / 155 | 0/0 | CHEMBL9509 | OATP1B3 Ki 3.27 µM; OATP1B1 (`Q9Y6L6`) 3.37 µM; CYP2C9 5.0 µM |
| Glabridin | 324.38 | 1/1 | 3.9 / 58.9 | 0/0 | CHEMBL480477 | Tyrosinase (`P14679`) IC50 90 nM; CYP3A4 (`P08684`) Ki 7.0 µM |
| Urolithin A | 228.20 | 0/0 | 2.3 / 66.8 | 0/2 | CHEMBL1836264 | PDE IC50 14.2 µM; `NCT03283462` |
| S-Equol | 242.27 | 1/1 | 3.0 / 49.7 | 0/0 | CHEMBL198877 | ERβ (`Q92731`) Ki 0.73 nM (PMID:15883431) / 16 nM (PMID:15018930); IC50 5.57 µM |
| N-Acetyl-D-glucosamine | 221.21 | 2/2 | -1.7 / 119 | 0/0 | CHEMBL447878 | Ph2; chondrocyte iNOS/COX-2 (PMID:11290798) |
| L-Carnosine | 226.24 | 6/6 | -4.0 / 121 | 0/0 | CHEMBL242948 | Ph3; CNDP1 (`Q96KN2`) substrate (PMID:16046297) |
| alpha-Bisabolol | 222.37 | 4/4 | 3.8 / 20.2 | 0/1 | CHEMBL1096927 | α7-nAChR IC50 3.1 µM; STAT3 73 µM |
| Salidroside | 300.31 | 5/5 | -0.6 / 120 | 0/0 | CHEMBL465208 | MAO-B (`P27338`) IC50 810 nM; COX-1 72 µM |
| Hesperetin | 302.28 | 2/2 | 2.4 / 96.2 | 0/0 | CHEMBL399121 | CA7 (`P43166`) Ki 3.3 nM; CA4 102.1 nM; DPP-4 (`P27487`) IC50 280 nM |
| Phloretin | 274.27 | 4/4 | 2.6 / 98.0 | 0/0 | CHEMBL45068 | ER (`P03372`) IC50 300 nM; MCT1 (`P53985`) 2.57 µM; aromatase 2.60 µM |

*RotB = PubChem/RDKit. Benign Brenk flags: aliphatic chain (Azelaic, Dexpanthenol), quat-N/thione (Ergothioneine), isolated alkene (Asiatic acid, Bisabolol), coumarin/PAH (Urolithin A); **all 15 pass `PAINS=0`**.*

## 4. Free-Concentration PK Analysis (`Cmax,u` vs `IC50`/`Ki`)
Per exposure-equivalence standards (PMID:43176240), conjugated total `Cmax` is separated from free aglycone `Cmax,u`; `f_u` bands are modeled scenarios where human `f_u` was absent in retrieved abstracts:
- **Hesperetin (135 mg PO, PMID:17047689):** Total `Cmax 2,731.8 nM`, >99% conjugated (PMID:20100371, PMID:43176240). At `f_u,eff=0.5–1%`: **`Cmax,u=13.7–27.3 nM`** (**4.1–8.3× CA7 `Ki`** 3.3 nM; 0.13–0.27× CA4; 0.05–0.10× DPP-4). OJ (0.14–2.2 µM total) → 1.4–22.0 nM free.
- **Silibinin (130 mg, PMID:40733088):** LMM `Cmax 154.2–597.6 nM` (STD 3.9–63.6 nM; krill-oil +15.08×, PMID:41583423). At upper LMM, `f_u=0.05–0.10`: **`Cmax,u=29.9–59.8 nM`** (0.009–0.018× OATP1B1 `Ki` 3.37 µM; 0.006–0.012× CYP2C9 `Ki` 5.0 µM): low systemic DDI risk.
- **S-Equol (dietary, PMID:16857839):** Serum `10.3–139 nM`; at `f_u=0.05`: **`Cmax,u=0.52–6.95 nM`** (**0.71–9.52× ERβ `Ki`** 0.73 nM, PMID:15883431; 0.03–0.43× `Ki` 16 nM, β/α=13× vs R-equol ERα 50 nM, PMID:15018930).
- **Glabridin (rat 10 mg/kg PO, PMID:17934243):** Aglycone `Cmax 87 nM` (std)/`145 nM` (LFO = 1.61× tyrosinase `IC50` 90 nM total, 0.08× at `f_u=0.05`: 7.2 nM), favoring **topical delivery**; CYP3A4 `Ki` 7.0 µM = 0.02× total.
- **Enoxolone (HSA-bound, PMID:16412649):** At hypothetical 100 ng/mL (212.5 nM) and `f_u=0.001–0.01`: `Cmax,u=0.21–2.12 nM` (**0.18–1.77× 11β-HSD2 `IC50` 1.2 nM**), explaining pseudohyperaldosteronism.
- **Azelaic acid (FDA label):** Topical plasma 0.22–0.34 µM overlaps vehicle (0.13–0.48 µM).

## 5. Safety, DDI & Repurposing Notes
- **Enoxolone:** Glycyrrhizic acid oral NOEL **2 mg/kg/d** (8 wk, n=39; CIR, PMID:17613133); excess suppresses RAAS/BP via 11β-HSD2, unlike 18α-epimer (inactive ≤20 µM; PMID:43028232). Topical ≤2% safe.
- **Glabridin:** Whole licorice BP risk outweighs hsCRP benefit (PMID:42771606); topical 0.5% blocks UVB pigmentation (PMID:9870547).
- **L-Carnosine:** Primate CNDP1 (`Q96KN2`) rapidly clears oral carnosine; doses >10 g trigger 77% AE (PMID:40647235); topical bypasses CNDP1.
- **Pure Actives:** Isolated **alpha-bisabolol** avoids chamomile ophthalmic allergy (EMA; PMID:40421213); fermented GlcNAc avoids shrimp allergy (PMID:40424515). Rare pantothenate contact allergy (PMID:42514853).
- **Topical Wins:** Azelaic acid is pregnancy-favorable (PMID:43175529); phloretin+ferulic+Vit C blunts 5× MED UV damage (PMID:19146606); **Urolithin A** aglycone protects fibroblasts via NRF2/mitophagy (PMID:35567884) and differs from its 3-glucuronide (PMID:42812264).

*Verified NCTs:* `NCT03283462`, `NCT03464500`, `NCT05699122`, `NCT01493687`, `NCT04872946`. *Reviews:* PMID:1712709, PMID:12113650, PMID:33013406, PMID:24894548.