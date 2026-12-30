<!-- task_key=generics_evidence_audit:pramipexole | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Pramipexole : audit (palier 4 pour un usage de longévité)

## Conclusion
Médicament établi pour des maladies précises, sans preuve de bénéfice sur le vieillissement ou la survie (aucun essai de longévité repéré, recherche non exhaustive). Les risques sont importants : **palier 4** pour cet usage. Ceci n'est pas un conseil posologique ; toute décision relève du médecin.

## Statut
- Indications de la notice américaine lue : maladie de Parkinson ; syndrome des jambes sans repos primaire modéré à sévère ([DailyMed](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=fb2260d6-204c-4d25-a331-0f8340d83a6e)). La notice européenne n'a pas été lue.
- Dépression et longévité : hors AMM au regard de cette notice.

## Preuves humaines
- **CALM-PD** (PMID 15262734), 301 patients, 4 ans, contre lévodopa : dyskinésies 24,5 % contre 54 % (HR 0,37), fluctuations de fin de dose 47 % contre 62,7 % ; mais plus de « freezing » (37,1 % contre 25,3 %), moins bon score UPDRS, plus de somnolence (36 % contre 21 %) et d'œdèmes (42 % contre 15 %). Qualité de vie (variations moyennes) non différente.
- **PROUD** (PMID 23726851), 535 patients, initiation précoce contre différée : UPDRS à 15 mois -0,4 point (IC 95 % -2,2 à 1,4). Pas d'argument pour un effet modificateur de la maladie.
- **PAX-D** (PMID 40602411), 151 patients avec dépression unipolaire résistante, ajout aux antidépresseurs : différence QIDS-SR16 à 12 semaines -3,91 (IC 95 % -5,37 à -2,45) ; arrêts pour effets indésirables 20 % contre 5 %. Un erratum existe ; il n'a pas été lu.
- **Dépression dans le Parkinson** (PMID 40846158), 12 essais, 772 patients : efficacité non différente de celle des antidépresseurs.
- **Jambes sans repos** : la recommandation AASM 2025 (PMID 39324694) suggère de **ne pas** l'utiliser en routine (recommandation conditionnelle, certitude modérée) à cause des effets à long terme, surtout l'augmentation ; un usage reste possible chez qui privilégie le soulagement à court terme.

## Sécurité (notice américaine, sauf mention)
- Endormissements pendant les activités, parfois sans prodrome et jusqu'à un an après le début ; accidents de la route (aussi PMID 10371546).
- Hypotension orthostatique, surtout pendant l'augmentation de dose.
- Troubles du contrôle des impulsions. Effet de classe des agonistes dopaminergiques : chez des parkinsoniens, incidence cumulée à 5 ans de 46 % parmi ceux sans trouble au départ, liée à la dose et à la durée (PMID 29925549) ; étude transversale de 3 090 patients : 17,1 % contre 6,9 % avec ou sans agoniste ([PMID 20457959](https://pubmed.ncbi.nlm.nih.gov/20457959/)).
- Hallucinations : Parkinson précoce 9 % contre 2,6 % sous placebo ; avancé 16,5 % contre 3,8 % ; risque accru avec l'âge. Comportements de type psychotique ou maniaque.
- Dyskinésies, déformations posturales.
- Jambes sans repos : augmentation (12 % contre 9 % sous placebo à 26 semaines) ; à l'arrêt brutal, aggravation au-delà de l'état initial (10 % contre 2 %).
- Sevrage (apathie, anxiété, dépression, fatigue, insomnie, sueurs, douleurs) ; syndrome proche du syndrome malin décrit avec d'autres dopaminergiques en cas de réduction rapide.
- Insuffisance cardiaque : signal observationnel, preuve jugée modérée (ratios d'incidence 1,40 à 1,81 ; PMID 26585874) ; « cardiac failure » figure aussi dans les notifications après commercialisation de la notice.
- Rhabdomyolyse (un cas), SIADH, prise de poids, réactions cutanées, syncope, priapisme, complications fibrotiques possibles, pathologie rétinienne observée chez le rat albinos, signification humaine inconnue.
- Grossesse : données insuffisantes. Allaitement : inhibition de la lactation attendue. Enfant : non établi.
- Interactions : antagonistes dopaminergiques (neuroleptiques, métoclopramide) ; cimétidine (exposition +50 %) et autres médicaments sécrétés par le rein ; alcool et sédatifs (somnolence).
- Contre-indications : la notice américaine lue indique « aucune » ; cela ne signifie pas absence de risque.

## Suivi
Fonction rénale (clairance de la créatinine) ; tension couché et debout ; interrogatoire répété sur somnolence, impulsions, hallucinations (patient et entourage) ; signes d'insuffisance cardiaque ; CPK en cas de douleurs musculaires ; dans les jambes sans repos, ferritine et saturation de la transferrine (AASM). Les passages lus de la notice ne demandent pas de suivi spécifique des lipides, de l'HbA1c ni du potassium.

## Non vérifié
Notice européenne ; textes intégraux des essais ; erratum PAX-D ; données de longévité (pas de recherche exhaustive).

```json
{
 "id": "pramipexole",
 "tier": 4,
 "category": "brain",
 "rx": true,
 "name_fr": "Pramipexole",
 "name_en": "Pramipexole",
 "subtitle_fr": "Agoniste dopaminergique non ergoté (sur ordonnance)",
 "subtitle_en": "Non-ergot dopamine agonist (prescription only)",
 "verdict_fr": "Pas un médicament de longévité. Utile dans des maladies précises sous suivi médical ; risques comportementaux, de somnolence brutale et d'augmentation des impatiences.",
 "verdict_en": "Not a longevity drug. Useful for specific diseases under medical follow-up; risks include behavioural disorders, sudden sleep and worsening of restless legs (augmentation).",
 "profile_fr": "Personnes ayant une maladie de Parkinson ou un syndrome des jambes sans repos primaire modéré à sévère, sur décision médicale. Aucune indication chez une personne en bonne santé.",
 "profile_en": "People with Parkinson's disease or moderate-to-severe primary restless legs syndrome, on medical decision. No indication for a healthy person.",
 "dose_form_fr": "Comprimés sur ordonnance. Régimes observés en essais (non des conseils) : CALM-PD, départ à 0,5 mg trois fois par jour avec escalade possible ; PROUD, 1,5 mg/jour ; PAX-D (dépression résistante, hors AMM), titration visant 2,5 mg/jour. La notice impose une titration progressive et une adaptation à la fonction rénale.",
 "dose_form_en": "Prescription tablets. Regimens observed in trials (not advice): CALM-PD, starting at 0.5 mg three times daily with escalation allowed; PROUD, 1.5 mg/day; PAX-D (resistant depression, off-label), titration targeting 2.5 mg/day. The label requires gradual titration and adjustment to kidney function.",
 "safety_fr": "À discuter avec le médecin. Endormissements brutaux, y compris au volant ; hypotension orthostatique ; troubles du contrôle des impulsions (jeu, achats, sexualité, alimentation) ; hallucinations et troubles psychotiques (plus fréquents avec l'âge ; éviter en principe en cas de trouble psychotique majeur) ; dyskinésies ; déformations posturales ; augmentation et rebond dans les jambes sans repos ; symptômes de sevrage et risque de syndrome proche du syndrome malin à l'arrêt ou à la réduction rapide : ne pas arrêter seul. Signal d'insuffisance cardiaque. Aussi : œdèmes, nausées, SIADH, rhabdomyolyse (cas isolé), complications fibrotiques possibles, pathologie rétinienne (signal animal), syncope et priapisme (notifications après commercialisation). Élimination rénale : prudence en cas d'insuffisance rénale ou de dialyse. Interactions : neuroleptiques et métoclopramide (perte d'effet), cimétidine et autres médicaments sécrétés par le rein, alcool et sédatifs. Grossesse : données insuffisantes ; allaitement : inhibition de la lactation attendue. Sécurité non établie chez l'enfant. La notice américaine lue ne liste aucune contre-indication.",
 "safety_en": "Discuss with a doctor. Sudden sleep onset, including while driving; orthostatic hypotension; impulse control disorders (gambling, shopping, sex, eating); hallucinations and psychotic-like behaviour (more frequent with age; ordinarily avoided in major psychotic disorder); dyskinesia; postural deformity; augmentation and rebound in restless legs; withdrawal symptoms and risk of a neuroleptic-malignant-like syndrome on stopping or rapid reduction: do not stop on your own. Heart failure signal. Also: oedema, nausea, SIADH, rhabdomyolysis (single case), possible fibrotic complications, retinal pathology (animal signal), syncope and priapism (postmarketing reports). Renal elimination: caution in kidney impairment or dialysis. Interactions: antipsychotics and metoclopramide (loss of effect), cimetidine and other renally secreted drugs, alcohol and sedatives. Pregnancy: inadequate data; breastfeeding: inhibition of lactation expected. Safety not established in children. The US label read lists no contraindication.",
 "human_evidence_fr": "Parkinson précoce (CALM-PD, n=301, 4 ans) : moins de dyskinésies qu'avec la lévodopa (24,5 % contre 54 %) mais moins bon contrôle moteur, plus de somnolence et d'œdèmes. PROUD (n=535, 15 mois) : pas d'effet modificateur de la maladie. Dépression résistante (PAX-D, n=151) : baisse du score QIDS à 12 semaines supérieure au placebo, avec 20 % d'arrêts pour effets indésirables contre 5 %. Aucun essai de longévité repéré (recherche non exhaustive).",
 "human_evidence_en": "Early Parkinson's (CALM-PD, n=301, 4 years): less dyskinesia than levodopa (24.5% vs 54%) but weaker motor control, more somnolence and oedema. PROUD (n=535, 15 months): no disease-modifying effect. Resistant depression (PAX-D, n=151): greater QIDS score reduction than placebo at 12 weeks, with 20% vs 5% stopping for adverse events. No longevity trial identified (non-exhaustive search).",
 "pk_liver_fr": "Environ 90 % de la dose retrouvée dans les urines, presque entièrement inchangée, avec sécrétion tubulaire. Demi-vie d'environ 8 h chez le jeune adulte et 12 h chez le sujet âgé. Insuffisance hépatique non étudiée, effet majeur non attendu. Surveiller la fonction rénale.",
 "pk_liver_en": "About 90% of the dose is recovered in urine, almost all unchanged, with tubular secretion. Half-life about 8 h in young adults and 12 h in the elderly. Hepatic impairment not studied, no major effect expected. Monitor kidney function.",
 "pmids": [
  "15262734",
  "23726851",
  "40602411",
  "39324694",
  "29925549",
  "10371546",
  "26585874",
  "40846158"
 ],
 "refs": [
  {
   "label": "Notice américaine (DailyMed, comprimés pramipexole, Strides)",
   "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=fb2260d6-204c-4d25-a331-0f8340d83a6e"
  },
  {
   "label": "CALM-PD, Arch Neurol 2004",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15262734/"
  },
  {
   "label": "PROUD, Lancet Neurol 2013",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23726851/"
  },
  {
   "label": "PAX-D, Lancet Psychiatry 2025",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40602411/"
  },
  {
   "label": "Recommandation AASM jambes sans repos 2025",
   "url": "https://pubmed.ncbi.nlm.nih.gov/39324694/"
  },
  {
   "label": "Contrôle des impulsions, Neurology 2018",
   "url": "https://pubmed.ncbi.nlm.nih.gov/29925549/"
  },
  {
   "label": "Endormissements au volant, Neurology 1999",
   "url": "https://pubmed.ncbi.nlm.nih.gov/10371546/"
  },
  {
   "label": "Valvulopathie et insuffisance cardiaque, CNS Drugs 2015",
   "url": "https://pubmed.ncbi.nlm.nih.gov/26585874/"
  },
  {
   "label": "Dépression dans le Parkinson, méta-analyse 2026",
   "url": "https://pubmed.ncbi.nlm.nih.gov/40846158/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.