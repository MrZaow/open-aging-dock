<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w1 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Scope & Deduplication
This wave-1 expansion (`endocrine_bone_muscle_w1`) proposes 12 novel off-patent prescription generics spanning skeletal fragility, sarcopenia/lean mass, sex-hormone axes, mineral-bone endocrinology, and aldosterone signaling. None overlap with the existing 29 sampled atlas entries (for example, `Estriol (Ultra-Low-Dose Vaginal)` is distinct from systemic `Transdermal Estradiol (MHT)` and `17α-Estradiol`, `Calcitriol` is distinct from OTC cholecalciferol, and `Clomiphene Citrate`, `Anastrozole`, `Oxandrolone`, and `Danazol` modulate endocrine/anabolic pathways distinct from `Testosterone (TRT)`). Every PMID below was live-verified via NCBI PubMed E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`) against primary abstracts.

## Thematic Grouping & Evidence Strength
- **Bone Density & Fracture Prevention:** `Zoledronic Acid` (`17878149`, *N Engl J Med* 2007, n=2,127) and `Teriparatide` (`11346808`, *N Engl J Med* 2001, n=1,637) represent complementary antiresorptive and anabolic pillars, with Zoledronic Acid additionally demonstrating a 28% all-cause mortality reduction post-hip fracture in the safety analysis. `Raloxifene` (`10517716`, *JAMA* 1999, n=7,705) reduces vertebral fractures and breast cancer incidence without endometrial stimulation, while `Calcitriol` (`1729617`, *N Engl J Med* 1992, n=622) delivers active 1,25-dihydroxyvitamin D3 signaling with lower vertebral and peripheral fracture rates versus calcium alone.
- **Menopausal Hormone Modulation & Urogenital Aging:** `Tibolone` (`18703472`, *N Engl J Med* 2008, n=4,538) lowers vertebral, nonvertebral, breast cancer, and colon cancer risk in older postmenopausal women, though its elevated stroke risk (RH 2.19; trial stopped early) requires prominent risk framing in any atlas monograph. `Estriol (Ultra-Low-Dose Vaginal)` (`39388913`, *Maturitas* 2024, n=108) targets genitourinary syndrome of menopause locally with reduced recurrent UTIs and improved vaginal pH.
- **HPG Axis & Anabolic / Geroprotective Androgens:** `Clomiphene Citrate` (`34933414`, *Andrology* 2022, 19 studies / 1,642 men) restores endogenous testosterone while preserving spermatogenesis, and `Anastrozole` (`26176805`, *J Sex Med* 2015, n=26) selectively raises the testosterone-to-estradiol ratio. `Oxandrolone` (`11940697`, *Neurology* 2002, n=19 enrolled) provides human crossover RCT evidence for upper-extremity muscle strength and stair climbing in older adults with inclusion body myositis, whereas `Danazol` (`27192671`, *N Engl J Med* 2016, n=27) provides landmark prospective human evidence of telomere elongation in telomere diseases.
- **Parathyroid & Mineralocorticoid Axes:** `Cinacalcet` (`23121374`, *N Engl J Med* 2012, n=3,883) directly modulates the PTH/calcium-bone endocrine axis, though its unadjusted ITT cardiovascular composite endpoint in EVOLVE was null (RH 0.93, P=0.11). `Eplerenone` (`21073363`, *N Engl J Med* 2011, n=2,737) provides selective aldosterone blockade without spironolactone's anti-androgenic burden and lowered mortality and hospitalizations in mild systolic heart failure.

## Key Safety & Evidence Caveats for Full Reviews
Full monographs should flag venous thromboembolism risk (`Raloxifene`), stroke risk (`Tibolone`), hepatic enzyme/lipid monitoring and muscle cramps (`Danazol`, `Oxandrolone`), hyperkalemia monitoring (`Eplerenone`), hypocalcemia and gastrointestinal intolerance (`Cinacalcet`), and off-label/regional approval status differences (e.g., `Tibolone` and low-dose `Estriol` are prescription staples outside the United States, and `Oxandrolone` is a controlled anabolic steroid with restricted availability). Note also that `Danazol` and `Oxandrolone` evidence derives from small specialty cohorts, warranting cautious translational grading relative to large phase 3 outcome trials.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Zoledronic Acid",
      "pmid": "17878149",
      "rationale": "Off-patent annual IV bisphosphonate; in the HORIZON-RFT randomized trial (n=2,127 post-hip fracture, median 1.9 years), 5 mg yearly reduced new clinical fractures by 35% (8.6% vs 13.9%, P=0.001) and lowered all-cause mortality by 28% (9.6%"
    },
    {
      "name": "Teriparatide",
      "pmid": "11346808",
      "rationale": "Off-patent recombinant PTH(1-34) bone anabolic peptide; in a randomized trial of 1,637 postmenopausal women with prior vertebral fractures (median 21 months), daily 20 or 40 mcg injections lowered new vertebral fracture risk (RR 0.35 and"
    },
    {
      "name": "Raloxifene",
      "pmid": "10517716",
      "rationale": "Off-patent bone-selective estrogen receptor modulator (SERM); in the 3-year MORE randomized trial (n=7,705 postmenopausal women with osteoporosis), 60 and 120 mg/day reduced incident vertebral fractures (RR 0.7 and 0.5) and raised spine"
    },
    {
      "name": "Tibolone",
      "pmid": "18703472",
      "rationale": "Off-patent synthetic steroid (STEAR) with estrogenic, progestogenic, and androgenic activity; in the LIFT trial (n=4,538 women aged 60 to 85 years, median 34 months), 1.25 mg/day cut vertebral (RH 0.55) and nonvertebral fractures (RH 0.74)"
    },
    {
      "name": "Estriol (Ultra-Low-Dose Vaginal)",
      "pmid": "39388913",
      "rationale": "Off-patent endogenous weak estrogen (E3) distinct from systemic estradiol; in a 24-week multicenter double-blind RCT (n=108 postmenopausal women with genitourinary syndrome of menopause), 50 mcg (0.005%) vaginal estriol gel lowered UTI"
    },
    {
      "name": "Clomiphene Citrate",
      "pmid": "34933414",
      "rationale": "Off-patent central SERM used off-label to treat male hypogonadism while preserving spermatogenesis; a 2022 systematic review and meta-analysis (19 studies, 1,642 men; 17 pooled, n=1,279) found significant increases in total and free"
    },
    {
      "name": "Anastrozole",
      "pmid": "26176805",
      "rationale": "Off-patent oral aromatase inhibitor modulating the androgen-to-estrogen balance; in a 12-week double-blind RCT in 26 hypogonadal infertile men, 1 mg/day raised total testosterone (to 408 ng/dL vs 571 ng/dL with clomiphene) while lowering"
    },
    {
      "name": "Oxandrolone",
      "pmid": "11940697",
      "rationale": "Oral DHT-derived synthetic anabolic steroid studied for muscle wasting and strength; in a double-blind placebo-controlled crossover RCT in inclusion body myositis (n=19 enrolled, median age 68.5 years), 12 weeks of oxandrolone"
    },
    {
      "name": "Danazol",
      "pmid": "27192671",
      "rationale": "Off-patent synthetic attenuated androgen regulating telomerase expression preclinically; in an NIH phase 1-2 trial (n=27 patients with telomere diseases, 800 mg/day), 11 of 12 evaluable patients (92%) gained telomere length at 24 months"
    },
    {
      "name": "Calcitriol",
      "pmid": "1729617",
      "rationale": "Off-patent active 1,25-dihydroxyvitamin D3 prescription hormone distinct from OTC cholecalciferol; in a 3-year randomized trial of 622 postmenopausal women with vertebral fractures, 0.25 mcg twice daily significantly reduced new vertebral"
    },
    {
      "name": "Cinacalcet",
      "pmid": "23121374",
      "rationale": "Off-patent oral calcimimetic targeting the calcium-sensing receptor to suppress parathyroid hormone; in the EVOLVE randomized trial (n=3,883 hemodialysis patients with secondary hyperparathyroidism), unadjusted ITT analysis showed no"
    },
    {
      "name": "Eplerenone",
      "pmid": "21073363",
      "rationale": "Off-patent selective mineralocorticoid (aldosterone) receptor antagonist avoiding spironolactone's anti-androgenic effects; in the EMPHASIS-HF trial (n=2,737 patients with mild systolic heart failure, median 21 months), up to 50 mg/day"
    }
  ]
}
```