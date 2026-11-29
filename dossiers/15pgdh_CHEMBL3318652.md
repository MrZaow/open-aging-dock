# Audit IA — `CHEMBL3318652` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318652`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cnn(C(=O)NCc2ccc(-c3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.226 kcal/mol`** (conformations : `-10.366` / `-10.085` kcal/mol)
- Dispersion inter-conformations : `0.281 kcal/mol`
- Nouveaute : Tanimoto max `0.2424` · QED `0.8009`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.2 A` · interaction `-27.96 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 291.35` · `AlogP = 3.62` · `QED = 0.80` · `PSA = 46.92` · `HBA/HBD = 3/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`5000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Unchecked a `5000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318652` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Ce candidat est le temoin negatif d'une serie deja presente dans cette file

Son unique mesure biologique est :

> `Ki > 5000 nM`, cible annotee **`Unchecked`**, essai : *inhibition de la `FAAH` recombinante de rat (mutant deltaTM), oleamide marquee au `14C`, `3 h` de preincubation*.

C'est **le meme essai, sur la meme serie chimique**, que celui qui a servi a mesurer deux autres candidats de cette file :

| Candidat | `Ki` `FAAH` | Verdict que j'ai rendu |
|---|---|---|
| `CHEMBL3318667` | `17 nM` | `REJECTED_CLINICAL_SAFETY` |
| `CHEMBL3318604` | `130 nM` | `REJECTED_CLINICAL_SAFETY` |
| `CHEMBL3318652` (ce candidat) | **`> 5000 nM`** | ce dossier |

Ce candidat est **inactif** la ou ses congeneres sont nanomolaires. C'est, selon toute vraisemblance, le temoin negatif publie avec la serie.

### 2. Deux observations qui comptent pour le pipeline

**Le filtre ne distingue pas un resultat negatif d'une absence de donnee.** Les trois composes ci-dessus ressortent differemment du contre-criblage uniquement par la valeur : mais `CHEMBL3318652`, lui, aurait ete classe « propre » meme s'il n'avait jamais ete teste. Un resultat negatif explicite est une information de qualite superieure a l'absence d'information, et le pipeline les confond.

**Le score d'amarrage ne separe pas les trois.** `-10.226`, `-10.264` et `-10.253 kcal/mol` : un ecart de `0.038 kcal/mol` pour un rapport d'activite `FAAH` superieur a un facteur `294`. **C'est la deuxieme fois que je mesure cette non-discrimination intra-serie**, apres les naphtols 5-LOX de la file precedente — et cette fois sur la file elle-meme, pas sur une serie que j'avais reconstituee.

### 3. Ce que vaut le candidat lui-meme

Positivement : pas de hors-cible nanomolaire, pas d'alerte `PAINS` ni `Brenk`, molecule petite (`MW 291.4`, `3` liaisons rotatives), `cLogP 3.62` raisonnable, et une inactivite **demontree** sur la `FAAH` — ce qui l'ecarte de la promiscuite des serine-hydrolases qui plombe ses congeneres.

Negativement : son activite sur `15-PGDH` n'a jamais ete mesuree, et son chassis reste un **carboxamide de pyrazole `N`-acyle**. Le fait qu'il n'inhibe pas la `FAAH` ne garantit pas qu'il soit chimiquement inerte ; il peut simplement ne pas s'ajuster a cette poche-la.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`**.
2. **Test de reactivite** (piegeage au glutathion, `LC-MS`), impose par le chassis acylazole independamment du resultat `FAAH`.
3. Si actif sur la cible : profilage `FP-rhodamine` sur proteome, pour verifier que l'inactivite `FAAH` s'etend aux autres serine-hydrolases.

### 5. Descripteurs

`TPSA = 46.92 A2`, `HBD = 1`, `QED = 0.8009`, amarrage `-10.226 kcal/mol`, `max Tanimoto = 0.2424`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Candidat inactif sur la `FAAH` (`> 5000 nM`) la ou deux autres membres de sa serie, presents dans la meme file, sont a `17` et `130 nM`. Les trois sont separes par moins d'un kcal/mol d'amarrage : le score ne discrimine pas a l'interieur de la serie.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*