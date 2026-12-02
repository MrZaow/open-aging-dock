## Une mesure micromolaire sur une cible que ChEMBL ne nomme pas

| cible | valeur |
|---|---|
| *(champ `target_pref_name` non renseigne)* | 5 000 nM |

### Le probleme de fond

On ne peut pas evaluer une responsabilite qu'on ne peut pas nommer. Le champ
cible est vide, la valeur est micromolaire, et la description d'essai est elle
aussi absente.

C'est la troisieme fois dans ce rapport que je rencontre ce cas : une mesure
existe, elle est enregistree, et elle est inexploitable parce que les champs
d'annotation sont vides. Le contre-criblage du projet, lui, la compterait comme
une cible — ce qui est pire que de l'ignorer.

### Signalements

- Alerte BRENK `beta-keto/anhydride`.
- Deux mesures seulement dans ChEMBL, **zero article PubMed**.
- Squelette thiadiazole-carboxamide porte sur un systeme tetracyclique fusionne
  avec lactame, proche de `CHEMBL61952` et `CHEMBL60499` du meme lot.

### Ce qu'il faudrait

Remonter au document ChEMBL (`document_chembl_id`) pour retrouver l'essai. Une
requete.
### Annexe — cette molecule appartient a une serie presente dans le meme lot

Plusieurs membres du meme squelette de Murcko figurent parmi les 40 candidats
de cette vague. Ils partagent la meme pharmacologie et sont separes par des
ecarts de score inferieurs au bruit inter-conformations que j'ai mesure sur ce
jeu de donnees (0.425 kcal/mol mediane).

Le classement ne les distingue donc pas : ce qui les distingue est leur
chimie, et elle est commune.

### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
