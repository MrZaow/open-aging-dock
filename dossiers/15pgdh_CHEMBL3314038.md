# Audit IA — `CHEMBL3314038` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3314038`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `NC(=O)c1ccc2c(c1)CCN2Cc1ccc(C(O)(C(F)(F)F)C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.189 kcal/mol`** (conformations : `-10.32` / `-10.059` kcal/mol)
- Dispersion inter-conformations : `0.261 kcal/mol`
- Nouveaute : Tanimoto max `0.2361` · QED `0.7453`
- Contacts de poche : `17` dont `5` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.426 A` · interaction `-34.11 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 418.34` · `AlogP = 3.66` · `QED = 0.75` · `PSA = 66.56` · `HBA/HBD = 3/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Nuclear receptor ROR-gamma | Homo sapiens | `EC50` | **`10000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Nuclear receptor ROR-gamma a `10000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3314038` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

Les `2` lignes portent toutes sur le **recepteur nucleaire `ROR-gamma`** :

- Activite **agoniste inverse** sur `RoRc` humain, modele de peau humaine, evaluee par la suppression de l'**`IL-17F`** : `EC50 < 10000 nM`.
- Meme essai, suppression de l'**`IL-17A`** : `EC50 < 10000 nM`.

Les deux valeurs sont **censurees** (`<`) : la puissance reelle n'est pas determinee, on sait seulement qu'elle est inferieure a `10 microM`. Le filtre du projet, qui compare a `100 nM`, ne se declenche pas — a juste titre, puisque la valeur vraie est inconnue.

### 2. Ce que fait la molecule

`ROR-gamma-t` est le facteur de transcription qui commande la differenciation des lymphocytes `Th17` et la production d'`IL-17`. Un agoniste inverse l'eteint. C'est une **immunomodulation reelle**, demontree ici dans un modele de peau humaine, pas une simple affinite de liaison.

### 3. Pourquoi ce candidat est ambigu, et dans les deux sens

C'est l'un des rares de ces files dont la pharmacologie ne soit ni clairement opposee, ni clairement alignee avec l'objectif.

**En faveur.** L'axe `IL-17` participe a l'inflammation chronique de bas grade associee au vieillissement. Le reduire n'est pas absurde dans un programme de longevite, et c'est une pharmacologie qui va dans le meme sens general que la resolution de l'inflammation.

**En defaveur.** `ROR-gamma-t` est requis pour la defense anti-fongique et anti-bacterienne aux muqueuses : son extinction chronique expose aux candidoses, comme l'a montre la classe des anti-`IL-17`. Le recepteur gouverne en outre le developpement thymocytaire, et sa perte de fonction a ete associee a des lymphomes thymiques chez la souris. Pour un traitement destine a des sujets non malades, pris des annees, ce sont des objections serieuses.

**Je ne tranche pas.** Le dossier ne contient ni valeur de puissance exploitable, ni donnee de selectivite sur les autres recepteurs `ROR` (`alpha`, `beta`), ni activite sur `15-PGDH`.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — jamais effectue.
2. **`EC50` reelle sur `ROR-gamma`**, non censuree, pour savoir si la fenetre de selectivite existe.
3. **Selectivite `ROR-alpha` / `ROR-beta`** : `ROR-alpha` a des roles cardiovasculaires et cerebelleux distincts.
4. Si la puissance `ROR-gamma` est proche de celle sur la cible, abandonner.

### 5. Descripteurs

`cLogP = 3.66`, `TPSA = 66.56 A2`, `MW = 418.3`, `HBD = 2`, `4` liaisons rotatives, `5` contacts polaires sur `17` — l'un des meilleurs rapports polaires de la file. Amarrage `-10.189 kcal/mol`, `max Tanimoto = 0.2361`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Agoniste inverse de `ROR-gamma` demontre fonctionnellement sur peau humaine (suppression d'`IL-17A` et `IL-17F`), mais a puissance **censuree** (`< 10 microM`), donc non quantifiee. Pharmacologie ambivalente pour un programme de longevite : favorable sur l'inflammation chronique, defavorable sur la defense muqueuse en usage prolonge.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*