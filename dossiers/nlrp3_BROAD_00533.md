## AZD3839 — un inhibiteur de BACE, classe abandonnee pour aggravation cognitive

`BROAD_00533` est **AZD3839** (AstraZeneca), resolu en `CHEMBL2177913`,
55 mesures.

| cible | IC50 |
|---|---|
| Beta-secretase 1 (BACE1) | **0.6 nM** |
| Beta-secretase 2 (BACE2) | **0.9 nM** |
| BACE1 (second essai) | 51 nM |
| canal potassique (hERG-like) | 4 800 nM |

### Le probleme n'est pas la puissance, c'est l'histoire clinique de la classe

Les inhibiteurs de BACE1 ont fait l'objet d'un des echecs les mieux documentes
de la pharmacologie recente : plusieurs essais de Phase 3 ont ete arretes non
pour inefficacite seule mais pour **aggravation cognitive mesurable** dans le
bras traite. L'absence de selectivite BACE1/BACE2 — ici 0.6 contre 0.9 nM,
soit aucune — aggrave le probleme, BACE2 ayant des substrats distincts.

Pour un programme qui vise des interventions longues sur une population agee,
une molecule de cette classe est inacceptable independamment de son affinite
pour NLRP3.

### Note sur le score

`-10.828 kcal/mol`, deuxieme du lot. Le classement d'amarrage place donc en
seconde position une molecule dont la pharmacologie connue est redhibitoire.
C'est l'illustration la plus directe de ce que le criblage ne voit pas.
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
