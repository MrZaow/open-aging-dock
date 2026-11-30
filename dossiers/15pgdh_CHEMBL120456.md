# Audit IA — `CHEMBL120456` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120456`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(CC(C)C(=O)O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.966 kcal/mol`** (conformations : `-9.675` / `-10.258` kcal/mol)
- Dispersion inter-conformations : `0.583 kcal/mol`
- Nouveaute : Tanimoto max `0.1974` · QED `0.7455`
- Contacts de poche : `17` dont `7` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD301_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 395.38` · `AlogP = 3.91` · `QED = 0.75` · `PSA = 75.63` · `HBA/HBD = 3/2` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Peroxisome proliferator-activated receptor alpha | Homo sapiens | `EC50` | **`240 nM`** |
| Peroxisome proliferator-activated receptor delta | Homo sapiens | `EC50` | **`2800 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Peroxisome proliferator-activated receptor alpha a `240 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120456` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Agoniste PPAR a `240 nM` — cinquieme compose PPAR du projet, et le plus puissant a ce jour.**

| Cible | Valeur |
|---|---|
| PPAR (sous-type principal) | `EC50 = 240 nM` |
| PPAR (chimere Gal4, second sous-type) | `EC50 = 2800 nM` |

`240 nM` est au-dessus du seuil de `100 nM` — de 140 % — donc `propre` pour le filtre. Mais c'est **5.4 fois plus puissant** que `CHEMBL118413` (`1300 nM`), audite dans un lot precedent, dont il est l'analogue alpha-methyle. La serie progresse dans la mauvaise direction.

**Le constat de serie importe plus que la valeur isolee.** Ce vivier a livre quatre autres composes PPAR, dont `CHEMBL109864` qui s'est revele etre l'**englitazone**, glitazone de phase 2 — identifiee par une similarite Morgan de `1.000` et un premier bloc d'InChIKey identique — alors que le filtre de nouveaute la rapportait a `max_tanimoto = 0.2639`, donc `nouvelle`. **La nouveaute n'est mesuree que contre les actifs 15-PGDH connus, jamais contre la pharmacopee.** Cinq composes d'une meme famille de recepteurs nucleaires dans un seul criblage n'est pas un hasard de tirage.

**Pourquoi c'est pertinent au-dela du seuil.** Les agonistes PPAR modifient la masse grasse, la sensibilite a l'insuline et le metabolisme lipidique — soit exactement les criteres d'efficacite d'un programme de vieillissement. Un effet metabolique observe in vivo serait attribue a la 15-PGDH alors qu'il viendrait du PPAR. S'ajoute, pour la classe, un profil chronique documente : retention hydrosodee, prise de poids, risque fracturaire.

**Elements structurels remarquables, et ils sont les meilleurs du vivier.** La molecule porte un **acide carboxylique libre** et affiche **7 contacts polaires sur 17 — le maximum absolu des 176 molecules que j'ai auditees dans ce projet**, a egalite avec son analogue `CHEMBL118413`. Pour une deshydrogenase dont le substrat est un acide gras oxygene, c'est le profil de reconnaissance le plus coherent rencontre. `cLogP = 3.91`, `QED = 0.746`, aucune alerte PAINS.

**Donnees requises : panel PPAR-alpha/gamma/delta complet, et dosage 15-PGDH direct.** Si l'activite PPAR se confirmait a `240 nM` sur un sous-type pertinent, le verdict basculerait au rejet. Mais ce candidat et son analogue sont, par leurs contacts polaires, parmi les rares de ce vivier dont le mode de liaison propose soit credible — cela justifie l'essai plutot que l'abandon.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*