# Audit IA — `CHEMBL3318501` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318501`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2ccccc2)CC(O)=C1SCc1ccc(F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.235 kcal/mol`** (conformations : `-10.578` / `-9.892` kcal/mol)
- Dispersion inter-conformations : `0.686 kcal/mol`
- Nouveaute : Tanimoto max `0.2083` · QED `0.8603`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.32 A` · interaction `-27.52 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 328.41` · `AlogP = 4.98` · `QED = 0.86` · `PSA = 37.30` · `HBA/HBD = 3/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| L-lactate dehydrogenase A chain | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est L-lactate dehydrogenase A chain a `100000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318501` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'unique mesure est un resultat negatif, et il est pertinent

> `IC50 > 100 microM`, essai : *inhibition de la `LDHA` humaine recombinante marquee `His` en `C`-terminal, methode `UV` en point final*.

Le compose est **inactif** sur la lactate deshydrogenase A jusqu'a `100 microM`.

Ce negatif n'est pas anodin. **La `LDHA` est, comme la `15-PGDH`, une deshydrogenase dependante du `NAD+`.** C'est donc, par chance, exactement le contre-dosage que je reclame depuis le debut de ces audits : une mesure sur une autre oxydoreductase a cofacteur dinucleotidique.

Et le resultat est rassurant dans un sens, decevant dans l'autre. **Rassurant** : ce candidat n'est pas un liant generique de sites a `NAD+`, contrairement a plusieurs autres de cette file dont la pharmacologie connue est precisement de ce type. **Decevant** : la `LDHA` a un repliement de Rossmann proche, et l'inactivite n'indique pas non plus une affinite pour la poche de la cible.

### 2. L'alerte structurale, qu'il faut peser correctement

Mon jeu d'alertes signale un **accepteur de Michael de type enone** sur cette molecule, et le catalogue Brenk un motif `beta-keto/anhydride`.

L'alerte est fondee sur la presence du motif, pas sur une reactivite mesuree. Je ne peux pas evaluer l'encombrement du carbone beta sans examiner la geometrie, et je ne dispose pas ici de l'argument stérique qui m'avait permis d'ecarter l'alerte sur `CHEMBL109415`. **Je la maintiens donc comme ouverte, a trancher experimentalement.**

Avec `cLogP = 4.98` et `TPSA = 37.3 A2`, le compose est par ailleurs lipophile et peu polaire : `3` contacts polaires sur `15`.

### 3. Pourquoi « incertain »

Il n'y a **rien** d'autre au dossier : une seule mesure, negative, et aucune publication. L'activite sur `15-PGDH` n'a jamais ete mesuree. Rejeter reviendrait a rejeter sur une alerte structurale non confirmee ; promouvoir reviendrait a promouvoir sur un resultat negatif.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Piegeage au glutathion suivi par `LC-MS`** — a faire **avant** le dosage enzymatique. Si l'enone est reactive, toute mesure d'inhibition ulterieure sera un artefact d'alkylation, et l'experience aura ete gaspillee.
2. **Dosage enzymatique `15-PGDH`**, avec detergent, le rapport polaire etant faible.
3. Si actif et non reactif : elargir le contre-dosage aux autres deshydrogenases a `NAD+` — la `LDHA` seule ne suffit pas a etablir la selectivite.

### 5. Descripteurs

`MW = 328.4`, `HBD = 1`, `4` liaisons rotatives, `QED = 0.8603`, amarrage `-10.235 kcal/mol`, `max Tanimoto = 0.2083`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Unique mesure : **inactif sur la `LDHA` au-dela de `100 microM`**, ce qui constitue le seul contre-dosage sur une autre deshydrogenase a `NAD+` que j'aie rencontre dans ces files, et ecarte l'hypothese d'un liant generique de site a cofacteur. L'alerte accepteur de Michael reste ouverte et doit etre levee par un test de piegeage au glutathion avant tout dosage.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*