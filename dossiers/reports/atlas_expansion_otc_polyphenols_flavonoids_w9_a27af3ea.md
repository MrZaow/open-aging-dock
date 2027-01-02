<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w9 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 9 Expansion — Novel Dietary Polyphenols, Flavanones, Anthocyanidins & Plant Stilbenes

All 12 OTC candidates were selected to avoid duplicates in the 40-item `existing_sample` (e.g., Oligonol, Avenanthramides, Dihydromyricetin, Eriocitrin/Eriomin, Glavonoid, Delphinol, Morosil, Ashitaba chalcones, *Terminalia bellerica*) and common atlas staples (e.g., plain resveratrol, quercetin, curcumin, EGCG, hesperidin, berberine). Every PubMed PMID below was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi` XML abstracts).

### Coverage by Polyphenol Subclass & Evidence Summary

1. **Plant Stilbenes (Dimers & Hydroxystilbenes)**
   - **Melinjo Seed Extract (Gnetin C Stilbene Dimer)** (`PMID: 32152335`, *Sci Rep* 2020): DB-RCT in 42 healthy young adults (150 or 300 mg/day for 14 days) linking 300 mg/day to an elevated HMW/total adiponectin ratio via *DsbA-L*, especially in `rs191776` G/T or T/T carriers. (Distinct from monomer resveratrol; note a smaller pilot with purified gnetin C, `PMID: 31234376`, n=12, reported NK-cell upregulation alongside reductions in uric acid, LDL, HDL, and adiponectin.)
   - **Rhaponticin (Siberian Rhubarb ERr 731)** (`PMID: 16894335`, *Menopause* 2006): Multicenter Phase III DB-RCT in 109 perimenopausal women over 12 weeks showing significant MRS II total and symptom reductions (P < 0.0001), fewer hot flushes, improved QoL (P < 0.05), and no endometrial safety differences vs placebo.

2. **Flavanones (Bioavailable & Prenylated Forms)**
   - **Alpha-Glucosyl Hesperidin (G-Hesperidin)** (`PMID: 42463117`, *Clin Transl Gastroenterol* 2026): Multicenter open-label RCT in 71 PBC patients (500 or 1,000 mg/day, 24 weeks) showing a 6.2% GGT reduction at 1,000 mg/day with no treatment-related adverse events; standalone G-Hsp beverage also mitigated prolonged-sitting ankle swelling in `PMID: 34248662` (*Front Physiol* 2021, n=6, P = 0.004).
   - **8-Prenylnaringenin (Hop Prenylflavanone)** (`PMID: 16934044`, *Br J Clin Pharmacol* 2006): DB-RCT dose-escalation PK study (50, 250, 750 mg single oral doses; 3 groups of 8 postmenopausal women) demonstrating dose-linear exposure, enterohepatic recirculation, good tolerability, and a 16.7% drop in serum LH at 750 mg.

3. **Marine Phlorotannins & Ellagitannins**
   - **Dieckol-Rich Ecklonia cava Phlorotannin Extract** (`PMID: 25608849`, *Food Funct* 2015): 12-week DB-RCT in 80 pre-diabetic adults (AG-dieckol 1,500 mg/day) reducing postprandial glucose vs placebo with normal safety labs and no significant adverse events.
   - **French Oak Wood Extract (Robuvit Roburins)** (`PMID: 32230721`, *Nutrients* 2020): 4-week DB-RCT pilot (300 mg/day; ≥40% ellagitannins) improving SF-36 general/mental health while lowering oxidative stress and MMP-9 activity post-hysterectomy.

4. **Oligomeric Procyanidins & Methylated Flavanols**
   - **Unripe Apple Procyanidin Extract (Applephenon)** (`PMID: 28505543`, *Diabetes Res Clin Pract* 2017): 12-week DB-RCT in 65 adults (FPG 100–125 mg/dL, 600 mg/day) blunting 30-min post-75g OGTT glucose excursion vs placebo (164.0 vs 194.7 mg/dL in the high-normal/borderline subgroup, p < 0.05).
   - **O-Methylated EGCG (Benifuuki Green Tea Catechin)** (`PMID: 24561771`, *Allergol Int* 2014): DB-RCT in 51 adults with seasonal pollinosis comparing Benifuuki vs Yabukita tea (lacking O-methylated EGCG), significantly lowering nasal/ocular symptom-medication scores and eosinophil increases.

5. **Anthocyanidin-Rich Extracts**
   - **Black Soybean Seed Coat Extract (C3G Anthocyanins)** (`PMID: 40501501`, *Food Sci Nutr* 2025): 12-week DB-RCT (n=64 randomized) improving morning sleepiness, sleep-onset latency, and palmar skin temperature with no adverse events (also endothelial aging findings in `PMID: 38294791`).
   - **Purple Sweet Potato Anthocyanin Extract** (`PMID: 27530473`, *Eur J Clin Nutr* 2017): 8-week DB-RCT pilot in 40 healthy Caucasians with borderline hepatitis lowering day-43 GGT (P = 0.038), AST (P = 0.045), and ALT (P = 0.037) vs placebo.

6. **Phenylethanoid Glycosides & C-Glucosyl Xanthones**
   - **Lemon Verbena Polyphenol Extract (Aloysia citrodora)** (`PMID: 38794761`, *Nutrients* 2024): 90-day DB-RCT (n=71) improving PSQI total score (p = 0.008), actigraphy sleep metrics (p = 0.001), and nocturnal melatonin (p = 0.048).
   - **Soluble Mango Leaf Extract (Zynamite S, Mangiferin)** (`PMID: 40284006`, *Pharmaceuticals* 2025): DB-RCT crossover (n=119; acute 100/150 mg) improving processing speed, cognitive flexibility, and mood subscales over 5 h.

### Notes on Excluded Candidates
Mangosteen xanthone (`PMID: 19807152`) was excluded because the tested beverage combined green tea, aloe vera, and multivitamins. *Cornus mas* (`PMID: 38107130`) was deferred due to an apparent label discrepancy in the abstract text.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Melinjo Seed Extract (Gnetin C Stilbene Dimer)",
      "pmid": "32152335",
      "rationale": "Resveratrol-dimer-rich polyphenol extract from Gnetum gnemon seeds. In a 14-day double-blind RCT in 42 healthy young adults (Sci Rep 2020), 300 mg/day increased the HMW/total adiponectin ratio in relation to DsbA-L regulation, particularly"
    },
    {
      "name": "Rhaponticin (Siberian Rhubarb ERr 731)",
      "pmid": "16894335",
      "rationale": "Standardized hydroxystilbene extract from Rheum rhaponticum roots. In a 12-week multicenter Phase III double-blind RCT in 109 perimenopausal women (Menopause 2006), daily ERr 731 significantly reduced MRS II total and symptom scores (P <"
    },
    {
      "name": "Alpha-Glucosyl Hesperidin (G-Hesperidin)",
      "pmid": "42463117",
      "rationale": "Enzymatically modified, water-soluble citrus flavanone glycoside targeting NRF2/KEAP1 signaling. In a 24-week multicenter open-label RCT in 71 patients with primary biliary cholangitis (Clin Transl Gastroenterol 2026), 1,000 mg/day lowered"
    },
    {
      "name": "8-Prenylnaringenin (Hop Prenylflavanone)",
      "pmid": "16934044",
      "rationale": "Potent prenylated flavanone derived from hops (Humulus lupulus). In a randomized, double-blind, placebo-controlled single-dose escalation study in postmenopausal women (50, 250, and 750 mg"
    },
    {
      "name": "Dieckol-Rich Ecklonia cava Phlorotannin Extract",
      "pmid": "25608849",
      "rationale": "Marine brown-algae phlorotannin polyphenol extract (AG-dieckol) structurally distinct from terrestrial flavonoids. In a 12-week double-blind RCT in 80 pre-diabetic adults (Food Funct 2015), 1,500 mg/day significantly lowered postprandial"
    },
    {
      "name": "French Oak Wood Extract (Robuvit Roburins)",
      "pmid": "32230721",
      "rationale": "Standardized Quercus robur extract containing at least 40% ellagitannins including unique roburin oligomers. In a 4-week double-blind placebo-controlled pilot RCT after hysterectomy (Nutrients 2020), 300 mg/day significantly improved SF-36"
    },
    {
      "name": "Unripe Apple Procyanidin Extract (Applephenon)",
      "pmid": "28505543",
      "rationale": "Oligomeric procyanidin-rich polyphenol extract from unripe apples. In a 12-week double-blind RCT in 65 adults with fasting glucose 100-125 mg/dL (Diabetes Res Clin Pract 2017), 600 mg/day significantly reduced 30-minute post-75 g OGTT"
    },
    {
      "name": "O-Methylated EGCG (Benifuuki Green Tea Catechin)",
      "pmid": "24561771",
      "rationale": "Naturally occurring O-methylated flavan-3-ol (epigallocatechin-3-O-[3-O-methyl] gallate) from Benifuuki tea. In a double-blind RCT in 51 adults with cedar pollinosis (Allergol Int 2014), Benifuuki tea significantly reduced peak-season"
    },
    {
      "name": "Black Soybean Seed Coat Extract (C3G Anthocyanins)",
      "pmid": "40501501",
      "rationale": "Polyphenol-rich Glycine max seed coat extract rich in anthocyanins and flavan-3-ols. In a 12-week double-blind parallel RCT in 64 randomized adults with poor sleep quality (Food Sci Nutr 2025), daily intake reduced sleep-onset latency and"
    },
    {
      "name": "Purple Sweet Potato Anthocyanin Extract",
      "pmid": "27530473",
      "rationale": "Acylated anthocyanin-rich extract from purple-fleshed Ipomoea batatas. In an 8-week double-blind placebo-controlled pilot RCT in 40 healthy Caucasians aged 41-69 with borderline hepatitis (Eur J Clin Nutr 2017), 531 mg/day total"
    },
    {
      "name": "Lemon Verbena Polyphenol Extract (Aloysia citrodora)",
      "pmid": "38794761",
      "rationale": "Leaf polyphenol extract (characterized by phenylethanoid glycosides such as verbascoside). In a 90-day double-blind RCT in 71 healthy adults with sleep disturbances (Nutrients 2024), supplementation significantly improved PSQI total score"
    },
    {
      "name": "Soluble Mango Leaf Extract (Zynamite S, Mangiferin)",
      "pmid": "40284006",
      "rationale": "Enhanced-solubility Mangifera indica leaf extract standardized for the C-glucosyl xanthone polyphenol mangiferin. In a double-blind crossover RCT in 119 young adults (Pharmaceuticals 2025), acute 100 mg and 150 mg doses improved processing"
    }
  ]
}
```