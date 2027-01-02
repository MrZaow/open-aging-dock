<!-- task_key=supplement_evidence_audit:oleoylethanolamide_oea | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Oleoylethanolamide (OEA)

## 1. Verdict — TIER_2 (Moderate, Conditional Evidence)
Oleoylethanolamide (OEA) is an endogenous monounsaturated fatty acid ethanolamide synthesized in the proximal small intestine from oleic acid. It acts primarily as a high-affinity PPAR-alpha agonist (PMID:15123613) and enteroendocrine GPR119 ligand (PMID:19208912), promoting vagal satiety signaling, lipid oxidation, and GLP-1 secretion. Across human RCTs (2018-2026) and two 2025 meta-analyses, oral OEA (125-400 mg/day) shows consistent short-term improvements in cardiometabolic, inflammatory, and gut-barrier surrogate markers with good tolerability. It **does not qualify for TIER_1**: zero Phase 3 trials or hard aging/longevity endpoints, overlapping single-center Iranian cohorts, unquantified absolute oral bioavailability, and unauthorized EU Novel Food status.

## 2. Human Clinical Evidence & Cohort Overlap
- **2025 Meta-Analyses:**
  - *Front Nutr* 2025 (PMID:40469682; 10 RCTs, 11 arms): significant SMD gains in CRP, TNF-alpha, TAC, MDA, weight, BMI, waist circumference (WC), fat mass, body fat %, triglycerides (TG), fasting glucose (FBG), insulin, and HOMA-IR. **Null:** IL-6, FFM, TC, LDL-C, HDL-C, HbA1c.
  - *Cardiovasc Endocrinol Metab* 2025 (PMID:40661161; 13 studies): WMD drops in FBG (-5.84 mg/dL), insulin (-3.26 uU/mL), WC (-2.15 cm), TG (-17.73 mg/dL), TNF-alpha (-2.44 pg/mL), IL-6 (-0.87 pg/mL); TAC +0.43 mg/dL.
- **Cohort Overlap Bias:** Several pooled Iranian articles share identical single-center cohorts, risking double-counting:
  - *2016 Tabriz obesity trial* (n=60, 125 mg BID x 8 wk, IRCT201607132017N30): reported across PMID:29787831 (PPAR-alpha/appetite), PMID:30276145 (inflammation), PMID:31132422 (*A. muciniphila*), and PMID:39379951 (lipids/diet).
  - *Tabriz NAFLD triple-blind RCT* (n=76, 12 wk + calorie restriction): PMID:32217148 (PPAR-alpha/UCP1/2, TG, ALT/AST; steatosis between-group p=0.061 NS) and PMID:32572955 (NF-kB/IL-6/IL-10, fat mass; fibrosis score NS).
- **Other Iranian RCTs:** Prediabetes (PMID:35659064, n=46, 125 mg/d x 8 wk: glucose, insulin, IR, HbA1c, CRP down); PCOS (PMID:38778429, n=90, 125 mg/d x 8 wk, retrospective registration: FBS, IR, MDA, CRP, TNF-alpha, AMH down; TAC up); acute ischemic stroke add-on (PMID:36120593, n=60, 300 vs 600 mg/d x 3 d: 300 mg lowered IL-6/TTG vs placebo; 600 mg mostly null).
- **2026 Non-Iranian RCTs:**
  - *Gulf War Illness* (PMID:41513981, NCT05252949, n=52 Veterans, 200 mg BID x 10 wk DB-RCT + 5 wk open-label): improved fatigue (MFI-20), mood (POMS), and SF-36V vitality/social scores (p<=0.05); **cognition and pain null**.
  - *Gut Microbiome* (PMID:41924306, n=57 obese adults, 300 mg TRPTI = 250 mg OEA/d x 12 wk DB-RCT): enriched *Akkermansia muciniphila* and *Faecalibacterium prausnitzii*, higher occludin, lower IL-1beta.
  - *Acute Incretin Crossover* (PMID:42528740, NCT06840080, n=37, single 150/300 mg TRPTI): ~20-25% higher acute GLP-1/GIP within 15 min, later DPP-4 modulation, reduced meal intake.

## 3. Oral Bioavailability & First-Pass Metabolism
Highly lipophilic with poor aqueous solubility, native oral OEA undergoes extensive intestinal/hepatic first-pass hydrolysis by FAAH (PMID:15579492) and NAAA into oleic acid and ethanolamine. Absolute human %F is unquantified. A multi-ingredient pilot (n=5 men, NCT05017428, PMID:39549554) showed dose-dependent plasma rises; TRPTI triggers GLP-1/GIP within 15 min (PMID:42528740), consistent with predominantly local gut action.

## 4. Regulatory Limits, LiverTox & Interactions
- **Limits / Status:** No EFSA or NIH/FDA UL. **EU:** unauthorized Novel Food (Regulation 2015/2283). **US:** marketed OTC via a 2015 FDA NDI notification (NutriForward LLC, RiduZone; acknowledgment is not efficacy approval); Orphan Drug Designation for Prader-Willi syndrome.
- **LiverTox & Safety:** No NIH LiverTox monograph (NBK547852) and no human DILI cases. Zero SAEs in RCTs (125-400 mg/d, <=15 wk; 300-600 mg/d x 3 d); ALT/AST stable or lowered in NAFLD (PMID:32217148).
- **Interactions:** Amidase-cleared rather than CYP450-dependent, but formal DDI trials are lacking. Monitor overlap with fibrates (PPAR-alpha), statins (liver/muscle), antidiabetics/GLP-1 RAs, and warfarin (INR). Avoid in pregnancy/lactation.

## 5. Gaps for TIER_1
Independently funded multi-center RCTs (>=6-12 mo) on hard endpoints (incident T2DM, MASH MRI-PDFF/biopsy, CVD events, aging biomarkers), human mass-balance PK (%F), and >15-week safety data.

```json
{
  "id": "oleoylethanolamide_oea",
  "tier": 2,
  "category": "cardio",
  "name_fr": "Oléoyléthanolamide (OEA)",
  "name_en": "Oleoylethanolamide (OEA)",
  "subtitle_fr": "Lipide endogène agoniste PPAR-α : signaux cardiométaboliques et intestinaux prometteurs à court terme, mais cohortes redondantes et statut Novel Food UE non autorisé.",
  "subtitle_en": "Endogenous PPAR-α lipid agonist with promising short-term cardiometabolic and gut signals, tempered by overlapping trial cohorts and unapproved EU Novel Food status.",
  "verdict_fr": "Niveau 2 (prometteur mais conditionnel) : deux méta-analyses de 2025 et des essais hors Iran de 2026 montrent des améliorations cardiométaboliques, inflammatoires et intestinales modestes sur 8 à 15 semaines (125-400 mg/j). Aucun critère clinique dur de longévité ni donnée au-delà de 15 semaines n'est établi.",
  "verdict_en": "Tier 2 (promising, conditional): two 2025 RCT meta-analyses and 2026 non-Iranian trials show modest short-term cardiometabolic, inflammatory, and gut-barrier gains over 8-15 weeks (125-400 mg/day). Hard longevity endpoints and safety data beyond 15 weeks remain absent.",
  "profile_fr": "L'OEA est une éthanolamide d'acide gras endogène synthétisée dans l'intestin grêle à partir de l'acide oléique. Agoniste naturel à haute affinité de PPAR-α et ligand de GPR119 (ainsi que TRPV1), il régule la satiété via le nerf vague, stimule la lipolyse et l'oxydation des acides gras, et favorise la sécrétion entéroendocrine de GLP-1. Son profil d'intérêt vise surtout la santé cardiométabolique (glycémie, insulinosensibilité, triglycérides, tour de taille), l'inflammation de bas grade, la barrière intestinale (Akkermansia muciniphila) et la fatigue associée à l'inflammation.",
  "profile_en": "OEA is an endogenous fatty acid ethanolamide produced in the proximal small intestine from oleic acid. Acting as a high-affinity PPAR-α agonist and GPR119/TRPV1 ligand, it drives vagally mediated satiety, lipolysis, fatty acid oxidation, and enteroendocrine GLP-1 secretion. Its evidence profile centers on cardiometabolic health (fasting glucose, insulin sensitivity, triglycerides, waist circumference), low-grade systemic inflammation, gut barrier integrity (Akkermansia muciniphila), and inflammation-related fatigue.",
  "dose_form_fr": "Doses étudiées chez l'humain : 125 à 250 mg/j (souvent 125 mg × 2/j avant les repas) dans les essais métaboliques et NAFLD (8-12 semaines), jusqu'à 200 mg × 2/j (400 mg/j, 10-15 semaines) dans la fatigue chronique (GWI). Des formulations optimisées pour la biodisponibilité (ex. TRPTI™ 150-300 mg, apportant 250 mg d'OEA à 300 mg) ciblent une libération rapide. Statut réglementaire : aucune limite supérieure officielle (UL) définie par l'EFSA ou le NIH ; autorisé en complément aux États-Unis (notification NDI FDA de 2015), mais non autorisé comme Novel Food dans l'UE (Règlement 2015/2283).",
  "dose_form_en": "Human trial dosing ranges from 125-250 mg/day (typically 125 mg twice daily before meals) in metabolic and NAFLD trials (8-12 weeks), up to 200 mg twice daily (400 mg/day, 10-15 weeks) in Gulf War Illness. Dispersion/bioavailable formulations (e.g., TRPTI™ 150-300 mg, delivering 250 mg OEA at 300 mg) target rapid gut engagement. Regulatory limits: no official EFSA or NIH Tolerable Upper Intake Level (UL); marketed in the US under a 2015 FDA NDI notification, but not authorized as a Novel Food in the EU (Regulation 2015/2283).",
  "safety_fr": "Tolérance globalement favorable à court terme : aucun événement indésirable grave rapporté entre 125 et 400 mg/j jusqu'à 15 semaines (ni à 300-600 mg/j pendant 3 jours en contexte post-AVC aigu). Aucune monographie dédiée dans NIH LiverTox (NBK547852) ni signal d'hépatotoxicité humaine ; les transaminases (ALT/AST) ont même baissé dans la NAFLD. Interactions potentielles (aucune étude formelle DDI) : prudence pharmacodynamique avec les fibrates (agonistes PPAR-α), les statines (suivi hépatique/musculaire), les antidiabétiques/agonistes GLP-1 et la warfarine (suivi INR). Déconseillé pendant la grossesse et l'allaitement faute de données.",
  "safety_en": "Short-term tolerability is favorable: no serious adverse events occurred at 125-400 mg/day up to 15 weeks (or 300-600 mg/day for 3 days post-stroke). No dedicated NIH LiverTox monograph (NBK547852) or documented human DILI exists; ALT/AST decreased or stayed normal in NAFLD trials. Interactions (no formal human DDI trials): monitor for additive pharmacodynamics with prescription PPAR-α agonists (fibrates), statins (liver/muscle monitoring), antidiabetics/GLP-1 receptor agonists, and warfarin (INR caution). Avoid in pregnancy and lactation due to absent data.",
  "human_evidence_fr": "Deux méta-analyses de 2025 (10-13 essais : PMID 40469682, 40661161) rapportent des baisses significatives de la glycémie à jeun (-5,84 mg/dL), de l'insuline, du tour de taille (-2,15 cm), des triglycérides (-17,73 mg/dL), de la CRP et du TNF-α (résultats nuls ou hétérogènes sur LDL-C, HDL-C, HbA1c et IL-6). Limite majeure : plusieurs articles iraniens partagent exactement les mêmes cohortes (Tabriz n=60 et NAFLD n=76), exposant à un double comptage. Hors Iran, 3 essais 2026 confirment la piste : fatigue/humeur (GWI, n=52, cognition/douleur nulles), enrichissement d'Akkermansia et occludine (n=57), et hausse aiguë de GLP-1/GIP de ~20-25 % (n=37).",
  "human_evidence_en": "Two 2025 meta-analyses (10-13 studies: PMID 40469682, 40661161) report lower fasting glucose (-5.84 mg/dL), insulin, waist circumference (-2.15 cm), triglycerides (-17.73 mg/dL), CRP, and TNF-α, with null/mixed effects on LDL-C, HDL-C, HbA1c, and IL-6. Key caveat: several Iranian papers reuse identical cohorts (Tabriz obesity n=60; NAFLD n=76), risking double-counting; NAFLD steatosis (p=0.061) and fibrosis scores were non-significant. Independent 2026 trials report improved GWI fatigue/mood (n=52; cognition/pain null), higher A. muciniphila and occludin (n=57), and ~20-25% acute GLP-1/GIP rises (n=37).",
  "pk_liver_fr": "Molécule très lipophile à faible solubilité aqueuse : l'OEA oral natif subit une hydrolyse de premier passage intestinale et hépatique majeure par la FAAH (fatty acid amide hydrolase) et la NAAA en acide oléique et éthanolamine. La biodisponibilité orale absolue (%F) chez l'humain reste non quantifiée. Une petite étude pilote multi-ingrédients montre une hausse plasmatique dose-dépendante, et la formulation TRPTI™ induit une réponse incrétine dès 15 min, suggérant une action majoritairement locale/pré-systémique dans la lumière intestinale. Voie hépatique : clairance surtout par amidases (non dépendante du CYP450 en voie principale) et absence de signal DILI.",
  "pk_liver_en": "Highly lipophilic with poor aqueous solubility, native oral OEA undergoes extensive intestinal and hepatic first-pass hydrolysis by FAAH (fatty acid amide hydrolase) and NAAA into oleic acid and ethanolamine. Absolute human oral bioavailability (%F) has not been established. A small multi-ingredient pilot showed dose-dependent plasma rises, and formulated TRPTI™ triggers incretin responses within 15 min, pointing to predominantly local, pre-systemic gut action. Hepatic clearance relies primarily on amidases rather than CYP450 oxidation, with no human hepatotoxicity signal reported.",
  "pmids": [
    "40469682",
    "40661161",
    "32217148",
    "35659064",
    "41513981",
    "41924306",
    "42528740",
    "29787831"
  ],
  "refs": [
    {
      "label": "Bahari et al. (2025) Front Nutr — Cardiometabolic Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40469682/"
    },
    {
      "label": "Eslahi et al. (2025) Cardiovasc Endocrinol Metab — Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40661161/"
    },
    {
      "label": "Tutunchi et al. (2020) Pharmacol Res — NAFLD Triple-Blind RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32217148/"
    },
    {
      "label": "Abdullah et al. (2026) Sci Rep — GWI RCT (NCT05252949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41513981/"
    },
    {
      "label": "Briskey et al. (2026) Front Endocrinol — TRPTI Crossover (NCT06840080)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42528740/"
    },
    {
      "label": "NIH LiverTox Database (NBK547852) — No OEA Monograph",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    }
  ]
}
```