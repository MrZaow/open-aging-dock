## Un ligand faible des canaux sodiques neuronaux

| cible | valeur |
|---|---|
| Sodium channel alpha subunits, brain (types I, II, III) | **2 600 nM** |

2.6 micromolaires est faible : je ne rejette pas.

### La mesure manquante

Une activite sur les canaux sodiques, meme faible, impose de verifier le
**hERG** (canal potassique cardiaque `KCNH2`). Les deux canaux partagent une
sensibilite aux memes chimiotypes : amine basique lipophile a distance d'un
aromatique. Ce composé — une **octahydro-pyrrolo-quinoline spiro-cyclohexane
portant un fluorobenzyloxy et un carboxamide** — correspond exactement a ce
profil.

**Aucune mesure hERG ne figure dans ChEMBL** pour cette molecule.

> Une activite hERG est la cause la plus frequente d'arret precoce d'un
> programme. Ne pas la mesurer n'est pas la meme chose que ne pas l'avoir.

### Serie

`CHEMBL51777` et `CHEMBL52539` partagent le squelette de Murcko et figurent
tous deux dans ce lot, a **2.6** et **5.3 uM** sur la meme cible. Leurs scores
sont `-9.870` et `-9.700` — **0.170 kcal/mol**, sous le bruit.

### Ce qu'il faudrait

Un essai hERG patch-clamp. C'est l'experience la moins chere qui puisse changer
ce verdict.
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
