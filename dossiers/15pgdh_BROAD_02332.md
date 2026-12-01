# Audit IA — `JNJ-16259685` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02332` · BroadHub `BROAD_02332`
- **Molecule** : `JNJ-16259685` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `QOTAQTRFJWLFCR-XFHMXUHZSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.123 kcal/mol`** (`-10.483` / `-9.762`)
- Dispersion inter-conformations : `0.721 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2237` · QED `0.8019`
- Contacts de poche : `13` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL174588`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 159 mesures, 9 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL174588`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Metabotropic glutamate receptor 1 | *Homo sapiens* | `Ki` | **`0.34 nM`** |
| Metabotropic glutamate receptor 1 | *Rattus norvegicus* | `IC50` | **`3 nM`** |
| Homo sapiens | *Homo sapiens* | `IC50` | **`73 nM`** |
| Cytochrome P450 3A4 | *Homo sapiens* | `Potency` | `5011.9 nM` |
| Cellular tumor antigen p53 | *Homo sapiens* | `Potency` | `10000 nM` |
| Adhesion G-protein coupled receptor F1 | *Homo sapiens* | `IC50` | `10000 nM` |
| Free fatty acid receptor 4 | *Homo sapiens* | `IC50` | `10000 nM` |
| Survival motor neuron protein | *Homo sapiens* | `Potency` | `12589.3 nM` |
| Mitogen-activated protein kinase 1 | *Homo sapiens* | `Potency` | `39810.7 nM` |

> **3 cible(s) sous le seuil de `100 nM` du projet** sur 9 quantifiees. La plus puissante : Metabotropic glutamate receptor 1 a **`0.34 nM`**.

## 4. Analyse

**Antagoniste mGluR1 a `0.34 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL174588`. **159 mesures, 9 cibles quantifiees, 3 sous le seuil** : recepteur metabotropique du glutamate 1 `Ki = 0.34 nM` et `IC50 = 3 nM` (deux formats), plus une `IC50` cellulaire a `73 nM`. Le JNJ-16259685 est l'antagoniste mGluR1 de reference en pharmacologie experimentale.

`0.34 nM` est **294 fois** sous le seuil de `100 nM` du projet. La concordance entre liaison (`0.34 nM`), fonction (`3 nM`) et cellule (`73 nM`) etablit une pharmacologie entierement caracterisee.

**Pourquoi c'est disqualifiant.** Le mGluR1 est un recepteur glutamatergique central, particulierement dense dans le cervelet, ou il gouverne la depression a long terme des synapses des fibres parallèles. **Son blocage produit une ataxie et des troubles de la coordination motrice**, effet documente et a la cible — donc non contournable par optimisation de selectivite. Chez des sujets ages, une atteinte de la coordination se traduit directement en chutes et en fractures, c'est-a-dire en l'inverse exact de l'objectif fonctionnel d'un programme contre la fragilite.

**C'est le deuxieme candidat glutamatergique metabotropique du projet**, apres `ADX-47273` (modulateur allosterique positif de mGluR5, `EC50 = 55 nM`), lui aussi declare `0 mesure` par le contre-criblage. S'y ajoutent les quelque trente antagonistes NMDA NR2B du vivier, dont les valeurs mesurees vont de `3.16 nM` (radiprodil) a `1100 nM`. **La pharmacologie glutamatergique est, apres la pharmacologie aminergique, la plus representee de ce criblage.**

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

J'ai compare trois methodes de resolution sur les 32 candidats BroadHub que j'ai traites dans ce projet :

| Methode | Resultat |
|---|---|
| par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe (flubendazole, A-674563, BIBR-1532 : aucun resultat) |
| par **similarite** de SMILES | echoue silencieusement : `0` voisin a 90 % pour un medicament commercialise |
| par **InChIKey exact**, recalcule localement depuis le SMILES | **resout tous les cas ou la molecule existe dans la base** |

**La methode change le verdict, pas seulement la commodite.** Le radiprodil en est la preuve : la recherche par nom rend une entree de Tanimoto `1.000` **sans aucune mesure**, et seul l'InChIKey retrouve celle qui porte les 43 mesures et le NR2B a `3.162 nM`.

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline). Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire.*