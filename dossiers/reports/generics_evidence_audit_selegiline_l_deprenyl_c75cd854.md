<!-- task_key=generics_evidence_audit:selegiline_l_deprenyl | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : sélégiline (L-déprényl), générique Rx, Tier 4

Résumé destiné à une discussion avec un médecin, jamais à l'automédication. Les régimes cités sont ceux observés dans les essais.

## Verdict
**TIER_4** : aucun essai humain de longévité. Le signal de durée de vie est murin. Les bénéfices humains documentés concernent Parkinson (symptomatique, retard de lévodopa), pas la longévité, et ne se retrouvent pas dans Alzheimer.

## Essais et méta-analyses lus (résumés PubMed)
- **8417384** DATATOP (NEJM 1993, n=800) : 10 mg/j de déprényl contre placebo ; HR 0,50 (0,41-0,62) pour le délai avant lévodopa ; tocophérol (2000 UI/j) sans effet.
- **9749589** (Ann Neurol 1998) : environ 8,2 ans d'observation ; pas de gain de survie ni sur les effets indésirables de la lévodopa ; mortalité de la cohorte 2,1 %/an, proche de celle d'une population appariée sans Parkinson.
- **8555803** PDRG-UK (BMJ 1995, n=520, essai ouvert) : mortalité plus élevée avec lévodopa + sélégiline, rapport 1,57 (1,09-2,30) ; dyskinésies et fluctuations plus fréquentes.
- **9748034** Olanow (Neurology 1998, 5 essais) : HR mortalité 1,02 (0,44-2,37), 14/297 contre 17/292 décès.
- **15310558** Ives (BMJ 2004, 17 essais, n=3525, IMAO-B) : mortalité OR 1,13 (0,94-1,34 ; P=0,2) ; moins de lévodopa additionnelle (0,57).
- **9110909** Sano (NEJM 1997, n=341, Alzheimer d'intensité modérée) : 10 mg/j ; différence non significative en analyse non ajustée ; 655 contre 440 jours (P=0,012) avec ajustement sur le MMSE initial, plus élevé dans le groupe placebo.
- **12535396** Cochrane 2003 : pas de bénéfice cliniquement significatif, aucune justification à l'usage dans Alzheimer selon les auteurs ; pas de profil d'effets indésirables marqué.
- **40816452** Bene (Ageing Res Rev 2025) : 22 expériences chez le rongeur, SMD 0,6773 (p=0,0002), hétérogénéité importante, effets plus grands avec doses élevées et début tardif ; réanalyse d'une étude canine non significative après ajustement.

Aucun résumé lu ne signale de rétractation.

## Surveillance et contre-indications
Les résumés ne traitent pas de biologie de routine (eGFR, lipides, HbA1c, K+). À discuter avec le médecin (mémoire, non vérifié) : tension artérielle, bilan hépatique, liste complète des médicaments, aliments à tyramine, délais autour d'un antidépresseur, anesthésie. Statut hors AMM pour la longévité : aucune indication de longévité n'est établie par les sources lues ; statut d'autorisation précis (mémoire, non vérifié).

## Bloc de données
```json
{
 "id": "selegiline_l_deprenyl",
 "tier": 4,
 "category": "brain",
 "rx": true,
 "name_fr": "Sélégiline (L-déprényl)",
 "name_en": "Selegiline (L-deprenyl)",
 "subtitle_fr": "IMAO-B prescrit dans la maladie de Parkinson · allongement de la durée de vie chez le rongeur, aucun essai humain de longévité",
 "subtitle_en": "MAO-B inhibitor used in Parkinson's disease · lifespan extension in rodents, no human longevity trial",
 "verdict_fr": "Médicament sur ordonnance : aucune preuve humaine de longévité. Le signal de durée de vie vient des rongeurs (méta-analyse hétérogène), et les essais humains concernent Parkinson et Alzheimer. À discuter uniquement avec un médecin.",
 "verdict_en": "Prescription drug: no human longevity evidence. The lifespan signal comes from rodents (heterogeneous meta-analysis), and human trials address Parkinson's and Alzheimer's disease. Discuss only with a physician.",
 "profile_fr": "Aucun profil « longévité » n'est établi chez l'humain. Les essais ont inclus des patients atteints de Parkinson débutant ou d'Alzheimer modérément sévère, pas des adultes en bonne santé.",
 "profile_en": "No human 'longevity' profile is established. Trials enrolled patients with early Parkinson's disease or moderately severe Alzheimer's disease, not healthy adults.",
 "dose_form_fr": "Médicament Rx. Régime observé dans les essais (non une recommandation) : 10 mg par jour par voie orale dans DATATOP (8417384) et dans l'essai Sano (9110909). Toute décision relève du médecin.",
 "dose_form_en": "Rx drug. Regimen observed in trials (not a recommendation): 10 mg per day orally in DATATOP (8417384) and in the Sano trial (9110909). Any decision rests with the physician.",
 "safety_fr": "Inhibiteur de la monoamine oxydase B : interactions possibles avec antidépresseurs, opioïdes, sympathomimétiques et aliments riches en tyramine, risque de syndrome sérotoninergique ou de crise hypertensive (mémoire, non vérifié). L'essai ouvert PDRG-UK (8555803) a trouvé une mortalité plus élevée avec lévodopa + sélégiline (rapport 1,57 ; IC 95 % 1,09-2,30), non retrouvée dans la méta-analyse d'Olanow (9748034 : HR 1,02 ; 0,44-2,37) ni chez Ives (15310558 : OR 1,13 ; 0,94-1,34 ; IC compatible avec un excès modéré). Sécurité en traitement chronique chez l'adulte sain : non étudiée. Contre-indications et délais de sevrage : voir la notice et le médecin.",
 "safety_en": "Monoamine oxidase B inhibitor: possible interactions with antidepressants, opioids, sympathomimetics and tyramine-rich foods, with risk of serotonin syndrome or hypertensive crisis (memory, not verified). The open-label PDRG-UK trial (8555803) found higher mortality with levodopa plus selegiline (ratio 1.57; 95% CI 1.09-2.30), not found in Olanow's meta-analysis (9748034: HR 1.02; 0.44-2.37) nor by Ives (15310558: OR 1.13; 0.94-1.34; the CI is compatible with a moderate excess). Chronic safety in healthy adults: not studied. Contraindications and washout periods: see the label and the physician.",
 "human_evidence_fr": "Parkinson : DATATOP (8417384, n=800) a retardé le besoin de lévodopa (HR 0,50 ; IC 0,41-0,62 ; environ 9 mois d'écart de la médiane), sans effet sur la survie ni sur les effets indésirables de la lévodopa à environ 8 ans (9749589). Ives (15310558, 17 essais, n=3525) : moins de lévodopa additionnelle (0,57 ; 0,48-0,67), pas de différence de mortalité significative. Alzheimer : Sano (9110909, n=341) sans différence en analyse non ajustée ; effet (655 contre 440 jours, P=0,012) seulement après ajustement sur le MMSE initial, déséquilibré. Cochrane (12535396) : aucune preuve de bénéfice cliniquement significatif. Longévité : méta-analyse de 22 expériences chez le rongeur (40816452 : SMD 0,68 ; p=0,0002) avec forte hétérogénéité, et une étude canine réanalysée non significative. Aucun essai humain de longévité.",
 "human_evidence_en": "Parkinson's: DATATOP (8417384, n=800) delayed the need for levodopa (HR 0.50; CI 0.41-0.62; about 9 months difference in median time), with no effect on survival or levodopa-related adverse effects at about 8 years (9749589). Ives (15310558, 17 trials, n=3525): less additional levodopa (0.57; 0.48-0.67), no significant mortality difference. Alzheimer's: Sano (9110909, n=341) found no difference in the unadjusted analysis; the effect (655 vs 440 days, P=0.012) appeared only after adjusting for an imbalanced baseline MMSE. Cochrane (12535396): no evidence of clinically meaningful benefit. Longevity: meta-analysis of 22 rodent experiments (40816452: SMD 0.68; p=0.0002) with substantial heterogeneity, and a reanalysed dog study that was not significant. No human longevity trial.",
 "pk_liver_fr": "Pharmacocinétique, métabolisme hépatique (CYP) et métabolites amphétaminiques : non vérifiés dans les résumés lus (mémoire, non vérifié). Bilan hépatique, pression artérielle et revue des médicaments associés à discuter avec le médecin.",
 "pk_liver_en": "Pharmacokinetics, hepatic (CYP) metabolism and amphetamine-type metabolites: not verified in the abstracts read (memory, not verified). Liver tests, blood pressure and a review of co-medication to be discussed with the physician.",
 "pmids": [
  "8417384",
  "9749589",
  "8555803",
  "9748034",
  "15310558",
  "9110909",
  "12535396",
  "40816452"
 ],
 "refs": [
  {
   "label": "DATATOP, Parkinson Study Group, NEJM 1993",
   "url": "https://pubmed.ncbi.nlm.nih.gov/8417384/"
  },
  {
   "label": "Shoulson, DATATOP, Ann Neurol 1998",
   "url": "https://pubmed.ncbi.nlm.nih.gov/9749589/"
  },
  {
   "label": "PDRG-UK, Lees, BMJ 1995",
   "url": "https://pubmed.ncbi.nlm.nih.gov/8555803/"
  },
  {
   "label": "Olanow, méta-analyse mortalité, Neurology 1998",
   "url": "https://pubmed.ncbi.nlm.nih.gov/9748034/"
  },
  {
   "label": "Ives, méta-analyse IMAO-B, BMJ 2004",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15310558/"
  },
  {
   "label": "Sano, ADCS, NEJM 1997",
   "url": "https://pubmed.ncbi.nlm.nih.gov/9110909/"
  },
  {
   "label": "Birks & Flicker, Cochrane 2003",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12535396/"
  },
  {
   "label": "Bene, méta-analyse rongeurs, Ageing Res Rev 2025",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40816452/"
  }
 ]
}
```

## Non vérifié
Posologies hors essais, formes (comprimé, patch), pharmacocinétique, liste exacte des interactions et contre-indications, statut réglementaire : tout cela vient de la mémoire et n'a pas été relu dans une source.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.