<!-- task_key=otc_expansion:dietary_saponins_triterpenes:w7 | type=otc_expansion | verdict=OTC_BATCH_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 11 OTC Expansion — Wave 7 (`dietary_saponins_triterpenes`)

## 1. Rationale, Novelty & Exclusions
We curated **15 edible saponin aglycones & pentacyclic/tetracyclic triterpenes** spanning ginsenoside dammaranes (`n=2`), *Centella* asiaticoside aglycones (`n=2`), oleanolic derivatives (`n=5`), ursane isomers (`n=4`), and cycloartane/cucurbitane food sapogenins (`n=2`).

**Why aglycones:** Parent saponins fail `MW 180-560` and oral absorption—asiaticoside (CID `11954171`, MW `959.1`), madecassoside (CID `24825675`, `975.1`), astragaloside IV (CID `13943297`, `785.0`), Rb1 (CID `9898279`, `1109.3`), Rg1 (CID `441923`, `801.0`), mogroside V (CID `24721270`, `1287.4`), soyasaponin I (CID `122097`, `943.1`), hederacoside C (CID `11491905`, `1221.4`), Compound K (CID `9852086`, `622.9`), Rh2 (CID `119307`, `622.9`). Humans circulate asiatic/madecassic acids (not parent glycosides, PMID:35204098) and soyasapogenol B conjugates (PMID:32260066).

**Novelty & stereochemistry:** Common wave 1-5 cores (oleanolic/ursolic/betulinic/enone-bearing boswellic & glycyrrhetinic acids) are omitted. Natural C-20(S) PPD is **CID `11213350`** (PubChem plain `"Protopanaxadiol"` returns `(20R)` CID `9920281`). Zero industrial dyes (C.I./FD&C/D&C), plasticizers, heavy metals, or toxic quinone-methides/cucurbitacins.

## 2. Verified Compound Table (PubChem PUG REST)

| Name | PubChem_CID | SMILES | Source | Oral_PK_Note |
| :--- | :--- | :--- | :--- | :--- |
| Asiatic acid | 119034 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | *Centella asiatica* (asiaticoside aglycone) | Rat 20 mg/kg PO: Cmax 324.67 ng/mL, AUC 749.15 ug*h/L, t1/2 2.04 h (PMID:29357733); in human plasma post-CAP (PMID:35204098). |
| Madecassic acid | 73412 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(C[C@H]([C@@H]5[C@@]4(C[C@H]([C@@H]([C@@]5(C)CO)O)O)C)O)C)[C@@H]2[C@H]1C)C)C(=O)O` | *Centella asiatica* (madecassoside aglycone) | Low solubility; SNEDDS +8.47x Cmax/+4.01x AUC via lymph (PMID:37187996); in human plasma (PMID:35204098). |
| Maslinic acid | 73659 | `C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H](C3(C)C)O)O)C` | Olive fruit/pomace, jujube (2a-OH oleanolic) | Rat PO 50 mg/kg: F=5.13%, Tmax 0.51 h, Vp 63.6 L/70 kg (PMID:25045029). Human 30-120 mg PK; 60 mg RCT (PMID:37251961). |
| Corosolic acid | 6918774 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@H]1C)C)C(=O)O` | Banaba leaf, loquat (2a-OH ursolic) | Rat gastric abs. 20-40%, CYP1A2/3A4 metab. (PMID:31150656). Trials: NCT03813914, NCT03388762. |
| Hederagenin | 73299 | `C[C@]12CC[C@@H]([C@@]([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)C)(C)CO)O` | Quinoa hull, *Hedera helix* (23-OH oleanolic) | Low F, CSF-detectable in rats (PMID:21680262); LLOQ 0.32 ng/mL (PMID:27465077). OATP1B3 Ki 680 nM (PMID:23571415). |
| (20S)-Protopanaxadiol | 11213350 | `CC(=CCC[C@@](C)([C@H]1CC[C@@]2([C@@H]1[C@@H](C[C@H]3[C@]2(CC[C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)C)O)C)O)C` | *Panax ginseng* (Rb1/Rd/Rg3 aglycone) | Rat DS 75 mg/kg PO: F=48.12%, Cmax 1.04 ug/mL, Tmax 1.82 h, t1/2 6.25 h (PMID:23391424). SMEDDS ~3x F (PMID:26084568). |
| (20S)-Protopanaxatriol | 11468733 | `CC(=CCC[C@@](C)([C@H]1CC[C@@]2([C@@H]1[C@@H](C[C@H]3[C@]2(C[C@@H]([C@@H]4[C@@]3(CC[C@@H](C4(C)C)O)C)O)C)O)C)O)C` | *Panax ginseng* (Rg1/Re/Rg2 aglycone) | Rat DS 75 mg/kg PO: F=3.69%, Cmax 0.13 ug/mL, t1/2 0.80 h; 40% acid deg. pH 1.2 (PMID:23391424). |
| Cycloastragenol | 13943286 | `C[C@]12CC[C@@]34C[C@@]35CC[C@@H](C([C@@H]5[C@H](C[C@H]4[C@@]1(C[C@@H]([C@@H]2[C@]6(CC[C@H](O6)C(C)(C)O)C)O)C)O)(C)C)O` | *Astragalus membranaceus* (AS-IV aglycone) | Rat 10 mg/kg PO: F=25.70% (PMID:27412909); HLM 8.2% left/30 min (PMID:20877137). NCT02530255. |
| Soyasapogenol B | 115012 | `C[C@]12CC[C@@H]([C@]([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(C[C@H]5O)(C)C)C)C)C)(C)CO)O` | Soybean/legumes (soyasaponin aglycone) | Rat PO F>60%, Tmax ~2 h (PMID:36615477). Human soy meal 3 h: 48.5-103.2 ng/mL (PMID:32260066). |
| Mogrol | 14525327 | `C[C@H](CC[C@H](C(C)(C)O)O)[C@H]1CC[C@@]2([C@@]1(C[C@H]([C@@]3([C@H]2CC=C4[C@H]3CC[C@@H](C4(C)C)O)C)O)C)C` | Monk fruit (mogroside V aglycone) | Rat 5 mg/kg PO: F=10.3+/-2.15%, t1/2 2.41+/-0.11 h (PMID:27884874). |
| Arjunolic acid | 73641 | `C[C@@]12CC[C@@H]3[C@@]([C@H]1CC=C4[C@]2(CC[C@@]5([C@H]4CC(CC5)(C)C)C(=O)O)C)(C[C@H]([C@@H]([C@@]3(C)CO)O)O)C` | *Terminalia arjuna* bark OTC (2a,3b,23-triOH) | Limited direct PK; rat acute oral 2,000 mg/kg safe (PMID:31772835). |
| Tormentic acid | 73193 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(C[C@H]([C@@H](C5(C)C)O)O)C)C)[C@@H]2[C@]1(C)O)C)C(=O)O` | Strawberry/loquat/rosehip (2a,19a-diOH ursolic) | Low solubility; limited human PK; oral efficacy in MAFLD mice (PMID:42565737). |
| Pomolic acid | 382831 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@]1(C)O)C)C(=O)O` | Apple peel, rosemary, loquat (19a-OH ursolic) | Rat PO extract: bimodal (0.5/4-5 h), Tmax 1.4-1.6 h, t1/2 7.3-11 h (PMID:36080179). |
| Erythrodiol | 101761 | `C[C@]12CC[C@@H](C([C@@H]1CC[C@@]3([C@@H]2CC=C4[C@]3(CC[C@@]5([C@H]4CC(CC5)(C)C)CO)C)C)(C)C)O` | EVOO/pomace olive oil (oleanane-3b,28-diol) | XLogP 7.6, micellar abs.; Phase 2 NCT07422051 & prodromal AD NCT07847944. |
| Uvaol | 92802 | `C[C@@H]1CC[C@@]2(CC[C@@]3(C(=CC[C@H]4[C@]3(CC[C@@H]5[C@@]4(CC[C@@H](C5(C)C)O)C)C)[C@@H]2[C@H]1C)C)CO` | EVOO, rosemary, sage (ursane-3b,28-diol) | XLogP 7.4, low native F; nanocarrier study (PMID:40757268). |

## 3. Chemical Gates & SAR
All 15 pass: `MW 442.7-504.7` (`180-560`), `RotB 1-5` (`<=9`), `{C,H,O}` only, full isomeric SMILES (`13-21` `@`/`@@`), `HBD 2-5`, `HBA 2-6`, `TPSA 40.5-118 A^2`, `XLogP 4.4-7.6`. Without local `rdkit`, programmatic checks confirmed zero `N/S/P/halogens`, aromatics, catechols, quinones, aldehydes, rhodanines, or non-acid carbonyls/enones (`PAINS=0`). **SAR:** `2a-OH` (maslinic/corosolic) unlocks `AKR1B10` (`630 nM`) and `TGR5`/`11b-HSD1`; `23-OH` (hederagenin/arjunolic) adds `OATP1B` interaction; `C-28` diols (`erythrodiol`/`uvaol`) maximize lipophilicity (`XLogP 7.4-7.6`).

## 4. Target Engagement (ChEMBL/UniProt) & `Cmax,u` Math
Verified human data (excluding `EC50=0.0 nM` artifacts in `CHEMBL1156761`):

| Compound | ChEMBL | Target (UniProt) | Potency | Ref |
| :--- | :--- | :--- | :--- | :--- |
| Asiatic acid | CHEMBL404313 | AKR1B10 (`O60218`) | IC50 5,900 nM | PMID:21561086 |
| Madecassic acid | CHEMBL481854 | PTP1B (`P18031`) | IC50 12,380 nM | PMID:18707891 |
| Maslinic acid | CHEMBL201515 | AKR1B10 (`O60218`); PTP1B | IC50 630; 5,930 nM | PMID:21561086; CHEMBL1154642 |
| Corosolic acid | CHEMBL391533 | TGR5 (`Q8TDU6`); 11b-HSD1 (`P28845`) | EC50 500; IC50 810 nM | PMID:38691888; PMID:20100662 |
| Hederagenin | CHEMBL486400 | OATP1B3 (`Q9NPD5`); OATP1B1 (`Q9Y6L6`) | Ki 680; 2,110 nM | PMID:23571415 |
| (20S)-PPD | CHEMBL375563 | PTP1B (`P18031`) | IC50 23,600 nM | PMID:23177789 |
| (20S)-PPT | CHEMBL255683 | MDA-MB-231 (`CHEMBL400`) | IC50 12,200 nM | CHEMBL3351753 |
| Cycloastragenol | CHEMBL4171632 | A549; EpSC repair | IC50 1,542; 300 nM | CHEMBL4138079; PMID:31930133 |
| Soyasapogenol B | CHEMBL1762007 | A549 (`CHEMBL392`) | IC50 2,104 nM | PMID:28482219 |
| Mogrol | CHEMBL1829226 | AMPK a2b1g1 (`P54646`/`P54619`/`Q9Y478`) | EC50 3,000 nM | PMID:31744674 |
| Arjunolic acid | CHEMBL464466 | PTP1B (`P18031`); 5-LOX (`P09917`) | Ki 8,300; IC50 42,000 nM | CHEMBL5729725; CHEMBL4414666 |
| Tormentic acid | CHEMBL239077 | SENP1 (`Q9P0U3`) | IC50 4,300 nM | PMID:35500202 |
| Pomolic acid | CHEMBL486986 | PTP1B; SENP1 (`Q9P0U3`) | IC50 3,900; 5,100 nM | PMID:18798681; PMID:35500202 |
| Erythrodiol | CHEMBL400074 | PTP1B (`P18031`) | IC50 9,600 nM | PMID:25264584 |
| Uvaol | CHEMBL399873 | PTP1B (`P18031`) | Ki 2,500; IC50 15,600 nM | CHEMBL5729725; PMID:18798681 |

**Free-concentration math** (illustrative `fu=0.01-0.05` sensitivity bounds for `XLogP 4.4-7.6` amphiphiles; measured human `fu` unpublished):
- **Asiatic acid** (rat 20 mg/kg, PMID:29357733): `324.67 ng/mL = 664.4 nM` -> `Cmax,u = 6.64-33.22 nM` (`0.0011-0.0056x` vs AKR1B10 `5,900 nM`; `0.113x` total).
- **(20S)-PPD** (rat DS 75 mg/kg, PMID:23391424): `1,040 ng/mL = 2,257.4 nM` -> `Cmax,u = 22.57-112.87 nM` (`0.0010-0.0048x` vs PTP1B `23,600 nM`).
- **(20S)-PPT** (rat DS 75 mg/kg, PMID:23391424): `130 ng/mL = 272.7 nM` -> `Cmax,u = 2.73-13.64 nM` (`0.0002-0.0011x` vs `12,200 nM`).
- **Soyasapogenol B** (human 3 h, PMID:32260066): `48.5-103.2 ng/mL = 105.7-225.0 nM` -> `Cmax,u = 1.06-11.25 nM` (`0.0005-0.0053x` vs `2,104 nM`).
- **Target parity (`fu=1%`)** demands total `Cmax` of `30 uM` (cycloastragenol), `50 uM` (corosolic TGR5), `63 uM` (maslinic AKR1B10), `68 uM` (hederagenin OATP1B3), and `300 uM` (mogrol AMPK). Oral efficacy instead relies on **GI/portal exposure** (TGR5, PPT gut mucin PMID:42112117), **active metabolites** (`25OH-PPT` `1.52 uM` vs PPT `40.34 uM`, PMID:42719344), **enterohepatic recycling**, and **SNEDDS/SMEDDS** lymphatic uptake.

## 5. Safety, DDIs & Formulation
- **DDIs:** Hederagenin inhibits `OATP1B3`/`1B1` (Ki `680`/`2,110 nM`, PMID:23571415; high-dose statin caution). Glycyrrhizin cuts asiatic acid `Cmax` `-31.8%` (`324.67->221.33 ng/mL`) and `AUC` `-33.8%` (`749.15->496.12 ug*h/L`, PMID:29357733). Corosolic acid hits `CYP1A2/3A4` (PMID:31150656). PPD (70 mg/kg BID, mice) raises calcitriol `AUC +35%`, `Cmax +41%` (PMID:30654110).
- **Safety & gaps:** *Centella* Phase 1 (`2-4 g`, PMID:35204098), maslinic RCT (`30-60 mg/d`, `n=69`, PMID:37251961), and arjunolic rat acute oral (`2,000 mg/kg`, PMID:31772835) show favorable tolerability. Enteric lipid/SNEDDS delivery mitigates PPT gastric degradation (`40%`, pH 1.2) and poor solubility; human `Cmax`/`fu` remain gaps for arjunolic, tormentic, pomolic, mogrol, and uvaol.