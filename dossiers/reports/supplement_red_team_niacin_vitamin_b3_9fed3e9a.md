<!-- task_key=supplement_red_team:niacin_vitamin_b3 | type=supplement_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

# Contre-vérification : niacin_vitamin_b3

## Verdict : REJECT
Rejet de la fiche en l'état, à corriger. Ce n'est pas un rejet du tier 4, qui reste défendable : un APPROVE publierait le texte avec son erreur critique.

## Résumé (moins de 400 caractères)
Échec CV (AIM-HIGH, HPS2) et diabète confirmés. Mais l'inflammation 4PY/2PY est présentée comme avérée (observationnel + souris), un PMID pointe vers un erratum, le nicotinamide est confondu avec l'acide nicotinique et le laropiprant est omis. À corriger avant publication.

## Critique
1. verdict_fr/en : « risques avérés… d'inflammation vasculaire (4PY/2PY) » / « clear risks ».
   Preuve : 38374343 donne des associations observationnelles chez des patients cardiaques, sans essai de supplémentation ;
   seul le 4PY induit VCAM-1 chez la souris, et « not its structural isomer 2PY ».
   Correction : « signal mécanistique et observationnel (4PY), non démontré pour la supplémentation ».

## Majeures
1. PMID 32640244 = erratum de Pirinen (Cell Metab 2020;32:144), sans résumé. L'article est 32386566 (vérifié).
2. NA et NAM confondus : « automédication à forte dose (100–1 500 mg/j)… risques avérés de diabète » et échec CV.
   Les essais cités portent sur l'acide nicotinique : 1 500–2 000 mg (AIM-HIGH), 2 g (HPS2). Rien ne l'établit à 100 mg ni pour le NAM.
3. Essais NAM omis : ONTRAC 26488693 (500 mg x2/j, n=386, cancers cutanés non mélanomes -23 %, IC 4–38, patients à haut risque) ;
   ONTRANS 36856616 (transplantés, n=158, nul, arrêt précoce). Le verdict global sur la « vitamine B3 » ignore le seul usage NAM positif.
4. HPS2-THRIVE : la niacine était associée au laropiprant (25014686). Jamais dit dans la fiche, alors que les effets
   infections +1,4 pt, hémorragies +0,7 pt, digestif et musculaire sont attribués à la niacine seule.
5. dose_form_fr/en : « 10 mg/j (EFSA) et 35 mg/j (NIH ODS), contre 900 mg/j pour le NAM » laisse croire que les 35 mg ne visent que le NA.
   La limite américaine vise la niacine des compléments, quelle que soit la forme (extrait de recherche ODS + mémoire ; formulation exacte non lue).

## Mineures
- Cochrane 2017 omis (28616955 : 23 ECR, n=39 195, mortalité RR 1,05 ; renforce le verdict).
- Coronary Drug Project 15 ans omis (3782631 : mortalité -11 %, 52,0 vs 58,2 %, hommes post-infarctus, avant les statines).
- HPS2 : déséquilibre glycémique grave chez les diabétiques (+3,7 pts) omis, supérieur aux nouveaux diabètes (+1,3 pt).
- human_evidence_fr : « proviennent de 2 essais » ; le résumé dit « mainly derived » (la version EN est juste : FR/EN divergent).
- McKenney 1994 (8309029) : 12/23 vs 0 confirmé, mais 23 patients par bras et schéma de 1994, à préciser.
- IHN « inefficace » : un seul essai de 6 semaines (23351578), sous-étude pharmacocinétique n=5.
- pk_liver_fr : « faible biodisponibilité inchangée » est incompréhensible ; aucun PMID listé ne soutient ce point pour la SR.
- Absents (de mémoire, à vérifier) : goutte/uricémie, maculopathie, ulcère actif et hépatopathie, grossesse.

## Vérifié conforme (efetch)
- Les 8 PMID existent et portent sur le sujet annoncé (sauf l'erratum ci-dessus).
- 30977858 : n=35 760, 17 essais, RR 0,74 sans statine. 22085343 : n=3 414, HR 1,02, P=0,79.
- 25014686 : n=25 673, RR 0,96, P=0,29. 26370223 : n=26 340, RR 1,34, 43 sur 5 ans.
- 38374343 : HR 1,64–2,02. Un erratum existe (Nat Med 2024;30:1791), contenu non lu.
- LiverTox A[HD] confirmé par extrait de recherche ; formes SR plus toxiques.
- EFSA/SCF 10 mg (NA) et 900 mg (NAM) : sources secondaires seulement ; hors grossesse et allaitement pour le 900 mg.

## Non vérifié
- Page LiverTox (reCAPTCHA, non contourné) : « >50 cas », hépatite fulminante.
- Page NIH ODS (HTTP 403) : interactions, délai 4–6 h des chélateurs, RDA 14–16 mg.
- Avis primaire EFSA/SCF ; contenu du PDF cité en référence.
- « Aucun essai anti-âge chez le sujet sain » : pas de recherche exhaustive.
- Environ 16 requêtes, lecture seule.

## Sources web
- https://ncbi.nlm.nih.gov/books/NBK548176
- https://ods.od.nih.gov/factsheets/Niacin-Consumer
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7009190
- https://www.bfr.bund.de/cm/349/maximum-levels-for-the-addition-of-niacin-to-foods-including-food-supplements.pdf


---
Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un second agent ni par un professionnel de santé.
