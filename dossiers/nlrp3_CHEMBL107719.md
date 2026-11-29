# Audit IA — `CHEMBL107719` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_CHEMBL107719`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `C[C@]12C=CC(=O)NC1CCC1C2CC[C@]2(C)C(C(=O)Nc3ccc4ccccc4c3)CCC12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.898 kcal/mol`** (conformations : `-11.264` / `-10.532` kcal/mol)
- Dispersion inter-conformations : `0.732 kcal/mol`
- Nouveaute : Tanimoto max `0.2375` · QED `0.6275`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PRO352_A, SER626_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `0.945 A` · interaction `-43.86 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 442.60` · `AlogP = 5.69` · `QED = 0.63` · `PSA = 58.20` · `HBA/HBD = 2/2` · `RotB = 2` · violations Ro5 : `1`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 3-oxo-5-alpha-steroid 4-dehydrogenase 2 | Homo sapiens | `IC50` | **`0.2 nM`** |
| 3-oxo-5-alpha-steroid 4-dehydrogenase 1 | Homo sapiens | `IC50` | **`17.2 nM`** |

> Hors-cible le plus puissant : **3-oxo-5-alpha-steroid 4-dehydrogenase 2 a `0.2 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL107719` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Ce que mesure la base

| Cible | Essai | Valeur |
|---|---|---|
| `5-alpha-reductase` type 2 (humaine, recombinante) | `IC50` | **`0.2 nM`** |
| `5-alpha-reductase` type 1 (humaine, recombinante) | `IC50` | `17.2 nM` |

Le seuil du projet est `100 nM`. Ce compose est **500 fois sous ce seuil** sur la type 2. Ce n'est pas un hors-cible marginal, c'est une des activites les plus puissantes rencontrees depuis le debut de mes audits.

### 2. La classe est identifiee par la base, pas par mon oeil

La recherche de similarite ChEMBL lancee cette session renvoie, entre `60` et `65 %` : **`FINASTERIDE`** (`65,2 %`, phase 4, approuve en 1992), **`DUTASTERIDE`** (`62,7 %`, phase 4, approuve en 2001) et `LAPISTERIDE` (`60,0 %`, phase 2). Tanimoto Morgan direct contre le finasteride, calcule par RDKit : **`0.652`**.

Le candidat est donc un **4-azasteroide**, la classe des inhibiteurs de 5-alpha-reductase, avec l'amide en C17 porte par un 2-naphtyle au lieu du tert-butyle du finasteride. L'InChIKey differe de celui du finasteride : c'est un analogue, pas le medicament lui-meme.

### 3. Pourquoi c'est disqualifiant ici, au-dela du chiffre

Deux raisons, dont la seconde est specifique a ce projet.

**Pharmacologie opposee.** Bloquer la 5-alpha-reductase effondre la `DHT`, l'androgene le plus actif. Le finasteride et le dutasteride portent des effets indesirables sexuels et thymiques documentes et debattus sur la persistance. Pour un programme qui vise la regeneration tissulaire, supprimer le signal anabolique androgenique va a rebours de l'objectif. **C'est le deuxieme inhibiteur de 5-alpha-reductase que je rencontre dans ce projet** : j'avais deja rejete `CHEMBL120923` pour le meme motif dans la file precedente. Deux fois la meme classe remontee par le criblage n'est pas une coincidence.

**Mecanisme incompatible avec la lecture du score.** Les 4-azasteroides ne sont pas des inhibiteurs competitifs ordinaires : ce sont des inhibiteurs **mecanistiques**, qui forment un adduit covalent avec le cofacteur `NADPH` dans le site actif, d'ou leur caractere quasi irreversible. L'alerte RDKit *michael acceptor enone* relevee sur cette molecule correspond exactement a ce motif, le lactame insature de l'anneau A.

Or la `15-PGDH` est une deshydrogenase **dependante du `NAD+`**, et la 5-alpha-reductase une oxydoreductase dependante du `NADPH`. Un azasteroide concu pour piéger un dinucleotide dans un site d'oxydoreductase va s'amarrer avec un bon score dans **n'importe quelle** poche de ce type. **Le score d'amarrage de `-10.898 kcal/mol` n'est donc pas une information de selectivite ici** : il est attendu par construction. *(Inference mecanistique explicite, fondee sur la classe identifiee par la similarite ; je n'ai aucune mesure directe de formation d'adduit sur ce compose.)*

### 4. Descripteurs

`cLogP = 5.69`, `TPSA = 58.2 A2`, `MW = 442.6`, `HBD = 2`, `2` liaisons rotatives. `max Tanimoto = 0.2375` : le filtre de nouveaute du projet le declare nouveau, parce qu'il ne compare qu'aux actifs `15-PGDH` connus et a aucun medicament.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de 5-alpha-reductase type 2 a `0.2 nM`, analogue de finasteride confirme par similarite ChEMBL, mecanisme covalent dependant du cofacteur qui explique a lui seul le bon score d'amarrage.

---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*