<!-- task_key=generics_red_team:dapagliflozin | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (tier 1 défendable pour IC et MRC après correction)

### Erreurs critiques
1. **Mortalité toutes causes dans le DT2.** Le verdict (FR et EN) range le DT2 parmi les populations avec « réduction répliquée de la mortalité toutes causes » et ne cite que DAPA-HF et DAPA-CKD. Or DECLARE-TIMI 58 (DT2, n=17 160) donne une mortalité toutes causes non réduite : HR 0,93 (IC95 0,82–1,04) (PMID 30415602). La section des preuves omet ce résultat.
2. **Grossesse et allaitement absents** des deux versions. La notice américaine FARXIGA (DailyMed) ne recommande pas le produit aux 2e et 3e trimestres (données animales rénales) ni pendant l'allaitement.

### Erreurs majeures
- **Chirurgie / jeûne** : la version française ne dit rien de l'interruption ; la version anglaise dit seulement « selon le protocole ». La notice demande de suspendre au moins 3 jours, si possible, avant une chirurgie ou un jeûne prolongé (décision du médecin).
- **Contresens FR** : « cétonémie basse » alors que la version anglaise dit « mild ketosis » (cétose légère). Pour un médicament à risque d'acidocétose, à corriger.
- **MRC trop large** : la notice ne recommande pas le traitement de la MRC en cas de polykystose rénale, ni de maladie rénale sous immunosuppresseurs ou traitée ainsi récemment. Ces exclusions manquent.
- **Méta-analyses de classe non signalées** : « IC, n=21 947, HR 0,92 » (PMID 36041474, cinq essais d'inhibiteurs SGLT2) et « n=90 409, RR 0,63 » (PMID 36351458, 13 essais de la classe) se lisent comme des résultats propres à la dapagliflozine.
- **Référence DailyMed cassée** : l'URL en `search.gx` redirige vers la page d'accueil de DailyMed, pas vers la notice.

### Erreurs mineures
- Le « cancer actif de la vessie », listé parmi les contre-indications et précautions, ne figure pas dans la notice américaine actuelle, dont la seule contre-indication est l'hypersensibilité grave. La formulation européenne n'a pas été vérifiée.
- Acide méfénamique : la notice indique ASC +51 % (IC 44–58 %) ; la borne « +55 % » n'y a pas été retrouvée.
- Démence (PMID 42614235) : le n=845 433 couvre toute la méta-analyse en réseau (plusieurs inhibiteurs SGLT2, cohortes), pas la seule dapagliflozine ; il n'apparaît qu'en français.
- PMID 36041474 présent dans la liste mais sans entrée dans les références ; il fait l'objet d'un erratum (Lancet 2023), non lu ici.

### Conforme
- Les 8 PMID existent, correspondent aux sujets annoncés et aucune rétractation n'est signalée dans PubMed.
- Chiffres vérifiés sur les résumés : DAPA-HF (31535829), DAPA-CKD (32970396), DELIVER (36027570), DECLARE pour MACE, IC/décès CV et rein, les deux méta-analyses, DAPA-FORTRESS (42969229).
- Notice : biodisponibilité 78 %, liaison 91 %, demi-vie 12,9 h, insuffisance hépatique, lithium, rifampicine, seuils de DFGe 25 et 45, dose de 5 mg en contrôle glycémique.
- Génériques : openFDA montre de nombreuses ANDA approuvées le 6 avril 2026.
- Cadrage « discussion médicale, pas d'automédication » correct ; extrapolation à la longévité clairement refusée.

### Non vérifié
Textes intégraux, notice européenne (EMA), mortalité toutes causes de DELIVER (absente du résumé), statut hiérarchique du critère de mortalité dans DAPA-HF.

### Corrections demandées
Limiter la mortalité toutes causes à DAPA-HF et DAPA-CKD et écrire qu'elle n'est pas réduite dans DECLARE ; ajouter grossesse, allaitement, arrêt avant chirurgie et exclusions rénales ; corriger « cétonémie basse » ; préciser « classe SGLT2 » ; réparer le lien.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.