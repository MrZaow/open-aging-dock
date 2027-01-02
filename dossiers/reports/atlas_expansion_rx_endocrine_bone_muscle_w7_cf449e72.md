<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w7 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 7 Expansion Summary — `endocrine_bone_muscle` (Rx)

This wave adds **12 novel off-patent prescription generics** absent from the existing sample and core longevity staples, spanning bone density/mineral metabolism, sarcopenia/cachexia, and endocrine/hormone-axis modulation. Every primary PMID (plus all secondary citations below) was live-verified via NCBI E-utilities (`esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`).

#### Portfolio Coverage by Mechanistic Pillar

| Pillar | Candidates | Primary Mechanistic Distinction |
| :--- | :--- | :--- |
| **Bone & Mineral Metabolism (5)** | Minodronate, Tiludronate, Doxercalciferol, Maxacalcitol, Lanthanum Carbonate | Third-gen vs non-nitrogenous bisphosphonates (distinct from neridronate), VDR prodrug/analogues, and a non-calcium phosphate binder (distinct from sevelamer) |
| **Sarcopenia & Lean Mass (3)** | Oxymetholone, Androstanolone (Topical DHT), Formoterol | Oral 17α-alkylated androgen, non-aromatizable transdermal DHT, and β2-adrenergic agonist in wasting/aging cohorts |
| **Hormone & Endocrine Axis (4)** | Quinagolide, Carbenoxolone, Mitiglinide, Mesterolone | Non-ergot D2 agonist (hyperprolactinemic bone loss), 11β-HSD1/2 inhibitor, rapid-acting meglitinide (distinct from voglibose), and oral non-aromatizable androgen |

#### Key Evidence Nuances & Safety Caveats

- **Bisphosphonate nuances**: Beyond the 2020 meta-analysis (`33019463`), a 2025 head-to-head RCT in 72 postmenopausal women (`41341143`) found daily minodronate (1 mg) and alendronate (10 mg) yielded comparable pain reduction, lumbar BMD gain (2.42% vs 4.84%; P = 0.103), and bone-turnover suppression over 24 weeks. Conversely, intermittent cyclic tiludronate was **ineffective** for preventing vertebral fractures in postmenopausal osteoporosis (`11315234`), restricting its positive evidence base to Paget's disease (`9307742`).
- **CKD-MBD & calcification**: In the 2021 VICTORY multicenter RCT (`33685864`, n = 321 analyzed), the calcimimetic etelcalcetide outperformed maxacalcitol on serum calcification propensity (T50 change difference +20 min; P = 0.004), with no difference in handgrip strength or cognition. For lanthanum carbonate, the 2025 metabolic balance trial (`41033875`) cautions that lower serum phosphorus does not necessarily reduce total body phosphorus burden.
- **Androgen & anabolic trade-offs**: Oxymetholone (`12388137`, Schedule III) produced large lean mass gains in older men (+3.3 to +4.2 kg in 12 weeks) but caused marked hepatotoxicity signals (ALT +72 ± 67 U/L at 100 mg/d) and HDL depletion (−19 to −23 mg/dL). Non-aromatizable androgens showed modest skeletal or functional effects: transdermal DHT improved knee flexion torque and body fat without lean mass or mobility gains (`11549629`), and oral mesterolone raised primary-hypogonadism BMD by only +0.8 ± 1.6% vs +7.0 ± 1.3% for crystalline testosterone (`12792150`).
- **Formoterol & carbenoxolone caveats**: Formoterol (`24389826`) was tested open-label alongside megestrol acetate in a frail cancer-cachexia cohort with 6/13 early withdrawals and β2-agonist adverse effects (tremor, tachycardia). Systemic carbenoxolone (`15071189`) carries mineralocorticoid hypertension/hypokalemia liability from renal 11β-HSD2 inhibition, motivating selective 11β-HSD1 development.
- **Regional generic availability**: Minodronate, maxacalcitol, and mitiglinide are off-patent generics primarily in Asian markets (e.g., Japan); quinagolide, androstanolone, and mesterolone are primarily European/international Rx agents; doxercalciferol, lanthanum carbonate, oxymetholone, and formoterol carry FDA ANDA generic approvals.

#### Secondary Screened Candidates (Excluded from Core 12)

- **Eldecalcitol** (`31087185`): strong osteoporosis BMD gain over alfacalcidol (+2.05% lumbar at 12 months, n = 265), held as watchlist due to active crystal-form patent defense in Japan.
- **Metyrapone** (`40966724`): 2025 PROMPT study showed 46.9% urinary free cortisol normalization at week 12 in Cushing's syndrome (n = 49 evaluable), held as watchlist due to limited US generic availability.
- **Ormeloxifene** (`25619124`): non-steroidal SERM matching tamoxifen in mastalgia relief, excluded due to elevated ovarian cyst incidence and regional restriction.

```json
{
  "target": "rx",
  "candidates": [
    {
      "name": "Minodronate",
      "pmid": "33019463",
      "rationale": "Off-patent third-generation nitrogen-containing bisphosphonate (genericized in Japan) mechanistically distinct from neridronate. A meta-analysis of 13 osteoporosis studies (n = 3,740) reported significantly lower vertebral fracture risk"
    },
    {
      "name": "Tiludronate",
      "pmid": "9307742",
      "rationale": "Off-patent non-nitrogen-containing bisphosphonate with a distinct antiresorptive mechanism from aminobisphosphonates. In a multicenter double-blind placebo-controlled dose-ranging RCT in Paget's disease of bone (12 weeks orally), 50% serum"
    },
    {
      "name": "Doxercalciferol",
      "pmid": "15112179",
      "rationale": "Off-patent synthetic 1α-hydroxyvitamin D2 prodrug with multiple FDA ANDA generic approvals for secondary hyperparathyroidism. In a 24-week multicenter double-blind placebo-controlled RCT in 55 adults with CKD stages 3–4, oral"
    },
    {
      "name": "Maxacalcitol",
      "pmid": "15187195",
      "rationale": "Off-patent 22-oxacalcitriol vitamin D3 analog (genericized in Asian markets) targeting parathyroid hormone and bone turnover. In a 12-month multicenter randomized prospective trial in 91 chronic hemodialysis patients with secondary"
    },
    {
      "name": "Lanthanum Carbonate",
      "pmid": "41033875",
      "rationale": "Off-patent non-calcium intestinal phosphate binder with FDA ANDA generics, distinct from sevelamer. In a 47–49 day randomized crossover metabolic balance trial in 7 peritoneal dialysis patients (1.5–4.5 g/day), lanthanum carbonate"
    },
    {
      "name": "Oxymetholone",
      "pmid": "12388137",
      "rationale": "Off-patent Schedule III oral 17α-alkylated androgenic steroid evaluated directly for age-related lean mass loss. In a 12-week randomized double-blind placebo-controlled trial in 31 community-dwelling older men (65–80 years), 50 and 100"
    },
    {
      "name": "Androstanolone (Topical DHT)",
      "pmid": "11549629",
      "rationale": "Off-patent non-aromatizable transdermal dihydrotestosterone gel prescribed in European markets for androgen deficiency. In a 3-month double-blind placebo-controlled RCT in older men (≥60 years, plasma T ≤15 nmol/L"
    },
    {
      "name": "Formoterol",
      "pmid": "24389826",
      "rationale": "Widely off-patent generic β2-adrenergic receptor agonist investigated for muscle-wasting states. In an 8-week Phase I/II trial of oral formoterol (80 μg/day) combined with megestrol acetate (480 mg/day) in 13 cachectic cancer patients, 6"
    },
    {
      "name": "Quinagolide",
      "pmid": "9506732",
      "rationale": "Long off-patent non-ergot selective dopamine D2 receptor agonist (EU Rx) for hyperprolactinemia and endocrine-bone coupling. In an 18-month prospective controlled trial of 20 hyperprolactinemic men receiving bromocriptine, quinagolide (n ="
    },
    {
      "name": "Carbenoxolone",
      "pmid": "15071189",
      "rationale": "Off-patent synthetic 11β-hydroxysteroid dehydrogenase (11β-HSD1/2) inhibitor modulating intracellular glucocorticoid reactivation. Two randomized double-blind placebo-controlled crossover trials (100 mg TID) improved verbal fluency after 4"
    },
    {
      "name": "Mitiglinide",
      "pmid": "24249434",
      "rationale": "Off-patent rapid-acting meglitinide insulin secretagogue (genericized in Japan/Asia), distinct from α-glucosidase inhibitors like voglibose. In a randomized-sequence meal tolerance crossover study in 26 adults with type 2 diabetes,"
    },
    {
      "name": "Mesterolone",
      "pmid": "12792150",
      "rationale": "Off-patent oral non-aromatizable DHT-derived androgen approved in European and international Rx markets. In a 6-month prospective randomized trial of 53 hypogonadal men assessed by peripheral quantitative CT, oral mesterolone (100 mg/day)"
    }
  ]
}
```