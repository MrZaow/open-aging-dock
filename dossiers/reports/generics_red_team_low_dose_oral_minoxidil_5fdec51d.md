<!-- task_key=generics_red_team:low_dose_oral_minoxidil | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

## Verdict : REJECT (le tier 4 reste défendable ; la fiche doit être corrigée avant publication)

### Erreurs majeures, dont une touchant la sécurité
1. **Encadré FDA mal rapporté (FR et EN).** La fiche attribue à l'encadré « épanchement péricardique, tamponnade, tachycardie réflexe ». Le libellé des comprimés de minoxidil (openFDA, version du 21/01/2026) cite dans l'encadré : épanchement péricardique pouvant aller jusqu'à la tamponnade **et aggravation possible de l'angor**. La tachycardie y figure comme un effet à prévenir par un bêtabloquant. L'aggravation de l'angor manque dans tout le champ sécurité (seule figure une prudence en cas de cardiopathie ischémique).
2. **Attribution inexacte du PMID 39686699.** La fiche dit que les « analyses FAERS (PMID 41901041, 39686699) » détectent une disproportionnalité pour l'épanchement péricardique. C'est le cas de 41901041. 39686699 compare, parmi les seuls rapports sur le minoxidil oral, les caractéristiques des cas d'épanchement à celles des autres événements (arrêt favorable, rôle primaire, sexe) : son résumé ne présente pas d'analyse de disproportionnalité contre d'autres médicaments.
3. **Fréquence de l'épanchement absente.** Le libellé rapporte un épanchement, parfois avec tamponnade, chez environ 3 % des patients traités non dialysés (doses antihypertensives, population hypertendue sévère, non transposable à la faible dose). La fiche dit seulement « signaux rares graves (FAERS/cas) ». Il faudrait donner les deux contextes.

### Erreurs mineures
- Absorption « ≥ 95 % » : le libellé dit au moins 90 %.
- Non retrouvés dans le libellé : sulfatation par SULT1A1, prolongation d'effet « par localisation tissulaire », risque lié à l'insuffisance hépatique (non vérifiés ailleurs).
- Infarctus récent (libellé : pas d'utilisation chez des patients ayant eu un infarctus dans le mois précédent) non mentionné.
- Surveillance : ALAT/ASAT et lipides/HbA1c ne sont pas soutenus par les sources lues. Le libellé cite analyse d'urine, fonction rénale, ECG, radiographie thoracique et échocardiographie, à répéter si anormaux au départ, ainsi que poids et équilibre hydro-électrolytique.
- La grossesse est classée en contre-indication : le libellé la réserve aux cas où le bénéfice justifie le risque ; le consensus Delphi (41782304) conseille de l'éviter. Le consensus porte sur des patients en contexte de greffe capillaire, ce que la fiche ne précise pas.
- « 1,3–10 % » (40142611) concerne la rétention hydrique, pas la tachycardie.
- 41782304 et 42701670 sont cités dans le texte mais absents de la liste pmids.
- La cohorte TriNetX (40902655) n'a pas de résumé : la fiche n'en donne aucun résultat, ce qui ne renseigne pas le lecteur.
- La référence FDA pointe vers une page d'accueil générique, pas vers le libellé.

### Conforme
- Les 10 PMID cités existent, correspondent à leur sujet, sans mention de rétractation dans les métadonnées PubMed.
- 38598226 : 90 inclus, 68 ayant terminé, valeurs de p, hypertrichose 49 %, non-supériorité de l'oral : exacts.
- 33639244 : 1 404 patients, hypertrichose 15,1 %, arrêt 1,7 % : exacts.
- 31138170 : 17 analysés, +0,03 contre +0,01 mm (p=0,4), +0,07 contre +0,01 mm à 18 mois (p=0,008) : exacts.
- 41782304 : doses initiales et maximales : exactes.
- Contre-indications phéochromocytome et hypersensibilité, interaction avec la guanéthidine, demi-vie, durée d'effet d'environ 75 h : conformes au libellé.
- Cadrage « discussion médicale », sans posologie personnelle : présent.
- Tier 4 pour la longévité : cohérent.

### Non vérifié
Texte intégral des articles ; résultats de la cohorte TriNetX ; hypothèse élastine chez le rongeur (aucune référence dans la fiche) ; exhaustivité de « aucun essai humain » (recherche limitée).

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.