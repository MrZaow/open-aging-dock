<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w14 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 14 Expansion Synthesis (`microbiome_postbiotics`, OTC)

This wave adds 12 distinct, clinically studied microbiome and fermentation-derived interventions balanced across all five sub-domains of the theme while avoiding overlap with `existing_sample` (such as *L. reuteri* DSM 17648, Yeast Mannan, Coffee MOS, MGN-3/BioBran, and γ-PGA) and core staples.

#### Portfolio Coverage by Sub-Domain
- **Postbiotics (4):** Heat-inactivated *B. bifidum* MIMBb75 (PMID 32277872; n=443 multicenter RCT), heat-inactivated *L. gasseri* CP2305 (PMID 31405122; 24-week EEG sleep/stress RCT), heat-killed *L. plantarum* TWK10 (PMID 37816697; muscle/endurance RCT), and heat-treated *B. longum* CECT 7347 (PMID 39599737; lipid/butyrate-producer/calprotectin pilot RCT).
- **Prebiotic Fibers & Targeted Phage (3):** *Aspergillus niger* chitin-glucan fiber (PMID 22948945; n=130 OxLDL/LDL RCT), carrot-derived rhamnogalacturonan-I / cRG-I (PMID 38593705; n=146 microbiota RCT), and an *E. coli*-targeting bacteriophage cocktail (PMID 30897686; 28-day crossover PHAGE trial).
- **SCFA Esters (2):** Inulin-propionate ester (PMID 30971437; 3-arm crossover insulin sensitivity/IL-8 RCT) and acetylated/butyrylated high-amylose maize starch / HAMS-A/B (PMID 42581384; crossover intestinal barrier RCT).
- **Specific Live Probiotic Strain (1):** *Bifidobacterium animalis* subsp. *lactis* CECT 8145 delivered via sugar-free chewing gum (PMID 43095336; n=113 triple-blind RCT, NCT05882149).
- **Fermented-Food & Microalgal Bioactives (2):** *Euglena gracilis* paramylon β-1,3-glucan (PMID 42260549; n=200 RCT, UMIN000056125) and *L. paracasei* A221-fermented *Panax ginseng* standardized for Compound K bioavailability (PMID 30543483; crossover PK study).

#### Evidence Quality, Null Findings & Key Caveats
- **Stronger RCT anchors:** MIMBb75 (n=443, RR 1.7, p=0.0007), *E. gracilis* (n=200 randomized, p=0.004 for pDC CD86), cRG-I (n=146), chitin-glucan (n=130), and CECT 8145 (n=113) provide substantial sample sizes, with low adverse-event rates reported across trials.
- **Null or mixed endpoints retained transparently:** CECT 8145 showed no inter-group change in MRI waist circumference despite lowering MRI VAT/SAT ratio and ApoB/LDL-C. Heat-treated CECT 7347 produced minimal GI symptom changes in its pilot despite favorable cholesterol, calprotectin stability, and *Faecalibacterium*/*Anaerobutyricum* shifts. HAMS-A/B preserved intestinal barrier markers and elevated SCFAs without sparing muscle glycogen or improving 5 km time-trial performance.
- **Small / early-stage human designs:** TWK10-HK (n=30 males), IPE (n=12), HAMS-A/B (n=12 active men), and fermented *Panax ginseng* (n=12, open-label single-dose PK) warrant larger, longer-term replication in older adults.
- **OTC availability note:** Unlike commercial probiotics, postbiotics, and prebiotic fibers, both SCFA-esterified polysaccharides (IPE and HAMS-A/B) are specialized colonic-delivery ingredients whose direct retail OTC availability is narrower than standard capsules.

#### Additional Live-Verified Supporting / Reserve Evidence
- **Chitin-glucan microbiota crossover RCT:** PMID 35614185 (2022, *Sci Rep*, n=15, 4.5 g/day) demonstrated altered gut taxa and reduced postprandial glycemia/triglyceridemia linked to breath H2 status.
- **cRG-I innate immune challenge study:** PMID 36296939 (2022, *Nutrients*) reported accelerated antiviral interferon responses and milder rhinovirus-16 symptom burden.
- **Reserve postbiotic candidate:** Heat-treated *Lactiplantibacillus plantarum* OLL2712 (PMID 38454743; 2024, *Diabetes Obes Metab*, n=148 prediabetes RCT) lowered HbA1c versus control yogurt at weeks 12 (p=0.014) and 16 (p=0.006), though delivered in a yogurt matrix rather than a standalone capsule.

All 12 primary PMIDs and 3 supporting PMIDs were live-verified via NCBI PubMed `esummary.fcgi` and `efetch.fcgi` abstracts.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Chitin-Glucan Fiber (Aspergillus niger)",
      "pmid": "22948945",
      "rationale": "In a 6-week multicenter double-blind RCT (n=130) in adults with borderline-to-high LDL-C, 4.5 g/day of this insoluble fungal fiber reduced oxidized LDL versus placebo (P=0.035), while 1.5 g/day lowered LDL-C (P=0.019) without excess"
    },
    {
      "name": "Carrot Rhamnogalacturonan-I (cRG-I)",
      "pmid": "38593705",
      "rationale": "In an 8-week double-blind RCT (n=146) using 0.3 g/day or 1.5 g/day of carrot-derived pectic polysaccharide cRG-I prior to rhinovirus-16 challenge, both doses significantly increased Bifidobacterium spp. (mainly B. adolescentis and B."
    },
    {
      "name": "Heat-Inactivated Bifidobacterium bifidum MIMBb75",
      "pmid": "32277872",
      "rationale": "In a 20-site double-blind RCT in 443 patients with Rome III IBS, 1x10^9 non-viable cells/day for 8 weeks achieved the composite endpoint (≥30% abdominal pain improvement plus adequate relief in ≥4 of 8 weeks) in 34% vs 19% with placebo (RR"
    },
    {
      "name": "Heat-Inactivated Lactobacillus gasseri CP2305",
      "pmid": "31405122",
      "rationale": "In a 24-week double-blind RCT of 60 medical students under chronic exam stress, daily tablets of heat-inactivated, washed CP2305 significantly lowered anxiety (STAI), sleep disturbance (PSQI), and salivary chromogranin A versus placebo."
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum TWK10",
      "pmid": "37816697",
      "rationale": "In a 6-week double-blind RCT in 30 healthy males aged 20-40 years, heat-killed TWK10 significantly increased endurance time (p=0.0028), right and left grip strength (p=0.0002 and p=0.0140), and muscle weight (p=0.0275) versus control."
    },
    {
      "name": "Heat-Treated Bifidobacterium longum CECT 7347",
      "pmid": "39599737",
      "rationale": "In an 8-week double-blind placebo-controlled pilot RCT in 60 adults with mild-to-moderate digestive symptoms, postbiotic HT-ES1 significantly reduced total and non-HDL cholesterol, expanded butyrate-producing Faecalibacterium and"
    },
    {
      "name": "Bifidobacterium animalis subsp. lactis CECT 8145",
      "pmid": "43095336",
      "rationale": "In a 12-week triple-blind RCT (n=113, NCT05882149) in adults with abdominal obesity, 1x10^10 CFU/day in sugar-free chewing gum did not change MRI waist circumference versus placebo but significantly reduced MRI VAT/SAT ratio (-0.305,"
    },
    {
      "name": "E. coli-Targeting Bacteriophage Cocktail",
      "pmid": "30897686",
      "rationale": "In a 28-day double-blind crossover RCT (PHAGE study) in normal-to-overweight adults, oral supplementation with a commercial E. coli-targeting bacteriophage cocktail reduced fecal E."
    },
    {
      "name": "Inulin-Propionate Ester",
      "pmid": "30971437",
      "rationale": "In a 42-day randomized double-blind 3-arm crossover trial (n=12 non-diabetic adults with overweight/obesity), 20 g/day of this colonic-targeted SCFA ester improved HOMA2 insulin resistance versus cellulose (1.23±0.17 vs 1.59±0.17, p=0.001)"
    },
    {
      "name": "Acetylated Butyrylated High-Amylose Maize Starch",
      "pmid": "42581384",
      "rationale": "In a 7-day double-blind crossover RCT in 12 active men, HAMS-A/B engineered to deliver SCFAs to the colon elevated fecal and serum SCFAs and lowered markers of intestinal barrier damage and permeability during endurance exercise versus"
    },
    {
      "name": "Euglena gracilis Paramylon (Beta-1,3-Glucan)",
      "pmid": "42260549",
      "rationale": "In an 8-week double-blind RCT (n=200 randomized, 181 per-protocol; UMIN000056125), 1,000 mg/day of paramylon-containing microalgal E. gracilis raised log-transformed CD86 MFI on plasmacytoid dendritic cells versus placebo (7.7±0.4 vs"
    },
    {
      "name": "Fermented Panax ginseng (Compound K)",
      "pmid": "30543483",
      "rationale": "In an open-label randomized single-dose crossover pharmacokinetic study in 12 healthy adults aged 40-60 years, Panax ginseng fermented with Lactobacillus paracasei A221 raised plasma Compound K AUC0-12h by 58.3-fold and AUC0-24h by"
    }
  ]
}
```