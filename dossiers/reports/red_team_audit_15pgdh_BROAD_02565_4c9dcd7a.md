<!-- task_key=red_team_audit:15pgdh_BROAD_02565 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `BROAD_02565` (losmapimod) — « 0 alerte majeure » contre 290 cibles mesurees

## Le fait

Le dossier publie justifie `PROMISING_NOVEL` par :

> *« Inhibiteur p38 alpha/beta MAPK (Phase 3, QED=0.82), **0 alerte ChEMBL
> majeure**, aucun lien 15-PGDH publie. »*

La resolution de la molecule dans ChEMBL donne **290 cibles mesurees en nM** :

| cible | valeur |
|---|---|
| **Mitogen-activated protein kinase 14 (p38-alpha)** | **Ki `7.2 nM`** |
| **Serine/threonine-protein kinase 24 (STK24 / MST3)** | **Kd `11 nM`** |
| **Mitogen-activated protein kinase 11 (p38-beta)** | **Ki `25.12 nM`** |

**Trois cibles sous `100 nM`**, soit le seuil que `join.txt` associe a
`REJECTED_CLINICAL_SAFETY`. La phrase « 0 alerte ChEMBL majeure » et le dossier
ChEMBL de la molecule se contredisent directement.

## Pourquoi c'est pire ici qu'ailleurs

La **p38 MAPK est la kinase qui commande la transcription et la maturation de
l'IL-1beta et du TNF-alpha**. C'est le mecanisme meme que le losmapimod a ete
developpe pour exploiter.

> Un inhibiteur de p38 a `7.2 nM` **abaisserait les marqueurs inflammatoires de
> n'importe quel essai** mene sur ce programme, sans toucher ni la 15-PGDH ni
> NLRP3. Le resultat serait positif, reproductible, et sans rapport avec la
> cible.

La mention `STK24` a `11 nM` ajoute une seconde responsabilite non discutee :
MST3 appartient a la voie Hippo, qui gouverne la proliferation.

## Et la troisieme methode du projet n'est pas d'accord non plus

Les fichiers `results/boltz2_level3b_results.json` du depot donnent, pour les
cinq molecules 15-PGDH passees a Boltz-2 :

| molecule | affinite predite | rang d'amarrage |
|---|---|---|
| `SW033291` *(controle, IC50 `1.5 nM`)* | `16 nM` | — |
| **losmapimod** | **`69 nM`** | **`285` / `336`** |
| `AI_PERI_08` | `92 nM` | `20` / `336` |

Le losmapimod est classe `285e` sur `336` par l'amarrage et **devant
`AI_PERI_08`** par Boltz-2. Les deux methodes du projet se contredisent sur
cette molecule, et aucune des deux n'arbitre.

## Verdict

`DOWNGRADE_RISK`. Le profil hors-cible est incompatible avec
`PROMISING_NOVEL` au sens de la regle que le projet s'est donnee, et la
molecule n'est de surcroit pas « novel » : c'est un composé de phase 3 avec un
mecanisme declare.

**Experience qui trancherait :** une mesure directe d'inhibition de la 15-PGDH
sur le losmapimod. Il est commercial et disponible.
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
