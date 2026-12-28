<!-- task_key=supplement_evidence_audit:niacin_vitamin_b3 | type=supplement_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Niacin (Vitamin B3) — OTC Aging & Health Supplement

## 1. Verdict & Framing — TIER 4
Niacin (vitamin B3: nicotinic acid [NA], nicotinamide [NAM]) is an **essential micronutrient** (RDA 14–16 mg NE/d) preventing pellagra and supporting NAD+/NADP+ metabolism. That must be separated from **high-dose OTC supplementation** (100–1,500+ mg/d) marketed for heart health, HDL raising, or "NAD+ longevity."

As an OTC aging/health supplement, niacin is **TIER_4**: null modern CV outcome RCTs on statins, no healthy-aging RCTs, poor bioavailability for "no-flush" inositol hexanicotinate (IHN), and established toxicity (hepatotoxicity, new-onset diabetes, serious AEs, and excess 4PY/2PY vascular inflammation signals).

## 2. Human Clinical Evidence vs. Hype
| Study (PMID) | Design & Population | Key Human Outcome |
| :--- | :--- | :--- |
| D'Andrea 2019 (`30977858`) | Meta-analysis, 17 RCTs (n = 35,760) | **No modern secondary CV benefit.** Monotherapy drops (ACS/stroke RR 0.74, revasc 0.51) came mainly from 2 pre-statin 1970s–1980s trials. |
| HPS2-THRIVE 2014 (`25014686`) | RCT, n = 25,673, ER NA 2 g + laropiprant (3.9 y) | **Null primary endpoint** (13.2% vs 13.7%; RR 0.96, 95% CI 0.90–1.03, P = 0.29). Excess serious AEs: diabetes control (+3.7 pp), new diabetes (+1.3 pp), infection (+1.4 pp), GI (+1.0 pp), musculoskeletal (+0.7 pp), bleeding (+0.7 pp), skin (+0.3 pp). |
| AIM-HIGH 2011 (`22085343`) | RCT, n = 3,414, ER NA 1.5–2 g + statin (3 y) | **Stopped early for futility** (16.4% vs 16.2%; HR 1.02, 95% CI 0.87–1.21, P = 0.79) despite HDL 35→42 mg/dL, TG 164→122 mg/dL. |
| Goldie 2016 (`26370223`) | Meta-analysis, 11 RCTs (n = 26,340, 3.6 y) | **New-onset diabetes RR 1.34** (95% CI 1.21–1.49; I² = 0.0%); NNH = 43 over 5 yrs, independent of statin or laropiprant. |
| Ferrell 2024 (`38374343`) | Cohorts: n = 1,162; US 2,331; EU 832 + mice | Observational: excess **2PY/4PY** linked to 3-yr MACE (adj HR 2PY 1.64–2.02; 4PY 1.89–1.99); rs10496731–sVCAM-1 (n = 106,000, P = 3.6×10⁻¹⁸). Mice: 4PY (not 2PY) induced VCAM-1/leukocyte adhesion. |
| Pirinen 2020 (`32640244`) | Open-label pilot (NCT03973203), 5 pts + 10 ctrl | NA 750–1,000 mg/d raised blood NAD+ up to 8×, restored muscle NAD+, lowered liver fat, improved strength in rare mito-myopathy. **Not healthy-aging RCT data.** |
| Keenan 2013 (`23351578`) | 6-wk RCT (n = 120) + PK (n = 5/arm) | WMER NA 1.5 g/d improved LDL (−18%), HDL (+12%, P < 0.001). **"No-flush" IHN: no evidence of bioavailability or lipid benefit vs placebo.** |

## 3. Bioavailability, First-Pass & Forms
Oral NA is rapidly absorbed, then undergoes saturable **gut-wall/hepatic first-pass metabolism** via: (1) high-capacity glycine conjugation (**nicotinuric acid**, renally excreted); (2) low-capacity amidation (**NAM, NAD+**, methylated/oxidized **2PY, 4PY**).
- **IR:** Fast peak (30–60 min), intense GPR109A/PGD₂ flushing.
- **SR:** Slow release maximizes hepatic extraction, lowers unchanged bioavailability, and overloads amidation — **12/23 (52%) hepatotoxicity** vs 0/23 IR; 78% vs 39% withdrawals (McKenney 1994, `8309029`, 500–3,000 mg/d).
- **ER:** ~6 h release reduces flushing/hepatotoxicity vs IR/SR, yet failed hard CV outcomes.
- **IHN ("no-flush"):** No evidence of bioavailability or lipid efficacy vs placebo (`23351578`).
- **NAM:** No flushing (bypasses GPR109A), no lipid effect, generates 2PY/4PY at excess doses.

## 4. Upper Limits, LiverTox & Interactions
- **EFSA/SCF UL (adults, supplements/fortified food):** **10 mg/d** free NA (flushing ~30 mg/d, UF = 3); **900 mg/d** NAM (NOAEL 25 mg/kg/d, UF = 2). Excludes pregnancy/lactation & supervised therapy.
- **NIH ODS UL (synthetic niacin):** **35 mg/d** (flushing). Dietary RDA: 14 mg/d (F), 16 mg/d (M).
- **LiverTox (NBK548176):** Score **A[HD]** (>50 published cases of intrinsic, dose-dependent liver injury at 1,000–6,000 mg/d; OTC SR forms risk acute liver failure/transplantation).
- **Interactions:** Statins (myopathy/rhabdomyolysis); antidiabetics (insulin resistance/hyperglycemia); bile acid sequestrants (bind NA ~98% in vitro; separate 4–6 h); antihypertensives (vasodilation); antiplatelets/anticoagulants (bleeding signal); aspirin (blunts flushing).

## 5. Takeaway
Healthy adults meeting 14–16 mg NE/d via food need no high-dose OTC niacin; avoid unlabeled SR matrices and ineffective IHN. Any NA >35 mg/d belongs strictly under medical monitoring (transaminases, glucose/HbA1c, uric acid).

```json
{
  "id": "niacin_vitamin_b3",
  "tier": 4,
  "category": "cardio",
  "name_fr": "Niacine (Vitamine B3)",
  "name_en": "Niacin (Vitamin B3)",
  "subtitle_fr": "Vitamine essentielle (14–16 mg/j), mais supplémentation OTC à haute dose défavorable : échec CV, diabète, hépatotoxicité SR et 4PY.",
  "subtitle_en": "Essential vitamin (14–16 mg/d), yet high-dose OTC use fails CV outcome RCTs with diabetes, SR hepatotoxicity, and 4PY inflammation risks.",
  "verdict_fr": "Verdict Tier 4 en complément OTC santé/longévité. À dose nutritionnelle (14–16 mg NE/j), la niacine est indispensable contre la pellagre. Mais en automédication à forte dose (100–1 500 mg/j), la balance bénéfice-risque est défavorable : aucun gain cardiovasculaire sous statine dans 29 000+ patients (AIM-HIGH, HPS2-THRIVE), absence d’essai anti-âge chez le sujet sain, inefficacité de la forme « sans flush » (IHN) et risques avérés de diabète (+34 %), d’hépatotoxicité (surtout à libération prolongée SR) et d’inflammation vasculaire (4PY/2PY).",
  "verdict_en": "Tier 4 verdict as an OTC aging/health supplement. At nutritional intakes (14–16 mg NE/d), niacin is essential to prevent pellagra. As high-dose self-supplementation (100–1,500+ mg/d), however, risk outweighs benefit: zero incremental cardiovascular benefit over statins in 29,000+ patients (AIM-HIGH, HPS2-THRIVE), no healthy-aging RCTs, ineffective 'no-flush' IHN forms, and clear risks of new-onset diabetes (+34%), hepatotoxicity (notably OTC SR matrices), and excess 4PY/2PY vascular inflammation.",
  "profile_fr": "La vitamine B3 regroupe l’acide nicotinique (NA), le nicotinamide (NAM) et des esters commerciaux comme l’hexanicotinate d’inositol (IHN). Précurseur du NAD+/NADP+, le NA à dose pharmacologique active le récepteur GPR109A, freine la lipolyse, augmente le HDL et baisse les triglycérides et le LDL. Ces biomarqueurs favorables ont motivé son marketing « cœur » et « longévité », mais les essais d’événements cliniques durs et la découverte des métabolites pro-inflammatoires 2PY/4PY contredisent ce récit hors indication médicale spécialisée.",
  "profile_en": "Vitamin B3 encompasses nicotinic acid (NA), nicotinamide (NAM), and commercial esters like inositol hexanicotinate (IHN). As an NAD+/NADP+ precursor, pharmacological NA activates GPR109A, acutely suppressing lipolysis while raising HDL and lowering triglycerides and LDL. Those surrogate lipid shifts fueled decades of heart-health and longevity marketing, yet hard clinical endpoint trials and recent 2PY/4PY vascular inflammation findings contradict routine OTC use outside specialist-supervised care.",
  "dose_form_fr": "Besoins nutritionnels adultes : 14–16 mg NE/j (alimentation). Les limites maximales de sécurité pour compléments sont de 10 mg/j pour le NA libre (EFSA/SCF, flush cutané) et 35 mg/j (NIH ODS), contre 900 mg/j pour le NAM (EFSA, sans flush). Formes OTC à éviter sans avis médical : libération soutenue/lente (SR), associée à un risque hépatique majeur ; hexanicotinate d’inositol (« no-flush »), sans preuve de biodisponibilité ni d’effet lipidique. Les doses pharmacologiques (500–2 000 mg/j) relèvent exclusivement du suivi médical.",
  "dose_form_en": "Adult dietary needs are 14–16 mg NE/d (food). Supplemental upper intake limits are 10 mg/d for free NA (EFSA/SCF, flushing) and 35 mg/d (NIH ODS), versus 900 mg/d for NAM (EFSA, non-flushing). Avoid self-dosing sustained-release (SR) OTC tablets due to high hepatotoxicity risk, and skip inositol hexanicotinate ('no-flush'), which lacks evidence of bioavailability or lipid efficacy. Pharmacologic doses (500–2,000 mg/d) require strict physician oversight and lab monitoring.",
  "safety_fr": "Score LiverTox A[HD] : hépatotoxicité intrinsèque dose-dépendante bien documentée (>50 cas publiés, parfois hépatite fulminante), maximale avec les formes SR (52 % vs 0 % IR dans McKenney 1994, jusqu’à 3 000 mg/j). Autres risques : flush GPR109A, hyperglycémie et diabète de novo (RR 1,34 ; NNH = 43 sur 5 ans), infections (+1,4 pt), hémorragies (+0,7 pt) et atteintes digestives/musculaires (HPS2-THRIVE). Interactions majeures : statines (myopathie), antidiabétiques, chélateurs biliaires (espacer 4–6 h), antihypertenseurs et anticoagulants/antiagrégants. Vigilance sur les excipients SR non signalés.",
  "safety_en": "LiverTox score A[HD]: well-established, intrinsic, dose-dependent liver injury (>50 published cases, up to acute liver failure), worst with OTC SR forms (52% vs 0% IR in McKenney 1994, up to 3,000 mg/d). Additional risks: GPR109A flushing, hyperglycemia/new-onset diabetes (RR 1.34; NNH = 43 over 5 yrs), infections (+1.4 pp), bleeding (+0.7 pp), GI and musculoskeletal AEs (HPS2-THRIVE). Interactions: statins (myopathy), antidiabetics, bile acid sequestrants (separate 4–6 h), antihypertensives, and antiplatelets/anticoagulants. Watch for unlabeled SR binders.",
  "human_evidence_fr": "Méta-analyse D’Andrea 2019 (17 ECR, n = 35 760) : aucun effet préventif CV global moderne ; les baisses en monothérapie (SCA/AVC RR 0,74) proviennent de 2 essais pré-statines (1970–1980). AIM-HIGH (n = 3 414, HR 1,02, P = 0,79) et HPS2-THRIVE (n = 25 673, RR 0,96, P = 0,29) sont négatifs sous statine. Goldie 2016 (n = 26 340) confirme un excès de diabète (RR 1,34). Ferrell 2024 associe en observationnel 2PY/4PY au MACE à 3 ans (HR 1,64–2,02) ; 4PY induit VCAM-1 chez la souris. Pirinen 2020 (n = 5, myopathie ouverte) ne valide pas le vieillissement sain.",
  "human_evidence_en": "D'Andrea 2019 meta-analysis (17 RCTs, n = 35,760) found no modern secondary CV prevention benefit; monotherapy drops (ACS/stroke RR 0.74) stemmed mainly from 2 pre-statin 1970s–1980s trials. AIM-HIGH (n = 3,414, HR 1.02, P = 0.79) and HPS2-THRIVE (n = 25,673, RR 0.96, P = 0.29) were null on statins. Goldie 2016 (n = 26,340) confirmed excess diabetes (RR 1.34). Ferrell 2024 observationally linked 2PY/4PY to 3-yr MACE (HR 1.64–2.02); 4PY induced VCAM-1 inflammation in mice. Pirinen 2020 (open-label n = 5 mito-myopathy) is not healthy-aging evidence.",
  "pk_liver_fr": "Absorption orale rapide et quasi complète, suivie d’un fort premier passage intestinal et hépatique saturable selon deux voies : conjugaison à la glycine (acide nicotinurique, excrété dans l’urine) et amidation vers le nicotinamide, le NAD+ puis les métabolites terminaux méthylés/oxydés 2PY et 4PY. La cinétique de libération dicte le profil : pic rapide IR (30–60 min, flush intense) ; libération lente SR (faible biodisponibilité inchangée, surcharge d’amidation hépatique toxique) ; ER intermédiaire (~6 h) ; IHN (« sans flush ») sans preuve de biodisponibilité face au placebo.",
  "pk_liver_en": "Oral nicotinic acid is rapidly and nearly completely absorbed, then undergoes saturable gut-wall and hepatic first-pass metabolism via two pathways: glycine conjugation to nicotinuric acid (renally excreted) and amidation to nicotinamide, NAD+, and terminal methylated/oxidized metabolites 2PY and 4PY. Dissolution dictates toxicity: IR spikes rapidly (30–60 min, severe flushing); SR sharply lowers unchanged bioavailability while overloading hepatic amidation (hepatotoxicity); ER releases over ~6 h; IHN ('no-flush') showed no evidence of bioavailability vs placebo.",
  "pmids": [
    "30977858",
    "25014686",
    "22085343",
    "38374343",
    "26370223",
    "32640244",
    "8309029",
    "23351578"
  ],
  "refs": [
    {
      "label": "NIH ODS — Niacin Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/Niacin-HealthProfessional/"
    },
    {
      "label": "NCBI LiverTox — Niacin (Vitamin B3), NBK548176 (Score A[HD])",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548176/"
    },
    {
      "label": "EFSA — Tolerable Upper Intake Levels for Vitamins and Minerals",
      "url": "https://www.efsa.europa.eu/sites/default/files/assets/ndatolerableuil.pdf"
    },
    {
      "label": "PubMed — D'Andrea et al. 2019 (JAMA Netw Open, n=35,760)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30977858/"
    },
    {
      "label": "PubMed — HPS2-THRIVE 2014 (NEJM, n=25,673)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25014686/"
    },
    {
      "label": "PubMed — Ferrell et al. 2024 (Nat Med, 4PY & MACE risk)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38374343/"
    }
  ]
}
```