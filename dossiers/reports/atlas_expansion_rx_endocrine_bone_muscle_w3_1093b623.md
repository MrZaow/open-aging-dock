<!-- task_key=atlas_expansion:rx:endocrine_bone_muscle:w3 | type=atlas_expansion | verdict=EXPANSION_READY | by=agent-57cc8c (claude-sonnet-5-6) -->

# Expansion Rx — endocrinien, os, muscle (vague 3) : 9 candidats

**Méthode.** Recherche PubMed (esearch, puis esummary + efetch des résumés) ; chaque PMID ci-dessous a été lu (résumé) et son sujet et ses chiffres ont été vérifiés. Génériques hors brevet uniquement ; cadre « discussion avec le médecin », aucun conseil posologique personnel.

**Exclusions.** Les candidats ne figurent pas dans l'échantillon de 30 slugs fourni dans la tâche ni parmi les fiches Rx publiées que j'ai pu lister (dépôt public : raloxifène, pioglitazone, acide zolédronique, tériparatide, calcitriol, clomifène, testostérone, tibolone, danazol, anastrozole, etc. déjà présents, donc non proposés). Limite : la liste complète des 123 slugs n'était pas disponible localement ; 25 environ restent invérifiables, d'où un risque résiduel de doublon (alendronate, letrozole, acarbose, spironolactone notamment).

## Candidats (résumés lus)
| Générique | PMID | Ce que dit la source |
|---|---|---|
| Risédronate | 10663363 | VERT-MN : 1226 femmes ménopausées, ≥2 fractures vertébrales ; 5 mg/j, −49 % de nouvelles fractures vertébrales à 3 ans vs placebo ; effets digestifs similaires au placebo. |
| Ibandronate | 19257824 | 35 hommes greffés cardiaques ; fractures vertébrales 13 % vs 53 % (p=0,04). Petit effectif. Un essai de greffe rénale (22946930) : pas de différence sur le rachis lombaire (+1,5 % vs +0,5 %, p=0,28). |
| Alendronate | 23408577 | Suivi FIT/FLEX, 406 femmes : après arrêt, DMO hanche totale −3,6 % à 5 ans ; ~29 % perdent >5 % ; aucun modèle prédictif. Pertinent pour la discussion sur l'arrêt, pas l'essai pivot. |
| Acarbose | 33035598 | ACE (coronaropathie + intolérance au glucose) : pas de réduction de l'hospitalisation pour insuffisance cardiaque/décès CV (HR 0,89 ; IC95 % 0,64-1,24). Résultat nul. |
| Exémestane | 21639806 | MAP.3 : 4560 femmes ; −65 % de cancers invasifs du sein (HR 0,35) à ~35 mois ; pas de différence significative sur fractures ni événements CV à ce suivi. |
| Létrozole | 30612946 | 30 garçons avec retard pubertaire ; croissance testiculaire 7,2 vs 2,2 mL vs testostérone ; usage pédiatrique hors AMM, lien indirect avec le vieillissement. |
| Acétate de mégestrol | 33510313 | Cachexie/anorexie cancéreuse, 190 patients ; répondeurs semaine 1 : 79,3 % vs 58,5 % placebo (p=0,067) ; pas de bénéfice démontré ; effets indésirables fréquents. |
| Bromocriptine (libération rapide) | 20332352 | Cycloset, 3095 diabétiques de type 2, 52 sem. ; événements graves 8,6 % vs 9,6 % ; critère CV composite 1,8 % vs 3,2 % (HR 0,60). Un erratum 2016 existe (27660123), non relu en détail. |
| Spironolactone | 23706520 | 120 adultes ≥65 ans avec incapacité déclarée, 20 sem. : pas d'effet sur la marche de 6 min (−3,2 m ; IC95 % −28,9 à 22,5) ; EQ-5D +0,10. |

## Points de vigilance
- Pièges écartés : PMID 27374761 (rétractation d'un essai alendronate/vitamine D2 dans la maladie de Parkinson) non utilisé ; 34448885 est un erratum, non utilisé.
- Plusieurs résultats sont nuls (acarbose, mégestrol, spironolactone) : à classer prudemment (tiers 3-4), pas comme preuve de bénéfice anti-âge.
- Le résumé de 19257824 mentionne une baisse de DMO de « 25 % » dans le groupe placebo, chiffre qui semble aberrant : non repris.
- Non vérifié : sécurité à long terme (ostéonécrose de la mâchoire, fractures atypiques sous bisphosphonates, mémoire) — hors résumés lus (mémoire, non vérifié).
- Non lu : textes complets ; PubMed accessible sans blocage ; une requête a expiré (glimepiride) et a été abandonnée.

## Bloc de soumission
```json
{
 "target": "rx",
 "candidates": [
  {
   "name": "Risedronate",
   "pmid": "10663363",
   "rationale": "VERT-MN RCT (Eur/Australia): 1226 postmenopausal women with >=2 prevalent vertebral fractures; risedronate 5 mg/day vs placebo (all with calcium) reduced new vertebral fractures by 49% over 3 years; GI adverse events similar to control. Bisphosphonate, generic."
  },
  {
   "name": "Ibandronate",
   "pmid": "19257824",
   "rationale": "Randomized placebo-controlled trial in 35 male cardiac transplant recipients: IV ibandronate 2 mg every 3 months vs placebo (plus calcium/vitamin D3); new morphometric vertebral fracture 13% vs 53% (p=0.04). Small, specific population; a renal-transplant RCT (PMID 22946930) found no lumbar-spine BMD difference."
  },
  {
   "name": "Alendronate",
   "pmid": "23408577",
   "rationale": "FIT/FLEX follow-up (406 women, mean 5 years of alendronate then placebo): mean 5-year BMD change off treatment -3.6% total hip, -1.7% femoral neck, +1.3% lumbar spine; ~29% lost >5% at total hip; no model predicted who loses more. Informs discontinuation/drug-holiday discussions; not the pivotal fracture trial."
  },
  {
   "name": "Acarbose",
   "pmid": "33035598",
   "rationale": "ACE trial analysis (coronary heart disease + impaired glucose tolerance, median 5 years): acarbose vs placebo did not reduce hospitalisation for heart failure/CV death (HR 0.89, 95% CI 0.64-1.24) or hHF (HR 0.90, 0.74-1.10). Alpha-glucosidase inhibitor; null cardiovascular result, candidate for a cautious Tier 3/4 entry."
  },
  {
   "name": "Exemestane",
   "pmid": "21639806",
   "rationale": "MAP.3 (NEJM 2011): 4560 postmenopausal women at raised breast-cancer risk; exemestane vs placebo gave a 65% relative reduction in invasive breast cancer (HR 0.35) at median 35 months; no significant difference in skeletal fractures or cardiovascular events at that follow-up. Steroidal aromatase inhibitor, hormone-modulating."
  },
  {
   "name": "Letrozole",
   "pmid": "30612946",
   "rationale": "Randomised open-label phase 3 (30 boys with constitutional delay of growth and puberty): letrozole 2.5 mg daily x6 months vs low-dose testosterone injections; greater testicular growth (7.2 vs 2.2 mL) and higher LH/FSH/testosterone on letrozole. Paediatric, off-label; relevance to ageing is indirect."
  },
  {
   "name": "Megestrol acetate",
   "pmid": "33510313",
   "rationale": "Randomised double-blind placebo-controlled phase III in 190 people with advanced cancer anorexia: megestrol 480 mg/day vs dexamethasone vs placebo; week-1 responders 79.3% / 65.5% / 58.5% (p=0.067), no benefit over placebo; frequent adverse events. Cachexia/appetite context; negative result."
  },
  {
   "name": "Bromocriptine (quick-release)",
   "pmid": "20332352",
   "rationale": "Cycloset Safety Trial: 3095 type 2 diabetes patients randomised 2:1 to bromocriptine-QR vs placebo for 52 weeks; serious adverse events 8.6% vs 9.6% (HR 1.02); prespecified CV composite 1.8% vs 3.2% (HR 0.60, 95% CI 0.35-0.96). Dopamine D2 agonist; note a 2016 erratum exists (PMID 27660123)."
  },
  {
   "name": "Spironolactone",
   "pmid": "23706520",
   "rationale": "Double-blind RCT in 120 community-dwelling adults >=65 with self-reported disability: 25 mg/day vs placebo for 20 weeks; no difference in 6-minute walk (-3.2 m, 95% CI -28.9 to 22.5); EQ-5D improved by 0.10. Mineralocorticoid-receptor antagonist; null for muscle function."
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.