<!-- task_key=evidence_refresh:otc:selenium:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de preuves : sélénium (sélénométhionine), OTC, q2026q4

**Verdict : UPDATED** (tier 2 conservé, texte corrigé et complété). Complément OTC, rx:false, aucun conseil de dose personnel.

## Méthode
Recherche PubMed (essais randomisés, méta-analyses, revues systématiques sur le sélénium, 2023-2026, humains), 114 résultats, titres triés, puis lecture des résumés des PMID retenus. Le texte de la fiche vient d'atlas.json (entrée `selenium`) ; le fichier de tâche ne contenait que le PMID 21990298.

## Écart avec la fiche actuelle
- **Erreur d'attribution.** La fiche écrit que SELECT (Klein, JAMA 2011, PMID 21990298) a montré « un signal négatif sur le risque métabolique/diabète » et un risque de prostate. Le résumé lu porte sur la vitamine E et le cancer de la prostate : vitamine E HR 1,17 (IC 99 % 1,004-1,36) ; sélénium HR 1,09 (IC 99 % 0,93-1,27, non significatif). Aucun résultat sur le diabète n'y figure. Le texte est corrigé.
- Le chiffre « absorption >80-90 % » et le plafond EFSA 255 µg/j ne sont pas relus ici (EFSA conservé en référence, signalé comme non relu).
- La ligne « 50 à 100 µg/jour max » était un conseil de dose ; remplacée par les régimes observés dans les essais.

## Nouvelles preuves lues (résumés PubMed)
1. **PMID 42581651**, Vinceti et al., Am J Epidemiol 2026 : suivi post-essai de SELECT (34 887 hommes, 200 µg/j de L-sélénométhionine, 341 697 personnes-années, Medicare jusqu'en 2019, registre des décès jusqu'en 2024). Risque plus élevé de lymphome de Hodgkin, de myélome multiple et de SLA, sur peu de cas ; risque plus faible de mélanome et de cancer colorectal ; résultats proches de la nulle pour leucémie, lymphome non hodgkinien, Parkinson. Les auteurs parlent d'effets indésirables à long terme possibles. Analyse secondaire, hypothèse à confirmer.
2. **PMID 41384622**, GRASS, Eur Thyroid J 2026 : 430 participants, Basedow récent, 200 µg/j ou placebo, 24-30 mois ; non-rémission 54,6 % (sélénium) contre 53,3 % (placebo), OR 1,0 (0,7-1,5) ; aucun effet sur la qualité de vie. Un auteur détient des parts d'une société d'évaluation du statut en sélénium.
3. **PMID 40898469**, Zhang et al., Medicine 2025 : 21 essais, 1 610 sujets, Hashimoto ; baisse des TPOAb à 3 et 6 mois, des TgAb à 3 mois, de la TSH à 6 mois. Qualité des essais inclus non détaillée dans le résumé.
4. **PMID 42958331**, Yang et al., Nutr J 2026 : 52 bras, 10 916 participants ; baisse de l'insuline à jeun et de l'HOMA-IR, pas d'effet clair sur glycémie à jeun ni HbA1c ; à extrapoler avec prudence aux sujets non carencés.
5. **PMID 43196786**, revue en hébreu (Harefuah 2026), lue en résumé seulement, non retenue dans les PMID de la fiche ; elle évoque un sur-risque de diabète de type 2 en cas d'excès. Cité en prudence dans safety.

## Tier
Tier 2 maintenu : bénéfice plausible mais limité aux statuts bas et à la thyroïde, essais contradictoires, signaux de sécurité à long terme. Un passage au tier 3 est défendable si la relecture humaine juge le signal SELECT 2026 suffisant.

## Non vérifié
EFSA 2023 (255 µg/j), absorption orale, essai SELECT 2009 sur le diabète (non lu). Les articles ont été lus via leurs résumés seulement.

## Entrée complète
```json
{
 "id": "selenium",
 "tier": 2,
 "category": "inflammation",
 "rx": false,
 "name_fr": "Sélénium (Sélénométhionine)",
 "name_en": "Selenium (Selenomethionine)",
 "subtitle_fr": "Thyroïde & défenses antioxydantes · Fenêtre étroite entre carence et excès",
 "subtitle_en": "Thyroid & antioxidant enzymes · Narrow window between deficiency and excess",
 "verdict_fr": "Pertinent surtout si les apports sont bas ; aucun bénéfice démontré chez les personnes suffisamment pourvues, et des signaux de prudence à long terme avec l'excès.",
 "verdict_en": "Relevant mainly when intake is low; no demonstrated benefit in replete people, and long-term caution signals with excess.",
 "profile_fr": "Adultes à apports alimentaires bas (poisson, œufs, noix du Brésil peu consommés) ou statut sanguin bas vérifié. À discuter avec un médecin ou un pharmacien, surtout en cas de maladie thyroïdienne.",
 "profile_en": "Adults with low dietary intake (little fish, eggs, Brazil nuts) or confirmed low blood levels. Discuss with a doctor or pharmacist, especially with thyroid disease.",
 "dose_form_fr": "Pas de conseil de dose personnel. Les essais cités ont utilisé 200 µg/jour de sélénium (L-sélénométhionine dans SELECT). Le plafond EFSA 2023 pour l'adulte est de 255 µg/jour, tous apports confondus (source EFSA, non relue ici). Éviter les noix du Brésil non standardisées, très variables.",
 "dose_form_en": "No personal dose advice. The trials cited used 200 µg/day of selenium (L-selenomethionine in SELECT). The 2023 EFSA adult upper limit is 255 µg/day from all sources (EFSA source, not re-read here). Avoid unstandardized Brazil nuts, which vary widely.",
 "safety_fr": "Fenêtre étroite : l'excès expose à la sélénose (ongles, cheveux). Dans SELECT (hommes nord-américains, 200 µg/j), l'analyse de suivi 2026 (Vinceti, Am J Epidemiol) rapporte un risque plus élevé de lymphome de Hodgkin, de myélome multiple et de sclérose latérale amyotrophique, sur peu de cas, ce qui reste une hypothèse. Le plafond EFSA adulte est de 255 µg/jour (2023). Une revue 2026 évoque aussi un risque accru de diabète de type 2 en cas d'excès, sans l'établir ici.",
 "safety_en": "Narrow window: excess can cause selenosis (nails, hair). In SELECT (North American men, 200 µg/day), the 2026 follow-up analysis (Vinceti, Am J Epidemiol) reports higher risks of Hodgkin lymphoma, multiple myeloma and amyotrophic lateral sclerosis, based on few cases, so this remains a hypothesis. The EFSA adult upper limit is 255 µg/day (2023). A 2026 review also mentions higher type 2 diabetes risk with excess intake, which is not established here.",
 "human_evidence_fr": "Le sélénium est nécessaire aux sélénoprotéines (thyroïde, défense antioxydante). Chez des hommes déjà pourvus, SELECT (Klein, JAMA 2011) n'a pas montré de réduction du cancer de la prostate (sélénium : HR 1,09, IC 99 % 0,93-1,27, non significatif). Dans la thyroïdite de Hashimoto, une méta-analyse de 21 essais (1 610 participants) montre une baisse des anticorps anti-TPO à 3 et 6 mois et une baisse de la TSH à 6 mois (Zhang 2025). Dans la maladie de Basedow récente, l'essai GRASS (430 participants, 200 µg/j, 24-30 mois) n'a trouvé aucun effet sur la rémission ni sur la qualité de vie (Cramon 2026). Une méta-analyse 2026 d'essais montre une amélioration modeste des marqueurs de sensibilité à l'insuline, sans effet clair sur la glycémie à jeun ni l'HbA1c, surtout applicable aux statuts bas (Yang 2026).",
 "human_evidence_en": "Selenium is needed for selenoproteins (thyroid, antioxidant defence). In already-replete men, SELECT (Klein, JAMA 2011) showed no reduction in prostate cancer (selenium: HR 1.09, 99% CI 0.93-1.27, not significant). In Hashimoto thyroiditis, a meta-analysis of 21 trials (1,610 participants) shows lower TPO antibodies at 3 and 6 months and lower TSH at 6 months (Zhang 2025). In newly diagnosed Graves' disease, the GRASS trial (430 participants, 200 µg/day, 24-30 months) found no effect on remission or quality of life (Cramon 2026). A 2026 meta-analysis of trials shows modest improvement in insulin-sensitivity markers with no clear effect on fasting glucose or HbA1c, mostly applicable to low-status populations (Yang 2026).",
 "pk_liver_fr": "Absorption orale élevée de la sélénométhionine, incorporée dans les protéines de l'organisme (d'où un risque d'accumulation en cas d'excès). Chiffre d'absorption non vérifié dans cette revue (mémoire, non vérifié).",
 "pk_liver_en": "High oral absorption of selenomethionine, which is incorporated into body proteins (hence accumulation risk with excess). Absorption figure not verified in this review (memory, not verified).",
 "pmids": [
  "21990298",
  "42581651",
  "41384622",
  "40898469",
  "42958331"
 ],
 "refs": [
  {
   "label": "SELECT, Klein et al., JAMA 2011 (PMID 21990298)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21990298/"
  },
  {
   "label": "SELECT post-intervention analysis, Vinceti et al., Am J Epidemiol 2026 (PMID 42581651)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42581651/"
  },
  {
   "label": "GRASS trial, selenium in Graves' hyperthyroidism, Eur Thyroid J 2026 (PMID 41384622)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41384622/"
  },
  {
   "label": "Selenium in Hashimoto thyroiditis, meta-analysis, Medicine 2025 (PMID 40898469)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40898469/"
  },
  {
   "label": "Selenium, glycemic indices and oxidative stress, meta-analysis, Nutr J 2026 (PMID 42958331)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42958331/"
  },
  {
   "label": "EFSA 2023, Selenium upper limit (255 µg/d), non relu ici",
   "url": "https://www.efsa.europa.eu/en/efsajournal/pub/7704"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.