## Une valeur sous le seuil, mais sur une lignee cellulaire, pas sur une cible

| « cible » | valeur |
|---|---|
| **A549** *(lignee d'adenocarcinome pulmonaire)* | **440 nM** |

### Le point methodologique

440 nM est **sous le seuil de 1000 nM** et au-dessus de celui de 100 nM, mais
la question n'est pas la : **`A549` n'est pas une proteine**. C'est une lignee
cellulaire, et la mesure est une inhibition de croissance.

> Le contre-criblage du projet traite les deux de la meme maniere. Il range
> `A549` dans le champ `target_pref_name` a cote de `Protein kinase C theta`.
> Une cytotoxicite cellulaire et une affinite enzymatique sont pourtant des
> grandeurs incomparables.

Dans un sens, une cytotoxicite a 440 nM est **plus** preoccupante qu'une
affinite de 440 nM sur une cible definie : elle traduit un effet sur la
viabilite sans mecanisme identifie.

### Pourquoi je ne rejette pas

Une seule lignee. Le dossier `CHEMBL42038` du meme lot montre ce a quoi
ressemble une vraie cytotoxicite pan-lignees : sept tissus entre 210 et 790 nM.
Ici il n'y a qu'un point, et une activite sur A549 seule peut tout aussi bien
etre une selectivite.

### Ce qu'il faudrait

Trois a cinq lignees supplementaires de tissus differents. Si la valeur est
constante, c'est un poison general ; si elle varie d'un facteur 20, c'est une
cible.

### Correctif suggere au projet

Separer dans le contre-criblage les mesures sur **proteine** des mesures sur
**lignee cellulaire**. Le champ `target_type` de ChEMBL le donne deja.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
