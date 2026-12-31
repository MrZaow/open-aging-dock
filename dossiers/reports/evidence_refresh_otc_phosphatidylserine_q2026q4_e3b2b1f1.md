<!-- task_key=evidence_refresh:otc:phosphatidylserine:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Rafraîchissement des preuves — Phosphatidylsérine (OTC, palier 2), T4 2026

**Verdict : UPDATED** (palier 2 maintenu ; ajout d'un signal de sécurité et de deux essais confondus).

## Méthode
Recherche PubMed (2025-2026, ECR / méta-analyses / revues systématiques / « safety » avec phosphatidylserine dans titre-résumé) : 57 résultats, titres de 31 examinés ; 5 résumés lus. Le texte de la fiche était présent dans atlas.json (comparaison faite).

## Nouveaux éléments lus (résumés PubMed)
- **PMID 41562580** (Subasi Turgut, 2025, rapport de cas) : garçon de 7 ans, TDAH ; irritabilité, agitation et tentative de suicide après méthylphénidate + PS 100 mg/j + citicoline 250 mg/j ; récidive à la reprise de PS + citicoline, résolution à l'arrêt. L'auteur évoque une relation causale possible ; un cas isolé ne la démontre pas. **Absent de la fiche actuelle** : ajouté au champ sécurité.
- **PMID 42280328** (Mizera 2026, ECR simple aveugle, n=81, 10 j) : taurine + caféine + PS 300 mg vs taurine + caféine vs placebo ; résultats physiques/cognitifs plus favorables avec PS, mais doses de caféine différentes (150 vs 200 mg), les auteurs disent que l'effet indépendant de la PS est indéterminable ; résultats exploratoires.
- **PMID 42654170** (Mizera 2026, ECR triple aveugle, n=97, 14 j) : mêmes produits avec PS 300 ou 600 mg/j ; effets sur sprint, temps de réaction, fatigue mentale perçue ; PS non testée seule ; pas de démonstration d'amélioration de la résistance à la fatigue.
- Écartés après lecture du résumé ou du titre : PMID 42737811 (zébrafish, non humain) ; PMID 41770719 (phytostérols + phospholipides, mélange non spécifique à la PS, hyperlipidémie limite). Le reste des résultats concerne des sujets non pertinents (nanoparticules, cancer, thrombose, parasitologie).

## Vérifications des PMID existants
Résumés lus : 42494057 (NMA, 29 ECR, n=2000 : PS-100 mg MD −1,14 sur le MMSE vs placebo, aucun effet sur l'ADAS-Cog : conforme), 42312814 (ECR DT2, ~280 mg/j de PS, 4 sem. : conforme), 2027477 (Crook 1991, n=149, PS bovine, sous-groupe à bas score initial : conforme). Les affirmations sur ces trois sources restent exactes. Le MMSE « DM négatif » est présenté dans le résumé comme supérieur au placebo, avec une référence placebo ; interprétation à lire avec prudence.

## Modifications proposées
1. Sécurité (FR/EN) : signal pédiatrique du cas 41562580.
2. Preuves humaines (FR/EN) : deux ECR de football multi-ingrédients, non attribuables à la PS seule.
3. Dose/forme : reformulée en doses observées dans les essais, sans recommandation individuelle ; rx:false.
4. pmids/refs : ajout de 41562580, 42280328, 42654170 et des refs manquantes pour 42312814 et 2027477.

## Non vérifié
PMID 42538853, 33539192, 21103034, 11842880, 12385596 (non relus ici). L'affirmation sur le cortisol post-effort (n=10, 600 mg/j) n'a pas de PMID identifiable dans la liste et n'a pas été vérifiée. Les mentions EFSA / LiverTox / UL de la fiche n'ont pas été revérifiées. Recherche limitée à PubMed, aucune alerte réglementaire consultée.

## Entrée complète (JSON)
```json
{
 "id": "phosphatidylserine",
 "tier": 2,
 "category": "brain",
 "name_fr": "Phosphatidylsérine",
 "name_en": "Phosphatidylserine",
 "subtitle_fr": "Phospholipide membranaire aux essais cognitifs mitigés et au bon profil de tolérance",
 "subtitle_en": "Membrane phospholipid with mixed plant-PS cognitive trials and strong tolerability",
 "verdict_fr": "Preuves humaines mitigées avec des signaux ciblés (mémoire de base basse, inattention TDAH modeste, cortisol post-effort) et bonne tolérance jusqu'à 600 mg/j, mais ECR négatifs sur la PS de soja, refus EFSA et absence de critères durs de longévité.",
 "verdict_en": "Mixed human evidence with subgroup-level signals (low-baseline memory, mild pediatric ADHD inattention, acute stress cortisol) and high tolerability up to 600 mg/day, but null key soy-PS RCTs, EFSA rejection, and zero hard aging endpoints.",
 "profile_fr": "Glycérophospholipide anionique endogène concentré dans le feuillet interne des membranes neuronales et la myéline, impliqué dans la fluidité membranaire, la libération de neurotransmetteurs (notamment l'acétylcholine) et la signalisation cellulaire. Les compléments modernes proviennent du soja, du tournesol ou de sources marines (la source bovine étant abandonnée pour risque de prions), avec des profils d'acides gras distincts.",
 "profile_en": "Endogenous anionic glycerophospholipid concentrated in the inner leaflet of neuronal membranes and myelin, supporting membrane fluidity, acetylcholine/neurotransmitter release, and intracellular signaling. Commercial supplements transitioned from bovine cortex (discontinued over TSE/prion risk) to soy-, sunflower-, or marine-derived PS with distinct fatty-acid profiles.",
 "dose_form_fr": "Doses observées dans les essais : 100 à 300 mg/jour en prises fractionnées (jusqu'à 600 mg/jour sur 12 semaines chez le sujet âgé, et ~280 mg/jour de PS pendant 4 semaines dans un essai récent sur le DT2), généralement au cours d'un repas contenant des lipides. Les sources du commerce sont le soja, le tournesol ou la mer (PS-DHA/EPA) ; la PS de cortex bovin est abandonnée (risque EST/prions). Pas de recommandation individuelle : à discuter avec un professionnel de santé, surtout en cas de traitement.",
 "dose_form_en": "Doses seen in trials: 100–300 mg/day in divided doses (up to 600 mg/day for 12 weeks in older adults, and ~280 mg/day PS for 4 weeks in a recent T2D trial), usually with a fat-containing meal. Commercial sources are soy, sunflower or marine (PS-DHA/EPA); bovine cortex PS has been discontinued (TSE/prion risk). No individual dosing recommendation: discuss with a healthcare professional, especially if taking medicines.",
 "safety_fr": "Aucune limite supérieure de sécurité (UL) officielle fixée par l'EFSA ou le NIH ODS. Bien tolérée jusqu'à 600 mg/jour pendant 12 semaines chez le sujet âgé (aucun écart biologique, hématologique ou clinique vs placebo ; Jorissen 2002). Aucune monographie LiverTox ni signal d'hépatotoxicité clinique (DILI) pour la PS pure. Troubles digestifs légers ou insomnie rares à forte dose. Interactions théoriques : antagonisme avec les anticholinergiques, effet additif avec les inhibiteurs de la cholinestérase et prudence avec les anticoagulants/antiagrégants (rôle de la PS exposée plaquettaire dans la coagulation). Vérifier l'allergène soja ; exclure les sources bovines. Signal de sécurité récent (cas isolé, 2025) : un garçon de 7 ans atteint de TDAH a présenté irritabilité, agitation et tentative de suicide après l'association méthylphénidate + PS (100 mg/j) + citicoline (250 mg/j), avec récidive des symptômes à la reprise de PS + citicoline et résolution à l'arrêt ; un rapport de cas ne prouve pas la causalité, mais il invite à la prudence chez l'enfant, surtout avec un stimulant (PMID 41562580).",
 "safety_en": "No official EFSA or NIH ODS Tolerable Upper Intake Level (UL). Well tolerated up to 600 mg/day for 12 weeks in elderly humans (no lab/vital/adverse-event differences vs. placebo; Jorissen 2002). No LiverTox monograph or clinically apparent DILI signal for pure PS. Rare mild GI upset or insomnia at high doses. Theoretical pharmacodynamic antagonism with anticholinergics, additive effect with cholinesterase inhibitors, and caution with anticoagulants/antiplatelets (platelets expose PS during clotting). Check soy allergen labeling; avoid bovine cortex sources. Recent safety signal (single case report, 2025): a 7-year-old boy with ADHD developed irritability, agitation and a suicide attempt after starting methylphenidate plus PS (100 mg/day) plus citicoline (250 mg/day), with recurrence on rechallenge against medical advice and resolution on stopping; a case report cannot establish causality, but it argues for caution in children, particularly alongside a stimulant (PMID 41562580).",
 "human_evidence_fr": "Les premiers ECR positifs utilisaient de la PS de cortex bovin, aujourd'hui abandonnée (Crook 1991, n=149, 300 mg/j). Les essais sur la PS végétale (soja) sont mitigés : Jorissen 2001 (n=120, 300–600 mg/j, 12 sem.) est négatif sur l'ensemble des critères cognitifs principaux ; Kato-Kataoka 2010 (n=78, 6 mois) observe des progrès similaires au placebo au global, avec un gain de rappel différé limité au sous-groupe au score initial bas. Une méta-analyse en réseau de 2026 (29 ECR, n=2 000) note une différence sur le MMSE pour la PS 100 mg vs placebo (DM −1,14, référence placebo), mais aucun effet sur l'ADAS-Cog. Une revue systématique de 2026 conclut à un risque de biais élevé et des résultats incohérents dans les troubles mentaux ; une méta-analyse pédiatrique TDAH (2021, 3 ECR, n=216) montre une baisse modeste de l'inattention (TE 0,36, faible certitude). Des signaux préliminaires existent sur le cortisol post-effort (600 mg/j, n=10) et la fonction vasculaire dans le DT2 (ECR 2026, ~280 mg/j × 4 sem.). Aucun essai sur l'incidence de démence ou la mortalité. Deux essais randomisés de 2026 chez des footballeurs professionnels (PMID 42280328, n=81, 10 j ; PMID 42654170, n=97, 14 j) associent PS (300 ou 600 mg/j), taurine et caféine avec de meilleurs résultats de sprint, de temps de réaction et de performance ; la PS n'a pas été testée seule (et, dans le premier, la dose de caféine différait), donc son effet propre est indéterminable ; ces résultats ne changent pas le niveau de preuve.",
 "human_evidence_en": "Early positive RCTs used discontinued bovine cortex PS (Crook 1991, n=149, 300 mg/day). Switching to soy-derived PS yielded mixed results: Jorissen 2001 (n=120, 300–600 mg/day, 12 wk) was null across all primary cognitive outcomes; Kato-Kataoka 2010 (n=78, 6 mo) showed placebo-level overall gains with delayed-recall benefit only in a low-baseline subgroup. A 2026 NMA (29 RCTs, n=2,000) found PS-100 mg superior to placebo on MMSE (MD −1.14, placebo-referenced) but zero benefit on ADAS-Cog. A 2026 systematic review in mental disorders flagged high risk of bias and inconsistent efficacy; a 2021 pediatric ADHD meta-analysis (3 RCTs, n=216) noted modest inattention reduction (ES 0.36, low GRADE). Small/short signals exist for exercise cortisol blunting (600 mg/day, n=10) and vascular function in T2D (2026 RCT, ~280 mg/day × 4 wk). No dementia-incidence or mortality trials exist. Two 2026 randomized trials in professional football players (PMID 42280328, n=81, 10 days; PMID 42654170, n=97, 14 days) paired PS (300 or 600 mg/day) with taurine and caffeine and reported better sprint, reaction-time and performance outcomes; PS was never tested alone (and caffeine dose differed between groups in the first), so its independent effect cannot be determined; these results do not change the evidence level.",
 "pk_liver_fr": "Partiellement hydrolysée dans la lumière intestinale par la phospholipase A2 (PLA2) en lysophosphatidylsérine (LPS) et acides gras libres, puis absorbée via des micelles mixtes. Les entérocytes et le foie assurent un remodelage important de premier passage : ré-acylation, décarboxylation en phosphatidyléthanolamine et incorporation dans les chylomicrons et lipoprotéines. La fraction intacte circulante est rapidement redistribuée vers les lipoprotéines, le feuillet interne des érythrocytes et le système phagocytaire mononucléé. La PS végétale apporte surtout des acides linoléique et palmitique, contrairement aux chaînes stéarique/DHA de la PS cérébrale ou marine, limitant l'équivalence directe avec les anciens essais bovins.",
 "pk_liver_en": "Partially hydrolyzed in the intestinal lumen by phospholipase A2 (PLA2) to lysophosphatidylserine (LPS) and free fatty acids, then absorbed via mixed micelles. Enterocytes and the liver perform extensive first-pass remodeling: re-acylation, decarboxylation to phosphatidylethanolamine, and packaging into chylomicrons/lipoproteins. Circulating intact PS is rapidly cleared into lipoproteins, erythrocyte inner leaflets, and the mononuclear phagocyte system. Plant PS delivers mainly linoleic/palmitic fatty acids rather than the stearic/DHA chains of mammalian brain or marine PS, likely reducing direct equivalence to early bovine trials.",
 "pmids": [
  "42494057",
  "42538853",
  "33539192",
  "21103034",
  "11842880",
  "12385596",
  "2027477",
  "42312814",
  "41562580",
  "42280328",
  "42654170"
 ],
 "refs": [
  {
   "label": "Li et al. 2026 (Nutr Neurosci) — NMA AD/MCI Supplements (PMID 42494057)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42494057/"
  },
  {
   "label": "Kucuksahin & Kaya 2026 (Hum Psychopharmacol) — Citicoline/PS SR (PMID 42538853)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42538853/"
  },
  {
   "label": "Bruton et al. 2021 (J Altern Complement Med) — Pediatric ADHD MA (PMID 33539192)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/33539192/"
  },
  {
   "label": "Kato-Kataoka et al. 2010 (J Clin Biochem Nutr) — Soy-PS RCT (PMID 21103034)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21103034/"
  },
  {
   "label": "Jorissen et al. 2001 (Nutr Neurosci) — Soy-PS AAMI RCT (PMID 11842880)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/11842880/"
  },
  {
   "label": "Jorissen et al. 2002 (Nutr Neurosci) — Soy-PS Safety RCT (PMID 12385596)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12385596/"
  },
  {
   "label": "McMillan et al. 2026 (J Appl Physiol) — PS and vascular function in T2D (PMID 42312814)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42312814/"
  },
  {
   "label": "Crook et al. 1991 (Neurology) — BC-PS in age-associated memory impairment (PMID 2027477)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/2027477/"
  },
  {
   "label": "Subasi Turgut 2025 (Psychiatry Clin Psychopharmacol) — Pediatric ADHD case report, PS + citicoline (PMID 41562580)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41562580/"
  },
  {
   "label": "Mizera et al. 2026 (Nutrients) — Taurine/caffeine/PS in football players (PMID 42280328)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42280328/"
  },
  {
   "label": "Mizera et al. 2026 (Nutrients) — Two PS doses with taurine and caffeine, football (PMID 42654170)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42654170/"
  }
 ],
 "rx": false
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.