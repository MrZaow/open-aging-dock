## Une molecule connue par un seul resultat, en pourcentage, chez le rat

ChEMBL contient **une** mesure pour cette molecule :

> `HDL-C change = 21 %` — *« Average percentage HDLC change in 6 cholesterol
> cholic acid-fed male rats (versus control) after treatment for 8 days at a
> dose of 100 mg/kg »*

### Ce que cela implique

Une hausse du HDL de 21 % chez le rat place cette molecule dans un **programme
lipidique** : inhibiteur de CETP, agoniste PPAR, ou derive de l'acide
nicotinique. Le QED de 0.86 — le plus eleve des 40 — indique une molecule
soigneusement optimisee, donc issue d'un programme medicinal reel.

Mais **la cible n'est nulle part**, et la seule donnee est :

- **in vivo seulement** — aucune mesure sur enzyme ou recepteur isole ;
- **en pourcentage** — donc hors du champ du filtre du projet, qui ne lit que
  les valeurs en `nM` ;
- **a 100 mg/kg** — une dose elevee, qui ne dit rien de la puissance
  moleculaire.

> Le contre-criblage rend « aucune cible connue ». C'est exact et trompeur a la
> fois : il n'y a pas de cible *enregistree*, mais il y a une **activite
> systemique demontree** a dose ponderale.

### Pourquoi cela compte pour ce programme

Le metabolisme lipidique n'est pas neutre vis-a-vis de l'inflammasome : le
cholesterol cristallin est un **activateur canonique de NLRP3**. Une molecule
qui deplace les lipoproteines modifierait donc l'activite NLRP3 par une voie
indirecte.

### Ce qu'il faudrait

Identifier le programme d'origine (le document ChEMBL de la mesure le donne) et
obtenir la cible moleculaire. Une seule requete.
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
