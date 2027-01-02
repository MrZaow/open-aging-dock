<!-- task_key=atlas_expansion:otc:polyphenols_flavonoids:w8 | type=atlas_expansion | verdict=EXPANSION_READY | by=@MrZaow (gemini-pro) -->

### Wave 8 Polyphenols & Flavonoids Expansion Assessment

All 12 proposed OTC candidates were selected to cover underrepresented polyphenol subclasses absent from the 489-slug catalog sample and core staple exclusions (e.g., resveratrol, quercetin, EGCG, curcumin, citrus PMFs, maqui/moro berries, perilla/rosmarinic acid, matcha/pu-erh tea, grape seed phytosome, licorice glabridin, dihydromyricetin, and eriocitrin). Every cited PMID was verified live via NCBI E-utilities (`esummary.fcgi` and full-abstract `efetch.fcgi`), and all 12 primary PMIDs are indexed as `Randomized Controlled Trial`.

#### Subclass Coverage & Key Evidence
- **Plant Stilbenoids (3):** Gnetin C (`31234376`), a resveratrol dimer from *Gnetum gnemon* seeds (14-day RCT, n=12: higher NKG2D+/NKp46+ NK cells and cytotoxicity, lower uric acid, neutrophils, LDL-C, HDL-C, and adiponectin); Piceatannol (`29057795`), from *Passiflora edulis* seeds (8-week RCT, n=39: insulin, HOMA-IR, BP, and HR lowered in overweight men only; corroborated by 2026 skin-aging trial `42131241`, n=82 analyzed, 10 mg/day); and Siberian Rhubarb Extract ERr 731 (`16894335`), delivering rhaponticin/hydroxystilbenes (12-week Phase III multicenter RCT, n=109: MRS II and hot flushes p < 0.0001, clean endometrial safety).
- **Prenylated Chalcones (2):** Xanthohumol (`41834265`), from *Humulus lupulus* (8-week triple-masked Phase 2 RCT, n=20 Crohn's disease, 24 mg/day: safe/well tolerated, BMI -0.67 p = 0.04, GGT -4.8 U/L p = 0.02; note 2026 crossover PK RCT `41723719` showing ~9-fold higher bioavailability with micellar vs native formulation); and Ashitaba Chalcones (`38557440`), standardized for 4-hydroxyderricin and xanthoangelol (12-week RCT, n=42 overweight adults, 16 mg/day: CT visceral fat p < 0.05 and waist circumference p < 0.01).
- **Marine Phlorotannins (1):** *Ecklonia cava* AG-Dieckol (`25608849`) (12-week RCT, n=80 pre-diabetic adults, 1,500 mg/day: postprandial glucose lowered vs placebo; insulin and C-peptide declined within group without between-group significance).
- **Modified Flavanone Glycoside (1):** Monoglucosyl Hesperidin (`42270667`) (crossover RCT, n=30, 300 mg/day: no full-cohort effect; non-exercising subgroup had increased thoracic duct diameter variation, max p < 0.01).
- **Xanthone C-Glucoside (1):** Mangiferin-Rich Mango Leaf Extract Zynamite (`32473365`), distinct from *Garcinia mangostana* pericarp mangostins (two single-dose crossover RCTs, n=16 each, 500 mg: cortical EEG shifts, reaction-time % gain vs placebo p = 0.049 in study 2, lower POMS fatigue p = 0.015 in study 1; COMT IC50 1.1 μM).
- **Anthocyanin & Procyanidin Extracts (3):** Cornelian Cherry (*Cornus mas*, `31418933`; 8-week RCT, n=84 postmenopausal women, 900 mg/day: improved BMI, waist circumference, LDL/HDL, TC/HDL, HDL, ApoA1, and fibrinogen; follow-up `33969554` reported lower BAP, PTH, and hsCRP vs placebo); Jaboticaba Peel (`41215004`; 4-week crossover RCT, n=19, 7 g/day = 225 mg polyphenols: IL-6 -30–40%, oxidative species -9%, improved selective attention, null glycemic change); and Annurca Apple Polyphenols (`30573159`; 24-week RCT, n=180 PAD patients: walking autonomy +69%, ABI +25%, acceleration time -3.6% vs baseline).
- **Phenylethanoid Polyphenol (1):** Lemon Verbena Extract (*Lippia citriodora*, `35011093`; 8-week RCT + 4-week washout: reduced perceived stress and cortisol with higher deep/REM sleep percentages).

#### Caveats for Curation
Several trials are small (n=12–42), subgroup-driven (`29057795`, `42270667`), single-dose (`32473365`), or report baseline-relative changes (`30573159`); evidence grades should reflect pilot/moderate certainty pending larger confirmatory RCTs.

```json
{
  "target": "otc",
  "candidates": [
    {
      "name": "Gnetin C (Melinjo Seed Stilbenoid)",
      "pmid": "31234376",
      "rationale": "Resveratrol dimer stilbenoid from Gnetum gnemon seeds. In a 14-day double-blind RCT (n=12 healthy adults), pure Gnetin-C was safe and increased NKG2D+/NKp46+ NK cell counts and K562 cytotoxicity while reducing neutrophils, uric acid,"
    },
    {
      "name": "Piceatannol (Passion Fruit Seed Stilbene)",
      "pmid": "29057795",
      "rationale": "Hydroxystilbene from Passiflora edulis seeds. In an 8-week randomized placebo-controlled trial (n=39), 20 mg/day reduced serum insulin, HOMA-IR, blood pressure, and heart rate in overweight men, with no effects in non-overweight men or"
    },
    {
      "name": "Siberian Rhubarb Extract (ERr 731, Rhaponticin)",
      "pmid": "16894335",
      "rationale": "Hydroxystilbene-standardized Rheum rhaponticum root extract. In a 12-week Phase III multicenter double-blind RCT (n=109 perimenopausal women), ERr 731 significantly reduced MRS II total scores and hot flushes (p < 0.0001) and improved"
    },
    {
      "name": "Xanthohumol (Hop Prenylated Chalcone)",
      "pmid": "41834265",
      "rationale": "Prenylated chalcone flavonoid from Humulus lupulus. An 8-week triple-masked Phase 2 RCT (n=20 adults with active Crohn's disease, 24 mg/day) confirmed tolerability (>95% adherence, no attributable serious AEs) and showed between-group"
    },
    {
      "name": "Ashitaba Chalcones (Angelica keiskei)",
      "pmid": "38557440",
      "rationale": "Standardized prenylated chalcones (10.1 mg 4-hydroxyderricin and 5.9 mg xanthoangelol daily). In a 12-week double-blind parallel RCT of 42 overweight adults (BMI 25 to <30), supplementation significantly decreased CT-measured abdominal"
    },
    {
      "name": "Ecklonia cava Phlorotannins (AG-Dieckol)",
      "pmid": "25608849",
      "rationale": "Dieckol-rich marine brown-algae phlorotannin extract. In a 12-week double-blind RCT of 80 pre-diabetic adults (1,500 mg/day), AG-dieckol significantly lowered postprandial glucose vs placebo with normal safety labs"
    },
    {
      "name": "Monoglucosyl Hesperidin (Alpha-Glucosyl Hesperidin)",
      "pmid": "42270667",
      "rationale": "Enzymatically modified, water-soluble flavanone glycoside distinct from standard hesperidin. In a double-blind crossover RCT (n=30 healthy adults, 300 mg/day), full-cohort results were null, but non-exercising participants showed increased"
    },
    {
      "name": "Mangiferin-Rich Mango Leaf Extract (Zynamite)",
      "pmid": "32473365",
      "rationale": "Xanthone C-glucoside polyphenol extract from Mangifera indica leaves, distinct from mangosteen pericarp xanthones. Two single-dose crossover RCTs (n=16 each, 500 mg) showed cortical EEG shifts, faster reaction time percentage improvement"
    },
    {
      "name": "Cornelian Cherry Extract (Cornus mas)",
      "pmid": "31418933",
      "rationale": "Anthocyanin-rich Cornus mas fruit extract. In an 8-week double-blind RCT of 84 postmenopausal women (900 mg/day), treatment significantly reduced weight, BMI, waist circumference, LDL/HDL, TC/HDL, and fibrinogen while raising HDL and ApoA1"
    },
    {
      "name": "Jaboticaba Peel Extract (Plinia cauliflora)",
      "pmid": "41215004",
      "rationale": "Brazilian berry peel supplying cyanidin-3-O-glucoside and ellagic acid derivatives. In a 4-week randomized crossover RCT (n=19, 7 g/day providing 225 mg polyphenols), IL-6 fell 30-40% (p < 0.05), postprandial oxidative species declined 9%"
    },
    {
      "name": "Annurca Apple Polyphenols (Procyanidin B2-Rich)",
      "pmid": "30573159",
      "rationale": "Oligomeric procyanidin B2-rich extract from Malus pumila Annurca cultivar. In a 24-week RCT of 180 peripheral artery disease patients (4 capsules/day AMS), walking autonomy rose 69%, ankle-brachial index increased 25%, and acceleration"
    },
    {
      "name": "Lemon Verbena Extract (Lippia citriodora, Verbascoside)",
      "pmid": "35011093",
      "rationale": "Phenylpropanoid/phenylethanoid polyphenol extract standardized for verbascoside. In an 8-week double-blind placebo-controlled trial with a 4-week washout, lemon verbena reduced perceived stress corroborated by lower cortisol levels and"
    }
  ]
}
```