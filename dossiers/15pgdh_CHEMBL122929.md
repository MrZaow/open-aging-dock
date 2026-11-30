# Audit IA — `CHEMBL122929` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122929`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(Cc2ccc3ccccc3c2O)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.296 kcal/mol`** (conformations : `-10.308` / `-10.285` kcal/mol)
- Dispersion inter-conformations : `0.023 kcal/mol`
- Nouveaute : Tanimoto max `0.2203` · QED `0.7103`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 248.32` · `AlogP = 4.44` · `QED = 0.71` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`24 nM`** |

> Hors-cible le plus puissant : **Polyunsaturated fatty acid 5-lipoxygenase a `24 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122929` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : inhibiteur de la 5-lipoxygenase a `24 nM`.**

`IC50 = 24 nM` sur la 5-lipoxygenase (preparation cytosolique brute). C'est **4 fois** sous le seuil de `100 nM` du projet.

**Troisieme hors-cible de la cascade des eicosanoides releve dans ce vivier.** La 15-PGDH degrade la PGE2 ; or l'amarrage contre sa poche a maintenant selectionne des inhibiteurs nanomolaires de trois enzymes voisines de la meme cascade : la **5-lipoxygenase** (`CHEMBL122929`, `24 nM`, et `CHEMBL123458`, `180 nM`), la **LTA4 hydrolase** (`CHEMBL112522`, `55 nM`, confirmee en sang total a `170 nM`) et les **aldo-ceto-reductases AKR1B1/AKR1B10** (`CHEMBL3318218`, `98` et `20 nM`), dont l'AKR1B1 metabolise elle-meme les prostaglandines.

**Cette convergence se lit dans les deux sens.** D'un cote elle est encourageante : elle suggere que la poche modelisee se comporte reellement comme un tunnel a lipide et non comme une cavite hydrophobe quelconque. De l'autre elle est redoutable : **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour un inhibiteur de 5-LOX ou de LTA4H, sans que la 15-PGDH y soit pour quoi que ce soit.** Je recommande d'ajouter 5-LOX, LTA4H et AKR1B1 au panel de contre-criblage obligatoire du programme — ce sont les hors-cibles dont la confusion avec la cible serait la plus difficile a detecter.

**Sur la structure, une remarque qui vaut au-dela de cette molecule.** C'est un 2-naphtol porteur d'un benzyle — un phenol etendu, `cLogP = 4.44`, `MW = 248.3`, aucun azote. Les naphtols et les phenols etendus sont des inhibiteurs de lipoxygenase par deux mecanismes simultanes : la chelation du fer non hemique du site actif et la reduction directe du radical lipidique. **Ce second mecanisme est une activite redox, donc non specifique par nature** : la molecule est susceptible de reduire d'autres especes radicalaires et d'interferer avec les dosages d'oxydoreductases — dont celui de la 15-PGDH, qui suit l'apparition du NADH.

Je recommande donc, pour cette molecule comme pour les autres naphtols du vivier (la sous-serie menee par `CHEMBL122991` en compte 8), un dosage 15-PGDH en format orthogonal, par detection du produit plutot que par suivi du cofacteur.

Trois mesures seulement au dossier, dispersion inter-conformations de `0.023 kcal/mol` — l'un des scores les plus reproductibles du vivier.

**Rappel de contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`. S'y ajoutent 17 coumarines (dont 8 inhibitrices nanomolaires de la MAO-B, 8 sur 8 testees) et 10 tetrahydropyridines de type MPTP.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*