# Audit IA — `CHEMBL3318667` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318667`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1cnn(C(=O)NCc2ccc(OCc3ccccc3)cc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.264 kcal/mol`** (conformations : `-10.078` / `-10.449` kcal/mol)
- Dispersion inter-conformations : `0.371 kcal/mol`
- Nouveaute : Tanimoto max `0.3043` · QED `0.7784`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.969 A` · interaction `-30.72 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 332.36` · `AlogP = 3.09` · `QED = 0.78` · `PSA = 79.94` · `HBA/HBD = 5/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`17 nM`** |
| Fatty-acid amide hydrolase 1 | Mus musculus | `IC50` | **`60 nM`** |
| Monoglyceride lipase | Mus musculus | `IC50` | **`100 nM`** |
| Neutral cholesterol ester hydrolase 1 | Mus musculus | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Unchecked a `17 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318667` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. La mesure la plus puissante est annotee `Unchecked`

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `Ki` | **`17 nM`** |
| Fatty-acid amide hydrolase 1 | Mus musculus | `IC50` | **`60 nM`** |
| Monoglyceride lipase | Mus musculus | `IC50` | **`100 nM`** |
| Neutral cholesterol ester hydrolase 1 | Mus musculus | `IC50` | **`100000 nM`** |

La premiere ligne — **`Ki = 17 nM`**, `6` fois sous le seuil du projet — porte `target_pref_name = "Unchecked"`. Sa description d'essai dit : *inhibition de la `FAAH` recombinante de rat (mutant deltaTM) exprimee chez `E. coli`, oleamide marquee au `14C`*.

**C'est donc un inhibiteur de `FAAH` a `17 nM`, et le champ cible ne le dit pas.** La ligne suivante, `FAAH` murine a `60 nM`, le confirme independamment.

### 2. Meme classe chimique que `CHEMBL3318604`, dans le meme lot

Le chassis est un **carboxamide de 4-cyanopyrazole `N`-acyle**. Comme pour `CHEMBL3318604`, c'est un electrophile de serine-hydrolase, et le profilage `FP-rhodamine` montre la meme signature de promiscuite : `FAAH` `60 nM`, `MGLL` `100 nM`, `KIAA1363` `100000 nM`.

Deux membres de la meme serie covalente sont donc presents simultanement dans cette file, tous deux avec leur mesure principale masquee par une annotation `Unchecked`.

### 3. Pourquoi c'est un rejet

`17 nM` sur la `FAAH` et `100 nM` sur la `MGLL` : le compose desactive le catabolisme des **endocannabinoides**. Ce n'est pas un effet peripherique discret — c'est une intervention centrale sur un systeme de signalisation lipidique entier. S'y ajoute le caractere covalent, qui rend la duree d'action independante de la pharmacocinetique.

Et le mecanisme est mal represente par le score : l'amarrage `-10.264 kcal/mol` modelise une liaison reversible, alors que la molecule agit en carbamoylant une serine.

### 4. Descripteurs

`cLogP = 3.09`, `TPSA = 79.94 A2`, `MW = 332.4`, `QED = 0.7784` — le meilleur `QED` du lot. `max Tanimoto = 0.3043`, le plus eleve de la file : le filtre de nouveaute le classe deja comme le moins original des quarante.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur covalent de `FAAH` a `17 nM` et de `MGLL` a `100 nM`, dont la mesure principale est invisible a tout filtre lisant `target_pref_name` plutot que la description d'essai.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*