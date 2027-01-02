<!-- task_key=generics_evidence_audit:indomethacin | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## 1. Clinical Verdict & Scope (`TIER_4` — Rx-Only, Doctor Discussion Only)

**Indomethacin** is an off-patent non-selective indole-acetic-acid NSAID (COX-1/COX-2 inhibitor) rated **`TIER_4` (unfavorable longevity risk-benefit)**. This summary is **strictly for physician discussion**—no personal dosing or self-medication advice. Despite approved acute/rheumatologic uses and single-dose procedural prophylaxis, chronic off-label use for inflammaging or neuroprotection lacks RCT support and carries one of the **worst geriatric toxicity profiles among NSAIDs**.

## 2. Human Clinical Trials & Preclinical Aging Signal

- **AD Pilot — Rogers et al., *Neurology* 1993 (`8351023`)**: 6-month double-blind RCT (n=44 randomized), oral 100–150 mg/day in mild-to-moderate AD. Cognitive battery changed **+1.3% (±1.8%)** vs **−8.4% (±2.3%)** on placebo (*p*<0.003), limited by small scale and adverse-reaction dropouts.
- **AD Follow-Up — de Jong et al., *PLoS One* 2008 (`18213383`)**: 12-month multicenter RCT (n=51; 19/26 indomethacin, 19/25 placebo completed), **100 mg/day** PO vs placebo with mandatory **omeprazole**. ADAS-cog declined **7.8±7.6** vs **9.3±10.0** (diff 1.5, 95% CI −4.5 to 7.5; NS); all secondary endpoints NS; underpowered/inconclusive due to recruitment failure.
- **Healthy Aging / Lifespan RCTs**: **None** exist for mortality, healthspan, frailty, or senescence biomarkers.
- **Acute Benchmark — Elmunzer et al., *NEJM* 2012 (`22494121`, NCT00820612)**: Multicenter RCT (n=602; 82% suspected sphincter of Oddi dysfunction). A **single post-ERCP rectal dose** cut pancreatitis from **52/307 (16.9%)** to **27/295 (9.2%)** (*p*=0.005) and moderate-to-severe cases from **8.8%** to **4.4%** (*p*=0.03)—inpatient acute use only.
- **Preclinical Warning — Tu et al., *J Appl Toxicol* 2024 (`38840409`)**: In aged *C. elegans*, unlike aspirin/ibuprofen, **indomethacin accelerated aging** in old worms, causing oxidative stress and lower heat-stress resistance via `pmk-1/skn-1` (mitigated in `pmk-1(km25)`).

## 3. CV, GI, Renal & CNS Toxicity Profile

- **FDA Boxed Warnings** (DailyMed label): fatal **CV thrombotic events** (MI, stroke; contraindicated post-CABG) and serious/fatal **GI bleeding, ulceration, or perforation** without warning, heightened in older adults.
- **CV Risk**: **McGettigan & Henry (*PLoS Med* 2011, `21980265`)** (30 case-control, 184,946 events; 21 cohorts, >2.7M exposed) found pooled indomethacin CV **RR 1.30 (95% CI 1.19–1.41)** (vs naproxen 1.09, ibuprofen 1.18). **CNT Collaboration (*Lancet* 2013, `23726390`)** (280 placebo + 474 head-to-head RCTs) confirmed class-wide **heart failure doubling** and higher vascular events with coxibs (RR 1.37) and diclofenac (RR 1.41); indomethacin was not separately modeled in CNT's main high-dose contrasts.
- **Upper GI Risk — Castellsagué et al., *Drug Saf* 2012 (`23137151`, SOS)**: Across 28 observational studies, indomethacin fell in the **4–5× tier**: pooled UGIC **RR 4.14 (95% CI 2.91–5.90)** (vs celecoxib 1.45, ibuprofen 1.84, diclofenac 3.34).
- **2023 AGS Beers Criteria (`37139824`)**: **Avoid** in adults ≥65 y (strong rec, moderate evidence): highest adverse-effect burden among NSAIDs, notably **CNS toxicity** (confusion, dizziness, depression, psychosis), GI injury, and AKI.

## 4. Observed Regimens, PK, Contraindications & Monitoring

- **Observed Trial Regimens (No Personal Dosing Advice)**: 100–150 mg/d PO × 6 mo (1993 AD); 100 mg/d PO + omeprazole × 12 mo (2008 AD); single rectal dose post-ERCP (2012 NEJM).
- **PK & Liver**: ~100% oral bioavailability; Tmax 1–2 h; ~90% albumin-bound; FDA mean half-life **~4.5 h** (range ~4–10 h, enterohepatic recirculation). Cleared via **CYP2C9** (oxidation/O-demethylation) and **UGT2B7** (glucuronidation); ~60% renal, ~33–40% biliary/fecal. Major DDIs: anticoagulants/antiplatelets, SSRIs, lithium, methotrexate, ACEi/ARB/diuretics, CYP2C9 inhibitors.
- **Contraindications**: Post-CABG, active ulcer/GI bleed, severe renal or decompensated heart failure, NSAID-induced asthma (AERD), 3rd-trimester pregnancy.
- **Lab Monitoring (approved short-term Rx only)**: **eGFR/creatinine**, **K+**, **CBC**, **AST/ALT**, BP/volume, plus baseline **HbA1c/lipids** for CV risk stratification (and PPI review).

## 5. Off-Label Conclusion

Off-label longevity or chronic anti-inflammatory use is unsupported and hazardous. Zero healthy-aging RCTs, null 2008 AD follow-up, negative aged-*C. elegans* data, boxed CV/GI warnings, GI RR 4.14, CV RR 1.30, and AGS Beers **Avoid** warrant **`TIER_4`**.

**Verified PMIDs:** `8351023`, `18213383`, `23726390`, `23137151`, `21980265`, `37139824`, `22494121`, `38840409`.

```json
{
  "id": "indomethacin",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Indométacine",
  "name_en": "Indomethacin",
  "subtitle_fr": "AINS indolique non sélectif (COX-1/COX-2) — Rx uniquement, forte toxicité gériatrique",
  "subtitle_en": "Non-selective indole NSAID (COX-1/COX-2) — Rx-only, high geriatric toxicity",
  "verdict_fr": "TIER 4 — Défavorable en longévité (risque-bénéfice négatif hors indication aiguë courte)",
  "verdict_en": "TIER 4 — Unfavorable for longevity (negative chronic risk-benefit outside acute Rx use)",
  "profile_fr": "Indométacine (Rx uniquement) : AINS indolique non sélectif (inhibition COX-1/COX-2) indiqué à court terme dans certaines atteintes inflammatoires aiguës ou rhumatologiques (goutte aiguë, spondylarthrite, polyarthrite rhumatoïde sévère, poussées d'arthrose). Hors AMM, aucune indication de longévité ni de géroprotection n'est établie. Compte tenu d'une toxicité digestive, cardiovasculaire, rénale et neuropsychique élevée — explicitement classée « à éviter » chez les >=65 ans (Beers 2023) — son rapport bénéfice-risque est défavorable pour un usage chronique hors indication médicale validée. Résumé à discuter avec un médecin uniquement.",
  "profile_en": "Indomethacin (Rx-only) is a potent non-selective indole-acetic-acid NSAID (COX-1/COX-2 inhibitor) approved for short-term, targeted inflammatory or rheumatologic conditions (acute gout, ankylosing spondylitis, severe rheumatoid arthritis, osteoarthritis flares). Off-label longevity or geroprotection use has no validated clinical basis. Given high gastrointestinal, cardiovascular, renal, and CNS toxicity—explicitly flagged to avoid in adults >=65 years (2023 AGS Beers Criteria)—its risk-benefit profile is unfavorable for chronic healthy-aging use. For physician discussion only.",
  "dose_form_fr": "AUCUNE posologie personnelle ni recommandation d'automédication. Formes Rx classiques : gélules orales (libération immédiate ou prolongée), suspension et suppositoires. Schémas observés exclusivement dans les essais cliniques cités : 100 à 150 mg/j par voie orale sur 6 mois (pilote Alzheimer 1993) ; 100 mg/j pendant 12 mois avec oméprazole systématique (essai Alzheimer 2008) ; dose unique rectale immédiate post-CPRE en prévention hospitalière de la pancréatite aiguë (essai NEJM 2012). Toute prescription éventuelle relève exclusivement d'un médecin, à la dose efficace la plus faible et sur la durée la plus courte.",
  "dose_form_en": "NO personal dosing or self-medication advice. Standard Rx formulations include oral capsules (immediate/extended release), oral suspension, and rectal suppositories. Regimens strictly as observed in cited trials: 100–150 mg/day oral for 6 months (1993 AD pilot); 100 mg/day oral for 12 months with mandatory omeprazole (2008 AD RCT); and a single post-procedure rectal dose for inpatient post-ERCP pancreatitis prophylaxis (2012 NEJM RCT). Any clinical use belongs solely to a supervising physician at the lowest effective dose and shortest possible duration.",
  "safety_fr": "Avertissements encadrés FDA : événements thrombotiques cardiovasculaires graves (IDM, AVC, parfois fatals ; contre-indiquée après pontage coronarien/CABG) et hémorragies, ulcérations ou perforations digestives graves, parfois sans signe avant-coureur. Critères AGS Beers 2023 : à éviter chez >=65 ans (recommandation forte, preuve modérée) — profil d'effets indésirables SNC parmi les pires des AINS (confusion, vertiges, dépression, psychose). Contre-indications : ulcère actif, insuffisance rénale ou cardiaque sévère, allergie/asthme aux AINS, 3e trimestre de grossesse. Suivi biologique médical : eGFR/créatinine, K+, NFS (saignement occulte), transaminases, PA et bilan CV (HbA1c/lipides pour stratifier le risque).",
  "safety_en": "FDA Boxed Warnings: serious, potentially fatal CV thrombotic events (MI, stroke; contraindicated in CABG surgery) and GI bleeding, ulceration, or perforation occurring without warning. 2023 AGS Beers Criteria strongly recommend avoiding indomethacin in adults >=65 y (moderate-quality evidence), citing the highest adverse-effect burden among NSAIDs—notably CNS toxicity (confusion, dizziness, depression, psychosis), GI injury, and AKI. Contraindications: active peptic ulcer, severe renal/heart failure, NSAID-induced asthma, 3rd-trimester pregnancy. Physician lab monitoring: eGFR/creatinine, K+, CBC (occult GI bleed), AST/ALT, blood pressure, plus baseline CV risk (HbA1c/lipids).",
  "human_evidence_fr": "Aucun ECR humain n'évalue la longévité, la durée de vie en bonne santé ou le vieillissement chez l'adulte sain. Un petit pilote Alzheimer de 6 mois (Rogers 1993, n=44, 100–150 mg/j) a suggéré une variation cognitive de +1,3 % contre -8,4 % sous placebo (p<0,003), mais avec de nombreux arrêts pour effets indésirables. L'ECR de suivi de 12 mois (de Jong 2008, n=51, 100 mg/j + oméprazole) n'a montré aucune différence significative sur ADAS-cog (7,8 vs 9,3 pts ; écart 1,5, IC -4,5 à 7,5) et reste sous-puissant/non concluant. En sécurité : RR GI haut 4,14 (IC 2,91–5,90 ; SOS 2012) et RR CV majeur 1,30 (IC 1,19–1,41 ; McGettigan 2011). En aigu, une dose rectale post-CPRE réduit la pancréatite (9,2 % vs 16,9 %, p=0,005 ; NEJM 2012). En préclinique, elle accélère le vieillissement chez C. elegans âgé (Tu 2024).",
  "human_evidence_en": "Zero human RCTs test indomethacin for lifespan, healthspan, or healthy aging. A small 6-month AD pilot (Rogers 1993, n=44, 100–150 mg/d) showed +1.3% vs -8.4% cognitive change (p<0.003) but suffered notable adverse-event dropouts. The follow-up 12-month RCT (de Jong 2008, n=51, 100 mg/d + omeprazole) showed no significant ADAS-cog benefit (7.8 vs 9.3; diff 1.5, CI -4.5 to 7.5) and was underpowered/inconclusive. Safety meta-analyses show upper GI RR 4.14 (95% CI 2.91–5.90; SOS 2012) and CV RR 1.30 (95% CI 1.19–1.41; McGettigan 2011); CNT 2013 confirms class-wide HF doubling. Acute efficacy holds only for indications like post-ERCP pancreatitis prophylaxis (9.2% vs 16.9%, p=0.005; NEJM 2012). In aged C. elegans, it accelerated aging (Tu 2024).",
  "pk_liver_fr": "Biodisponibilité orale quasi complète (~100 %), pic plasmatique (Tmax) en 1–2 h (légèrement retardé par les repas sans réduire l'exposition totale). Liaison aux protéines plasmatiques élevée (~90 %, albumine). Demi-vie d'élimination moyenne ~4,5 h selon la notice FDA (plage rapportée 4–10 h due au cycle entéro-hépatique). Métabolisme hépatique intense : déméthylation/oxydation de phase I principalement via CYP2C9 et glucuroconjugaison de phase II via UGT2B7. Élimination ~60 % urinaire (inchangée et métabolites) et ~33–40 % fécale/biliaire. Risque d'accumulation et d'interactions (AVK/anticoagulants, lithium, méthotrexate, IEC/ARA2/diurétiques, ISRS, inhibiteurs CYP2C9) accru chez le sujet âgé ou insuffisant rénal/hépatique.",
  "pk_liver_en": "Near-complete oral bioavailability (~100%) with Tmax ~1–2 h (food delays peak rate without lowering overall extent). Plasma protein binding is ~90% (mainly albumin). FDA label mean elimination half-life is ~4.5 h (literature range ~4–10 h due to enterohepatic recirculation). Extensive hepatic metabolism via phase I CYP2C9-mediated oxidation/O-demethylation and phase II UGT2B7 acyl glucuronidation. Elimination is ~60% renal (urine) and ~33–40% fecal/biliary. Impaired clearance in older adults or renal/hepatic dysfunction heightens toxicity and drug-drug interaction risk (anticoagulants, lithium, methotrexate, ACEi/ARB/diuretics, SSRIs, CYP2C9 inhibitors).",
  "pmids": [
    "8351023",
    "18213383",
    "23726390",
    "23137151",
    "21980265",
    "37139824",
    "22494121",
    "38840409"
  ],
  "refs": [
    {
      "label": "DailyMed — FDA Label Indomethacin Capsules",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aa443877-b407-4ace-b162-9b2a3c89dc93"
    },
    {
      "label": "NCBI StatPearls — Indomethacin (NBK555936)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK555936/"
    },
    {
      "label": "de Jong et al., PLoS One 2008 (PMID 18213383)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18213383/"
    },
    {
      "label": "Castellsagué et al., Drug Saf 2012 (PMID 23137151)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23137151/"
    },
    {
      "label": "McGettigan & Henry, PLoS Med 2011 (PMID 21980265)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21980265/"
    },
    {
      "label": "AGS 2023 Beers Criteria (PMID 37139824)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"
    }
  ]
}
```