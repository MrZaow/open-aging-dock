# Audit IA — `CHEMBL105204` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL105204`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Fc1ccc2c(C3=CCN(CCOc4cccc5c4OCCO5)CC3)c[nH]c2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.685 kcal/mol`** (conformations : `-10.726` / `-10.644` kcal/mol)
- Dispersion inter-conformations : `0.082 kcal/mol`
- Nouveaute : Tanimoto max `0.1778` · QED `0.703`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.092 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 394.45` · `AlogP = 4.25` · `QED = 0.70` · `PSA = 46.72` · `HBA/HBD = 4/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 8 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur | ChEMBL cible |
|---|---|---|---|---|
| Sodium-dependent serotonin transporter | Rattus norvegicus | `Ki` | **`0.15 nM`** | `CHEMBL313` |
| Adrenergic receptor alpha-1 | Rattus norvegicus | `Ki` | **`4.1 nM`** | `CHEMBL1907610` |
| Sodium-dependent serotonin transporter | Homo sapiens | `Ki` | **`19.8 nM`** | `CHEMBL228` |
| 5-hydroxytryptamine receptor 1A | Homo sapiens | `Ki` | **`83.6 nM`** | `CHEMBL214` |

> Hors-cible le plus puissant : **Sodium-dependent serotonin transporter a `0.15 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL105204` : **0** publication(s)
- Croise avec la cible : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Pharmacologie annoncee : un profil monoaminergique triple, mesure

Les quatre affinites ci-dessous proviennent de l'API ChEMBL, interrogee pendant cette session.

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transporteur de la serotonine (`SERT`) | *Rattus norvegicus* | `Ki` | **`0.15 nM`** |
| Transporteur de la serotonine (`SERT`) | *Homo sapiens* | `Ki` | **`19.8 nM`** |
| Recepteur adrenergique alpha-1 | *Rattus norvegicus* | `Ki` | **`4.1 nM`** |
| Recepteur 5-HT1A | *Homo sapiens* | `Ki` | `83.6 nM` |

Ce n'est pas une activite hors-cible accessoire : c'est **le profil d'un antidepresseur a action multiple**, du type de ceux qui combinent inhibition de la recapture de la serotonine et modulation 5-HT1A. Les essais cites sont des dosages de deplacement de radioligand classiques (`[3H]5-HT` pour `SERT`, `[3H]prazosine` pour alpha-1, `[3H]8-OH-DPAT` pour 5-HT1A).

### 2. Pourquoi c'est redhibitoire pour un usage anti-age

Le contexte d'emploi vise par `15-PGDH` est une **administration chronique chez le sujet age** pour restaurer la masse et la force musculaires. Les trois activites mesurees ici posent chacune un probleme dans ce contexte precis :

- **Inhibition de `SERT` a `19.8 nM` sur la proteine humaine.** A cette puissance, l'occupation du transporteur serait substantielle a toute dose produisant une exposition tissulaire utile. Cela entraine le syndrome de sevrage a l'arret, les interactions avec les autres serotoninergiques, et chez le sujet age un risque documente d'hyponatremie et de saignement digestif.
- **Blocage alpha-1 a `4.1 nM`.** C'est le mecanisme de l'hypotension orthostatique. Dans une population agee deja exposee au risque de chute — la population meme que le traitement vise a renforcer — un antagoniste alpha-1 puissant travaille directement contre l'objectif therapeutique.
- **Affinite 5-HT1A a `83.6 nM`**, qui complete un profil central marque.

Un compose dont la signature pharmacologique est celle d'un psychotrope ne peut pas etre developpe comme agent de regeneration musculaire sans une reconception profonde. Et cette reconception reviendrait a abandonner le chassis.

### 3. Une serie entiere, pas un cas isole

Ce candidat n'est pas seul dans la file d'audit. Trois composes du meme chassis y figurent simultanement, tous `PASS_PEARL`, tous avec la meme signature :

| Molecule | SERT rat | SERT humain | alpha-1 | 5-HT1A | Amarrage |
|---|---|---|---|---|---|
| `CHEMBL105204` | **`0.15 nM`** | `19.8 nM` | `4.1 nM` | `83.6 nM` | `-10.685 kcal/mol` |
| `CHEMBL104144` | **`0.17 nM`** | `45 nM` | `4.7 nM` | `78.3 nM` | `-10.858 kcal/mol` |
| `CHEMBL105390` | **`1.17 nM`** | `46.9 nM` | `30 nM` | `83.3 nM` | `-10.817 kcal/mol` |

Les similarites de Morgan entre ces trois molecules vont de `0.81` a `0.87` : c'est **une seule serie chimique**, soumise trois fois. Les deux autres membres (`CHEMBL104144`, `CHEMBL105390`) recoivent le meme verdict dans cette session.

Toutes partagent le motif **1,4-benzodioxane-O-ethyl-amine relie a un indole par une tetrahydropyridine** — un chassis classique de la chimie medicinale des monoamines, et non un chassis neuf decouvert sur `15-PGDH`.

### 4. Ce que ce cas dit du pipeline

Le filtre de nouveaute `PASS_PEARL` exige `max Tanimoto < 0.40` contre les actifs `15-PGDH` connus. Ce candidat obtient `0.1778` — un excellent score de nouveaute. Mais cette nouveaute est mesuree **par rapport a la cible**, pas dans l'absolu : une serie optimisee pour `SERT` est evidemment tres eloignee des inhibiteurs de `15-PGDH`, donc elle franchit le filtre sans difficulte tout en etant parfaitement connue.

Une seule requete a l'API ChEMBL par candidat — exactement celle qui a produit le tableau de la section 1 — suffit a intercepter ces trois composes avant soumission. C'est d'ailleurs deja un critere `PASS_PEARL` documente pour le mode de conception de novo (`FAIL_KNOWN_OFFTARGET`), mais il ne semble pas applique au criblage des bibliotheques existantes.

### 5. Qualite de la pose : le probleme n'est pas la

Il faut etre precis : l'amarrage est de bonne qualite. `-10.685 kcal/mol` avec un ecart inter-conformations de `0.082 kcal/mol`, `16` contacts dont `3` polaire(s), un contact avec le cofacteur `NAD`, et une MD a 310 K qui conclut `STABLE_BINDER` avec un RMSD moyen de `1.092 A`.

Le rejet ne porte donc pas sur la plausibilite de la liaison a `15-PGDH`, qui est defendable. Il porte sur le fait que **cette molecule a deja un emploi pharmacologique etabli a des concentrations plus basses que celles qui seraient requises ici**. Une double activite SERT/15-PGDH n'est pas un bonus : c'est un facteur de confusion ingerable, en clinique comme en experimentation animale.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Profil monoaminergique triple mesure, incompatible avec une administration chronique chez le sujet age. Le chassis `1,4-benzodioxane`-indole est a ecarter en bloc pour cette cible.

Si l'equipe souhaite neanmoins exploiter la pose, la voie serait de conserver le point d'ancrage `NAD` tout en supprimant l'amine basique terminale — exactement la strategie qui a ete appliquee avec succes a la serie NMDA dans les molecules de novo `AI_PERI_06` et `AI_PERI_07`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*