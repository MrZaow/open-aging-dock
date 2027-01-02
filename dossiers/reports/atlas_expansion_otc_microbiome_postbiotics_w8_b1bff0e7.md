<!-- task_key=atlas_expansion:otc:microbiome_postbiotics:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 8 Discovery Scope (`microbiome_postbiotics`, OTC)

This wave proposes 12 novel OTC candidates spanning all five sub-categories of the theme without duplicating `existing_sample` entries or common staples (e.g., generic inulin, FOS, GOS, sodium butyrate, *L. rhamnosus* GG, or *S. boulardii*). All 12 numeric PMIDs were live-verified on NCBI PubMed via `esummary.fcgi` and cross-checked against full or primary `efetch.fcgi` abstracts.

### Sub-Category Breakdown

- **SCFA Ester (1):** *Inulin-Propionate Ester (IPE)* (`30971437`, *Gut* 2019) complements existing `HAMSAB` by targeting colonic propionate rather than acetate/butyrate delivery; in a 42-day crossover RCT (*n* = 12), IPE improved HOMA2 insulin resistance and uniquely reduced IL-8 relative to cellulose, whereas plain inulin did not alter systemic inflammatory markers.
- **Postbiotics (4):** Covers four distinct microbial lineages: *Lactococcus lactis* strain Plasma (`41280892`, *Front Immunol* 2025 IPD meta-analysis, 8 RCTs, *n* = 619), *Lactobacillus gasseri* CP2305 (`31405122`, *Nutrients* 2019, 24-week stress/sleep RCT, *n* = 60), heat-treated *Bifidobacterium longum* CECT 7347 / HT-ES1 (`38630015`, *Gut Microbes* 2024, 12-week IBS-D RCT, *n* = 200), and heat-killed *Lactiplantibacillus plantarum* L-137 (`31620886`, *Eur J Nutr* 2020, 12-week inflammation/lipid RCT, *n* = 100). Notably, L-137 is a heat-killed postbiotic distinct from live `L. plantarum P8`, and HT-ES1 is distinct from `HT-BPL1` (*B. lactis* CECT 8145).
- **Prebiotic Fibers & Oligosaccharides (3):** Adds structurally distinct non-starch fermentables: *1-Kestose* (`34578862`, *Nutrients* 2021, shortest-chain FOS reducing fasting serum insulin and expanding fecal *Bifidobacterium*), *3'-Sialyllactose* (`39408376`, *Nutrients* 2024, sialylated human milk oligosaccharide), and *Alpha-Cyclodextrin* (`27405337`, *Lipids Health Dis* 2016, cyclic 6-glucose lipid-binding soluble fiber lowering small-LDL particles by 10% and insulin resistance index by 11% across *n* = 75).
- **Specific Probiotic Strains (2):** *Bifidobacterium breve* A1 / MCC1274 (`35570493`, *J Alzheimers Dis* 2022, 24-week RCT in older adults with suspected MCI, *n* = 130) brings direct cognitive-aging and brain-atrophy imaging data, while *Limosilactobacillus fermentum* ME-3 (`16080791`, *Nutr J* 2005, *n* = 21 and *n* = 24) targets host redox homeostasis via antioxidant activity and fermented-milk glutathione redox balance.
- **Fermented-Food Bioactives (2):** *Poly-gamma-glutamic acid* (`18187428`, *J Am Coll Nutr* 2007, natto-derived biopolymer enhancing stable-isotope calcium absorption in postmenopausal women, *n* = 24) and *Compound K-enriched Fermented Red Ginseng* (`36559300`, *Pharmaceutics* 2022, *n* = 16 crossover PK study showing 69.23–74.53-fold higher Compound K Cmax/AUClast versus non-fermented red ginseng).

### Key Evidence Limitations & Downstream Curation Notes

1. **Pilot / modest sample sizes:** IPE (*n* = 12), fermented red ginseng (*n* = 16), γ-PGA (*n* = 24), and ME-3 (*n* = 21–24) represent early translational human data requiring larger confirmatory RCTs; `34578862` (1-kestose) does not report human cohort *n* in the abstract.
2. **Endpoint framing:** `39408376` (3'-SL) reports significant 12-week VAS and KWOMAC reductions versus baseline rather than explicitly demonstrating between-group superiority over placebo in the abstract; `36559300` (fermented red ginseng) establishes bioavailability rather than clinical outcomes.
3. **Cohort generalizability:** All three Japanese-developed postbiotics (`LC-Plasma`, `CP2305`, `L-137`) and `MCC1274` rely predominantly on East Asian populations, and `CP2305` / `L-137` / `ME-3` outcomes reflect specific strains rather than species-wide effects.
4. **Catalog check:** Because `existing_slugs_count` is 489 and only a sample was shown, the orchestrator should deduplicate against full existing slugs (especially `Alpha-Cyclodextrin` and `Fermented Red Ginseng`) before ingestion.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Inulin-Propionate Ester (IPE)",
      "pmid": "30971437",
      "rationale": "In a randomized, double-blind, placebo-controlled crossover trial in 12 non-diabetic adults with overweight or obesity (20 g/day for 42 days), colonic propionate delivery via IPE improved HOMA2 insulin resistance versus cellulose (1.23 ±"
    },
    {
      "name": "Heat-Killed Lactococcus lactis Plasma (LC-Plasma)",
      "pmid": "41280892",
      "rationale": "A 2025 individual participant data meta-analysis of 8 RCTs (n=619 healthy adults) found daily LC-Plasma significantly maintained plasmacytoid dendritic cell activation markers CD86 (SMD=0.37, 95% CI 0.17–0.57) and HLA-DR (SMD=0.47, 95% CI"
    },
    {
      "name": "Heat-Killed Lactobacillus gasseri CP2305",
      "pmid": "31405122",
      "rationale": "In a 24-week randomized, double-blind, placebo-controlled trial in 60 young adults under chronic exam stress, daily heat-inactivated CP2305 tablets reduced STAI anxiety, PSQI sleep disturbance, sleep latency, wake time after sleep onset,"
    },
    {
      "name": "Heat-Treated Bifidobacterium longum CECT 7347",
      "pmid": "38630015",
      "rationale": "In a 12-week randomized, double-blind, placebo-controlled trial of 200 adults with diarrhea-predominant IBS, postbiotic heat-treated CECT 7347 (HT-ES1) reduced IBS-SSS scores by -177.60 (±79.32) versus -60.44 (±65.5) with placebo"
    },
    {
      "name": "Heat-Killed Lactiplantibacillus plantarum L-137",
      "pmid": "31620886",
      "rationale": "In a 12-week randomized, double-blind, placebo-controlled parallel trial in 100 overweight healthy adults (BMI 23.0–29.9), daily 10 mg HK L-137 produced greater reductions in AST and ALT over time alongside larger single-timepoint"
    },
    {
      "name": "1-Kestose",
      "pmid": "34578862",
      "rationale": "In a 12-week human clinical trial in obesity-prone volunteers (UMIN 000028824), supplementation with 10 g/day of this shortest-chain fructooligosaccharide lowered fasting serum insulin from 6.5 (95% CI 5.5–7.6) to 5.3 µU/mL (4.6–6.0),"
    },
    {
      "name": "3'-Sialyllactose (3'-SL)",
      "pmid": "39408376",
      "rationale": "In a 12-week randomized pilot study of 60 adults with knee osteoarthritis, once-daily 200 mg or 600 mg supplementation with this sialylated human milk oligosaccharide significantly reduced VAS pain and KWOMAC physical function scores"
    },
    {
      "name": "Alpha-Cyclodextrin",
      "pmid": "27405337",
      "rationale": "In a double-blind, placebo-controlled crossover RCT (NCT01131299) with 75 healthy adults taking 6 g/day for 12–14 weeks per arm, this cyclic six-glucose soluble fiber reduced small-LDL particle number by 10% (p<0.045), insulin resistance"
    },
    {
      "name": "Bifidobacterium breve A1 (MCC1274)",
      "pmid": "35570493",
      "rationale": "In a 24-week randomized, double-blind, placebo-controlled trial in 130 older adults aged 65–88 (115 analyzed) with suspected mild cognitive impairment, daily MCC1274 (2×10¹⁰ CFU) significantly improved the ADAS-Jcog orientation subscale"
    },
    {
      "name": "Limosilactobacillus fermentum ME-3",
      "pmid": "16080791",
      "rationale": "Across two 3-week healthy volunteer trials (open placebo-controlled fermented goat milk, n=21; double-blind randomized placebo-controlled capsules, n=24), ME-3 increased total fecal lactobacilli and significantly improved blood total"
    },
    {
      "name": "Poly-gamma-glutamic Acid (Gamma-PGA)",
      "pmid": "18187428",
      "rationale": "In a single-blind, randomized crossover double-stable-isotope study of 24 healthy postmenopausal women, adding a single 60 mg dose of this natto-fermentation biopolymer to 200 mg calcium significantly increased intestinal calcium"
    },
    {
      "name": "Fermented Red Ginseng (Compound K-Enriched)",
      "pmid": "36559300",
      "rationale": "In a randomized, single-dose, two-period crossover pharmacokinetic trial in 16 healthy men comparing 6 g fermented versus non-fermented red ginseng, fermentation dramatically increased downstream ginsenoside bioavailability."
    }
  ]
}
```