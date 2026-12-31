<!-- task_key=supplement_evidence_audit:pentadecanoic_acid_c15_0 | type=supplement_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Pentadecanoic Acid (C15:0) — audit des preuves (OTC)

**Verdict : TIER_4.** Un seul essai randomisé humain, minuscule ; le reste est observationnel, et la randomisation mendélienne ne soutient pas un bénéfice causal sur la tension.

## Essai randomisé
- PMID 39069269 : essai en double aveugle, 30 adultes jeunes en surpoids/obésité (20 C15:0, 10 placebo), 200 mg/j pendant 12 semaines. C15:0 circulant +1,88 µg/mL vs placebo (P=0,003). Aucun événement indésirable significatif. Les baisses d'ALAT (-29 U/L) et d'ASAT (-6 U/L) concernent la moitié du groupe traité ayant dépassé 5 µg/mL : analyse de sous-groupe, exploratoire.

## Études observationnelles / méta-analyses
- PMID 30303968 : 16 cohortes, 63 682 participants, 15 180 cas de diabète de type 2 ; HR 0,80 (0,73-0,87) pour le C15:0 (étendue 10e-90e percentile). Biomarqueur de la graisse laitière, confusion résiduelle possible.
- PMID 31052447 : méta-analyse, RR 0,86 (0,76-0,98) par ET de C15:0 pour le diabète de type 2.
- PMID 36046138 : 49 études prospectives ; les AG saturés à chaîne impaire sont associés à un risque cardiométabolique réduit (RR 0,62 à 0,91), mais les auteurs soutiennent la réduction des graisses saturées globalement.
- PMID 41743064 : CARDIA (3 196) et ARIC (3 889) ; C15:0 associé à une tension plus basse (SBP -1,47 mmHg par ET) et à moins d'hypertension (HR 0,86), pas aux événements cardiovasculaires ; randomisation mendélienne sans effet causal. Les auteurs concluent que les données ne sont pas compatibles avec un bénéfice cardiovasculaire causal.

## Sécurité
- PMID 39434548 (souris, pas humain) : 1 % de C15:0 pendant la gestation a induit une légère insulinorésistance. Pertinence humaine inconnue ; prudence en grossesse/allaitement.

## Non vérifié
- Limites supérieures EFSA/NIH, LiverTox, interactions médicamenteuses, métabolisme de premier passage : non consultés (hors PubMed). Pas de conseil posologique.

```json
{
 "id": "pentadecanoic_acid_c15_0",
 "tier": 4,
 "category": "cardio",
 "name_fr": "Acide pentadécanoïque (C15:0)",
 "name_en": "Pentadecanoic Acid (C15:0)",
 "subtitle_fr": "Acide gras saturé à chaîne impaire, marqueur des produits laitiers",
 "subtitle_en": "Odd-chain saturated fatty acid, a dairy-fat biomarker",
 "verdict_fr": "Preuves insuffisantes : les niveaux sanguins élevés sont associés à un moindre risque cardiométabolique dans des études observationnelles, mais un seul petit essai randomisé (n=30, 12 semaines) existe et une randomisation mendélienne ne montre pas d'effet causal sur la tension.",
 "verdict_en": "Insufficient evidence: higher blood levels are linked to lower cardiometabolic risk in observational studies, but only one small randomized trial exists (n=30, 12 weeks) and Mendelian randomization shows no causal effect on blood pressure.",
 "profile_fr": "Acide gras saturé à 15 carbones, présent dans la matière grasse laitière. Les méta-analyses de cohortes associent des taux circulants plus élevés à un risque de diabète de type 2 plus faible (association, pas preuve de causalité).",
 "profile_en": "A 15-carbon saturated fatty acid found in dairy fat. Cohort meta-analyses link higher circulating levels to a lower risk of type 2 diabetes (association, not proof of causation).",
 "dose_form_fr": "Seul essai randomisé retrouvé : 200 mg par jour pendant 12 semaines (régime observé dans l'essai, pas une recommandation). Aucune limite supérieure EFSA/NIH n'a été vérifiée ici.",
 "dose_form_en": "The only randomized trial found used 200 mg daily for 12 weeks (regimen observed in the trial, not a recommendation). No EFSA/NIH upper limit was verified here.",
 "safety_fr": "Aucun événement indésirable significatif dans l'essai de 12 semaines (n=30), trop petit pour détecter des effets rares. Chez la souris gestante, 1 % de C15:0 dans l'alimentation a provoqué une légère insulinorésistance : prudence en grossesse. Hépatotoxicité (LiverTox) et interactions médicamenteuses : non vérifiées. Discuter avec un médecin en cas de traitement.",
 "safety_en": "No significant adverse events in the 12-week trial (n=30), too small to detect rare effects. In pregnant mice, 1% dietary C15:0 caused mild insulin resistance: caution in pregnancy. Hepatotoxicity (LiverTox) and drug interactions: not verified. Discuss with a physician if on medication.",
 "human_evidence_fr": "RCT (PMID 39069269) : 30 jeunes adultes en surpoids, 200 mg/j vs placebo, C15:0 plasmatique +1,88 µg/mL vs placebo (P=0,003) ; les baisses d'ALAT/ASAT concernent un sous-groupe défini après coup. Cohortes : méta-analyse de 16 cohortes (63 682 participants), HR 0,80 (0,73-0,87) pour le diabète (PMID 30303968) ; RR 0,86 (0,76-0,98) par ET (PMID 31052447). CARDIA/ARIC : lien modeste avec la tension, pas avec les événements cardiovasculaires, randomisation mendélienne négative (PMID 41743064).",
 "human_evidence_en": "RCT (PMID 39069269): 30 young adults with overweight, 200 mg/day vs placebo, plasma C15:0 +1.88 ug/mL vs placebo (P=0.003); the ALT/AST decreases concern a subgroup defined after the fact. Cohorts: 16-cohort pooled analysis (63,682 participants), HR 0.80 (0.73-0.87) for diabetes (PMID 30303968); RR 0.86 (0.76-0.98) per SD (PMID 31052447). CARDIA/ARIC: modest link with blood pressure, none with cardiovascular events, Mendelian randomization null (PMID 41743064).",
 "pk_liver_fr": "Dans l'essai, 12 semaines à 200 mg/j ont augmenté le C15:0 circulant (+1,88 µg/mL vs placebo), donc une absorption orale est démontrée. Métabolisme de premier passage intestinal/hépatique et pharmacocinétique détaillée : non vérifiés.",
 "pk_liver_en": "In the trial, 12 weeks at 200 mg/day raised circulating C15:0 (+1.88 ug/mL vs placebo), so oral absorption is shown. Gut/liver first-pass metabolism and detailed pharmacokinetics: not verified.",
 "pmids": [
  "39069269",
  "30303968",
  "31052447",
  "36046138",
  "41743064",
  "39434548"
 ],
 "refs": [
  {
   "label": "PMID 39069269",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39069269/"
  },
  {
   "label": "PMID 30303968",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30303968/"
  },
  {
   "label": "PMID 31052447",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31052447/"
  },
  {
   "label": "PMID 36046138",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36046138/"
  },
  {
   "label": "PMID 41743064",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41743064/"
  },
  {
   "label": "PMID 39434548",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39434548/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.