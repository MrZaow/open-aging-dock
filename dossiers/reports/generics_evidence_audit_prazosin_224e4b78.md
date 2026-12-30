<!-- task_key=generics_evidence_audit:prazosin | type=generics_evidence_audit | verdict=TIER_3 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Prazosine : audit des preuves (TIER_3)

Résumé destiné à une discussion avec un médecin. Aucune posologie n'est conseillée ; les régimes cités sont ceux observés dans les essais.

## Verdict
Médicament réel avec des effets cliniques, mais aucun essai portant sur la longévité ou le vieillissement n'a été repéré dans les recherches PubMed (limitées) menées pour cet audit. D'où TIER_3 (avis de l'auditeur).

## Statut et usage hors notice
La notice américaine consultée ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=bf6dbac4-a3d4-4689-8e74-072362328cd3)) n'indique que l'hypertension. Le TSPT, l'hypertrophie bénigne de la prostate, l'usage d'alcool et l'agitation dans la maladie d'Alzheimer sont hors de cette indication. Le statut en Europe n'a pas été vérifié.

## Essais et méta-analyses
**Cauchemars et TSPT**
- PMID 29414272 (NEJM 2018), 304 anciens combattants, 26 semaines : aucune différence significative sur les cauchemars, le sommeil ou l'évolution clinique globale à 10 semaines. Montée sur 5 semaines jusqu'à un maximum de 20 mg/j (hommes) et 12 mg/j (femmes). Pression systolique couchée abaissée de 6,7 mm Hg contre placebo.
- PMID 23846759 (2013), 67 militaires, 15 semaines : efficace sur les cauchemars, le sommeil et le fonctionnement global.
- PMID 39828080 (2025), 10 essais, 648 patients : amélioration de l'insomnie (SMD -0,65) et des cauchemars (SMD -0,64) ; symptômes globaux du TSPT non significatifs (p = 0,077).
- PMID 32362287 (2021), 6 essais, 429 patients : effet favorable, y compris sur le score global, avec hétérogénéité et peu d'études.

**Cœur et tension**
- PMID 3520315 (V-HeFT, 1986), 642 hommes en insuffisance cardiaque sous digoxine et diurétique : mortalité sous prazosine (20 mg/j dans l'essai) semblable au placebo, alors que l'association hydralazine et dinitrate d'isosorbide faisait mieux.
- PMID 10789664 (ALLHAT, 2000) : porte sur la **doxazosine**, pas sur la prazosine. Contre la chlortalidone, plus d'événements cardiovasculaires combinés (RR 1,25), dont l'insuffisance cardiaque (RR 2,04), sans différence de mortalité totale. L'extrapolation à la prazosine reste indirecte.

**Autres domaines**
- Alcool : PMID 30153753 (92 randomisés, 80 analysés, 12 semaines) : moindre consommation au fil du temps, somnolence et œdèmes plus fréquents. PMID 36809662 (102 militaires) : envie de boire non différente dans l'ensemble, consommation en baisse plus marquée.
- Agitation dans la maladie d'Alzheimer : PMID 19700947 (22 patients), résultat favorable. PMID 43202311 (PEACE-AD, 35 patients) : critères principal et secondaires non significatifs, un critère exploratoire favorable ; 7 événements indésirables graves chez 5 femmes sous prazosine contre aucun sous placebo (p = 0,309).
- Prostate : PMID 1384919 (93 randomisés, 12 semaines, ancien) : débit urinaire amélioré.

## Sécurité
- Personnes âgées : les critères de Beers 2023 (PMID 37139824) recommandent d'éviter la prazosine comme antihypertenseur (hypotension orthostatique), de l'éviter en cas de syncope pouvant être due à une hypotension orthostatique, et chez la femme ayant une incontinence urinaire ; association avec un diurétique de l'anse à éviter chez la femme âgée sauf nécessité.
- Notice : syncope (environ 1 % avec une première dose de 2 mg ou plus), vertiges, maux de tête, somnolence ; hypotension additive avec les autres antihypertenseurs, les bêtabloquants et les inhibiteurs de la PDE5 ; priapisme ; syndrome de l'iris flasque lors d'une chirurgie de la cataracte ; contre-indication en cas de sensibilité aux quinazolines. Prudence avec l'alcool, la chaleur, l'effort et la conduite à l'initiation.
- Grossesse : données limitées, à évaluer avec le médecin.

## Surveillance
La tension couchée et debout et les symptômes d'hypotension sont les points pratiques à discuter (avis de l'auditeur). La notice ne signale généralement pas d'effet défavorable sur les lipides. Elle indique un risque de faux positif au dépistage du phéochromocytome (VMA urinaire). Aucune surveillance biologique de routine propre au médicament n'a été relevée dans les passages lus.

## Limites
Résumés PubMed et extraits de la notice et des critères de Beers ; texte intégral des essais non lu. Recommandations sur les cauchemars et recommandations européennes non vérifiées.

```json
{
 "id": "prazosin",
 "tier": 3,
 "category": "cardio",
 "rx": true,
 "name_fr": "Prazosine",
 "name_en": "Prazosin",
 "subtitle_fr": "Alpha-1 bloquant ancien · hypertension ; cauchemars du TSPT hors AMM américaine",
 "subtitle_en": "Older alpha-1 blocker · hypertension; PTSD nightmares off the US label",
 "verdict_fr": "Aucun essai de longévité repéré. Résultats discordants dans le TSPT ; les critères de Beers 2023 déconseillent de l'utiliser comme antihypertenseur chez les personnes âgées.",
 "verdict_en": "No longevity trial found. Conflicting results in PTSD; the 2023 Beers Criteria advise against using it as an antihypertensive in older adults.",
 "profile_fr": "Sujet à discuter avec un médecin pour des cauchemars liés au TSPT (usage hors notice américaine) ; pas un produit anti-âge.",
 "profile_en": "A topic to discuss with a doctor for PTSD-related nightmares (use outside the US label); not an anti-ageing product.",
 "dose_form_fr": "Sur ordonnance. Gélules. Les essais cités utilisaient une montée progressive sous surveillance ; aucun régime n'est proposé ici.",
 "dose_form_en": "Prescription only. Capsules. The cited trials used gradual supervised titration; no regimen is suggested here.",
 "safety_fr": "Syncope et chute de tension, surtout à l'initiation ou lors d'une hausse de dose ; prudence avec les autres antihypertenseurs et les inhibiteurs de la PDE5 ; vertiges, somnolence ; priapisme (urgence) ; syndrome de l'iris flasque : prévenir l'ophtalmologue avant une chirurgie de la cataracte. Contre-indiqué en cas d'hypersensibilité aux quinazolines.",
 "safety_en": "Syncope and low blood pressure, especially at initiation or dose increases; caution with other antihypertensives and PDE5 inhibitors; dizziness, drowsiness; priapism (emergency); floppy iris syndrome: tell the eye surgeon before cataract surgery. Contraindicated with hypersensitivity to quinazolines.",
 "human_evidence_fr": "TSPT : un essai de 304 anciens combattants sur 26 semaines est négatif, un essai de 67 militaires est positif, les méta-analyses restent favorables pour les cauchemars. Insuffisance cardiaque : pas de gain de mortalité (642 hommes). Alcool et agitation dans l'Alzheimer : données préliminaires.",
 "human_evidence_en": "PTSD: a 26-week trial in 304 veterans was negative, a trial in 67 soldiers was positive, meta-analyses remain favourable for nightmares. Heart failure: no mortality gain (642 men). Alcohol use and agitation in Alzheimer's: preliminary data.",
 "pk_liver_fr": "Selon la notice : pic vers 3 h, demi-vie de 2 à 3 h, forte liaison aux protéines ; métabolisme important et élimination surtout biliaire et fécale (données surtout animales).",
 "pk_liver_en": "Per the label: peak at about 3 h, half-life 2 to 3 h, highly protein bound; extensive metabolism and mainly biliary and faecal excretion (mostly animal data).",
 "pmids": [
  "29414272",
  "39828080",
  "23846759",
  "3520315",
  "10789664",
  "37139824",
  "43202311",
  "30153753"
 ],
 "refs": [
  {
   "label": "DailyMed: prazosin hydrochloride capsules",
   "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=bf6dbac4-a3d4-4689-8e74-072362328cd3"
  },
  {
   "label": "PubMed 29414272",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29414272/"
  },
  {
   "label": "PubMed 39828080",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39828080/"
  },
  {
   "label": "PubMed 23846759",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23846759/"
  },
  {
   "label": "PubMed 3520315",
   "url": "https://pubmed.ncbi.nlm.nih.gov/3520315/"
  },
  {
   "label": "PubMed 10789664",
   "url": "https://pubmed.ncbi.nlm.nih.gov/10789664/"
  },
  {
   "label": "PubMed 37139824",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37139824/"
  },
  {
   "label": "PubMed 43202311",
   "url": "https://pubmed.ncbi.nlm.nih.gov/43202311/"
  },
  {
   "label": "PubMed 30153753",
   "url": "https://pubmed.ncbi.nlm.nih.gov/30153753/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.