<!-- task_key=generics_evidence_audit:erdosteine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Erdosteine — Translational Longevity & Clinical Audit (TIER_3 | Rx-only)

**Doctor-discussion summary only:** Erdosteine is prescription-only (`Rx`, ATC `R05CB15`) in Europe and parts of Asia and is **not FDA-approved in the United States** (OpenFDA `label` and `drugsfda` returned HTTP 404). No personal dosing or self-medication advice is given.

## 1. Verdict & Mechanism: TIER_3

Erdosteine is a thiol prodrug converted on first pass to active metabolite **M1** (*N*-thiodiglycolyl-homocysteine), which cleaves mucin disulfide bonds, lowers bacterial adhesion, and scavenges ROS. Despite good tolerability and COPD RCT data, longevity classification is **TIER_3** (limited, disease-specific, indirect evidence):

- **Zero** human healthy-aging, healthspan, or all-cause mortality RCTs.
- **No mortality benefit** in a 2024 COPD meta-analysis (PMID `39413571`).
- **RESTORE** reduced mild COPD exacerbations; moderate-to-severe events were non-significant (p=0.054).
- **Off-label:** Outside acute bronchitis exacerbations (UK SmPC max 10 days) or regional COPD maintenance labels, systemic anti-aging/antioxidant use is off-label.

## 2. Landmark Human RCTs & Meta-Analyses

- **RESTORE (PMID `29025888`, *Eur Respir J* 2017):** Double-blind RCT, n=445 ITT GOLD II–III COPD, 12 mo; **observed regimen: 300 mg twice daily vs placebo** plus usual care. Exacerbation rate fell 19.4% (0.91 vs 1.13/pt-yr, p=0.01), driven by mild events (−57.1%, 0.23 vs 0.54, p=0.002). Moderate-to-severe events were **non-significant** (0.68 vs 0.59, p=0.054). Duration fell 24.6% (9.55 vs 12.63 d, p=0.023) and reliever use fell (p<0.001), with no SGRQ or time-to-first-event gain. AEs matched placebo. Post hoc GOLD 2 analysis (PMID `31819405`, n=254): −47% rate (p=0.003).
- **EQUALIFE (PMID `15553660`, *Drugs Exp Clin Res* 2004):** 8-mo winter RCT in moderate COPD (155 randomized, 124 completed; **observed regimen: 300 mg twice daily**). Fewer exacerbations and hospital days, preserved lung function, and better SF-36/SGRQ vs placebo.
- **Comparative NMA (PMID `31133026`, *Respir Res* 2019):** 7 RCTs (n=2,753 COPD). Mucolytics lowered AECOPD risk (RR 0.74, 95% CI 0.68–0.80); rank favored erdosteine > carbocysteine > NAC (moderate certainty). Only erdosteine reduced ≥1 AECOPD (p<0.01) and COPD hospitalization (p<0.05).
- **Stable COPD SR/MA (PMID `39413571`, *Respir Investig* 2024):** 23 reports (incl. erdosteine). Fewer exacerbations/hospitalizations with placebo-like safety, **but no gain in mortality, SGRQ, FEV1, or FVC**.
- **2026 Bayesian NMA (PMID `41688985`, *BMC Pulm Med* 2026):** 18 RCTs (n=4,408 COPD). **Observed 900 mg/day regimen** ranked #1 (SUCRA) for 8-isoprostane (97.06%), ROS (75.26%), and FEV1 (89.40%); cineole ranked #1 for exacerbations (87.72%) and lower AEs (79.04%).
- **2026 Bronchiectasis SR/MA (PMID `42342264`, *Eur Respir Rev* 2026):** 24 studies (n=7,051; 8 agents incl. erdosteine). Exacerbations non-significant (MD −0.40/pt-yr, 95% CI −1.04 to 0.24, p=0.22; I²=91%; very low certainty); FEV1 % pred +3.23% (p=0.03; very low certainty).
- **Pilot Oxidative-Stress & Observational Data:** Short COPD RCTs (10–28 d; n=12–24) lowered plasma ROS, 8-isoprostane (PMID `26116425`, 900 vs 600 mg/d; PMID `27651323`, post-6MWT), and LTB4/LTE4 (PMID `21176724`). A 2026 retrospective VCap study (PMID `42904140`, n=127) favored erdosteine 600 mg/d over NAC with LABA/LAMA. CV mucus-plug hypotheses (PMID `42203184`) lack outcome trials. Pipeline: `NCT07242222` (NAFLD, recruiting), `NCT07329946` (COPD, not yet recruiting).

## 3. PK, Contraindications & Lab Monitoring

- **PK (UK EMC SmPC, Erdotin 300 mg, PL 27827/0039):** Rapid, food-independent absorption; parent Cmax 1.26 ± 0.23 µg/mL (Tmax 1.18 ± 0.26 h), M1 Cmax 3.46 µg/mL (Tmax 1.48 h) post-300 mg. Protein binding 64.5% (50–86%). T½: 1.46 ± 0.60 h (parent), 1.62 ± 0.59 h (M1). Renal excretion (M1/sulfates); fecal loss negligible. No accumulation (600–900 mg/d × 8 d); age-invariant.
- **Contraindications & AEs (UK SmPC):** Hypersensitivity, **active peptic ulcer**, **CrCl <25 mL/min**, **severe liver failure** (no data). Mild liver failure: SmPC ceiling 300 mg/d. Avoid in pregnancy/lactation. No adverse interactions reported. Common AE: epigastric pain; uncommon: headache, GI upset, taste changes, dyspnea, angioedema, skin hypersensitivity.
- **Lab Monitoring (Physician-Guided):** Baseline **eGFR/CrCl** and **LFTs (ALT, AST, bilirubin)** are prudent given renal excretion and hepatic restrictions. No SmPC mandate or toxicity signal exists for **lipids, HbA1c, or K+**.

```json
{
  "id": "erdosteine",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Erdostéine",
  "name_en": "Erdosteine",
  "subtitle_fr": "Prodrogue thiol mucolytique et antioxydante (Rx, UE/Asie ; non approuvée FDA)",
  "subtitle_en": "Thiol mucolytic and antioxidant prodrug (Rx, EU/Asia; not US FDA-approved)",
  "verdict_fr": "Preuve limitée à la BPCO : aucun essai humain de longévité ni baisse de mortalité.",
  "verdict_en": "COPD-specific evidence only: no human longevity trials or mortality reduction.",
  "profile_fr": "L'erdostéine (ATC R05CB15) est un médicament sur ordonnance (UE/Asie ; non approuvé par la FDA américaine) conçu comme agent mucolytique dans les bronchites chroniques et la BPCO. C'est une prodrogue transformée lors du premier passage hépatique en métabolite actif M1 porteur d'un groupe thiol libre. Elle réduit la viscosité du mucus en clivant les ponts disulfures des mucines, freine l'adhésion bactérienne épithéliale et neutralise les espèces réactives de l'oxygène (ROS). Son intérêt éventuel en longévité repose uniquement sur cette piste redox et anti-inflammatoire, mais toute utilisation hors indication respiratoire reste strictement hors AMM et relève d'une discussion médicale.",
  "profile_en": "Erdosteine (ATC R05CB15) is a prescription-only medicine in Europe and parts of Asia (not US FDA-approved) developed as a mucolytic for chronic bronchitis and COPD. It is a prodrug metabolized on first pass into active metabolite M1, carrying a free thiol group that cleaves mucin disulfide bonds, reduces bacterial adhesion to epithelium, and scavenges reactive oxygen species (ROS). Its translational interest for aging rests solely on these redox and airway anti-inflammatory mechanisms. Because no systemic anti-aging indication exists, any use outside approved respiratory indications is strictly off-label and solely for physician-guided discussion.",
  "dose_form_fr": "Formulation orale Rx : gélules de 300 mg (ex. Erdotin, Royaume-Uni). Schémas observés (à titre informatif, aucune recommandation personnelle) : le RCP britannique indique 300 mg deux fois par jour pendant 10 jours maximum dans les exacerbations aiguës de bronchite chronique chez l'adulte. Les essais cliniques BPCO à long terme (RESTORE, EQUALIFE) ont étudié 300 mg deux fois par jour (600 mg/jour) pendant 8 à 12 mois ; des essais courts sur le stress oxydatif et une méta-analyse 2026 ont aussi évalué 300 mg trois fois par jour (900 mg/jour). L'absorption est indépendante des repas. Toute évaluation thérapeutique relève exclusivement d'un médecin.",
  "dose_form_en": "Oral Rx formulation: 300 mg hard capsules (e.g., Erdotin, UK). Observed label and trial regimens (informational only; NOT personal dosing advice): the UK SmPC lists 300 mg twice daily for up to 10 days for acute exacerbations of chronic bronchitis in adults. Long-term COPD trials (RESTORE, EQUALIFE) studied 300 mg twice daily (600 mg/day) for 8–12 months; short oxidative-stress RCTs and a 2026 network meta-analysis also evaluated 300 mg three times daily (900 mg/day). Absorption is food-independent. Any prescribing decision belongs solely to a licensed physician.",
  "safety_fr": "Tolérance globale proche du placebo dans les essais. Effets indésirables fréquents (RCP britannique) : épigastralgies ; peu fréquents : céphalées, nausées, vomissements, diarrhée, dysgueusie, dyspnée, œdème de Quincke et réactions cutanées d'hypersensibilité. Contre-indications RCP : hypersensibilité, ulcère gastro-duodénal actif, clairance de la créatinine < 25 mL/min et insuffisance hépatique sévère (absence de données). Déconseillée pendant la grossesse et l'allaitement. Insuffisance hépatique légère : plafond mentionné au RCP à 300 mg/jour. Suivi biologique raisonnable en contexte médical : eGFR/clairance de la créatinine et bilan hépatique (ALAT, ASAT, bilirubine). Aucun suivi spécifique requis par le RCP pour lipides, HbA1c ou potassium (K+).",
  "safety_en": "Overall tolerability is placebo-like in RCTs. Common adverse effect (UK SmPC): epigastric pain; uncommon: headache, nausea, vomiting, diarrhea, taste alterations, dyspnea, angioedema, and cutaneous hypersensitivity reactions. UK SmPC contraindications: hypersensitivity, active peptic ulcer, creatinine clearance <25 mL/min, and severe hepatic failure (lack of data). Not recommended in pregnancy or lactation; mild hepatic failure carries a 300 mg/day ceiling in the SmPC. Practical physician-guided baseline labs for off-label or chronic evaluation: eGFR/CrCl and liver function tests (ALT, AST, bilirubin). No drug-specific SmPC monitoring mandate applies to lipids, HbA1c, or serum K+.",
  "human_evidence_fr": "Aucun essai humain de longévité, de santé générale ou de mortalité toutes causes. Dans RESTORE (PMID 29025888 ; n=445 BPCO, 12 mois), l'erdostéine a réduit le taux global d'exacerbations de 19,4 % (p=0,01), mais surtout les événements légers (-57,1 %, p=0,002), sans baisse significative des exacerbations modérées à sévères (p=0,054) ni du score SGRQ ; la durée a baissé de 24,6 % (p=0,023). EQUALIFE (PMID 15553660 ; n=155, 8 mois) a montré moins d'exacerbations et d'hospitalisations. La méta-analyse 2019 (PMID 31133026 ; n=2 753) la classe devant carbocystéine et NAC, mais celle de 2024 (PMID 39413571) ne trouve aucun gain de mortalité. En 2026, une NMA bayésienne (PMID 41688985 ; n=4 408) la place 1re sur 8-isoprostane/ROS/VEMS à 900 mg, tandis que la méta-analyse bronchectasies (PMID 42342264 ; n=7 051) est non significative sur les exacerbations (certitude très faible).",
  "human_evidence_en": "Zero human trials evaluate healthy aging, healthspan, or all-cause mortality. In RESTORE (PMID 29025888; n=445 COPD, 12 mo), exacerbation rate dropped 19.4% (p=0.01), driven by mild events (-57.1%, p=0.002), whereas moderate-to-severe exacerbations were non-significant (p=0.054) and SGRQ was unchanged; duration fell 24.6% (p=0.023). EQUALIFE (PMID 15553660; n=155, 8 mo) showed fewer exacerbations and hospital days. A 2019 NMA (PMID 31133026; n=2,753) ranked erdosteine above carbocysteine and NAC, yet a 2024 meta-analysis (PMID 39413571) found no mortality benefit. In 2026, a Bayesian NMA (PMID 41688985; n=4,408) ranked 900 mg first for 8-isoprostane, ROS, and FEV1, while a bronchiectasis meta-analysis (PMID 42342264; n=7,051) was non-significant for exacerbations (very low certainty).",
  "pk_liver_fr": "Absorption orale rapide, indépendante des repas, avec transformation de premier passage en métabolite actif M1 (N-thiodiglycolyl-homocystéine). Après 300 mg (RCP Erdotin) : Cmax erdostéine 1,26 ± 0,23 µg/mL (Tmax 1,18 ± 0,26 h) ; M1 Cmax 3,46 µg/mL (Tmax 1,48 h). Liaison protéique plasmatique : 64,5 % (50-86 %). Demi-vies courtes : 1,46 ± 0,60 h (molécule mère) et 1,62 ± 0,59 h (M1). Élimination urinaire (M1 et sulfates) ; excrétion fécale négligeable. Aucune accumulation observée entre 600 et 900 mg/jour sur 8 jours ; l'âge ne modifie pas la pharmacocinétique. À éviter si insuffisance hépatique sévère ou clairance rénale < 25 mL/min ; plafond à 300 mg/jour si insuffisance hépatique légère. Aucune interaction médicamenteuse défavorable signalée dans le RCP.",
  "pk_liver_en": "Rapid oral absorption, independent of food, with first-pass conversion to active metabolite M1 (N-thiodiglycolyl-homocysteine). After 300 mg (UK SmPC): parent Cmax 1.26 ± 0.23 µg/mL (Tmax 1.18 ± 0.26 h); M1 Cmax 3.46 µg/mL (Tmax 1.48 h). Plasma protein binding is 64.5% (50–86%). Elimination half-lives are short: 1.46 ± 0.60 h (parent) and 1.62 ± 0.59 h (M1). Renal excretion occurs as M1 and sulfates; fecal elimination is negligible. No accumulation or metabolic shift occurs at 600–900 mg/day over 8 days, and age does not alter PK. Avoid in severe liver failure or CrCl <25 mL/min; cap at 300 mg/day in mild hepatic failure. No adverse drug interactions are reported in the UK SmPC.",
  "pmids": [
    "29025888",
    "15553660",
    "31133026",
    "39413571",
    "41688985",
    "42342264",
    "26116425",
    "42904140"
  ],
  "refs": [
    {
      "label": "RESTORE RCT — Eur Respir J 2017 (PMID 29025888)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29025888/"
    },
    {
      "label": "Mucolytics NMA — Respir Res 2019 (PMID 31133026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31133026/"
    },
    {
      "label": "Stable COPD SR/MA — Respir Investig 2024 (PMID 39413571)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39413571/"
    },
    {
      "label": "COPD Bayesian NMA — BMC Pulm Med 2026 (PMID 41688985)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41688985/"
    },
    {
      "label": "Bronchiectasis SR/MA — Eur Respir Rev 2026 (PMID 42342264)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42342264/"
    },
    {
      "label": "UK EMC SmPC — Erdotin 300 mg capsules",
      "url": "https://www.medicines.org.uk/emc/product/287/smpc"
    }
  ]
}
```