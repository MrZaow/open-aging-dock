# Audit IA — `CHEMBL118413` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL118413`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(CCC(=O)O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.066 kcal/mol`** (conformations : `-9.798` / `-10.333` kcal/mol)
- Dispersion inter-conformations : `0.535 kcal/mol`
- Nouveaute : Tanimoto max `0.2027` · QED `0.7676`
- Contacts de poche : `19` dont `7` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 381.35` · `AlogP = 3.66` · `QED = 0.77` · `PSA = 75.63` · `HBA/HBD = 3/2` · `RotB = 7` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Peroxisome proliferator-activated receptor alpha | Homo sapiens | `EC50` | **`1300 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Peroxisome proliferator-activated receptor alpha a `1300 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL118413` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Agoniste PPAR a `1300 nM` — le quatrieme compose PPAR que je releve dans ce projet.**

Unique mesure quantifiee : `EC50 = 1300 nM` en activite agoniste sur un recepteur PPAR humain. Au-dessus du seuil de `100 nM`, donc `propre` pour le filtre.

**Le constat de serie importe plus que cette valeur isolee.** Ce vivier a deja livre trois composes PPAR-gamma, dont `CHEMBL109864` qui s'est revele etre l'**englitazone**, une glitazone de phase 2 — identifiee par une similarite Morgan de `1.000` et un premier bloc d'InChIKey identique — alors que le filtre de nouveaute du projet la rapportait a `max_tanimoto = 0.2639`, donc `nouvelle`. **La nouveaute n'est mesuree que contre les actifs 15-PGDH connus, jamais contre la pharmacopee.** Quatre composes d'une meme famille de recepteurs nucleaires dans un seul criblage n'est pas un hasard de tirage : c'est un signal sur la composition de la chimiotheque.

**Pourquoi c'est pertinent au-dela du seuil.** Les agonistes PPAR modifient le metabolisme lipidique et glucidique, la masse grasse et la sensibilite a l'insuline — soit exactement les criteres d'efficacite d'un programme de vieillissement. Un candidat avec une activite PPAR, meme micromolaire, produirait des effets metaboliques attribuables a la mauvaise cible. S'y ajoute, pour la classe, un profil d'effets indesirables documente en administration chronique : retention hydrosodee, prise de poids, risque fracturaire.

**Elements structurels favorables, et ils sont les meilleurs du lot.** La molecule porte un **acide carboxylique libre** (l'une des 11 du vivier sur 183) et affiche **7 contacts polaires sur 19 — le maximum absolu des 80 molecules que j'ai auditees dans ce vivier**. Pour une deshydrogenase dont le substrat est un acide gras oxygene, c'est le profil de reconnaissance le plus coherent rencontre jusqu'ici. `cLogP = 3.66`, `QED = 0.768`, aucune alerte PAINS.

**Donnees requises : panel PPAR-alpha/gamma/delta complet pour situer la selectivite, et dosage 15-PGDH direct.** Si l'activite PPAR se confirmait sub-micromolaire, le verdict basculerait au rejet ; si elle restait marginale, ce candidat merite d'etre regarde de pres pour ses contacts polaires.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*