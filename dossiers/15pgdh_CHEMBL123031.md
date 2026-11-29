# Audit IA — `CHEMBL123031` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123031`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(N2CCN(Cc3ccc4ccc(=O)oc4c3)CC2)cc1Cl`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.675 kcal/mol`** (conformations : `-11.381` / `-9.969` kcal/mol)
- Dispersion inter-conformations : `1.412 kcal/mol`
- Nouveaute : Tanimoto max `0.2361` · QED `0.6527`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 368.86` · `AlogP = 4.08` · `QED = 0.65` · `PSA = 36.69` · `HBA/HBD = 4/0` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 7 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(4) dopamine receptor | Homo sapiens | `IC50` | **`5.4 nM`** |
| Dopamine receptors; D2 & D4 | Homo sapiens | `Ki` | **`5882 nM`** |

> Hors-cible le plus puissant : **D(4) dopamine receptor a `5.4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123031` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : ligand D4 a `5.4 nM`, sur un chassis coumarine-arylpiperazine.**

`IC50 = 5.4 nM` sur le recepteur D4 humain, soit 18 fois sous le seuil de `100 nM` du projet.

**Une reserve que je signale au lieu de la taire.** L'essai annote pour cette valeur est une inhibition de l'incorporation de [3H]thymidine dans des cellules CHO p-5 transfectees par le D4 humain : c'est un essai fonctionnel de mitogenese, indirect, et non une liaison directe. La seconde entree de ChEMBL pour la meme molecule, un `Ki = 5882 nM` contre D2L/D4, est mille fois plus elevee. Les deux valeurs ne sont pas directement comparables — essais, formats et sous-types different — mais l'ecart merite d'etre mentionne. **Je retiens la valeur la plus contraignante, comme le fait la regle du projet, tout en signalant qu'elle repose sur un essai indirect.** Une liaison directe sur D4 trancherait.

L'alerte ne tient de toute facon pas a cette seule valeur. La molecule est une **coumarine** (17 dans le vivier) portant une **arylpiperazine chlorotoluyle** (9 dans le vivier) — deux pharmacophores dont chacun suffirait a declencher un contre-crible.

**Serie coumarine : une prediction verifiable.** Le vivier 15-PGDH contient **17 coumarines** (9.3 % des 183), identifiees par sous-structure `O=c1ccc2ccccc2o1`. Cinq d'entre elles ont ete interrogees dans ChEMBL au cours de cette session. Sur les deux qui portent une mesure de monoamine oxydase, **les deux sont des inhibiteurs nanomolaires de la MAO-B** : `CHEMBL108928` a `IC50 = 3.02 nM` et `CHEMBL107541` a `IC50 = 8.71 nM`. La coumarine substituee en 7 est un pharmacophore MAO-B etabli (PMID `19810674`, *J Med Chem* 2009, decouverte d'une classe de coumarines inhibitrices puissantes de la MAO-B ; 117 resultats PubMed sur la requete croisee coumarine x MAO-B). **Prediction testable : les 12 coumarines du vivier encore non caracterisees sont a fort risque d'inhibition MAO-B nanomolaire.** Un seul essai MAO-A/MAO-B sur ces 12 molecules trancherait, pour un cout derisoire compare au criblage deja realise.

Dispersion inter-conformations de `1.412 kcal/mol` (`-11.381` contre `-9.969`), la plus forte du lot : le consensus masque ici un desaccord important entre les deux conformations du recepteur.

**Fait mesure sur tout le vivier.** Sur les 183 molecules 15-PGDH du jeu public, 50 (27 %) portent un fragment aminergique privilegie (4-benzylpiperidine, N-benzylpiperidine, arylpiperazine, benzylpiperazine), verifie par sous-structure. Parmi les 40 meilleurs scores : 19/40 (48 %) ; parmi les autres : 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. La fonction de score enrichit donc significativement en fragments a pharmacologie SNC promiscue.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*