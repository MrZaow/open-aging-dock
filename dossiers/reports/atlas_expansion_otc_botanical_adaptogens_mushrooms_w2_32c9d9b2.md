<!-- task_key=atlas_expansion:otc:botanical_adaptogens_mushrooms:w2 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

## Wave 2 Botanical, Adaptogen & Medicinal Mushroom Expansion (`otc`)

All **12 candidates** below were screened against the 40 sampled atlas entries (excluding *Sceletium tortuosum*, *Schisandra chinensis*, *Terminalia arjuna*, *Terminalia chebula*, *Tremella fuciformis*, *Alpinia galanga*, and *Baicalein*) and core mainstream staples (e.g., Ashwagandha, Rhodiola, Curcumin, Ginkgo, Resveratrol, Lion's Mane, Reishi, Cordyceps, Bacopa). Every primary PMID was verified live via NCBI PubMed `esearch.fcgi`, `esummary.fcgi`, and `efetch.fcgi`.

### Evidence Portfolio Overview

| Candidate | Primary Domain | Study Design & Dose | Primary PMID |
| :--- | :--- | :--- | :--- |
| Pleuran (*Pleurotus ostreatus* β-Glucan) | Immune / URTI resilience | DB-PCT, n=50 athletes, 3 mo | `21249381` |
| *Antrodia cinnamomea* Mycelium | Hepatic steatosis / TNF-α | DB-PCT, n=28 NASH, 420 mg TID, 6 mo | `32657670` |
| *Lignosus rhinocerus* Extract (Tiger Milk Mushroom) | Post-chemo HRQoL / fatigue | Phase II DB-PCT, n=52, 1,040 mg/d, 6 mo | `40450240` |
| *Sideritis scardica* Extract (Greek Mountain Tea) | Cognition / CBF / anxiety | DB-PCT, n=155 (50–70 y), 475/950 mg, 28 d | `30042362` |
| *Kaempferia parviflora* Extract (Black Ginger) | Visceral fat / triglycerides | DB-PCT, n=76 overweight, 150 mg/d, 12 wk | `30214264` |
| *Andrographis paniculata* Extract (ParActin) | Knee OA pain / stiffness | DB-PCT, n=103, 300/600 mg/d, 84 d | `30968986` |
| *Asparagus racemosus* Root Extract (Shatavari) | Perimenopause / stress | DB-PCT, n=80, 300 mg/d, 8 wk | `41209045` |
| *Mangifera indica* Leaf Extract (Zynamite S) | Processing speed / mood | DB-PC crossover, n=119, 100/150 mg acute | `40284006` |
| *Lippia citriodora* Extract (Lemon Verbena) | Cortisol / deep & REM sleep | DB-PCT, 8 wk + 4 wk washout | `35011093` |
| *Aframomum melegueta* Seed Extract | Thermogenesis / visceral fat | DB-PCT, n=70, 250 mg BID, 12 wk | `36329722` |
| *Salacia reticulata* Extract | Glycemic control / GLP-1 | DB-PCT, n=100 prediabetes, 500 mg/d, 12 wk | `42663504` |
| *Eucommia ulmoides* Bark Extract | BP / 24-h DBP variability | Multicenter DB-PCT, n=58, 4 wk | `36703729` |

### Key Evidence & Safety Nuances

- **Mushroom matrix vs. extract fidelity:** *Pleuran* (`21249381`) isolates insoluble β-(1,3/1,6)-glucan and preserves phagocytosis alongside higher NK cell counts. *Antrodia cinnamomea* dried mycelium (`32657670`) improved SteatoTest/ActiTest in NASH, whereas a separate 250 mg/d mycelia extract trial in subhealth Japanese adults (`36476310`, n=44) showed no overall PP ALT/AST effect and only a regular-drinker subgroup benefit. *Lignosus rhinocerus* TM02 (`40450240`) demonstrated safety and within-patient Global Health Status improvement (p=0.001), though physical function and fatigue improvements versus placebo were trends rather than statistically decisive endpoints.
- **Secondary nulls & replication priorities:** *Sideritis scardica* (`30042362`) improved prefrontal oxygenation acutely (Day 1) and RVIP accuracy/state anxiety chronically (Day 28), supported by an exploratory physiological/redox trial (`38474625`, SidTea+, n=28). *Mangifera indica* soluble extract (`40284006`) improved DSST, TMT, and POMS domains acutely up to 5 h, while verbal memory (RAVLT) was unchanged. *Eucommia ulmoides* Quanduzhong (`36703729`) showed office BP and 24-h DBP variability reductions over only 4 weeks without 24-h mean ABPM separation.
- **Endocrine & clinical caveats:** *Asparagus racemosus* (`41209045`) increased estradiol (p=0.003), FSH (p=0.028), and T3 (p=0.021) over 8 weeks with normal hepatic/renal markers; clinical review is prudent in hormone-sensitive populations, and a separate 2025 trial in the literature was retracted and intentionally excluded. *Salacia reticulata* (`42663504`) should be monitored for additive glucose-lowering effects alongside antidiabetic medications.
- **Rejected near-misses:** *Agaricus blazei* Murill (`22010847`) was excluded after abstract review showed null cytokine changes (IL-6, IFN-γ, TNF-α) in elderly women. *Grifola frondosa* (`42055721`) was deferred in favor of standardized extract/beta-glucan interventions because the intervention used whole mushroom baked into bread.

### Backlog Readiness

All 12 candidates are OTC-available standardized extracts/fractions (or defined mycelium) with human RCT backing, clean nomenclature, and non-overlapping aging mechanisms suitable for wave-2 ingestion and full monograph dossier generation.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Pleuran (Pleurotus ostreatus Beta-Glucan)",
      "pmid": "21249381",
      "rationale": "In a 3-month double-blind, placebo-controlled RCT in 50 athletes, insoluble β-(1,3/1,6)-glucan from Pleurotus ostreatus (Imunoglukan) significantly lowered URTI symptom incidence and increased circulating NK cell counts."
    },
    {
      "name": "Antrodia cinnamomea Mycelium",
      "pmid": "32657670",
      "rationale": "In a 6-month double-blind, placebo-controlled RCT in 28 patients with NASH, Antrodia cinnamomea mycelium (420 mg three times daily) significantly lowered TNF-α and improved SteatoTest (0.66 to 0.49, p<0.029) and ActiTest (0.46 to 0.30,"
    },
    {
      "name": "Lignosus rhinocerus Extract (Tiger Milk Mushroom)",
      "pmid": "40450240",
      "rationale": "In a 6-month phase II double-blind, placebo-controlled RCT in 52 post-chemotherapy localized breast cancer patients in remission, standardized TM02 (1,040 mg/day) was safe with no excess adverse events and showed a significant"
    },
    {
      "name": "Sideritis scardica Extract (Greek Mountain Tea)",
      "pmid": "30042362",
      "rationale": "In a double-blind, placebo- and Ginkgo-controlled parallel RCT (n=155 healthy adults aged 50–70 years), 950 mg/day Greek mountain tea for 28 days significantly reduced RVIP false alarms and state anxiety versus placebo."
    },
    {
      "name": "Kaempferia parviflora Extract (Black Ginger)",
      "pmid": "30214264",
      "rationale": "In a 12-week double-blind, placebo-controlled RCT in 76 overweight and preobese Japanese adults (BMI 24 to <30 kg/m²), 150 mg/day Kaempferia parviflora extract significantly reduced CT-measured visceral, subcutaneous, and total abdominal"
    },
    {
      "name": "Andrographis paniculata Extract (ParActin)",
      "pmid": "30968986",
      "rationale": "In an 84-day double-blind, placebo-controlled RCT in 103 adults with mild-to-moderate (grade I–II) knee osteoarthritis, andrographolide-standardized ParActin at 300 or 600 mg/day significantly reduced WOMAC pain at days 28, 56, and 84."
    },
    {
      "name": "Asparagus racemosus Root Extract (Shatavari)",
      "pmid": "41209045",
      "rationale": "In an 8-week double-blind, placebo-controlled RCT in 80 perimenopausal women (73 completed per protocol), Shatavari root extract (300 mg/day) significantly improved Menopause Rating Scale domains, Perceived Stress Scale scores (p<0.0001),"
    },
    {
      "name": "Mangifera indica Leaf Extract (Zynamite S)",
      "pmid": "40284006",
      "rationale": "In a double-blind, placebo-controlled crossover RCT in 119 young adults, acute single doses of 100 mg and 150 mg soluble mangiferin-rich mango leaf extract improved processing speed (DSST), cognitive flexibility (TMT), and POMS tension,"
    },
    {
      "name": "Lippia citriodora Extract (Lemon Verbena)",
      "pmid": "35011093",
      "rationale": "In an 8-week double-blind, placebo-controlled RCT with a 4-week washout, phenylpropanoid-purified lemon verbena extract significantly reduced perceived stress and cortisol levels, with stress relief persisting after washout."
    },
    {
      "name": "Aframomum melegueta Seed Extract (Grains of Paradise)",
      "pmid": "36329722",
      "rationale": "In a 12-week double-blind, placebo-controlled RCT in 70 overweight adults (BMI 25–30 kg/m²), 250 mg twice daily of 6-paradol-standardized AfperFit significantly increased indirect-calorimetry energy expenditure (p<0.01) and lowered"
    },
    {
      "name": "Salacia reticulata Extract",
      "pmid": "42663504",
      "rationale": "In a 12-week double-blind, placebo-controlled RCT in 100 adults with prediabetes, standardized Salacia reticulata extract (500 mg/day) significantly lowered fasting plasma glucose, 90- and 120-minute postprandial glucose, OGTT glucose AUCs"
    },
    {
      "name": "Eucommia ulmoides Bark Extract",
      "pmid": "36703729",
      "rationale": "In a 4-week multicenter double-blind, placebo-controlled RCT in patients with low-to-moderate risk grade 1 hypertension (58 entering the treatment period), single-herb Eucommia ulmoides bark extract capsules (Quanduzhong) significantly"
    }
  ]
}
```