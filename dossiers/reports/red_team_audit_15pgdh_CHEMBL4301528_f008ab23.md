<!-- task_key=red_team_audit:15pgdh_CHEMBL4301528 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL4301528` — la meme molecule, deux cibles, deux verdicts contradictoires

## Le fait

Cette molecule figure dans **les deux viviers** du projet.

| | `15pgdh_CHEMBL4301528` | `nlrp3_CHEMBL4301528` |
|---|---|---|
| verdict | **`UNCERTAIN_NEEDS_DATA`** | **`REJECTED_CLINICAL_SAFETY`** |
| donnees ChEMBL retenues | *« aucune donnee ChEMBL ni PubMed »* | **`CaSR IC50 9.7 nM`**, `EC50 430 nM` |

Le dossier 15-PGDH, que j'ai moi-meme rendu, dit :

> *« Candidat sans aucune donnee ChEMBL ni PubMed, 2e au classement
> d'amarrage. Mais RDKit y confirme le pharmacophore du **cinacalcet** a un
> Tanimoto de **0.46**, au-dessus du seuil de nouveaute de 0,40 du projet, qui
> ne compare qu'aux actifs 15-PGDH. »*

L'audit NLRP3, rendu le meme jour apres resolution par InChIKey, a **confirme
l'hypothese par la mesure** :

| cible | valeur |
|---|---|
| **Extracellular calcium-sensing receptor (CaSR)** | **`9.7 nM` (IC50)** |
| CaSR | `430 nM` (EC50) |

Le cinacalcet est precisement un modulateur du `CaSR`. La prediction
structurelle a `0.46` etait juste, et elle est desormais mesuree.

## Le defaut de protocole, et il est structurel

> **Le meme composé porte deux verdicts opposes, non parce que la cible change
> quelque chose a sa pharmacologie, mais parce que les deux audits ont ete
> rendus a des moments differents et ne communiquent pas.**

Sur les `6` molecules presentes dans les deux viviers, `5` ont ete auditees sous
les deux cibles. **`1` sur `5` porte des verdicts divergents** — celle-ci. Et
la divergence ne vient d'aucune propriete de la molecule : elle vient de ce
qu'un contre-criblage effectue sous une cible **n'est pas propage a l'autre**.

Les `nM` d'une molecule ne dependent pas de la cible pour laquelle on
l'evalue. **Le resultat devrait etre attache au composé, pas a la ligne
d'audit.**

## Pourquoi `9.7 nM` disqualifie aussi sous 15-PGDH

Le `CaSR` gouverne la secretion de parathormone et l'homeostasie calcique — un
axe endocrinien dont le dereglement est dangereux chez le sujet age, et que le
cinacalcet exploite au prix d'hypocalcemies.

S'ajoutent `logP 5.79` et une violation de Lipinski.

Et la dynamique ne compense pas : `md_ps = 50`, **`1` replicat**, `md_rmsd_std`
nul — aucune marge calculable.

## Verdict

`DOWNGRADE_RISK` — vers `REJECTED_CLINICAL_SAFETY`, pour aligner le dossier
15-PGDH sur la mesure deja etablie sous NLRP3.

**Correctif de protocole, et il vaut plus que ce dossier :** indexer les
resultats de contre-criblage par **InChIKey de composé**, et non par
identifiant de candidat. Une molecule resolue une fois devrait l'etre pour
toutes les cibles ou elle apparait.
---

## Annexe — comment je calcule la marge du verdict de dynamique moleculaire

Le seuil de passage est `RMSD moyen < 3.0 A`. Avec `n` replicats et un
ecart-type publie `s`, l'erreur-type de la moyenne vaut `s / sqrt(n)`, et la
probabilite que la vraie moyenne depasse le seuil se lit sur une loi de Student
a `n-1` degres de liberte.

Ce calcul n'exige aucune donnee nouvelle : le projet publie deja `md_rmsd_std_A`
et `md_replicates`. Il ne les utilise simplement pas dans le verdict.

Un run **unique de 50 ps** (`md_replicates = 1`) n'a pas d'ecart-type du tout :
sa marge est par construction incalculable, et le verdict qui en decoule est
une valeur ponctuelle presentee comme une conclusion.
