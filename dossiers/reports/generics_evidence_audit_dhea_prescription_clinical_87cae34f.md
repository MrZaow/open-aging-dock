<!-- task_key=generics_evidence_audit:dhea_prescription_clinical | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: DHEA / Prasterone (`dhea_prescription_clinical`)

**Verdict:** `TIER_4` (negative trials / unfavorable risk-benefit for healthy aging)
**Scope:** Doctor-discussion evidence summary only — never personal dosing, prescribing, or self-medication advice.

## 1. Regulatory & Off-Label Status
- **Longevity / anti-aging (oral DHEA):** Strictly **off-label / unapproved** by FDA, EMA, and ANSM. In **France**, DHEA is **prohibited as a food supplement** and restricted to compounded magistral prescriptions. It is a WADA-prohibited anabolic precursor in competitive sports.
- **Approved pharmaceutical form:** Only intravaginal **prasterone 6.5 mg** (*Intrarosa*) is approved by FDA (NDA 208470, 2016) and EMA for postmenopausal vulvovaginal atrophy / dyspareunia (local action, minimal systemic exposure).

## 2. Hard Clinical Endpoints vs. Surrogate Biomarkers
- **Hard endpoints (mortality, MACE, T2DM, dementia, frailty, cancer):** Zero RCT evidence of benefit. Observational links between higher endogenous DHEA-S and lower mortality are non-causal.
- **Nair et al., *N Engl J Med* 2006 (PMID 17050889, NCT00254371):** 2-yr double-blind RCT in 87 elderly men (75 mg/d DHEA, 5 mg/d testosterone patch, or placebo) and 57 elderly women (50 mg/d DHEA or placebo). No clinically meaningful benefit on body composition, physical performance, strength, insulin sensitivity, peak aerobic capacity, or QoL; slight BMD gains at femoral neck (men) and ultradistal radius (women).
- **Elraiyah et al., *JCEM* 2014 (PMID 25279571):** Systematic review/meta-analysis of **23 RCTs (n=1,188 postmenopausal women, normal adrenal function)**. No significant benefit on libido, sexual function, body composition, BMD, lipids, or glucose; low-quality evidence overall.
- **Villareal & Holloszy, *JAMA* 2004 (PMID 15536111):** 6-mo RCT (n=56 randomized, 52 completed; 50 mg/d oral DHEA). Reduced visceral fat (−10.2% women, −7.4% men) and OGTT insulin AUC without glucose change — a short-term surrogate not replicated at 2 years.
- **Baulieu et al. (DHEAge), *PNAS* 2000 (PMID 10760294):** 1-yr RCT (n=280, aged 60–79 y; 50 mg/d). Restored DHEA-S with selective effects on skin (hydration, epidermal thickness, sebum, pigmentation), libido, and bone turnover in women >70 y.
- **Adrenal insufficiency:** **Arlt et al., *NEJM* 1999 (PMID 10502590)** (4-mo crossover, n=24 women, 50 mg/d) improved well-being, depression, and anxiety while lowering SHBG, total cholesterol, and HDL-C. **Alkatib et al., *JCEM* 2009 (PMID 19773400)** found only small/trivial HRQoL and mood gains and no anxiety or sexual benefit.

## 3. Clinical Practice Guidelines
- **Endocrine Society 2014 (PMID 25279570):** Recommends **against routine DHEA** in women for general wellness/anti-aging due to inconsistent efficacy and limited long-term safety.
- **Endocrine Society 2016 (PMID 26760044):** In women with **primary adrenal insufficiency** and persistent fatigue, low mood, or low libido despite optimized therapy, suggests only a conditional **6-mo trial of 25–50 mg/d morning DHEA**, guided by morning serum DHEA-S and stopped if no sustained benefit.

## 4. Safety, Contraindications & Monitoring
- **Risks:** Acne, seborrhea, hirsutism, alopecia; lowered **SHBG and HDL-C** (Arlt 1999); unpredictable androgen/estrogen conversion; unresolved long-term hormone-sensitive cancer risk.
- **Contraindications:** Known/suspected breast, endometrial, ovarian, or prostate cancer; unexplained vaginal bleeding; severe hepatic impairment; pregnancy/lactation; tested athletes.
- **Required monitoring (if prescribed in targeted endocrine care):** Morning DHEA-S, testosterone, estradiol, lipid panel (total/HDL/LDL), fasting glucose/HbA1c, LFTs (ALT/AST), eGFR/creatinine, blood pressure, PSA (men), breast/endometrial surveillance (women).

## 5. Pharmacokinetics & Interactions
Extensive intestinal/hepatic first-pass **sulfation (SULT2A1)** forms the **DHEA-S** reservoir; continuous peripheral steroid sulfatase back-conversion yields an apparent terminal half-life **>15–20 h** (vs short-lived free DHEA). Secondary glucuronidation and minor **CYP3A4** phase I oxidation precede renal/biliary excretion. Strong CYP3A4 inducers (rifampin, carbamazepine, St. John's wort) may accelerate oxidative clearance; strong inhibitors (ketoconazole, ritonavir) slow oxidation (buffered by SULT2A1). Additive/feedback crosstalk occurs with exogenous estrogens, androgens, or hormone therapies.

## 6. Verdict Rationale (`TIER_4`)
Unlike early untested candidates (`TIER_3`), oral DHEA has already undergone multi-year RCTs and a 23-RCT meta-analysis (n=1,188) yielding predominantly negative healthy-aging outcomes, zero hard-endpoint gains, endocrine/HDL/oncologic caveats, and guidelines against routine systemic use.

```json
{
  "id": "dhea_prescription_clinical",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "DHEA / Prastérone (prescription / clinique)",
  "name_en": "DHEA / Prasterone (Prescription / Clinical)",
  "subtitle_fr": "Précurseur stéroïdien surrénalien : essais anti-âge négatifs à 2 ans, usage systémique hors AMM non recommandé",
  "subtitle_en": "Adrenal steroid precursor: negative 2-year aging RCT, systemic off-label longevity use not recommended",
  "verdict_fr": "Niveau 4 (longévité / anti-âge) : les essais randomisés majeurs ne valident pas la DHEA orale pour ralentir le vieillissement chez l'adulte sain. L'essai NEJM sur 2 ans (n=144) et la méta-analyse de 23 ECR (n=1 188 femmes ménopausées) sont majoritairement négatifs sur la composition corporelle, la force, la sensibilité à l'insuline et la qualité de vie, sans aucune preuve sur la mortalité ou les événements cardiovasculaires. Seule la prastérone vaginale (6,5 mg) est approuvée par la FDA et l'EMA pour l'atrophie vulvo-vaginale ménopausique. Document d'information pour discussion médicale uniquement.",
  "verdict_en": "Tier 4 (longevity / anti-aging): major randomized trials do not support oral DHEA for healthy aging. The 2-year NEJM RCT (n=144) and a 23-RCT meta-analysis (n=1,188 postmenopausal women) were predominantly negative on body composition, strength, insulin sensitivity, and quality of life, with zero evidence on mortality, MACE, or cancer prevention. Routine systemic use is explicitly discouraged by Endocrine Society guidelines. Only intravaginal prasterone (6.5 mg) holds FDA/EMA approval for postmenopausal vulvovaginal atrophy. For physician discussion only.",
  "profile_fr": "La déhydroépiandrostérone (DHEA, DCI prastérone) et son réservoir circulant sulfaté (DHEA-S) sont des stéroïdes surrénaliens endogènes déclinant fortement avec l'âge. La DHEA agit comme prohormone périphérique convertie en androgènes (testostérone) et œstrogènes (estradiol) selon les tissus cibles (intracrinologie). Malgré des corrélations observationnelles liant une DHEA-S élevée à une moindre mortalité, la supplémentation orale restaure la concentration sérique sans reproduire les bénéfices attendus chez le sujet sain. En France, la DHEA n'est pas autorisée comme complément alimentaire et relève d'une préparation magistrale sur ordonnance.",
  "profile_en": "Dehydroepiandrosterone (DHEA, INN prasterone) and its sulfated circulating reservoir (DHEA-S) are endogenous adrenal steroids that decline markedly with age. DHEA acts primarily as a peripheral prohormone converted locally into active androgens (testosterone) and estrogens (estradiol). Although observational studies link higher endogenous DHEA-S to lower mortality, causal proof is absent and oral replacement restores serum DHEA-S without translating into meaningful anti-aging outcomes in healthy adults. Systemic oral longevity use remains unapproved; France forbids OTC food-supplement sales, restricting oral access to prescription compounding.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter avec un médecin uniquement, aucune recommandation posologique personnelle) : dans les essais contrôlés oraux chez l'adulte âgé, les schémas évalués étaient typiquement de 50 mg/jour chez la femme et 50 à 75 mg/jour chez l'homme pendant 4 mois à 2 ans (DHEAge 50 mg/j sur 1 an ; Villareal 50 mg/j sur 6 mois ; Nair 50 mg/j femme / 75 mg/j homme sur 2 ans). Dans l'insuffisance surrénalienne féminine, la recommandation conditionnelle de l'Endocrine Society évoque un essai limité de 6 mois (25 à 50 mg/j le matin). Forme autorisée FDA/EMA : ovule vaginal de prastérone 6,5 mg (action locale uniquement).",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only, never personal dosing advice): systemic aging RCTs evaluated oral regimens of 50 mg/day in women and 50–75 mg/day in men over 4 months to 2 years (DHEAge 50 mg/d, 1 yr; Villareal 50 mg/d, 6 mo; Nair 50 mg/d women / 75 mg/d men, 2 yr). For selected women with primary adrenal insufficiency and persistent symptoms, the Endocrine Society suggests a conditional 6-month trial of 25–50 mg/day in the morning. The sole FDA/EMA-approved pharmaceutical form is intravaginal prasterone 6.5 mg for local vulvovaginal atrophy.",
  "safety_fr": "Usage systémique anti-âge/longévité strictement HORS AMM (aucune autorisation orale dédiée FDA/EMA/ANSM ; interdit comme complément en France). Risques : effets androgéniques (acné, séborrhée, hirsutisme, alopécie), baisse de la SHBG et du HDL-cholestérol (Arlt 1999), conversion imprévisible en œstrogènes/androgènes et incertitude oncologique à long terme sur les cancers hormonodépendants. Contre-indications : antécédent/suspicion de cancer du sein, de l'endomètre, de l'ovaire ou de la prostate, saignement vaginal inexpliqué, insuffisance hépatique sévère, grossesse/allaitement, sportifs contrôlés (substance dopante). Surveillance biologique et clinique indispensable : DHEA-S matinale, testostérone, estradiol, bilan lipidique (HDL/LDL), glycémie/HbA1c, transaminases (ALAT/ASAT), créatinine/DFGe, tension artérielle, PSA (hommes), suivi mammaire/endométrial (femmes).",
  "safety_en": "Systemic longevity/anti-aging use is strictly OFF-LABEL (no FDA/EMA/ANSM oral aging approval; prohibited as a food supplement in France). Adverse effects include androgenic signs (acne, seborrhea, hirsutism, alopecia), lowered SHBG and HDL cholesterol (Arlt 1999), unpredictable sex-steroid conversion, and unresolved long-term safety regarding hormone-sensitive tumors. Contraindications: known/suspected breast, endometrial, ovarian, or prostate cancer, unexplained vaginal bleeding, severe hepatic impairment, pregnancy/lactation, and tested athletes (WADA-prohibited). Mandatory clinical/lab monitoring if prescribed: morning DHEA-S, testosterone, estradiol, lipids (total/HDL/LDL), fasting glucose/HbA1c, LFTs (ALT/AST), renal function (eGFR), blood pressure, PSA (men), breast/endometrial surveillance (women).",
  "human_evidence_fr": "Preuves humaines dures (mortalité, MACE, diabète, démence, fragilité, cancer) : AUCUN bénéfice démontré par ECR. Essais phares : (1) Nair 2006 (NEJM, PMID 17050889, 2 ans, n=87 hommes / n=57 femmes) : aucun effet pertinent sur la composition corporelle, la force, la capacité aérobie max, la sensibilité à l'insuline ou la qualité de vie ; hausse modeste de DMO (col fémoral H, radius ultradistal F). (2) Elraiyah 2014 (JCEM, PMID 25279571, 23 ECR, n=1 188 femmes ménopausées) : pas de bénéfice significatif sur libido, composition corporelle, DMO, lipides ou glycémie. (3) Villareal 2004 (JAMA, PMID 15536111, 6 mois, n=56) : baisse de graisse viscérale (−10,2 % F, −7,4 % H) et d'AUC insulinique, non répliquée à 2 ans. (4) DHEAge 2000 (PNAS, n=280) : effets sélectifs peau, libido et marqueurs osseux (>70 ans F). (5) Insuffisance surrénalienne : amélioration modeste (Arlt 1999, n=24 ; méta-analyse Alkatib 2009 triviale).",
  "human_evidence_en": "Hard clinical endpoints (mortality, MACE, T2DM incidence, dementia, frailty, cancer): ZERO RCT-proven benefit. Landmark trials: (1) Nair 2006 (NEJM, PMID 17050889, 2 yr, n=87 men / n=57 women): no clinically meaningful gain in body composition, muscle strength, peak aerobic capacity, insulin sensitivity, or QoL; slight BMD rise at femoral neck (men) and ultradistal radius (women). (2) Elraiyah 2014 (JCEM, PMID 25279571, 23 RCTs, n=1,188 postmenopausal women): no significant gain in libido, body composition, BMD, lipids, or glucose. (3) Villareal 2004 (JAMA, PMID 15536111, 6 mo, n=56): reduced visceral fat (−10.2% F, −7.4% M) and insulin AUC, not replicated at 2 yr. (4) DHEAge 2000 (PNAS, n=280): selective skin, libido, and bone-turnover signals (>70 yr F). (5) Adrenal insufficiency: small, inconsistent QoL/mood gains (Arlt 1999, n=24; Alkatib 2009 meta-analysis).",
  "pk_liver_fr": "Pharmacocinétique : après administration orale, la DHEA subit un important premier passage intestinal et hépatique avec sulfatation rapide (principalement via SULT2A1) vers le réservoir circulant DHEA-S. Si la DHEA libre a une demi-vie courte, sa demi-vie terminale apparente dépasse 15 à 20 h par rétro-conversion périphérique continue depuis la DHEA-S (sulfatases). Glucuronoconjugaison et oxydation hépatique minoritaire de phase I via CYP3A4 en métabolites hydroxylés, éliminés par voie rénale et biliaire. La voie vaginale (prastérone 6,5 mg) offre une exposition systémique minimale. Interactions : inducteurs puissants du CYP3A4 (rifampicine, carbamazépine, millepertuis) pouvant accélérer la clairance oxydative ; inhibiteurs puissants (kétoconazole, ritonavir) ralentissant cette voie (effet tamponné par SULT2A1) ; effets additifs et interférences d'axe avec œstrogènes, androgènes ou hormonothérapies.",
  "pk_liver_en": "Pharmacokinetics: oral DHEA undergoes extensive intestinal and hepatic first-pass sulfation (chiefly SULT2A1) into the abundant circulating DHEA-S reservoir. Although unconjugated DHEA clears rapidly, its apparent terminal half-life exceeds 15–20 h due to continuous peripheral back-hydrolysis from DHEA-S via steroid sulfatases. Additional glucuronidation and minor phase I hepatic oxidation via CYP3A4 generate hydroxylated metabolites cleared renally and in bile. Intravaginal prasterone 6.5 mg results in minimal systemic exposure. Drug interactions: strong CYP3A4 inducers (rifampin, carbamazepine, St. John's wort) may accelerate oxidative clearance; strong inhibitors (ketoconazole, ritonavir) slow oxidation (partially buffered by the SULT2A1 sulfate pool); additive or HPA-axis crosstalk with exogenous estrogens, androgens, or hormone therapies.",
  "pmids": [
    "17050889",
    "25279571",
    "15536111",
    "10760294",
    "10502590",
    "19773400",
    "25279570",
    "26760044"
  ],
  "refs": [
    {
      "label": "Nair KS et al., N Engl J Med 2006 — 2-yr DHEA RCT (PMID 17050889)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17050889/"
    },
    {
      "label": "Elraiyah T et al., JCEM 2014 — 23-RCT Meta-Analysis (PMID 25279571)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25279571/"
    },
    {
      "label": "Villareal DT & Holloszy JO, JAMA 2004 — 6-mo RCT (PMID 15536111)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15536111/"
    },
    {
      "label": "Endocrine Society 2014 — Androgen Therapy in Women (PMID 25279570)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25279570/"
    },
    {
      "label": "Endocrine Society 2016 — Adrenal Insufficiency (PMID 26760044)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26760044/"
    },
    {
      "label": "EMA EPAR — Intrarosa (prasterone 6.5 mg vaginal pessary)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/intrarosa"
    }
  ]
}
```