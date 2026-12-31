<!-- task_key=generics_evidence_audit:oxymetholone | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Oxymétholone : audit des preuves (résumé à discuter avec le médecin)

**Verdict : TIER_4.** Médicament Rx hors brevet (anémies par production insuffisante de globules rouges, PMID 11440282). Pas de preuve de bénéfice de longévité ; les essais lus sont courts et ciblent des maladies (VIH, dialyse, anémie aplasique). Ce texte n'est pas un conseil personnel : les schémas ci-dessous sont ceux observés dans les essais.

## Essais lus (résumés PubMed)
- **PMID 12646793** : RCT phase III, 89 patients VIH avec amaigrissement, 16 semaines, 50 mg 2 ou 3 fois par jour vs placebo : poids +3,5 et +3,0 kg vs +1,0 kg ; ALAT > 5x la valeur initiale chez 27 % (2x/j) et 35 % (3x/j), 0 % sous placebo.
- **PMID 19356374** : RCT, 44 hémodialysés, 50 mg 2x/j pendant 24 semaines : masse maigre +3,24 vs +0,65 kg, insulinorésistance (HOMA) améliorée ; 2 patients (9,52 %) avec enzymes hépatiques élevées.
- **PMID 21084036** : essai en double aveugle, 24 patients en dialyse péritonéale sous EPO, 6 mois : hémoglobine 12,9 vs 11,0 g/dl ; hausse des enzymes hépatiques, effet indésirable principal.
- **PMID 36514313** : étude rétrospective (anémie aplasique, 74 patients appariés) : réponse globale à 1 an 54,1 % (non sévère) vs 13,5 % (sévère) ; changement de traitement suggéré si pas de rémission à 6 mois.
- **PMID 11440282** : revue : approuvé par la FDA pour les anémies ; hépatotoxicité majeure (cholestase, péliose, tumeurs), effets androgéniques.

## Surveillance à discuter avec le médecin
Bilan hépatique, hématocrit/hémoglobine, lipides, glycémie/HbA1c (selon la situation clinique).

## Limites
Essais de petite taille et de courte durée, populations malades, aucun critère de longévité. Contre-indications précises et pharmacocinétique détaillée non lues (mémoire, non vérifié). Cas cliniques récents d'atteinte hépatique/rénale repérés dans PubMed (PMID 42729935, 30510659) non lus, donc non cités.

```json
{
 "id": "oxymetholone",
 "tier": 4,
 "category": "muscle",
 "rx": true,
 "name_fr": "Oxymétholone",
 "name_en": "Oxymetholone",
 "subtitle_fr": "Stéroïde anabolisant oral (17α-alkylé), indiqué dans certaines anémies",
 "subtitle_en": "Oral 17α-alkylated anabolic steroid, indicated for certain anemias",
 "verdict_fr": "Tier 4 : aucune preuve de longévité ; essais courts (6 mois max) dans l'anémie, l'amaigrissement du VIH et la dialyse, avec hépatotoxicité notable. À ne discuter qu'avec un médecin pour ses indications établies.",
 "verdict_en": "Tier 4: no longevity evidence; short trials (6 months max) in anemia, HIV wasting and dialysis, with notable liver toxicity. Discuss only with a physician for its established indications.",
 "profile_fr": "Dérivé de la testostérone, approuvé par la FDA pour les anémies par défaut de production de globules rouges (PMID 11440282). Étudié aussi dans l'amaigrissement associé au VIH et chez des patients dialysés, avec gain de masse maigre (PMID 12646793, 19356374, 21084036). Aucun essai de longévité chez des sujets sains n'a été lu.",
 "profile_en": "Testosterone derivative approved by the FDA for anemias due to deficient red cell production (PMID 11440282). Also studied in HIV-associated wasting and in dialysis patients, with lean mass gains (PMID 12646793, 19356374, 21084036). No longevity trial in healthy people was read.",
 "dose_form_fr": "Comprimés oraux (50 mg). Régimes observés dans les essais : 50 mg deux ou trois fois par jour pendant 16 semaines (VIH), 50 mg deux fois par jour pendant 24 semaines à 6 mois (dialyse). Ce sont des schémas d'essai, pas une recommandation ; toute décision relève du médecin.",
 "dose_form_en": "Oral tablets (50 mg). Regimens observed in trials: 50 mg twice or three times daily for 16 weeks (HIV), 50 mg twice daily for 24 weeks to 6 months (dialysis). These are trial regimens, not a recommendation; any decision belongs to the physician.",
 "safety_fr": "Risque principal : atteinte hépatique (hausse des transaminases : ALAT > 5 fois la valeur initiale chez 27 à 35 % des patients sous oxymétholone vs 0 % sous placebo dans l'essai VIH ; cholestase, péliose hépatique et tumeurs hépatiques décrites en revue). Effets androgéniques (acné, pilosité, voix, troubles menstruels, libido). Surveillance à discuter avec le médecin : bilan hépatique, hématocrite, lipides, glycémie/HbA1c. Hors indication, usage déconseillé sans suivi médical.",
 "safety_en": "Main risk: liver injury (ALT > 5x baseline in 27 to 35% of oxymetholone patients vs 0% on placebo in the HIV trial; cholestasis, peliosis hepatis and hepatic tumors described in a review). Androgenic effects (acne, hair growth, voice changes, menstrual disturbance, libido). Monitoring to discuss with the physician: liver panel, hematocrit, lipids, glucose/HbA1c. Off-label use is discouraged without medical supervision.",
 "human_evidence_fr": "RCT VIH (n=89, 16 sem.) : gain de poids 3,0 et 3,5 kg vs 1,0 kg placebo (PMID 12646793). RCT dialyse (n=44, 24 sem.) : masse maigre +3,24 kg vs +0,65 kg, meilleure sensibilité à l'insuline (PMID 19356374). RCT dialysés péritonéaux sous EPO (n=24, 6 mois) : hémoglobine 12,9 vs 11,0 g/dl, hausse des enzymes hépatiques (PMID 21084036). Étude rétrospective anémie aplasique (n=74 appariés) : réponse à 1 an 54,1 % (non sévère) vs 13,5 % (sévère) (PMID 36514313). Petits effectifs, courte durée.",
 "human_evidence_en": "HIV RCT (n=89, 16 wk): weight gain 3.0 and 3.5 kg vs 1.0 kg placebo (PMID 12646793). Dialysis RCT (n=44, 24 wk): fat-free mass +3.24 kg vs +0.65 kg, improved insulin sensitivity (PMID 19356374). RCT in peritoneal dialysis patients on EPO (n=24, 6 mo): hemoglobin 12.9 vs 11.0 g/dl, liver enzyme rises (PMID 21084036). Retrospective aplastic anemia study (n=74 matched): 1-year response 54.1% (nonsevere) vs 13.5% (severe) (PMID 36514313). Small samples, short duration.",
 "pk_liver_fr": "Stéroïde 17α-alkylé, d'où la toxicité hépatique ; peu d'études pharmacocinétiques avant l'approbation dans les années 1960 (PMID 11440282). Contre-indications et précautions détaillées : à voir dans la notice officielle (mémoire, non vérifié).",
 "pk_liver_en": "17α-alkylated steroid, hence the liver toxicity; few pharmacokinetic studies were done before approval in the 1960s (PMID 11440282). Detailed contraindications and precautions: see the official label (memory, not verified).",
 "pmids": [
  "12646793",
  "19356374",
  "21084036",
  "36514313",
  "11440282"
 ],
 "refs": [
  {
   "label": "PMID 12646793",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12646793/"
  },
  {
   "label": "PMID 19356374",
   "url": "https://pubmed.ncbi.nlm.nih.gov/19356374/"
  },
  {
   "label": "PMID 21084036",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21084036/"
  },
  {
   "label": "PMID 36514313",
   "url": "https://pubmed.ncbi.nlm.nih.gov/36514313/"
  },
  {
   "label": "PMID 11440282",
   "url": "https://pubmed.ncbi.nlm.nih.gov/11440282/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.
