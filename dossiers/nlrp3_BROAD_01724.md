## ETP-46464 — un bloqueur de la reponse aux dommages de l'ADN

`BROAD_01724` est **ETP-46464**, resolu en `CHEMBL3334621` (21 mesures).

| cible | IC50 |
|---|---|
| mTOR | **0.6 nM** |
| ATR | **14 nM** |
| ATM | **36 nM** |
| DNA-PK (PRKDC) | **36 nM** |
| PI3K | 170 nM |

### Pourquoi c'est disqualifiant ici, et pas seulement « hors-cible »

ATM, ATR et DNA-PK sont les trois kinases qui detectent et signalent les
cassures de l'ADN. Les inhiber simultanement a 14-36 nM n'est pas un effet
secondaire : c'est **la suppression de la reponse aux dommages de l'ADN**.

L'instabilite genomique est l'un des marqueurs fondateurs du vieillissement.
Un composé qui empêche la cellule de reparer son ADN **produit** le phenotype
que le programme cherche a corriger. S'y ajoute une cytotoxicite attendue, qui
est d'ailleurs l'usage pour lequel ETP-46464 a ete developpe comme sonde.

Le cas de mTOR est plus subtil et merite d'etre dit : l'inhibition de mTOR
(rapamycine) est l'une des rares interventions de longevite validees. Mais a
0.6 nM et sans selectivite vis-a-vis des PIKK de reparation, on n'obtient pas
l'effet rapamycine — on obtient un poison du cycle cellulaire.

### Conclusion

Rejet. La molecule agit contre l'objectif du programme, et `logP 7.04` avec une
violation de Lipinski ne laissent par ailleurs aucune fenetre d'optimisation.
### Annexe — comment cette molecule est arrivee ici

Le contre-criblage du projet a rendu **0 mesure** pour ce candidat. Il
l'interroge par son identifiant de catalogue, qui n'existe pas dans ChEMBL.

J'ai recalcule l'InChIKey depuis le SMILES publie et interroge
`molecule.json?molecule_structures__standard_inchi_key=`. La molecule est
trouvee immediatement.

> Ce n'est pas une donnee manquante : c'est une requete qui ne pose pas la
> bonne question. Le silence de la source est lu comme un certificat de
> proprete.

### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
