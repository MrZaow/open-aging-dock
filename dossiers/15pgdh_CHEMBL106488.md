# Audit IA — `CHEMBL106488` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL106488`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CN(CCc1ccccc1)C1CCN(C(=O)c2ccc3c(c2)NC(=O)CC3)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.561 kcal/mol`** (conformations : `-11.175` / `-9.946` kcal/mol)
- Dispersion inter-conformations : `1.229 kcal/mol`
- Nouveaute : Tanimoto max `0.2716` · QED `0.8504`
- Contacts de poche : `19` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.859 A` · interaction `-46.49 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 391.52` · `AlogP = 3.35` · `QED = 0.85` · `PSA = 52.65` · `HBA/HBD = 3/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL106488` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Les deux seules mesures sont des ratios sans unite, donc invisibles au filtre

2 lignes d'activite, **aucune en `nM`** — ce sont des rapports adimensionnels :

- *Activite vasodilatatrice (a `10 nmol`) rapportee a la nifedipine (a `1 nmol`), par debit sanguin femoral chez le chien* : **`0.19`**
- *Activite vasodilatatrice (a `100 nmol`) rapportee a la nifedipine (a `10 nmol`), par debit coronaire sur coeur de chien perfuse* : **`0.07`**

Le filtre hors-cible du projet classe donc ce candidat « propre ». En realite, **c'est un vasodilatateur mesure in vivo chez le grand animal**, sur deux lits vasculaires distincts.

### 2. Lecture quantitative honnete

Les deux essais comparent le candidat a la nifedipine **a dix fois la dose de celle-ci**. Un ratio de `0.19` dans ces conditions signifie une puissance de l'ordre de **`1` a `1` fois inferieure** a celle de la nifedipine selon le lit vasculaire. C'est faible.

Je ne transforme pas ce resultat en alerte majeure : un vasodilatateur cinquante a cent fois moins puissant que la nifedipine n'est pas, en soi, disqualifiant. Mais c'est un **effet hemodynamique systemique demontre chez le mammifere**, et il est strictement invisible a un filtre qui ne lit que des `nM`.

### 3. Structure

`SMILES` : `CN(CCc1ccccc1)C1CCN(C(=O)c2ccc3c(c2)NC(=O)CC3)CC1`

Une **4-(`N`-methyl-`N`-phenethylamino)piperidine** acylee par un acide dihydroquinolinone-carboxylique. L'amine tertiaire basique et le `cLogP` de `3.35` donnent un profil d'amine lipophile. RDKit ne releve **aucune alerte `PAINS` ni `Brenk`**.

Je ne rapproche ce candidat d'aucune classe nommee : la recherche de similarite ChEMBL ne renvoie pas de voisin nomme, et la vasodilatation mesuree ne suffit pas a designer un mecanisme. L'essai se refere a la nifedipine, ce qui **suggere** un canal calcique de type L sans le demontrer. *(Inference explicite, non verifiee.)*

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — jamais effectue.
2. **Contre-dosage `Cav1.2`** (canal calcique de type L), pour nommer le mecanisme de la vasodilatation observee.
3. **`hERG`**, impose par le couple amine basique / `cLogP 3.35`.
4. Mesure de pression arterielle chez le rongeur a dose repetee, si le candidat avance.

### 5. Descripteurs

`TPSA = 52.65 A2`, `MW = 391.5`, `HBD = 1`, `5` liaisons rotatives, `QED = 0.8504`, amarrage `-10.561 kcal/mol` (`8e` sur `40`), `max Tanimoto = 0.2716`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Le candidat est declare propre par le filtre parce que ses deux seules mesures sont des **ratios sans unite**. Ce sont en realite des mesures de **vasodilatation in vivo chez le chien** — faibles, de l'ordre de cinquante a cent fois sous la nifedipine, mais reelles. Un contre-dosage `Cav1.2` et `hERG` est requis avant toute suite.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*