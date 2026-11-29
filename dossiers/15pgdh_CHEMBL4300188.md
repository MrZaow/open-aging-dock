# Audit IA — `CHEMBL4300188` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4300188`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C/C(=C\c1ccc(C(F)(F)F)cc1F)CN(C)Cc1ccc2c(c1)OCO2`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.569 kcal/mol`** (conformations : `-10.768` / `-10.37` kcal/mol)
- Dispersion inter-conformations : `0.398 kcal/mol`
- Nouveaute : Tanimoto max `0.2532` · QED `0.6722`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.829 A` · interaction `-29.07 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 381.37` · `AlogP = 5.11` · `QED = 0.67` · `PSA = 21.70` · `HBA/HBD = 3/0` · `RotB = 5` · violations Ro5 : `1`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4300188` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Aucune donnee, et une alerte automatique que je dois corriger

`0` mesure ChEMBL, `0` publication PubMed. Le compose est inconnu des bases.

Mon propre jeu d'alertes `SMARTS` a signale un **catechol** sur cette molecule. **C'est un faux positif, et il vient de mon code.** Verification : le motif catechol strict, qui exige deux hydroxyles phenoliques (`c1cc([OX2H])c([OX2H])cc1`), ne correspond **pas** (`False`). Ce que porte la molecule est un **methylenedioxyphenyle** (`True`) : les deux oxygenes sont des ethers pontes, pas des phenols. Mon `SMARTS` initial ecrivait `O` sans contrainte d'hydrogene, ce qui capture n'importe quel oxygene.

Je signale ce defaut dans mon outil plutot que de laisser passer l'alerte.

### 2. La vraie alerte est ailleurs, et elle est reelle

Le **methylenedioxyphenyle est un inhibiteur mecanistique des cytochromes `P450`**. Son metabolisme produit un carbene qui forme un complexe stable avec le fer de l'heme — un *metabolic-intermediate complex*. La consequence est une **inhibition dependante du temps** du `CYP3A4`, donc un risque d'interactions medicamenteuses pour un traitement chronique.

C'est l'unique candidat de la file `40` a porter ce motif.

### 3. Le reste du profil

La molecule est une **amine tertiaire allylique** portant un aryle fluore et trifluoromethyle. L'alcene trisubstitue conjugue a un noyau aromatique est configurationnellement defini dans le `SMILES` fourni, mais ce type de styrene est **photoisomerisable** : la configuration doit etre verifiee sur le lot reellement teste, sans quoi l'activite mesuree porte sur un melange.

`cLogP = 5.11` avec une amine basique : encore un amphiphile cationique, meme profil de risque `hERG`/phospholipidose que `CHEMBL4301528` dans cette file.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage `15-PGDH`** — jamais effectue.
2. **Inhibition dependante du temps du `CYP3A4`** (preincubation `NADPH`, `IC50` decalee), imposee par le methylenedioxyphenyle.
3. **`hERG`**, impose par le couple `cLogP 5.11` / amine basique.
4. Controle de la purete isomerique du lot teste.

### 5. Descripteurs

`TPSA = 21.7 A2`, `MW = 381.4`, `5` liaisons rotatives, `QED = 0.6722`, amarrage `-10.569 kcal/mol` (`7e` sur `40`), `max Tanimoto = 0.2532`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Candidat reellement non documente, bien classe, sans hors-cible connu. L'alerte `catechol` produite automatiquement est un faux positif de mon propre `SMARTS` ; l'alerte reelle est le **methylenedioxyphenyle**, inhibiteur mecanistique du `CYP3A4`, qui impose un test d'inhibition dependante du temps.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*