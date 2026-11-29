# Audit IA — `CHEMBL125406` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_CHEMBL125406`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `O=S(=O)(c1ccc2ccccc2c1)N1CCC2(C=Cc3ccccc32)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.404 kcal/mol`** (conformations : `-11.122` / `-9.685` kcal/mol)
- Dispersion inter-conformations : `1.437 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.6569`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 375.49` · `AlogP = 4.59` · `QED = 0.66` · `PSA = 37.38` · `HBA/HBD = 2/0` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Oxytocin receptor | Rattus norvegicus | `IC50` | **`3000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Oxytocin receptor a `3000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL125406` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. La seule mesure existante est faible

`1` mesure dans ChEMBL : `IC50 = 3000 nM` sur le **recepteur de l'ocytocine** (Rattus norvegicus), essai de deplacement de `[3H]ocytocine` sur uterus de rat.

`3 microM`, soit `30` fois **au-dessus** du seuil de `100 nM`. Ce n'est pas une liaison hors-cible disqualifiante : c'est une mesure de criblage negative, et elle est la seule information disponible. `0` publication PubMed.

### 2. Ce que dit la structure

RDKit confirme un **sulfonamide aryle tertiaire** : un naphtalene-2-sulfonyle porte par l'azote d'une spiro-piperidine fusionnee a un indene.

Deux observations.

**Le sulfonamide aryle est un motif a contre-doser.** C'est le pharmacophore historique des inhibiteurs d'**anhydrase carbonique** lorsqu'il est primaire ; ici il est tertiaire, donc **non ionisable et donc pas un chelateur du zinc catalytique**. Je releve le motif et j'ecarte cette crainte precise plutot que de la laisser planer.

**L'architecture est rigide.** `2` liaisons rotatives pour `MW 375.5`, et `1` seul contact polaire sur `14`. La pose repose presque entierement sur de l'enfouissement apolaire : c'est le type de score qu'il faut confirmer experimentalement avant d'y croire.

### 3. Pourquoi ce n'est ni un rejet ni une promotion

Rien ne disqualifie ce candidat : pas de hors-cible nanomolaire, pas d'alerte `PAINS` ni `Brenk`, pas de pharmacologie opposee a l'objectif. Mais rien ne le soutient non plus : l'activite sur `NLRP3` n'a jamais ete mesuree, et l'unique essai publie est un resultat faible sur un recepteur sans rapport.

### 4. Ce qu'il faut mesurer

1. **Dosage fonctionnel `NLRP3`** (liberation d'`IL-1beta` sur macrophages amorces).
2. **Dosage avec et sans detergent**, pour exclure l'agregation colloidale — impose par `cLogP 4.59` et un unique contact polaire.
3. **Contre-dosage ocytocine** a concentration pertinente, pour verifier que la faible affinite ne remonte pas dans un format cellulaire.

### 5. Descripteurs

`cLogP = 4.59`, `TPSA = 37.38 A2`, `MW = 375.5`, `HBD = 0`, amarrage `-10.404 kcal/mol`, `max Tanimoto = 0.1667`, `QED = 0.6569`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Aucune liabilite identifiee, mais aucun soutien non plus : une seule mesure publiee, faible et hors sujet (`ocytocine`, `3 microM`), et une pose portee par un enfouissement presque entierement apolaire.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*