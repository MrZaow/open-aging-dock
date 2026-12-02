## Baloxavir — un chelateur de magnesium dans une poche a nucleotide

`BROAD_00575` est le **baloxavir** (Xofluza), resolu en `CHEMBL4297215` :
173 mesures, mecanisme declare « Polymerase acidic protein inhibitor ».

| cible | valeur |
|---|---|
| Polymerase acidic protein (PA) | **IC50 1 nM** |
| Influenza A | EC50 0.9 nM |
| Influenza B | EC50 2.02 nM |

### Pourquoi je ne rejette pas

Toutes les cibles mesurees sont **virales**. Il n'y a pas de responsabilite
pharmacologique humaine documentee dans ces 173 mesures, et la molecule est
approuvee, ce qui donne un dossier de securite reel. C'est, en principe, un
bon profil de repositionnement.

### Pourquoi je ne valide pas non plus

Le baloxavir inhibe l'endonuclease PA **en chelatant les deux ions Mg2+ de son
site actif**. Ce mode d'action n'est pas selectif d'une proteine : il est
selectif d'une **geometrie de site metallique nucleotidique**.

Or la poche NLRP3 modelisee ici **lie l'ADP** — les fichiers de dynamique du
projet mentionnent explicitement `cofactor_retained: ADP`. Et la seconde cible
du programme, la 15-PGDH, est **NAD+-dependante**.

> Un chelateur de metal divalent qui marque bien dans un site a nucleotide est
> le faux positif le plus classique de l'amarrage. Ici le pharmacophore et la
> poche sont precisement de ce type.

### Ce qu'il faudrait pour trancher

1. Verifier si la pose d'amarrage coordonne un metal ou occupe le site ADP.
   Le projet publie les poses `.pdbqt` : la verification est immediate et ne
   coute rien.
2. Noter que le **baloxavir marboxil** est une prodrogue esterifiee et que
   l'espece active est le **baloxavir acide**. Il faut verifier laquelle a ete
   amarree ; la difference change la charge et la geometrie de chelation.

### Signalement de procedure

Cette molecule est un **antiviral approuve de Phase 3** que le contre-criblage
du projet a rendu avec **0 mesure**.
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
