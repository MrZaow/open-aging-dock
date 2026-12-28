<!-- task_key=supplement_evidence_audit:vitamin_a_retinol_beta_carotene | type=supplement_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin A (Retinol / Beta-Carotene) — OTC Oral Supplements

**Verdict:** `TIER_4` (replete-adult OTC aging/prevention supplement) | **Category:** `cells` | **Scope:** Oral OTC supplements (retinyl palmitate/acetate, beta-carotene); excludes topical/Rx retinoids and pediatric deficiency programs.

## 1. Executive Summary
Vitamin A is an essential nutrient, yet high-dose oral supplementation in well-nourished adults shows a stark mismatch between observational/preclinical rationale and randomized trials. **Supplemental beta-carotene increases lung cancer and CV/all-cause mortality**, while **excess preformed retinol carries a narrow safety margin** due to teratogenicity, chronic hepatic fibrosis, and hip fracture risk.

## 2. Human Clinical Evidence vs. Preclinical Hype
- **Preclinical Gap:** Carotenoid-rich diets inversely track cancer in cohorts, and cell/rodent studies show RAR/RXR differentiation and antioxidant activity; isolated high-dose pills failed in RCTs.
- **ATBC (1994, PMID: 8127329):** 29,133 male smokers (5–8 y; 20 mg/d beta-carotene). Lung cancer **+18%** (95% CI 3–36%); total mortality **+8%** (1–16%).
- **CARET (1996, PMID: 8602180):** 18,314 smokers/asbestos workers (30 mg/d beta-carotene + 25,000 IU/d retinyl palmitate). Halted 21 mo early: lung cancer **RR 1.28** (1.04–1.57; P=0.02), all-cause death **RR 1.17** (1.03–1.33), lung cancer death **RR 1.46** (1.07–2.00), CVD death **RR 1.26** (0.99–1.61).
- **AREDS2 10-Yr (2022, PMID: 35653117):** 3,882 AMD patients. Beta-carotene nearly doubled lung cancer (**OR 1.82**, 1.06–3.12; P=0.02); lutein/zeaxanthin showed no excess risk (OR 1.15, P=0.46) and lower late-AMD progression vs. beta-carotene (HR 0.85, P=0.02).
- **Cochrane (Bjelakovic 2012, PMID: 22419320):** 78 RCTs (N=296,707). Low-bias trials: **beta-carotene raised mortality** (26 trials, **RR 1.05**, 1.01–1.09); vitamin A alone RR 1.07 (0.97–1.18), with significant **dose-mortality regression** (RR 1.0006, 1.0002–1.001; P=0.002).
- **USPSTF 2022 (O'Connor, PMID: 35727272):** 84 studies (N=739,803). Beta-carotene (+/- vitamin A) raised lung cancer (**OR 1.20**, 1.01–1.42; n=94,830) and CVD death (**OR 1.10**, 1.02–1.19; n=94,506), supporting the **Grade D recommendation against** CVD/cancer prevention; limited data flagged vitamin A hip-fracture harm.
- **Fracture Risk:** Feskanich 2002 (PMID: 11754708): retinol ≥2,000 vs. <500 µg/d → hip fracture **RR 1.89** (1.33–2.68). Wu 2014 (PMID: 24700407; 283,930 intake + 8,725 serum): hip fracture rose with vitamin A (**adj. RR 1.29**) and retinol (**adj. RR 1.40**, 1.03–1.91); U-shaped serum curve (high RR 1.87; low RR 1.56); beta-carotene neutral (RR 0.82).
- **Deficiency Context:** Cochrane 2022 (Imdad, PMID: 35294044; 47 studies, ~1.22M children 6–59 mo, LMICs): **RR 0.88** (0.83–0.93) mortality; night blindness RR 0.32; Bitot's spots RR 0.42. Not applicable to replete adults.

## 3. Bioavailability, First-Pass & Hepatic Storage
- **Absorption & Cleavage (PMID: 21718801):** Retinyl esters hydrolyze to retinol with high absorption; beta-carotene enters partly via **SR-BI** and undergoes feedback-/polymorphism-regulated **BCO1** cleavage. **NIH ODS:** 1 µg RAE = 1 µg retinol = 2 µg supplemental or 12 µg dietary beta-carotene.
- **Storage & Catabolism:** Enterocyte **LRAT** re-esterifies retinol into chylomicrons; the liver stores **80–90%** of body reserves in stellate (Ito) cells, mobilizing retinol via **RBP4–TTR**. Clearance uses **CYP26** hydroxylation and phase II **UGT glucuronidation** (biliary/urinary). Preformed retinol bypasses BCO1 feedback, causing cumulative storage overload.

## 4. Upper Limits, Hepatotoxicity & Interactions
- **EFSA 2024 (PMID: 38846679) & NIH ODS:** Adult preformed UL = **3,000 µg RE/d** (EFSA; 600–2,600 pediatric) / **3,000 µg RAE/d (10,000 IU)** (NIH; RDA 900 µg men, 700 women, 770 pregnancy, 1,300 lactation), anchored on **teratogenicity**. Avoid liver/offal in pregnancy/planning (≤1×/mo otherwise). **No beta-carotene UL**, yet EFSA warns **smokers to avoid supplements**.
- **LiverTox (NBK548165):** Chronic excess (>25,000–50,000 IU/d) drives stellate-cell hypertrophy, lipidosis, ROS/TGF-β activation, **perisinusoidal fibrosis**, and **non-cirrhotic portal hypertension** or cirrhosis, often with mild/normal enzymes early.
- **Interactions (NIH ODS):** Oral retinoids (isotretinoin, acitretin) → additive toxicity; **orlistat** → malabsorption (separate ≥2 h); **warfarin** → rare bleeding risk.

## 5. Bottom Line
Obtain vitamin A from whole foods (vegetables for regulated beta-carotene; balanced animal foods). Standalone OTC anti-aging supplementation merits **`TIER_4`**.

```json
{
  "id": "vitamin_a_retinol_beta_carotene",
  "tier": 4,
  "category": "cells",
  "name_fr": "Vitamine A (Rétinol / Bêta-carotène)",
  "name_en": "Vitamin A (Retinol / Beta-Carotene)",
  "subtitle_fr": "Nutriment essentiel, mais supplémentation préventive déconseillée : balance bénéfices/risques défavorable chez l'adulte non carencé",
  "subtitle_en": "Essential nutrient, yet poor OTC anti-aging supplement: net harm signals for beta-carotene and narrow retinol toxicity margin",
  "verdict_fr": "Tier 4 en supplémentation longévité/prévention grand public. Si la vitamine A est indispensable pour prévenir les carences (mortalité infantile en zone endémique, malabsorption), les grands essais randomisés chez l'adulte bien nourri n'ont montré aucun bénéfice cardiovasculaire, oncologique ou de longévité. Le bêta-carotène isolé augmente le cancer du poumon et la mortalité cardiovasculaire (recommandation Grade D USPSTF ; avertissement EFSA 2024 pour les fumeurs), tandis que le rétinol préformé expose à la tératogénicité, à l'hépatotoxicité chronique (LiverTox) et à un sur-risque de fracture de hanche à forte dose.",
  "verdict_en": "Tier 4 as an OTC aging, longevity, or disease-prevention supplement. While vitamin A is essential to treat or prevent deficiency (e.g., LMIC pediatric mortality, fat-malabsorption disorders), large human RCTs in replete adults show zero CVD, cancer, or mortality benefit. Supplemental beta-carotene raises lung cancer and cardiovascular mortality (USPSTF Grade D against; EFSA 2024 warning for smokers), and high-dose preformed retinol carries teratogenicity, chronic LiverTox hepatotoxicity, and hip fracture risks with a narrow safety margin above nutritional needs.",
  "profile_fr": "La vitamine A regroupe le rétinol préformé (esters de rétinyle d'origine animale : foie, œufs, produits laitiers) et les caroténoïdes provitamine A (bêta-carotène végétal). Ses métabolites actifs (rétinal, acide rétinoïque) régulent la vision, la différenciation épithéliale, l'immunité et la transcription génique (récepteurs RAR/RXR). Ce sont des données observationnelles sur l'alimentation riche en végétaux et des travaux précliniques antioxydants qui ont motivé sa mise en gélules, sans confirmation par les essais d'intervention. Cet audit porte sur les compléments oraux OTC, hors rétinoïdes topiques ou sur ordonnance.",
  "profile_en": "Vitamin A encompasses preformed retinol (retinyl esters from animal foods: liver, eggs, dairy) and provitamin A carotenoids (plant beta-carotene). Active metabolites (retinal, retinoic acid) govern vision, epithelial differentiation, immunity, and gene transcription via RAR/RXR nuclear receptors. Observational links between carotenoid-rich diets and lower cancer risk—plus preclinical antioxidant models—drove high-dose OTC supplementation, which failed in randomized trials. This audit covers oral OTC supplements, not topical or prescription dermatologic retinoids.",
  "dose_form_fr": "Apports de référence (NIH ODS, 19+ ans) : 900 µg RAE/j (hommes) et 700 µg RAE/j (femmes ; 770 grossesse, 1 300 allaitement). Équivalences : 1 µg RAE = 1 µg rétinol = 2 µg bêta-carotène en complément = 12 µg bêta-carotène alimentaire. Aucune dose « anti-âge » n'est justifiée : privilégier l'alimentation. En cas de multivitamine justifiée, rester sous les AJR et éviter le bêta-carotène isolé (surtout fumeurs/ex-fumeurs). Formes OTC usuelles : palmitate ou acétate de rétinyle et bêta-carotène ; pour la DMLA (formule AREDS2), la lutéine/zéaxanthine a remplacé le bêta-carotène.",
  "dose_form_en": "Adult RDAs (NIH ODS, 19+ y): 900 µg RAE/day (men) and 700 µg RAE/day (women; 770 pregnancy, 1,300 lactation). Conversions: 1 µg RAE = 1 µg retinol = 2 µg supplemental beta-carotene = 12 µg dietary beta-carotene. No supraphysiologic 'anti-aging' dose is warranted; meet needs via food. If a multivitamin is clinically indicated, stay within RDA and avoid standalone beta-carotene (especially smokers/former smokers). Common OTC forms include retinyl palmitate, retinyl acetate, and beta-carotene; AREDS2 AMD formulas replaced beta-carotene with lutein/zeaxanthin.",
  "safety_fr": "Limites supérieures (UL) pour le rétinol préformé adulte : 3 000 µg RE/j (EFSA 2024 ; 600–2 600 µg RE/j chez l'enfant/ado) et 3 000 µg RAE/j (10 000 UI, NIH ODS). L'effet critique retenu est la tératogénicité (malformations fœtales) ; l'EFSA déconseille le foie en cas de grossesse ou projet. Pas d'UL chiffrée pour le bêta-carotène, mais compléments à éviter chez les fumeurs. LiverTox documente une hépatotoxicité chronique (souvent >25 000–50 000 UI/j) : hypertrophie des cellules stellaires, fibrose périsinusoïdale, hypertension portale non cirrhotique. Interactions (NIH ODS) : rétinoïdes oraux (isotrétinoïne, acitrétine : toxicité additive), orlistat (malabsorption, espacer ≥2 h), warfarine (saignements rares).",
  "safety_en": "Adult Upper Levels (UL) for preformed vitamin A: 3,000 µg RE/day (EFSA 2024; 600–2,600 µg RE/day for infants to teens) and 3,000 µg RAE/day (10,000 IU, NIH ODS), anchored on teratogenicity; pregnant women or those planning pregnancy should avoid liver products. No numeric UL is set for beta-carotene, yet EFSA warns smokers to avoid supplemental forms. LiverTox documents chronic hepatotoxicity (typically >25,000–50,000 IU/day): stellate-cell hypertrophy, perisinusoidal fibrosis, and non-cirrhotic portal hypertension (often mild/normal enzymes early). NIH ODS interactions: oral retinoids (isotretinoin/acitretin, additive toxicity), orlistat (separate ≥2 h), warfarin (rare bleeding risk).",
  "human_evidence_fr": "Essais pivots de prévention : négatifs ou délétères. ATBC (1994, n=29 133 fumeurs, 20 mg/j bêta-carotène) : cancer du poumon +18 % (IC95 3–36 %), mortalité totale +8 % (1–16 %). CARET (1996, n=18 314, bêta-carotène + 25 000 UI rétinol) : arrêté précocement (RR poumon 1,28 ; mortalité totale 1,17 ; décès poumon 1,46). AREDS2 à 10 ans (2022, n=3 882) : OR poumon 1,82 (1,06–3,12). Cochrane 2012 (78 ECR, N=296 707) : hausse de mortalité avec bêta-carotène (RR 1,05 ; 1,01–1,09) et association dose-mortalité pour vitamine A (P=0,002). USPSTF 2022 (N=739 803) : OR poumon 1,20 et décès CV 1,10. Méta-analyse Wu 2014 : fracture de hanche accrue (rétinol RR 1,40 ; courbe en U sérique). Seul bénéfice solide : carence (Cochrane 2022, 1,22 M enfants, RR mortalité 0,88).",
  "human_evidence_en": "Landmark prevention RCTs show null or harmful outcomes. ATBC (1994, n=29,133 male smokers, 20 mg/d beta-carotene): +18% lung cancer (95% CI 3–36%) and +8% total mortality (1–16%). CARET (1996, n=18,314, beta-carotene + 25,000 IU retinol): halted early (lung cancer RR 1.28; all-cause death RR 1.17; lung cancer death RR 1.46). AREDS2 10-yr follow-up (2022, n=3,882): lung cancer OR 1.82 (1.06–3.12). Cochrane 2012 (78 RCTs, N=296,707): higher mortality with beta-carotene (RR 1.05; 1.01–1.09) and vitamin A dose-mortality link (P=0.002). USPSTF 2022 (N=739,803): lung cancer OR 1.20, CV death OR 1.10. Wu 2014 meta-analysis: hip fracture risk with high retinol (RR 1.40; U-shaped serum curve). Robust benefit applies only to deficiency (Cochrane 2022, ~1.22M children, mortality RR 0.88).",
  "pk_liver_fr": "Les esters de rétinyle sont hydrolysés en rétinol dans la lumière intestinale puis absorbés efficacement ; le bêta-carotène passe via SR-BI et est partiellement clivé par l'enzyme BCO1 (régulée par rétrocontrôle et polymorphisme génétique) en rétinal puis rétinol. Dans l'entérocyte, le rétinol est ré-estérifié (LRAT), incorporé aux chylomicrons et acheminé via la lymphe vers le foie. Celui-ci stocke 80–90 % des réserves totales dans les cellules stellaires (Ito). Le transport sanguin régulé repose sur le complexe RBP4-TTR. L'élimination implique l'oxydation de l'acide rétinoïque par les cytochromes CYP26 et la glucuronidation UGT (bêta-glucuronides) biliaire/urinaire, expliquant la forte accumulation hépatique du rétinol en excès.",
  "pk_liver_en": "Preformed retinyl esters are hydrolyzed to retinol in the intestinal lumen and absorbed efficiently, whereas beta-carotene enters partly via SR-BI and undergoes feedback- and polymorphism-regulated cleavage by BCO1 into retinal then retinol. Inside enterocytes, retinol is re-esterified by LRAT, packaged into chylomicrons, and delivered via lymphatics to the liver—which stores 80–90% of total body reserves in hepatic stellate (Ito) cells. Regulated plasma mobilization occurs via the RBP4-TTR complex. Clearance relies on CYP26 hydroxylation of retinoic acid and phase II UGT glucuronidation into biliary/urinary retinoid glucuronides; because preformed retinol bypasses BCO1 feedback, chronic excess progressively accumulates in stellate cells.",
  "pmids": [
    "8127329",
    "8602180",
    "22419320",
    "35727272",
    "35653117",
    "38846679",
    "24700407",
    "35294044"
  ],
  "refs": [
    {
      "label": "EFSA (2024) – UL for preformed vitamin A & beta-carotene",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38846679/"
    },
    {
      "label": "USPSTF Evidence Report (2022) – O'Connor et al., JAMA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35727272/"
    },
    {
      "label": "Cochrane (2012) – Bjelakovic et al., antioxidant mortality",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22419320/"
    },
    {
      "label": "AREDS2 10-yr (2022) – Chew et al., JAMA Ophthalmology",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35653117/"
    },
    {
      "label": "NIH ODS – Vitamin A and Carotenoids Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminA-HealthProfessional/"
    },
    {
      "label": "NCBI LiverTox – Vitamin A monograph (NBK548165)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548165/"
    }
  ]
}
```