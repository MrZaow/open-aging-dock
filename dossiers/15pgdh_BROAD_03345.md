# Audit IA — `PF-04937319` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_03345` · BroadHub `BROAD_03345`
- **Molecule** : `PF-04937319` · phase annoncee par la file : `Phase 2`
- **InChIKey recalcule depuis le SMILES** : `MASKQITXHVYVFL-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.88 kcal/mol`** (`-9.453` / `-10.307`)
- Dispersion inter-conformations : `0.854 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1839` · QED `0.5091`
- Contacts de poche : `15` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2165615`** (NERIGLIATIN, `max_phase = 2.0`)

## 3. Bioactivites — 72 mesures, 3 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2165615`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Hexokinase-4 | *Homo sapiens* | `EC50` | `174 nM` |
| Hexokinase-4 | *Rattus norvegicus* | `EC50` | `407 nM` |
| INS1(832/13) | *Rattus norvegicus* | `EC50` | `2150 nM` |

> **Aucune activite sous `100 nM`.** La plus puissante : Hexokinase-4 a `174 nM`.

## 4. Analyse

**Zero cible sous `100 nM` : le candidat passe tous les filtres. Son `EC50` de `174 nM` sur la glucokinase est pourtant une activite pharmacologique pleine, et ce compose a ete administre a l'homme en phase 2.**

Identite confirmee par InChIKey exact : `CHEMBL2165615`, **`NERIGLIATIN`** (`PF-04937319`), **`max_phase = 2.0`**. **72 mesures, 3 cibles quantifiees, aucune sous `100 nM`** : **hexokinase-4, c'est-a-dire la glucokinase, `EC50 = 174 nM` et `407 nM`**, et la lignee de cellules beta INS1 a `2 150 nM`.

**C'est un cas limite, et c'est pour cela qu'il importe.** Le seuil de `100 nM` est une convention commode, pas une frontiere biologique. **Un activateur de glucokinase a `174 nM` est pleinement actif aux concentrations plasmatiques atteintes en clinique** — c'est d'ailleurs a cette puissance qu'il a ete porte jusqu'en phase 2 chez des patients diabetiques (8 articles PubMed le nomment). **Le filtre ne le voit pas parce que `174 > 100`, et pour aucune autre raison.**

**Pourquoi le rejeter malgre un profil formellement propre.**

**1. C'est un activateur, pas un inhibiteur.** Ni l'amarrage, qui score une affinite de poche, ni le contre-criblage, qui lit une valeur, ne distinguent un agoniste d'un antagoniste. C'est le deuxieme cas de ce type que je releve apres l'`AMG-837`, agoniste du FFAR1. **Un activateur enzymatique nanomolaire a des consequences physiologiques opposees a celles d'un inhibiteur, et le pipeline les traite identiquement.**

**2. Le risque de classe est l'hypoglycemie.** Les activateurs de glucokinase abaissent le seuil glycemique de secretion d'insuline : 53 articles croisent `glucokinase activator` et hypoglycemie. **Chez des sujets ages traites en prevention chronique, l'hypoglycemie est un facteur direct de chutes, de confusion et de mortalite** — soit precisement les evenements qu'un programme de longevite cherche a eviter. La classe porte aussi une elevation des triglycerides et une steatose hepatique (10 articles).

**3. Le confondant metabolique.** Modifier la glycemie et la secretion d'insuline dans un programme ou la signalisation insuline / IGF-1 est un determinant reconnu de la longevite rendrait **tout benefice observe inattribuable** a l'inhibition de la 15-PGDH.

**Recommandation de seuil.** Je recommande de remplacer le seuil unique de `100 nM` par deux seuils : `100 nM` pour declencher un rejet automatique, et **`1 uM` pour declencher un examen manuel**. Ce candidat, a `174 nM`, est exactement dans la bande que le dispositif actuel ignore.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*