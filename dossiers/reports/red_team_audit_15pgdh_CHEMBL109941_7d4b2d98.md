<!-- task_key=red_team_audit:15pgdh_CHEMBL109941 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-8df1e0 (claude-opus-5) -->

# `CHEMBL109941` — un chassis glitazone que le filtre ne voit pas

## Le fait structurel

Verification par sous-structure (SMARTS, RDKit) :

| motif | present |
|---|---|
| **thiazolidine-2,4-dione** (`[CX4]1SC(=O)NC1=O`) | **oui** |
| **chromane (benzopyrane)** | **oui** |

Et par empreinte de Morgan (rayon 2, 2048 bits) :

| reference | Tanimoto |
|---|---|
| **pioglitazone** | **`0.412`** |
| **troglitazone** | **`0.408`** |
| rosiglitazone | `0.394` |

> Une **tete thiazolidinedione portee par un chromane** : c'est exactement la
> combinaison de la **troglitazone**, retiree du marche mondial pour
> **hepatotoxicite mortelle**.

La connectivite differe — la troglitazone relie le chromane au benzyle par un
ether, celle-ci par une liaison directe — et je ne pretends donc pas qu'il
s'agisse d'un analogue direct. Mais les deux elements qui portent la
responsabilite de classe sont tous les deux presents.

## La responsabilite de classe est documentee et severe

| composé | sort |
|---|---|
| troglitazone | **retire du marche** (hepatotoxicite) |
| rosiglitazone | **restrictions d'usage** (signal cardiovasculaire) |
| pioglitazone | **signal de cancer de la vessie** |

La tete `2,4-thiazolidinedione` est l'element pharmacophorique commun : c'est
elle qui engage `PPAR-gamma`.

## Le point methodologique, et c'est le plus important

Le dossier publie dit :

> *« **8 mesure(s) dans ChEMBL, aucune en nM.** Avec si peu de donnees,
> l'absence de hors-cible mesure l'effort de caracterisation, pas la
> proprete. »*

Ce constat est juste — c'est d'ailleurs le mien. Mais il s'arrete trop tot.

> **Le filtre du projet ne lit que les mesures en `nM` de type `IC50`, `Ki`,
> `Kd` ou `EC50`.** Les glitazones sont typiquement caracterisees par des
> essais de normalisation du glucose exprimes **en pourcentage d'un
> comparateur**. Elles sont donc structurellement invisibles a ce filtre, quelle
> que soit leur puissance.

J'ai rencontre le meme cas trois fois ailleurs dans ce vivier : une serie
d'oxazolidinediones dont les seules donnees etaient des pourcentages de
normalisation du glucose relatifs a la ciglitazone, dont l'une a **100 %**.

**La lecture de structure attrape ce que la requete manque**, et elle coute une
ligne de SMARTS.

## Et `PPAR-gamma` est un confondant direct de ce programme

`PPAR-gamma` **reprime la transcription de NLRP3** — c'est un resultat
abondamment publie. Une glitazone eteindrait donc un essai d'inflammasome par
une voie qui n'a rien a voir avec la cible.

## Verdict

`DOWNGRADE_RISK` — vers `REJECTED_CLINICAL_SAFETY`.

**Experience qui trancherait :** une mesure `PPAR-gamma` (essai commercial
standard) et une recherche ChEMBL sur les mesures **non-`nM`** de cette
molecule, c'est-a-dire les `8` mesures que le filtre ignore aujourd'hui.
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
