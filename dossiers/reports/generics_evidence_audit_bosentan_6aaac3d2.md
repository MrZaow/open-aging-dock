<!-- task_key=generics_evidence_audit:bosentan | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Bosentan : audit des preuves cliniques humaines (générique Rx)

Résumé destiné à une discussion avec un médecin, sans conseil posologique ni automédication.

## Constats (résumés PubMed lus)
- **BREATHE-1** (PMID 11907289) : essai en double aveugle contre placebo, 213 patients avec hypertension artérielle pulmonaire ; différence de 44 m au test de marche de 6 minutes (IC 95 % 21 à 67 ; P<0,001) ; amélioration de la dyspnée, de la classe fonctionnelle OMS et du délai d'aggravation clinique.
- **BREATHE-5** (PMID 16801459) : 54 patients en syndrome d'Eisenmenger, randomisation 2:1 ; saturation en oxygène non aggravée (effet corrigé du placebo 1,0 %, IC 95 % -0,7 à 2,8) ; marche +53,1 m (P=0,0079).
- **BUILD-1** (PMID 17901413) : 158 patients avec fibrose pulmonaire idiopathique ; pas de supériorité sur la distance de marche ; tendance non significative sur le délai décès/progression (HR 0,613 ; IC 95 % 0,328 à 1,144).
- **Méta-analyse** (PMID 24307846) : 7 essais, PAH ; marche +46,19 m ; moins d'aggravation clinique (OR 0,252) ; événements indésirables graves non différents (OR 0,948) ; tests hépatiques anormaux plus fréquents (OR 2,312 ; IC 95 % 1,020 à 5,241).

## Régimes observés dans les essais
BREATHE-1 : 62,5 mg deux fois par jour pendant 4 semaines, puis 125 ou 250 mg deux fois par jour (PMID 11907289). BUILD-1 : 62,5 mg deux fois par jour puis 125 mg deux fois par jour (PMID 17901413). Il s'agit de régimes d'essai, pas de recommandations.

## Surveillance, contre-indications, statut hors AMM
- Surveillance : enzymes hépatiques (signal confirmé par la méta-analyse). Hémoglobine, test de grossesse mensuel (mémoire, non vérifié).
- Contre-indications : grossesse, atteinte hépatique modérée à sévère, association à la ciclosporine ou au glibenclamide (mémoire, non vérifié).
- Statut : indiqué dans l'hypertension artérielle pulmonaire ; toute utilisation pour la longévité serait hors AMM et sans aucune donnée humaine retrouvée.

## Verdict : TIER_4
Aucune preuve humaine de bénéfice sur le vieillissement ; profil de risque (hépatique, tératogène) incompatible avec un usage de longévité sans maladie. Non vérifié : essais d'extension, registres de mortalité, notice officielle. Les essais BUILD-3 et autres n'ont pas été lus et ne sont pas cités.

```json
{
 "id": "bosentan",
 "tier": 4,
 "category": "cardio",
 "rx": true,
 "name_fr": "Bosentan",
 "name_en": "Bosentan",
 "subtitle_fr": "Antagoniste des récepteurs de l'endothéline, traitement de l'hypertension artérielle pulmonaire",
 "subtitle_en": "Endothelin receptor antagonist used for pulmonary arterial hypertension",
 "verdict_fr": "Médicament Rx utile dans l'hypertension pulmonaire, sans preuve humaine de bénéfice sur la longévité ou le vieillissement chez des personnes sans cette maladie. Non pertinent comme générique de longévité.",
 "verdict_en": "Rx drug with proven benefit in pulmonary arterial hypertension, but no human evidence of a longevity or aging benefit in people without that disease. Not relevant as a longevity generic.",
 "profile_fr": "Les essais publiés portent sur des patients atteints d'hypertension artérielle pulmonaire (BREATHE-1 : 213 patients, gain de 44 m au test de marche de 6 minutes, IC 95 % 21 à 67) ou de syndrome d'Eisenmenger (BREATHE-5 : 54 patients). Dans la fibrose pulmonaire idiopathique (BUILD-1, 158 patients), le critère principal n'a pas été atteint.",
 "profile_en": "Published trials enrolled patients with pulmonary arterial hypertension (BREATHE-1: 213 patients, 44 m gain in 6-minute walk distance, 95% CI 21 to 67) or Eisenmenger syndrome (BREATHE-5: 54 patients). In idiopathic pulmonary fibrosis (BUILD-1, 158 patients), the primary endpoint was not met.",
 "dose_form_fr": "Comprimés oraux. Régime observé dans BREATHE-1 : 62,5 mg deux fois par jour pendant 4 semaines, puis 125 ou 250 mg deux fois par jour ; 125 mg deux fois par jour décrit comme bien toléré. Régime observé uniquement, à discuter avec un médecin spécialiste.",
 "dose_form_en": "Oral tablets. Regimen observed in BREATHE-1: 62.5 mg twice daily for 4 weeks, then 125 or 250 mg twice daily; 125 mg twice daily described as well tolerated. Observed trial regimen only, to be discussed with a specialist physician.",
 "safety_fr": "Dans la méta-analyse de 7 essais (PMID 24307846), les anomalies du bilan hépatique étaient plus fréquentes sous bosentan que sous placebo (OR 2,31 ; IC 95 % 1,02 à 5,24). Une surveillance régulière des enzymes hépatiques est donc nécessaire. Selon la notice (mémoire, non vérifié) : risque tératogène majeur, contraception obligatoire, avertissement encadré hépatotoxicité, anémie, interactions (ciclosporine, glibenclamide, contraceptifs hormonaux). Médicament réservé aux spécialistes.",
 "safety_en": "In the meta-analysis of 7 trials (PMID 24307846), abnormal liver function tests were more frequent with bosentan than placebo (OR 2.31; 95% CI 1.02 to 5.24), so regular liver enzyme monitoring is needed. Per the label (memory, not verified): major teratogenic risk, mandatory contraception, boxed hepatotoxicity warning, anemia, interactions (cyclosporine, glibenclamide, hormonal contraceptives). Specialist-only drug.",
 "human_evidence_fr": "Bénéfice démontré dans l'hypertension artérielle pulmonaire (BREATHE-1, PMID 11907289 ; méta-analyse PMID 24307846 : 6MWD +46,19 m, IC 95 % 21,20 à 71,19) et amélioration de la capacité d'effort dans le syndrome d'Eisenmenger (PMID 16801459 : +53,1 m, sans dégradation de la saturation). Pas de supériorité sur placebo dans la fibrose pulmonaire idiopathique (PMID 17901413). Aucun essai retenu sur la longévité, le vieillissement ou des biomarqueurs de vieillissement.",
 "human_evidence_en": "Benefit shown in pulmonary arterial hypertension (BREATHE-1, PMID 11907289; meta-analysis PMID 24307846: 6MWD +46.19 m, 95% CI 21.20 to 71.19) and improved exercise capacity in Eisenmenger syndrome (PMID 16801459: +53.1 m, without worsening oxygen saturation). No superiority over placebo in idiopathic pulmonary fibrosis (PMID 17901413). No trial found on longevity, aging or aging biomarkers.",
 "pk_liver_fr": "Surveillance hépatique : enzymes hépatiques avant et pendant le traitement, selon la notice (mémoire, non vérifié). Le métabolisme hépatique et les interactions pharmacocinétiques ne sont pas détaillés dans les résumés lus.",
 "pk_liver_en": "Liver monitoring: liver enzymes before and during treatment, per the label (memory, not verified). Hepatic metabolism and pharmacokinetic interactions are not detailed in the abstracts read.",
 "pmids": [
  "11907289",
  "16801459",
  "17901413",
  "24307846"
 ],
 "refs": [
  {
   "label": "BREATHE-1, Rubin 2002 (NEJM)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/11907289/"
  },
  {
   "label": "BREATHE-5, Galiè 2006 (Circulation)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16801459/"
  },
  {
   "label": "BUILD-1, King 2008 (AJRCCM)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/17901413/"
  },
  {
   "label": "Méta-analyse, Lee & Song 2013 (Korean J Intern Med)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/24307846/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.