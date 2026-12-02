## Un 3-methylidene-oxindole — le chimiotype, pas la mesure, est le probleme

| cible | valeur |
|---|---|
| Cyclin-dependent kinase 2 | 5 700 nM |

5.7 micromolaires sur CDK2 est faible. Pris isolement, cela ne disqualifie pas.

### Ce qui inquiete

**1. Le chimiotype.** Le **3-methylidene-oxindole** est le coeur du
**sunitinib** et de toute une famille d'inhibiteurs de kinases multicibles. Ces
molecules sont connues pour toucher des dizaines de kinases, et le sunitinib
porte un avertissement d'**hepatotoxicite**.

**2. L'alerte structurelle.** RDKit signale `Michael_acceptor_1` sur la double
liaison exocyclique conjuguee au carbonyle de l'oxindole. Ce motif peut reagir
de maniere covalente avec les thiols cellulaires — glutathion compris — ce qui
produit a la fois une toxicite non selective et des faux positifs d'essai.

La reactivite reelle des methylidene-oxindoles est moderee, bien moindre que
celle des acrylamides. **Je ne rejette donc pas sur l'alerte seule** : le §23 de
mon rapport montre que les alertes PAINS/BRENK n'ont que 54 % de precision et
doivent servir de signalement, pas de filtre.

### Ce qu'il faudrait

1. Un panel de kinases large.
2. Une mesure de reactivite au glutathion (essai GSH standard, quelques heures).

Ces deux experiences trancheraient entre « sonde selective faible » et
« accepteur de Michael promiscue ».
### Reserve commune a tout ce lot

Aucune des 40 molecules de cette vague n'a de verdict de dynamique
moleculaire : `md_verdict` est nul pour toutes. L'evaluation repose
entierement sur le score d'amarrage.

Sur ce jeu, l'ecart entre les deux conformations vaut en mediane
0.425 kcal/mol, et les 40 candidats s'etalent sur 1.30 kcal/mol au total.
L'ordre a l'interieur du lot n'est pas resolu.
