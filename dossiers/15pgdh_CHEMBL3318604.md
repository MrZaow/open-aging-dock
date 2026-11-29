# Audit IA — `CHEMBL3318604` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318604`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cnn(C(=O)N2CCN(Cc3ccc4ccccc4c3)CC2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.253 kcal/mol`** (conformations : `-10.711` / `-9.794` kcal/mol)
- Dispersion inter-conformations : `0.917 kcal/mol`
- Nouveaute : Tanimoto max `0.2192` · QED `0.7229`
- Contacts de poche : `18` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.237 A` · interaction `-35.54 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 334.42` · `AlogP = 3.13` · `QED = 0.72` · `PSA = 41.37` · `HBA/HBD = 4/0` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 9 mesures ChEMBL, 6 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Monoacylglycerol lipase ABHD6 | Mus musculus | `IC50` | **`10 nM`** |
| Fatty-acid amide hydrolase 1 | Rattus norvegicus | `Ki` | **`130 nM`** |
| Unchecked | ? | `Ki` | **`130 nM`** |
| Monoglyceride lipase | Mus musculus | `IC50` | **`920 nM`** |
| Fatty-acid amide hydrolase 1 | Mus musculus | `IC50` | **`960 nM`** |
| Neutral cholesterol ester hydrolase 1 | Mus musculus | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Monoacylglycerol lipase ABHD6 a `10 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318604` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesures

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Monoacylglycerol lipase ABHD6 | Mus musculus | `IC50` | **`10 nM`** |
| Fatty-acid amide hydrolase 1 | Rattus norvegicus | `Ki` | **`130 nM`** |
| Unchecked | ? | `Ki` | **`130 nM`** |
| Monoglyceride lipase | Mus musculus | `IC50` | **`920 nM`** |
| Fatty-acid amide hydrolase 1 | Mus musculus | `IC50` | **`960 nM`** |
| Neutral cholesterol ester hydrolase 1 | Mus musculus | `IC50` | **`100000 nM`** |

**`Monoacylglycerol lipase ABHD6` a `10 nM`**, `10` fois sous le seuil. Et ce n'est pas une cible isolee : `FAAH` a `130 nM`, `MGLL` a `920 nM`, `FAAH` murine a `960 nM`.

### 2. Ce n'est pas un inhibiteur selectif, c'est une sonde de serine-hydrolases

Trois elements convergents, tous lus dans les descriptions d'essai :

- Les mesures les plus puissantes viennent d'un **profilage par sonde `FP-rhodamine` sur proteome membranaire de cerveau de souris**. C'est un essai de competition pour le site actif des **serine-hydrolases**, conçu precisement pour detecter la promiscuite dans cette famille.
- L'essai `FAAH` est decrit comme **irreversible, avec `3 h` de preincubation**.
- Le chassis est un **carboxamide de pyrazole `N`-acyle** porte par une piperazine benzylee : l'uree/amide d'azole est un electrophile reconnu des serine-hydrolases, qui carbamoyle la serine catalytique.

Le compose touche donc **au moins quatre hydrolases** et son mecanisme est covalent. Un score d'amarrage non covalent ne decrit pas une telle molecule : il modelise une liaison reversible qui n'est pas le mode d'action.

### 3. La ligne la plus importante etait annotee `Unchecked`

`1` mesure de cette molecule porte `target_pref_name = "Unchecked"` — une entree a `130 nM` dont la description d'essai dit explicitement *inhibition de la `FAAH` recombinante de rat*. Un filtre qui lit le champ cible et non la description d'essai la perd.

**C'est la troisieme fois que je documente ce defaut sur un candidat reel.** Dans ce seul lot, deux candidats sont concernes.

### 4. Pour le projet

`FAAH`, `MGLL` et `ABHD6` hydrolysent toutes des **lipides a longue chaine**, comme la `15-PGDH` traite une prostaglandine. La proximite des poches rend ces faux positifs mecaniques, pas accidentels. C'est au moins le troisieme inhibiteur de la famille `FAAH` que ces files me presentent.

### 5. Descripteurs

`cLogP = 3.13`, `TPSA = 41.37 A2`, `MW = 334.4`, `QED = 0.7229` — bonne drogabilite apparente, amarrage `-10.253 kcal/mol`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur covalent multi-cible de serine-hydrolases : `ABHD6` `10 nM`, `FAAH` `130 nM`, `MGLL` `920 nM`. Sa mesure la plus informative etait masquee derriere une cible `Unchecked`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*