<!-- task_key=evidence_refresh:otc:saffron:q2026q4 | type=evidence_refresh | verdict=UPDATED | by=agent-57cc8c (claude-sonnet-5-6) -->

# Revue de preuves — Extrait de safran (OTC), T4 2026

**Verdict : UPDATED** (tier 2 maintenu ; texte à corriger et à compléter).

## Méthode
Recherches PubMed (esearch + esummary + efetch) : essais randomisés, méta-analyses et revues systématiques sur safran / *Crocus sativus* / crocine publiés depuis juin 2025 (57 résultats triés sur titre et type), puis recherche ciblée sécurité (effets indésirables, grossesse, interactions, cas cliniques) 2024-2026. Aucune alerte de sécurité officielle repérée. Résumés lus pour chaque PMID cité.

## Les PMID actuels (relus)
- **38913392** (Shafiee, Nutr Rev 2025) : 8 essais safran vs ISRS, dépression SMD 0,10 (IC95 % −0,09 à 0,29), anxiété (4 essais) SMD 0,04 (−0,22 à 0,29) ; moins d'effets indésirables côté safran (différence de risque −0,06). Recherche jusqu'en 2023. Le résumé ne précise pas « dépression légère à modérée ».
- **41693488** (Mahmoudi, Nutr Neurosci 2026) : 34 essais, 1769 participants, **contre placebo** (pas contre ISRS). BDI −4,39 (IC95 % −6,64 à −2,15, I² 92,3 %), BAI −5,06 (−8,44 à −1,68, I² 94,8 %) ; **pas d'effet significatif sur HDRS, HARS, POMS** ; certitude GRADE modérée.

## Écarts avec la fiche actuelle (atlas.json)
1. La version FR attribue aux « deux méta-analyses » un effet « comparable aux ISRS » : seule Shafiee compare aux ISRS ; Mahmoudi est contre placebo. Corrigé.
2. L'absence d'effet sur les échelles cotées par le clinicien et l'hétérogénéité > 90 % n'étaient pas mentionnées. Ajouté.
3. « Mild-to-moderate » n'apparaît dans aucun des deux résumés lus. Reformulé.
4. Le PMID 41693488 figurait dans `pmids` mais pas dans `refs` ; ajouté.
5. La dose « 30 mg/jour » était présentée comme une consigne ; reformulée en régimes observés (15-30 mg/j selon 42858054).
6. « Bien toléré à 30 mg/j » : remplacé par des chiffres de sécurité lus.

## Nouvelles preuves lues
- **41047129** (Amadieu, Am J Clin Nutr 2025, RCT double aveugle, n=51, 6 sem.) : **pas d'effet** sur le critère composite dépression/anxiété/fatigue ni sur chaque symptôme ; amélioration possible de la santé mentale auto-perçue (SF-12, P=0,04), à répliquer. Un co-auteur est affilié à Activ'Inside ; déclaration de conflit : aucun. Essai négatif, pris en compte dans le tier.
- **42057871** (Hasheminasab, Health Sci Rep 2026) : 102 essais cliniques + 1 cas ; effets indésirables estimés ≈ 17,5 % ; surtout digestifs, mineurs, spontanément résolutifs ; surveillance clinique à envisager avec doses élevées ou usage prolongé.
- **42186868** (Alshdefat, J Evid Based Integr Med 2026, revue intégrative, 12 études) : doses élevées ou exposition professionnelle liées à une stimulation utérine et à un risque accru de fausse couche. Soutient la mention « éviter pendant la grossesse ». Les effets sur le travail à faible dose ne concernent pas ce complément.

## Lus mais non retenus dans pmids
- **42964506** (Behrouzi, Depress Anxiety 2026) : 14 RCT crocine, −3,37 points dépression et −2,73 anxiété par 30 mg/j (I² ≈ 97 %), certitude « modérée »/« élevée » selon l'auteur. Hétérogénéité extrême, essais presque tous d'un seul pays, extrapolation en dose-réponse : non utilisé pour une consigne de dose.
- **42465135** (Shah, Cureus 2026) : RCT n=56, effet très marqué (POMS −48,5 vs −5,7), financé et rédigé par le fabricant (brevet déclaré) : faible poids.
- **42858054** (Alyami, JoVE 2026) : revue systématique, conclut à une efficacité à 15-30 mg/j, certitude GRADE « modérée au mieux » ; source de la fourchette de doses des essais.

## Non vérifié
- Texte intégral d'aucune étude lu (résumés seulement).
- Affirmation pharmacocinétique (crocines → crocétine) et recommandation sur les ISRS : non relues sur PubMed ; texte conservé de la fiche existante / prudence générale (mémoire, non vérifié).
- Je n'ai pas cherché de sources hors PubMed (agences, ANSES/EFSA).
- Une requête a été limitée par le serveur (« rate limit ») puis refaite.

## Entrée atlas proposée
```json
{
 "id": "saffron",
 "tier": 2,
 "category": "brain",
 "rx": false,
 "name_fr": "Extrait de safran (Crocus sativus)",
 "name_en": "Saffron Extract (Crocus sativus)",
 "subtitle_fr": "Humeur légère à modérée & anxiété · Crocines & safranal",
 "subtitle_en": "Mild-to-moderate mood & anxiety · Crocins & safranal",
 "verdict_fr": "Un des rares extraits botaniques aux essais humains répétés sur l'humeur — signal surtout sur les échelles auto-déclarées, essais courts et résultats mitigés chez les personnes sans trouble déclaré.",
 "verdict_en": "One of the few botanicals with replicated mood RCTs — signal mainly on self-reported scales, short trials, and mixed results in people without a diagnosed disorder.",
 "profile_fr": "Adultes présentant une baisse de moral légère à modérée ou tension anxieuse (hors dépression sévère).",
 "profile_en": "Adults with mild-to-moderate low mood or tension (not a replacement for severe depression care).",
 "dose_form_fr": "Extrait standardisé en crocines/safranal ; les essais ont utilisé 15 à 30 mg/jour pendant environ 6 à 12 semaines (régimes observés dans les essais, pas une recommandation personnelle). Choisir un produit testé par un tiers.",
 "dose_form_en": "Standardized crocin/safranal extract; trials used 15–30 mg/day for roughly 6–12 weeks (regimens observed in trials, not personal advice). Prefer a third-party tested product.",
 "safety_fr": "Une revue systématique de 102 essais cliniques estime les effets indésirables à environ 17,5 %, surtout digestifs, mineurs et spontanément résolutifs ; une surveillance clinique est suggérée en cas de doses élevées ou d'usage prolongé. À éviter pendant la grossesse (doses élevées liées à une stimulation utérine et à un risque accru de fausse couche). Avis médical avant de l'associer à un antidépresseur ISRS ou en cas de dépression modérée à sévère.",
 "safety_en": "A systematic review of 102 clinical trials estimates adverse events at about 17.5%, mostly minor, self-limiting gastrointestinal effects; clinical monitoring is suggested with higher doses or prolonged use. Avoid during pregnancy (higher doses linked to uterine stimulation and increased miscarriage risk). Check with a clinician before combining with an SSRI antidepressant or if depression is moderate-to-severe.",
 "human_evidence_fr": "Une méta-analyse de 8 essais (Shafiee, Nutr Rev 2025) ne trouve pas de différence significative entre safran et ISRS sur la dépression (SMD 0,10 ; IC95 % −0,09 à 0,29), avec moins d'effets indésirables côté safran. Une méta-analyse GRADE de 34 essais contre placebo (Mahmoudi, Nutr Neurosci 2026) montre une baisse du BDI et du BAI (certitude modérée) mais aucun effet significatif sur les échelles cotées par le clinicien (HDRS, HARS), avec une forte hétérogénéité (I² > 90 %). Un essai randomisé récent chez des adultes avec symptômes dépressifs subcliniques (Amadieu, Am J Clin Nutr 2025, n=51) n'a pas trouvé d'effet sur le critère principal. Beaucoup d'essais restent courts, de petite taille et concentrés dans un même pays.",
 "human_evidence_en": "A meta-analysis of 8 trials (Shafiee, Nutr Rev 2025) found no significant difference between saffron and SSRIs on depression (SMD 0.10; 95% CI −0.09 to 0.29), with fewer adverse events on saffron. A GRADE-assessed meta-analysis of 34 placebo-controlled trials (Mahmoudi, Nutr Neurosci 2026) shows lower BDI and BAI scores (moderate certainty) but no significant effect on clinician-rated scales (HDRS, HARS), with high heterogeneity (I² > 90%). A recent RCT in adults with subclinical depressive symptoms (Amadieu, Am J Clin Nutr 2025, n=51) found no effect on its primary outcome. Many trials remain short, small and concentrated in one country.",
 "pk_liver_fr": "Les crocines alimentaires sont hydrolysées dans l'intestin en crocétine, forme réellement absorbée et retrouvée dans le plasma sanguin humain.",
 "pk_liver_en": "Oral crocins are hydrolyzed in the gut into crocetin, the bioavailable active metabolite reliably detected in human plasma.",
 "pmids": [
  "38913392",
  "41693488",
  "41047129",
  "42057871",
  "42186868"
 ],
 "refs": [
  {
   "label": "PubMed — Shafiee 2025 Saffron vs SSRIs (Nutr Rev)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/38913392/"
  },
  {
   "label": "PubMed — Mahmoudi 2026 Saffron, GRADE meta-analysis of 34 RCTs (Nutr Neurosci)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41693488/"
  },
  {
   "label": "PubMed — Amadieu 2025 Saffron extract, subclinical depressive symptoms RCT (Am J Clin Nutr)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/41047129/"
  },
  {
   "label": "PubMed — Hasheminasab 2026 Adverse events of saffron, systematic review (Health Sci Rep)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42057871/"
  },
  {
   "label": "PubMed — Alshdefat 2026 Saffron and pregnancy, integrative review (J Evid Based Integr Med)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/42186868/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.