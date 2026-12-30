<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_low_dose_aspirin_healthy_primary_preve | type=interaction_evidence_audit | verdict=NEUTRAL | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : créatine monohydrate + aspirine à faible dose (prévention primaire, sujet sain)

**Verdict : TIER_4** (preuves insuffisantes pour l'association ; NEUTRAL, sévérité 1, avec la réserve que l'absence de données n'est pas une preuve de neutralité / absence of data is not evidence of neutrality).

## Méthode
Recherches PubMed ciblées (créatine + aspirine, agrégation plaquettaire, saignement, rein, AINS), puis lecture des résumés des PMID cités. Le couple est absent d'atlas.json en tant que paire. Non pu être lu : textes complets.

## Constats (FR)
- Aucune étude humaine de l'association créatine-aspirine, ni de la créatine sur l'agrégation plaquettaire ou les saignements, n'a été retrouvée. Les requêtes ne renvoyaient que des études sans rapport (hors sujet, vérifié sur les titres).
- Aspirine seule, ASPREE (PMID 30221597) : 19 114 personnes de 70 ans et plus (65 ans et plus pour certains groupes aux États-Unis), 100 mg/j contre placebo, suivi médian 4,7 ans ; maladie cardiovasculaire 10,7 contre 11,3 événements/1000 personnes-années (HR 0,95 ; IC95 % 0,83-1,08) ; hémorragie majeure 8,6 contre 6,2 (HR 1,38 ; 1,18-1,62). Population âgée : extrapolation aux adultes plus jeunes non établie par cette source.
- Créatine seule, méta-analyse rénale (PMID 31375416) : 15 études qualitatives, 6 quantitatives ; créatininémie en hausse (DMS 0,48 ; IC95 % 0,24-0,73) et urée en hausse (DMS 1,10) ; les auteurs concluent à l'absence d'atteinte rénale aux doses et durées étudiées. La créatinine est un marqueur influencé par la créatine : pas de conclusion sur la fonction réelle à partir de ce seul chiffre.
- Position ISSN (PMID 28615996) : supplémentation courte et longue (jusqu'à 30 g/j pendant 5 ans) jugée sûre et bien tolérée chez le sujet sain. Revue de position, non un essai sur les saignements.

## Interprétation
Aucun signal d'interaction, mais aucune donnée directe : classement prudent TIER_4. Le risque dominant est celui de l'aspirine seule. Pour l'aspirine (médicament), discussion avec le médecin ; pas de conseil posologique.

## Findings (EN)
- No human study of creatine plus aspirin, or of creatine on platelet aggregation or bleeding, was found; searches returned unrelated papers only (checked by title).
- ASPREE (PMID 30221597): 19,114 older adults, aspirin 100 mg/day vs placebo, median 4.7 years; CVD HR 0.95 (0.83-1.08); major hemorrhage HR 1.38 (1.18-1.62). Older population; extrapolation to younger adults is not established by this source.
- Creatine renal meta-analysis (PMID 31375416): serum creatinine rose (SMD 0.48) and urea rose (SMD 1.10); authors conclude no renal damage at the amounts and durations studied. Creatinine is influenced by creatine itself.
- ISSN position stand (PMID 28615996): safe and well tolerated in healthy people up to 30 g/day for 5 years. Not a bleeding study.

## Non vérifié / Not verified
Mécanisme plaquettaire de la créatine ; lecture des textes complets ; données chez les sujets de moins de 65 ans sous aspirine ; ASPREE n'établit rien sur la créatine.

## Fiche JSON
```json
{
 "id": "creatine_monohydrate_plus_low_dose_aspirin_healthy_primary_preve",
 "pair_a": "Creatine Monohydrate",
 "pair_b": "Low-Dose Aspirin (Healthy Primary Prevention)",
 "interaction_type": "NEUTRAL",
 "severity": 1,
 "name_fr": "Créatine monohydrate + aspirine à faible dose (prévention primaire, sujet sain)",
 "name_en": "Creatine monohydrate + low-dose aspirin (healthy primary prevention)",
 "subtitle_fr": "Aucune étude de l'association : absence de données, pas preuve d'innocuité",
 "subtitle_en": "No study of the combination: absence of data, not proof of safety",
 "verdict_fr": "Aucune interaction documentée chez l'humain, mais aucun essai ne teste l'association. L'absence de données n'est pas une preuve de neutralité. Le risque principal vient de l'aspirine seule (saignements majeurs), pas de la créatine.",
 "verdict_en": "No human interaction is documented, but no trial has tested the combination. Absence of data is not proof of neutrality. The main risk comes from aspirin alone (major bleeding), not from creatine.",
 "mechanism_fr": "Aucun mécanisme d'interaction démontré dans les sources lues. La recherche PubMed ciblée n'a retrouvé aucune étude créatine-aspirine ni créatine-agrégation plaquettaire. Piste théorique non étudiée : l'aspirine et la créatine concernent le rein (le suivi de la créatininémie peut être faussé par la créatine).",
 "mechanism_en": "No interaction mechanism was demonstrated in the sources read. A targeted PubMed search found no creatine-aspirin or creatine-platelet-aggregation study. Unstudied theoretical point: both are relevant to the kidney, and creatine can distort creatinine-based monitoring.",
 "clinical_evidence_fr": "Aucune donnée humaine sur l'association. Aspirine seule : dans l'essai ASPREE (19 114 adultes âgés, 100 mg/j, 4,7 ans), maladies cardiovasculaires HR 0,95 (IC95 % 0,83-1,08) et hémorragie majeure HR 1,38 (1,18-1,62) (PMID 30221597). Créatine seule : une méta-analyse (15 études qualitatives, 6 quantitatives) conclut à l'absence d'atteinte rénale aux doses et durées étudiées ; la créatininémie monte toutefois (DMS 0,48) (PMID 31375416). Une revue de position juge la créatine sûre et bien tolérée chez le sujet sain, jusqu'à 30 g/j pendant 5 ans (PMID 28615996). Ces données ne portent pas sur les saignements sous créatine.",
 "clinical_evidence_en": "No human data on the combination. Aspirin alone: in ASPREE (19,114 older adults, 100 mg/day, 4.7 years), cardiovascular disease HR 0.95 (95% CI 0.83-1.08) and major hemorrhage HR 1.38 (1.18-1.62) (PMID 30221597). Creatine alone: a meta-analysis (15 studies qualitative, 6 quantitative) concluded no renal damage at the amounts and durations studied; serum creatinine did rise (SMD 0.48) (PMID 31375416). A position stand reports creatine as safe and well tolerated in healthy people, up to 30 g/day for 5 years (PMID 28615996). These data do not address bleeding under creatine.",
 "guidance_fr": "Pas de signal d'alerte propre à l'association, mais ne pas la considérer comme prouvée sans risque. L'aspirine en prévention primaire se discute avec le médecin, car le risque hémorragique est établi (ASPREE) ; ce n'est pas à décider seul. Signaler la prise de créatine avant un bilan rénal : elle peut élever la créatininémie.",
 "guidance_en": "No alert specific to the combination, but it should not be treated as proven safe. Aspirin for primary prevention is a decision to discuss with a doctor, since bleeding risk is established (ASPREE); it is not to be decided alone. Mention creatine use before kidney tests: it can raise serum creatinine.",
 "pmids": [
  "30221597",
  "31375416",
  "28615996"
 ],
 "refs": [
  {
   "label": "ASPREE: cardiovascular events and bleeding",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30221597/"
  },
  {
   "label": "Creatine and renal function meta-analysis",
   "url": "https://pubmed.ncbi.nlm.nih.gov/31375416/"
  },
  {
   "label": "ISSN position stand on creatine safety",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28615996/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.