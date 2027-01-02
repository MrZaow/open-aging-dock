<!-- task_key=atlas_expansion:rx:inflammation_immune_senolytics:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 7 Expansion Summary — `inflammation_immune_senolytics` (Rx)

This wave introduces **12 novel off-patent small-molecule Rx generics** spanning kinase-driven metabolic inflammation, IL-1beta and leukotriene pathways, antifibrotic TGF-beta modulation, neuroinflammatory immunomodulation, amyloid-stabilizing NSAIDs, and HDAC-mediated epigenetic regulation. All entries avoid `existing_sample` items and core atlas staples (e.g., metformin, rapamycin, statins, ARBs, azithromycin, dexamethasone, budesonide, colchicine, methotrexate). Every PMID below was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and full abstract retrieval via `efetch.fcgi`).

### Verified Evidence Matrix

| Candidate | Verified PMID | Design & Population | Key Finding (Direction) | Regulatory / Generic Note |
| :--- | :--- | :--- | :--- | :--- |
| Amlexanox | 28683283 | DB-PC RCT, n=42 obese T2D/NAFLD | Dual IKK-epsilon/TBK1 inhibition lowered HbA1c & fructosamine; responder subgroup improved insulin sensitivity & steatosis (positive) | Off-patent/off-exclusivity FDA Orange Book (no active US generic ANDA) |
| Diacerein | 41770553 | Multicenter DB-PC RCT, n=262 knee OA w/ effusion-synovitis | IL-1beta blocker did not improve 24-wk pain vs placebo (-19.9 vs -18.6 mm; diff -1.3 mm); higher diarrhea 38.6% vs 22.3% (null) | Off-patent generic in EU/Asia/LatAm; restricted safety reviews in EU; not FDA-approved |
| Dimethyl Fumarate | 31611264 | Phase IV trial, n=52 RRMS vs matched placebo | Reduced NFL by 73% CSF, 69% serum, 55% plasma over 12 mo (all p<0.0001); normalized CSF NFL in 73% (positive) | FDA-approved generic since Aug 2020 |
| Dapsone | 39874521 | Multicenter RCT, n=93 adult primary ITP (+ cohort n=46) | Wk-52 response 21.7% vs 8.5% (P=0.17); 78.3% discontinued by median 4.6 wk, 66.7% due to AEs (null / unfavorable) | Long-standing global generic Rx |
| Clofazimine | 9116272 | Phase II trial, n=22 chronic GVHD | >50% CR/PR in skin, contractures, or oral disease; 32% tapered other immunosuppressants; hyperpigmentation 55% (positive, uncontrolled) | Long-standing off-patent antimycobacterial/anti-inflammatory |
| Niclosamide | 41656183 | PROTECT-V DB-PC RCT subanalysis, n=32 AAV | Intranasal niclosamide lowered ENT symptoms vs placebo (7% vs 39%, P=0.04; PR3-ANCA+ 0/10 vs 5/9) (signal, small n) | Off-patent WHO-listed anthelmintic; US brand discontinued |
| Tranilast | 16820373 | RCT, n=20 early diabetic nephropathy on ACEi/ARB | 1 yr reduced urinary albumin (P=0.049) & type IV collagen (P=0.02) vs control rise; higher baseline U-IV (positive, small n) | Off-patent generic in Japan/South Korea; not FDA-approved |
| Zileuton | 9448552 | 38-center DB RCT, n=377 moderate asthma | 5-LOX inhibitor achieved 30-34% max FEV1 gain, comparable to theophylline over 13 wk (positive, active-controlled) | FDA-approved generic ER available |
| Zafirlukast | 9027267 | 28-clinic DB-PC RCT, n=146 mild-moderate asthma | 89% more symptom-free days (P=0.03) and beta-agonist-free days (P=0.001); 55% fewer health care contacts (P=0.007) (positive) | Long-standing FDA-approved generic |
| Diflunisal | 24368466 | Intl DB-PC RCT, n=130 FAP | TTR stabilizer cut 2-yr NIS+7 progression (+8.7 vs +25.0 pts; P<0.001); 29.7% vs 9.4% stable (P=0.007) (positive) | Long-standing FDA-approved generic NSAID |
| Fingolimod | 16971719 | Multicenter DB-PC RCT, n=281 relapsing MS | Lowered Gd-enhancing MRI lesions (1 & 3 vs 5; P<0.001, P=0.006) & ARR (0.35 & 0.36 vs 0.77) (positive) | FDA-approved generic since Dec 2019 |
| Sodium Phenylbutyrate | 18688762 | Phase II open-label dose-escalation, n=40 ALS | HDAC inhibitor increased depressed baseline blood histone acetylation (~50% lower at screen); 9 g/d effective (positive PD) | Off-patent active with FDA generics |

### Balanced Evidence & Safety Notes

Two trials report null or unfavorable risk-benefit outcomes in specific indications (diacerein in inflammatory knee OA, dapsone in adult primary ITP), and several repurposed studies are small or open-label (tranilast n=20, niclosamide subanalysis n=32, clofazimine n=22, sodium phenylbutyrate n=40). All systemic immunomodulators and leukotriene/NSAID agents carry class-specific toxicity profiles requiring physician monitoring (e.g., ALT elevations/bradycardia with fingolimod, GI intolerance with diacerein, hemolytic/AE burden with dapsone, renal/GI NSAID risks with diflunisal, and skin pigmentation with clofazimine).

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Amlexanox",
      "pmid": "28683283",
      "rationale": "In a double-blind, placebo-controlled RCT of 42 obese patients with type 2 diabetes and NAFLD (Cell Metab, 2017), the dual IKK-epsilon/TBK1 inhibitor amlexanox significantly reduced HbA1c and fructosamine."
    },
    {
      "name": "Diacerein",
      "pmid": "41770553",
      "rationale": "In a multicenter double-blind, placebo-controlled RCT of 262 adults with knee osteoarthritis and MRI-confirmed effusion-synovitis (JAMA Intern Med, 2026), the IL-1beta blocker diacerein (50 mg twice daily for 24 weeks) did not improve knee"
    },
    {
      "name": "Dimethyl Fumarate",
      "pmid": "31611264",
      "rationale": "In a prospective phase IV trial comparing 52 treatment-naive relapsing-remitting MS patients with 52 matched placebo controls (J Neurol Neurosurg Psychiatry, 2019), oral dimethyl fumarate reduced neurofilament light chain by 73% in CSF,"
    },
    {
      "name": "Dapsone",
      "pmid": "39874521",
      "rationale": "In a multicenter RCT of 93 adults with primary immune thrombocytopenia plus a 46-patient cohort (Blood Adv, 2025), adding dapsone to prednisone yielded a 52-week platelet response rate of 21.7% versus 8.5% with prednisone alone (P=0.17)."
    },
    {
      "name": "Clofazimine",
      "pmid": "9116272",
      "rationale": "In a phase II clinical trial of 22 patients with chronic graft-versus-host disease (Blood, 1997), oral clofazimine (300 mg/day for 90 days, then 100 mg/day) produced complete or partial responses in over 50% of patients with skin, flexion"
    },
    {
      "name": "Niclosamide",
      "pmid": "41656183",
      "rationale": "In a blinded subanalysis of the randomized, double-blind, placebo-controlled PROTECT-V trial involving 32 patients with ANCA-associated vasculitis (Arthritis Rheumatol, 2026), intranasal niclosamide reduced ENT symptoms during treatment to"
    },
    {
      "name": "Tranilast",
      "pmid": "16820373",
      "rationale": "In a 1-year RCT of 20 patients with early-stage diabetic nephropathy receiving ACEi/ARB therapy (Nephrol Dial Transplant, 2006), the TGF-beta/antifibrotic agent tranilast (100 mg three times daily) significantly lowered urinary albumin"
    },
    {
      "name": "Zileuton",
      "pmid": "9448552",
      "rationale": "In a 38-center double-blind RCT of 377 adults with moderate chronic asthma (Arch Intern Med, 1998), the 5-lipoxygenase leukotriene inhibitor zileuton (400 or 600 mg four times daily for 13 weeks) achieved 30% to 34% long-term maximal FEV1"
    },
    {
      "name": "Zafirlukast",
      "pmid": "9027267",
      "rationale": "In a 28-clinic double-blind, placebo-controlled RCT of 146 patients with mild-to-moderate asthma (Ann Intern Med, 1997), oral zafirlukast (20 mg twice daily for 13 weeks) increased symptom-free days by 89% (7.0 vs 3.7 days/month"
    },
    {
      "name": "Diflunisal",
      "pmid": "24368466",
      "rationale": "In an international double-blind, placebo-controlled RCT of 130 patients with familial amyloid polyneuropathy (JAMA, 2013), the transthyretin-stabilizing NSAID diflunisal (250 mg twice daily for 2 years) slowed NIS+7 neurological"
    },
    {
      "name": "Fingolimod",
      "pmid": "16971719",
      "rationale": "In a multicenter double-blind, placebo-controlled RCT of 281 patients with relapsing multiple sclerosis (N Engl J Med, 2006), once-daily oral fingolimod (1.25 mg or 5.0 mg for 6 months) reduced median gadolinium-enhanced MRI lesions to 1"
    },
    {
      "name": "Sodium Phenylbutyrate",
      "pmid": "18688762",
      "rationale": "In an 8-site phase II open-label dose-escalation study of 40 ALS participants (Amyotroph Lateral Scler, 2009), the histone deacetylase inhibitor sodium phenylbutyrate (9 to 21 g/day for 20 weeks) was safe and tolerable across the 26"
    }
  ]
}
```