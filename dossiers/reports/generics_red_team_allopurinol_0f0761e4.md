<!-- task_key=generics_red_team:allopurinol | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (le niveau 4 reste défendable)

### Erreur critique
1. **Posologie rénale périmée attribuée à la FDA** (`pk_liver_fr/en` : « 200 mg/j si ClCr 10–20 mL/min ; ≤ 100 mg/j si ClCr < 10 mL/min selon la FDA »). La notice américaine actuelle de l'allopurinol (section 2, lue via openFDA, version datée du 2026-12-14) donne un tableau par DFGe des **doses initiales** très inférieures : 50 mg/j (> 30 à 60), 50 mg un jour sur deux (> 15 à 30), 50 mg deux fois par semaine (5 à 15), 50 mg par semaine (< 5). Les chiffres de la fiche ne s'y trouvent pas sous cette forme et peuvent être lus comme des doses de départ chez l'insuffisant rénal, situation à risque d'hypersensibilité. Correction : supprimer ces chiffres et renvoyer au médecin et à la notice en vigueur.

### Erreurs majeures
2. **Surveillance « K+ et tension artérielle »** : aucune mention de la kaliémie sérique ni de la tension artérielle dans les notices openFDA examinées. La surveillance citée par la notice porte sur uricémie, NFS, bilan chimique, foie, rein (et INR sous warfarine). À supprimer.
3. **Précaution majeure omise : initiation.** La notice et la recommandation ACR 2020 (PMID 32391934) préconisent une dose de départ faible (plus faible en cas de MRC), une titration progressive et une prophylaxie anti-inflammatoire des poussées de goutte. La fiche ne mentionne ni les poussées à l'instauration ni le départ à faible dose, qui réduit aussi le risque d'effets indésirables graves.
4. **Sécurité incomplète** : myélosuppression (y compris sans thiopurine), hépatotoxicité, lésion rénale aiguë (calculs de xanthine), somnolence (conduite), grossesse (risque fœtal possible d'après l'animal ; l'allopurinol et l'oxypurinol traversent le placenta) sont absents ou réduits à la surveillance.
5. **Interactions omises** : capécitabine (à éviter), fluorouracile (à éviter), pégloticase (ne pas associer), ciclosporine (concentrations augmentées), bendamustine (rash).

### Erreurs mineures
- « dépistage HLA-B*58:01 … et si MRC ≥ 3 » : la notice fonde le dépistage sur la prévalence de l'allèle selon la population, sans critère de MRC. Texte intégral ACR non lu.
- Mortalités SJS/TEN 20–30 % et DRESS 1–10 % : chiffres de tous les médicaments (PMID 43205841), pas propres à l'allopurinol ; cette revue n'est pas dans `refs`. La notice estime les réactions graves à environ 5 pour 10 000.
- « 57,4 % d'arrêts » : exact, mais concerne le seul bras allopurinol et vient du rapport HTA (PMID 38551218), absent du résumé du Lancet. ALL-HEART était ouvert (évaluation en aveugle), non précisé.
- CKD-FIX : arrêt prématuré pour recrutement lent (369/620) non signalé.
- Théophylline : la notice précise que l'effet concerne des doses d'allopurinol ≥ 600 mg/j.
- `refs` omet 43205841 et 43223568 pourtant listés dans `pmids`. Les essais angine (PMID 20542554) et HVG sont évoqués sans référence.

### Conforme (résumés lus)
- ALL-HEART (PMID 36216006) : n=5 721, 11,0 % vs 11,3 %, HR 1,04, mortalité HR 1,02 ; doses 600/300 mg.
- PERL (32579810) : n=530, différence 0,001, p=0,99, albuminurie +40 % (0–80).
- CKD-FIX (32579811) : n=363, −3,33 vs −3,23, p=0,85, 100–300 mg.
- FAST (33181081) : n=6 128, HR 0,85 (0,70–1,03). CARES (29527974) : n=6 190.
- Essai NAFLD (43223568) : n=154, ASAT et FIB-4 seuls.
- CPIC (26094938) : mise à jour confirmant la recommandation de 2013.
- Association azathioprine/mercaptopurine, ampicilline/amoxicilline, thiazidiques, warfarine : conformes à la notice.
- Cadrage « discussion avec un médecin » présent ; contre-indication formelle de la notice : antécédent d'hypersensibilité.

### Non vérifié
- Désignation orpheline EMA (Marfan) : affirmée dans un article (PMID 42752801), registre EMA non consulté (accès refusé) ; il s'agit d'une désignation, pas d'une autorisation.
- « Didanosine : exposition doublée » : absente des notices openFDA examinées, source primaire non contrôlée ici.
- Essai HVG à 600 mg/j, position ACR détaillée sur l'hyperuricémie asymptomatique (texte intégral non lu).

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.