<!-- task_key=generics_evidence_audit:suplatast_tosilate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Suplatast Tosilate (`suplatast_tosilate`) — TIER 3

> **Doctor-Discussion Summary Only (Rx-Only):** Summarizes published trials and pharmacology for physician consultation only — NOT personal dosing or self-medication advice.

## 1. Verdict & Regulatory Status
- **Verdict:** **TIER 3** (`tier: 3`, category: `inflammation`, `rx: true`). Small RCTs support Th2 anti-inflammatory activity in allergic/airway disease, but **zero** human aging, frailty, healthspan, or mortality trials exist.
- **Regulatory:** Off-patent Rx drug (IPD, KEGG `D01423`, CAS `94055-76-2`, MW `499.64`) approved in Japan for asthma/allergy and atopic dermatitis. **NOT FDA- or EMA-approved** (OpenFDA: not found). Outside Japan, use is investigational or off-label.

## 2. Mechanism & Geroscience Rationale
Selective Th2 cytokine synthesis inhibitor (IL-4, IL-5, IL-13; spares IFN-γ), lowering serum IgE, ECP, and eosinophil/CD4+ T-cell infiltration. Murine studies show antifibrotic and hydroxyl-radical-scavenging effects in bleomycin pulmonary fibrosis (PMID 18832650), hyperoxic lung injury (PMID 28188922), radiation lung injury (PMID 30930296), and UUO renal fibrosis via ERK/TGF-β/JAK1/STAT3 (PMID 36596526). PubMed yielded zero human longevity or mortality trials.

## 3. Landmark Human Clinical Trials
- **Steroid-dependent asthma — Tamaoki et al., *Lancet* 2000 (PMID 11071181):** Double-blind RCT (`n=85`, `77` analyzed), 100 mg t.i.d. oral vs placebo for 8 wk (4-wk add-on, 4-wk 50% beclometasone taper). Improved FEV1 (+0.20 L, p=0.043), morning PEF (+18.6 L/min, p=0.037), symptoms (p=0.029), ECP, and IgE, preventing deterioration during steroid reduction. Authors noted PK needs improvement.
- **Airway remodeling — Hoshino et al., *Allergy* 2005 (PMID 16197471):** Double-blind RCT (`n=25`), 300 mg/day × 3 mo vs placebo; bronchial biopsies showed lower AB/PAS and MUC5AC staining (p<0.01), IL-4+/IL-13+ cells, eosinophils, and CD4+ T cells.
- **Smaller respiratory RCTs:** Mild/moderate asthma (`n=28`, 100 mg t.i.d. × 28 d, PMID 12375715); cough-variant asthma (`n=20`, 100 mg t.i.d. × 6 wk, PMID 12107601); 2-yr mild atopic asthma pilot vs fluticasone (`n=32`, PMID 21980828); pediatric prophylaxis pilot (`n=53`, 6 mg/kg/day vs ketotifen × 24 mo, asthma 20.8% vs 65.6%, p<0.01, PMID 19210644).
- **Atopic dermatitis — Miyachi et al., *Allergol Int* 2007 (PMID 17582208):** Meta-analysis showing combination with topical tacrolimus improved skin scores and reduced/stopped tacrolimus ointment use.
- **Chronic HCV — Matsuda et al., *Intern Med* 2002 (PMID 12412994):** Randomized trial (`n=38`, UDCA-resistant). Adding 300 mg/day t.i.d. × 24 wk cut ALT 40.2% (132→79 IU/L, p=0.001) vs 8.3% (UDCA alone, NS); HCV RNA unchanged; 2 reversible adverse reactions.
- **Negative / comparator trials:**
  - *SAR — Nagakura et al., Clin Exp Allergy 2008 (PMID 18070163):* Double-blind RCT (`n=308`); **omalizumab outperformed suplatast** (p<0.001), with comparable overall AEs.
  - *Interstitial cystitis — Ueda et al., Int J Urol 2019 (PMID 31144762):* **Two Phase III placebo-controlled trials failed** (diagnostic hydrodistention noted as a possible confounder).
- **Active Phase 2:** **COSMIC-IPF (`NCT05983471`)**, Melius Pharma AB, quadruple-blind crossover (`n≈40`, active not recruiting), testing ME-015 200 mg t.i.d. (600 mg/day) × 2 wk vs placebo in IPF cough.

## 4. Observed Trial Regimens (No Personal Dosing Advice)
Adult RCTs typically studied **100 mg oral t.i.d. (300 mg/day)** (4 wk–2 yr); COSMIC-IPF evaluates **200 mg oral t.i.d. (600 mg/day)** × 2 wk; pediatric pilot used **6 mg/kg/day**.

## 5. PK, Safety, Contraindications & Lab Monitoring
- **PK & metabolites:** Active metabolite M-1 quantified in human plasma (PMID 17634961). Biotransformation to **dimethyl sulfide** causes blood-borne extraoral halitosis (PMID 29164566; PMID 41519682). Western FDA/EMA labeling for exact human t½, bioavailability, CYP isoforms, and renal clearance is absent.
- **Safety signals:** Isolated ALT/GPT and bilirubin elevations in atopic dermatitis (`n=101`, PMID 11197882); 2 reversible reactions in HCV (PMID 12412994). Rat studies showed high-dose embryofetal lethality and inhibited theophylline clearance (PMID 15930745).
- **Contraindications / exclusions (physician review):** Hypersensitivity, pregnancy/lactation (excluded in `NCT05983471`), unstudied severe hepatic impairment, and caution with narrow-therapeutic-index drugs.
- **Lab monitoring to discuss:** Liver panel (**ALT, AST, bilirubin**), renal panel (**eGFR/creatinine, urinalysis**), **CBC/eosinophils**, and baseline metabolic panel (**HbA1c, lipids, K+**) during prolonged off-label supervision.

```json
{
  "id": "suplatast_tosilate",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Suplatast tosilate",
  "name_en": "Suplatast Tosilate",
  "subtitle_fr": "Inhibiteur Th2 (IL-4/IL-5/IL-13) — Rx au Japon, hors AMM FDA/EMA",
  "subtitle_en": "Th2 cytokine inhibitor (IL-4/IL-5/IL-13) — Rx in Japan, not FDA/EMA-approved",
  "verdict_fr": "Niveau 3 — Preuves anti-inflammatoires ciblées, zéro essai longévité humain",
  "verdict_en": "Tier 3 — Niche anti-inflammatory evidence, zero human longevity trials",
  "profile_fr": "Médicament de prescription hors brevet (IPD, KEGG D01423, CAS 94055-76-2), autorisé au Japon comme antiallergique/antiasthmatique et dans la dermatite atopique, mais non approuvé par la FDA ni l'EMA. Inhibiteur sélectif des cytokines Th2 (IL-4, IL-5, IL-13), réduisant les IgE sériques et l'infiltration éosinophilique sans bloquer l'IFN-γ. Intérêt géroscience purement indirect (inflammation chronique de type 2 et modèles murins antifibrotiques/antioxydants), sans aucun essai humain sur le vieillissement ou la mortalité. Synthèse strictement destinée à la discussion médicale (Rx uniquement).",
  "profile_en": "Off-patent prescription agent (IPD, KEGG D01423, CAS 94055-76-2) approved in Japan for allergic/asthmatic indications and atopic dermatitis, but NOT approved by the FDA or EMA. Selective Th2 cytokine synthesis inhibitor (IL-4, IL-5, IL-13) that lowers serum IgE and eosinophilic inflammation while sparing IFN-γ. Geroscience relevance is strictly indirect (chronic type-2 inflammation and murine antifibrotic/antioxidant models), with zero human aging, healthspan, or mortality trials. Strictly for physician discussion (Rx-only).",
  "dose_form_fr": "Régimes observés en essais cliniques uniquement (AUCUN conseil de posologie personnelle ni automédication) : capsules orales à 100 mg trois fois par jour (300 mg/j) étudiées dans les essais contrôlés chez l'adulte (asthme corticodépendant 8 semaines, biopsie bronchique 3 mois, asthme léger 2 ans, hépatite C chronique 24 semaines, dermatite atopique 8 semaines). Dans l'essai de phase 2 COSMIC-IPF (NCT05983471, toux liée à la fibrose pulmonaire idiopathique), le protocole teste ME-015 en capsules orales à 200 mg trois fois par jour (600 mg/j) pendant 2 semaines en cross-over. En pédiatrie, sirop sec à 6 mg/kg/j sur 24 mois (pilote). Toute utilisation hors AMM relève exclusivement d'un médecin prescripteur.",
  "dose_form_en": "Observed clinical trial regimens ONLY (NO personal dosing or self-medication advice): oral capsules at 100 mg three times daily (300 mg/day) were studied in adult RCTs (8-week steroid-dependent asthma, 3-month bronchial biopsy remodeling, 2-year mild asthma pilot, 24-week chronic HCV, 8-week atopic dermatitis). The active Phase 2 COSMIC-IPF crossover trial (NCT05983471, idiopathic pulmonary fibrosis cough) evaluates ME-015 oral capsules at 200 mg three times daily (600 mg/day) for 2 weeks. Pediatric pilot studies used 6 mg/kg/day dry syrup for 24 months. Any off-label evaluation requires direct physician supervision.",
  "safety_fr": "Contre-indications/exclusions clés (discussion médicale) : hypersensibilité connue, grossesse ou allaitement (mortalité embryofœtale observée à très forte dose chez le rat ; exclusion stricte de NCT05983471), insuffisance hépatique sévère non évaluée. Aucune monographie FDA/EMA disponible. Effets indésirables documentés : halitose extra-orale liée au sulfure de diméthyle, élévations isolées des transaminases (ALT/GPT) ou de la bilirubine, et rares réactions résolutives à l'arrêt. Prudence sur les interactions métaboliques (inhibition de la clairance de la théophylline observée chez le rat). Suivi biologique à discuter avec le médecin avant/pendant tout usage : bilan hépatique (ALT, AST, bilirubine), fonction rénale (eGFR/créatinine, bandelette urinaire), NFS (éosinophiles), et bilan métabolique standard (HbA1c, lipides, K+) en cas de suivi prolongé hors AMM.",
  "safety_en": "Key contraindications/exclusions (physician discussion): known hypersensitivity, pregnancy or lactation (embryofetal lethality at high doses in rats; excluded in NCT05983471), and unstudied severe hepatic impairment. No FDA/EMA prescribing label exists. Documented safety signals include extraoral blood-borne halitosis (dimethyl sulfide metabolite), isolated ALT/GPT and bilirubin elevations, and occasional adverse reactions resolving upon discontinuation. Caution for metabolic drug interactions (inhibited theophylline clearance in rats). Lab monitoring to discuss with a physician: liver panel (ALT, AST, bilirubin), renal function (eGFR/creatinine, urinalysis), CBC with eosinophils, plus baseline metabolic panel (HbA1c, lipids, K+) during any prolonged off-label follow-up.",
  "human_evidence_fr": "Aucun essai humain de longévité, fragilité ou mortalité. Meilleurs signaux publiés : RCT multicentrique en double aveugle (Lancet 2000, n=85, 77 analysés) dans l'asthme corticodépendant montrant VEMS +0,20 L (p=0,043), DEP matinal +18,6 L/min (p=0,037) et épargne de béclométasone (−50 %) ; RCT biopsique (Allergy 2005, n=25) réduisant métaplasie caliciforme (MUC5AC, p<0,01) et cellules IL-4+/IL-13+ ; pilote 2 ans (2011, n=32) comparable à la fluticasone inhalée ; méta-analyse (2007) d'épargne du tacrolimus topique dans la dermatite atopique ; RCT (2002, n=38) en hépatite C chronique résistante à l'UDCA (ALT −40,2 % vs −8,3 %, p=0,001 ; ARN viral inchangé). Limites majeures : inférieur à l'omalizumab dans la rhinite allergique (2008, n=308, p<0,001) et échec de deux phases III contre placebo dans la cystite interstitielle (2019). Essai actif : phase 2 COSMIC-IPF (NCT05983471).",
  "human_evidence_en": "Zero human longevity, frailty, or mortality trials. Strongest published data: multicenter double-blind RCT (Lancet 2000, n=85, 77 analyzed) in steroid-dependent asthma improved FEV1 by +0.20 L (p=0.043), morning PEF by +18.6 L/min (p=0.037), and maintained control during 50% beclometasone reduction; biopsy RCT (Allergy 2005, n=25) reduced goblet-cell metaplasia (MUC5AC, p<0.01) and IL-4+/IL-13+ cells; 2-year pilot RCT (2011, n=32) matched low-dose fluticasone; meta-analysis (2007) showed topical tacrolimus-sparing effects in adult atopic dermatitis; small HCV RCT (2002, n=38) cut ALT by 40.2% vs 8.3% with UDCA alone (p=0.001, HCV RNA unchanged). Major caveats: inferior to omalizumab in seasonal allergic rhinitis (2008, n=308, p<0.001) and two negative placebo-controlled Phase III interstitial cystitis trials (2019). Active repurposing: Phase 2 COSMIC-IPF (NCT05983471).",
  "pk_liver_fr": "Forme orale (sel de tosilate, PM 499,64) nécessitant trois prises quotidiennes en raison d'une pharmacocinétique courte explicitement soulignée dans le Lancet 2000 (« some improvements in pharmacokinetics are needed »). Le métabolite actif M-1 (4-(3-éthoxy-2-hydroxypropoxy)acrylanilide) est quantifiable dans le plasma humain. Une voie métabolique soufrée produit du sulfure de diméthyle volatil, responsable d'une halitose d'origine sanguine (revue systématique 2017). Les données publiques FDA/EMA détaillant biodisponibilité exacte, demi-vie, isoformes CYP et clairance rénale font défaut. Signaux hépatiques : rares hausses d'ALT/GPT et de bilirubine en cohorte atopique, mais réduction paradoxale d'ALT dans l'hépatite C chronique. Inhibition de la clairance de la théophylline observée chez le rat (vigilance sur substrats hépatiques à marge étroite).",
  "pk_liver_en": "Oral tosylate salt (MW 499.64) requiring three-times-daily dosing due to short pharmacokinetics explicitly flagged in Lancet 2000 (\"some improvements in pharmacokinetics are needed\"). Active metabolite M-1 (4-(3-ethoxy-2-hydroxypropoxy)acrylanilide) is quantifiable in human plasma. Sulfur-pathway biotransformation yields volatile dimethyl sulfide, causing blood-borne extraoral halitosis (2017 systematic review). Public Western FDA/EMA labeling specifying exact human bioavailability, half-life, CYP isoforms, and renal clearance is lacking. Hepatic profile shows isolated ALT/GPT and bilirubin elevations in atopic cohorts alongside ALT reduction in chronic HCV (no antiviral effect). Preclinical rat data show inhibited theophylline metabolic clearance, warranting caution with narrow-therapeutic-index co-medications.",
  "pmids": [
    "11071181",
    "16197471",
    "18070163",
    "21980828",
    "12412994",
    "31144762",
    "17582208",
    "29164566"
  ],
  "refs": [
    {
      "label": "Tamaoki et al., Lancet 2000 (PMID 11071181)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11071181/"
    },
    {
      "label": "Nagakura et al., Clin Exp Allergy 2008 (PMID 18070163)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18070163/"
    },
    {
      "label": "Ueda et al., Int J Urol 2019 (PMID 31144762)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31144762/"
    },
    {
      "label": "Torsten et al., Eur Rev Med Pharmacol Sci 2017 (PMID 29164566)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29164566/"
    },
    {
      "label": "ClinicalTrials.gov — COSMIC-IPF (NCT05983471)",
      "url": "https://clinicaltrials.gov/study/NCT05983471"
    },
    {
      "label": "KEGG Drug D01423 — Suplatast tosilate (JP)",
      "url": "https://www.genome.jp/entry/D01423"
    }
  ]
}
```