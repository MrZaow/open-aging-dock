# Audit IA — `CHEMBL119273` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL119273`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(C2=CCC[C@@H](CN3CC=C(c4ccccc4)CC3)C2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.18 kcal/mol`** (conformations : `-10.416` / `-9.944` kcal/mol)
- Dispersion inter-conformations : `0.472 kcal/mol`
- Nouveaute : Tanimoto max `0.2027` · QED `0.682`
- Contacts de poche : `17` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `0.836 A` · interaction `-38.75 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 359.51` · `AlogP = 5.67` · `QED = 0.68` · `PSA = 12.47` · `HBA/HBD = 2/0` · `RotB = 5` · violations Ro5 : `1`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Rattus norvegicus | `IC50` | **`100 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est D(2) dopamine receptor a `100 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL119273` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Rattus norvegicus | `IC50` | **`100 nM`** |

`D(2) dopamine receptor` a **`100 nM`** — exactement **au** seuil de `100 nM` du projet, et non en dessous. Pris isolement, ce chiffre ne declencherait pas le filtre `FAIL_KNOWN_OFFTARGET`. C'est pour cela que la suite compte.

### 2. L'alerte structurale, elle, est sans ambiguite

RDKit confirme une **4-phenyl-1,2,3,6-tetrahydropyridine** `N`-substituee : la sous-structure du `MPTP`. Tanimoto Morgan contre le `MPTP` : **`0.38`**.

Le `MPTP` induit un parkinsonisme irreversible par un mecanisme qui depend de ce motif : oxydation par la `MAO-B` en ion pyridinium `MPP+`, capture selective par le transporteur de la dopamine, blocage du complexe I. Et ce candidat **a une affinite mesuree pour le recepteur `D2`**, donc une distribution dopaminergique plausible — la conjonction du toxicophore et du tropisme est plus preoccupante que chacun des deux.

Je ne declare pas ce compose neurotoxique : l'oxydation par la `MAO-B` depend du substituant azote et doit etre mesuree. Mais c'est exactement le cas ou un criblage virtuel ne doit pas s'arreter au chiffre du hors-cible.

### 3. Le profil physico-chimique va dans le meme sens

`cLogP = 5.67` et `TPSA = 12.47 A2` — parmi les plus basses de la file. Une amine basique lipophile a tres faible surface polaire penetre le `SNC` efficacement. La molecule a donc le motif, le tropisme et l'acces.

### 4. Ce qu'il faut mesurer

1. **Incubation avec `MAO-A` et `MAO-B` recombinantes**, recherche de l'ion pyridinium par `LC-MS`. Cette seule experience tranche.
2. Dosage `15-PGDH`, jamais effectue.
3. Si le pyridinium se forme, le candidat est a ecarter definitivement, quelle que soit son activite sur la cible.

### 5. Descripteurs

`MW = 359.5`, `HBD = 0`, `5` liaisons rotatives, `QED = 0.682`, amarrage `-10.18 kcal/mol`, `max Tanimoto = 0.2027`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Affinite `D2` a `100 nM` — au seuil, donc juste invisible au filtre — portee par une **4-phenyl-tetrahydropyridine**, la sous-structure du `MPTP`, sur une molecule au profil nettement penetrant pour le `SNC`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*