<!-- task_key=atlas_expansion:otc:amino_peptides_mitochondrial:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Expansion Overview

This wave-1 discovery batch adds **12 novel OTC candidates** matching *Amino-acid derivatives, bioactive peptides, mitochondrial cofactors & organic acids with human trials*. None overlap the 40-item atlas sample or standard core staples (creatine, CoQ10, L-carnitine/ALCAR, L-carnosine, taurine, glycine, L-theanine, NAC, alpha-lipoic acid, Urolithin A, spermidine, PQQ, or Ca-AKG); targeted or derivative forms included here (MitoQ, Pantethine, Zinc L-Carnosine, Propionyl-L-Carnitine) have distinct pharmacokinetics and clinical endpoints. All 12 primary PMIDs were live-verified via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`.

## Thematic Breakdown

### Mitochondrial Cofactors & Targeted Derivatives
- **MitoQ (Mitoquinol Mesylate)** (PMID 29661838; Hypertension, 2018): 6-week crossover RCT (n=20, ages 60–79) showing 42% higher brachial FMD, reduced aortic stiffness in high-baseline individuals, and lower oxidized LDL.
- **Pantethine** (PMID 24600231; Vasc Health Risk Manag, 2014): 16-week triple-blind RCT (n=32, 600–900 mg/day) lowering total, LDL (-11% vs baseline), and non-HDL cholesterol vs placebo.
- **Propionyl-L-Carnitine (PLC)** (PMID 34954832; Cochrane, 2021): Meta-analysis of 12 double-blind RCTs (n=1,423) reporting moderate-certainty improvements in maximal (+50.86 m) and pain-free (+32.98 m) walking distance in intermittent claudication.

### Bioactive Peptides & Chelated Dipeptides
- **Anserine** (PMID 26682691; J Alzheimers Dis, 2016): Double-blind RCT (n=39 completers, ages 60–78) using 1.0 g/day of a 3:1 anserine/carnosine formula for 3 months, preserving delayed verbal episodic memory and posterior cingulate perfusion. Note: evidence is co-formulated with carnosine.
- **Zinc L-Carnosine (Polaprezinc)** (PMID 16777920; Gut, 2007): Crossover RCT (n=10) demonstrating prevention of a 3-fold indomethacin-induced rise in small-bowel permeability.
- **Lactotripeptides (Val-Pro-Pro / Ile-Pro-Pro)** (PMID 20811398; J Hum Hypertens, 2011): Meta-analysis of 18 trials showing -3.73 mmHg systolic BP reduction overall, driven largely by Asian cohorts (-6.93 mmHg) vs non-significant effects in Caucasian cohorts (-1.17 mmHg).
- **Alpha-s1-Casein Hydrolysate (Alpha-Casozepine)** (PMID 31252661; Nutrients, 2019): 4-week crossover RCT (n=48) improving subjective sleep profiles and actigraphy-measured sleep efficiency after sustained use.

### Organic Acids & Metabolic Fuels
- **Oxaloacetate (Anhydrous Enol-Oxaloacetate)** (PMID 39664752; Front Neurol, 2024): 3-month RCT (n=82 ME/CFS, 2,000 mg/day) reducing fatigue >25% from baseline vs ~10% in control (p=0.0039).
- **Exogenous Beta-Hydroxybutyrate (BHB)** (PMID 38068734; Nutrients, 2023): 5-condition crossover RCT (n=14) quantifying rapid dose-dependent plasma R-BHB peaks (2.1–2.4 mM at 10 g) and tolerability of ketone monoester and monoester/salt formulations.

### Amino Acids & Urea-Cycle Salts
- **L-Ornithine L-Aspartate (LOLA)** (PMID 38403493; Arab J Gastroenterol, 2024): Meta-analysis of 6 RCTs (n=292) showing reversal of minimal hepatic encephalopathy (RR=2.264) and reduced progression to overt HE (RR=0.220), without significant mortality or ammonia reductions.
- **L-Serine** (PMID 30626650; Neurology, 2019): Class I 1-year RCT (n=18, 16 completers, 400 mg/kg/day) slowing HSAN1 neuropathy progression and lowering deoxysphinganine by 59%.
- **L-Histidine** (PMID 23361591; Diabetologia, 2013): 12-week double-blind RCT (n=100, 92 completers, 4 g/day) improving HOMA-IR (-1.09), fat mass (-2.71 kg), adiponectin, TNF-alpha, and IL-6 in obese women with metabolic syndrome.

## Key Evidence & Regulatory Caveats

- Several trials are small or disease-specific (MitoQ n=20; ZnC n=10; BHB PK n=14; L-serine in rare HSAN1; LOLA in cirrhosis; PLC with industry-sponsored trial share noted by Cochrane), so extrapolating to healthy aging requires appropriate evidence grading.
- While available as OTC dietary supplements in the US, Polaprezinc, LOLA, and PLC carry prescription/drug registrations in specific international markets (e.g., Japan/EU).
- Supplementary verified PMIDs for follow-up evidence extraction include 38568933 and 32706261 (MitoQ), 6365107 (Pantethine), 31319510 (Anserine/Carnosine), 23566677 (Lactotripeptides), 17136040 (Alpha-s1-casein hydrolysate), 29762873 and 34822189 (LOLA), 23321261 (PLC), 40757370 (Oxaloacetate), 35512774 and 33807731 (BHB), and 27589995 and 25197619 (L-Serine).

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "MitoQ (Mitoquinol Mesylate)",
      "pmid": "29661838",
      "rationale": "Mitochondria-targeted ubiquinol derivative that improved brachial flow-mediated dilation by 42% vs placebo (p<0.05), lowered oxidized LDL, and reduced aortic stiffness in high-baseline older adults (n=20, 20 mg/day, 6-week crossover RCT"
    },
    {
      "name": "Pantethine",
      "pmid": "24600231",
      "rationale": "Stable disulfide precursor of coenzyme A distinct from standard vitamin B5; in a 16-week triple-blind RCT (n=32, 600–900 mg/day), it lowered total (p=0.040), LDL (-11% vs baseline"
    },
    {
      "name": "Anserine (Beta-Alanyl-1-Methyl-L-Histidine)",
      "pmid": "26682691",
      "rationale": "Bioactive imidazole dipeptide tested in a 3-month double-blind RCT (n=39 completers, ages 60–78) as 1.0 g/day of a 3:1 anserine/carnosine formula, preserving delayed verbal episodic memory (p=0.0128) and posterior cingulate blood flow"
    },
    {
      "name": "Zinc L-Carnosine (Polaprezinc)",
      "pmid": "16777920",
      "rationale": "Chelated zinc-dipeptide complex evaluated in a double-blind randomized crossover trial (n=10) at 37.5 mg twice daily, preventing the 3-fold rise in small-bowel lactulose:rhamnose permeability caused by 5 days of indomethacin (p<0.01 in"
    },
    {
      "name": "Lactotripeptides (Val-Pro-Pro / Ile-Pro-Pro)",
      "pmid": "20811398",
      "rationale": "Casein-derived ACE-inhibitory tripeptides pooled across 18 placebo-controlled trials showed a -3.73 mmHg systolic BP reduction (95% CI -6.70 to -1.76), driven mainly by Asian cohorts (-6.93 mmHg) vs a non-significant effect in Caucasian"
    },
    {
      "name": "Alpha-s1-Casein Hydrolysate (Alpha-Casozepine)",
      "pmid": "31252661",
      "rationale": "Bioactive milk-derived peptide (Lactium) studied in a 4-week randomized crossover RCT (n=48 with poor sleep), improving diary-rated sleep latency, total sleep time, and WASO while increasing actigraphy-measured sleep efficiency after"
    },
    {
      "name": "L-Ornithine L-Aspartate (LOLA)",
      "pmid": "38403493",
      "rationale": "Urea-cycle amino-acid/organic-acid salt meta-analyzed across 6 RCTs (n=292 cirrhosis patients) demonstrating significant reversal of minimal hepatic encephalopathy (RR=2.264, p=0.000) and reduced progression to overt HE (RR=0.220,"
    },
    {
      "name": "Propionyl-L-Carnitine (PLC)",
      "pmid": "34954832",
      "rationale": "Distinct short-chain acylcarnitine ester analyzed in a 2021 Cochrane review of 12 double-blind RCTs (n=1,423) for intermittent claudication, showing moderate-certainty gains in maximal (+50.86 m; +26%) and pain-free (+32.98 m"
    },
    {
      "name": "Oxaloacetate (Anhydrous Enol-Oxaloacetate)",
      "pmid": "39664752",
      "rationale": "TCA-cycle organic acid evaluated at 2,000 mg/day for 3 months in the RESTORE ME RCT (n=82 ME/CFS), reducing physical and mental fatigue by >25% from baseline vs ~10% in controls (intergroup p=0.0039) with good tolerability (NCT05273372)."
    },
    {
      "name": "Exogenous Beta-Hydroxybutyrate (BHB)",
      "pmid": "38068734",
      "rationale": "Ketone-body organic acid tested in a 5-condition randomized crossover trial (n=14 healthy adults) comparing 5 g and 10 g ketone monoester vs monoester/salt formulations, achieving dose-dependent circulating R-BHB peaks of 2.1–2.4 mM within"
    },
    {
      "name": "L-Serine",
      "pmid": "30626650",
      "rationale": "Conditionally essential amino acid yielding Class I evidence in a 1-year randomized placebo-controlled trial in HSAN1 (n=18, 16 completers, 400 mg/kg/day), slowing Charcot-Marie-Tooth Neuropathy Score progression (-1.5 units, p=0.03) and"
    },
    {
      "name": "L-Histidine",
      "pmid": "23361591",
      "rationale": "Essential amino acid and carnosine precursor assessed in a 12-week double-blind RCT (n=100 obese women with metabolic syndrome, 92 completers, 4 g/day), significantly reducing HOMA-IR (-1.09), BMI (-0.86 kg/m2), fat mass (-2.71 kg),"
    }
  ]
}
```