# Audit IA — `BMS-626531` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00743` · BroadHub `BROAD_00743`
- **Molecule** : `BMS-626531` · phase annoncee : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `ZZZJRULMCGMYRH-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.793 kcal/mol`** (`-9.83` / `-9.756`)
- Dispersion inter-conformations : `0.074 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.3171` · QED `0.6229`
- Contacts de poche : `15` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2401979`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 13 mesures, 3 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mitogen-activated protein kinase 14 | *Homo sapiens* | `Kd` | **`3.3 nM`** |
| Mitogen-activated protein kinase 11 | *Homo sapiens* | `IC50` | **`4 nM`** |
| MAP kinase p38 | *Homo sapiens* | `IC50` | **`50 nM`** |

> **3 cible(s) sous le seuil de `100 nM`** sur 3 quantifiees. La plus puissante : Mitogen-activated protein kinase 14 a **`3.3 nM`**.

## 4. Analyse

**Le troisieme inhibiteur de p38 du vivier, et le plus puissant.**

Identite confirmee par InChIKey exact : `CHEMBL2401979` (entree sans nom enregistre). **13 mesures, 3 cibles quantifiees, les 3 sous `100 nM`** : **p38-alpha (MAPK14) `Kd = 3.3 nM`**, **p38-beta (MAPK11) `IC50 = 4 nM`** et une entree `MAP kinase p38` a `50 nM`. **Les trois mesures portent sur la meme famille : c'est un inhibiteur de p38 pur.**

**L'anti-efficacite est frontale pour la cible 15-PGDH.** La voie p38 est **requise pour la differenciation myogenique** : 114 articles croisent `p38` et `myogenic differentiation`, et la sortie du cycle des myoblastes vers la fusion en myotubes en depend. **L'inhibition de la 15-PGDH vise a relancer la regeneration musculaire ; un inhibiteur de p38-alpha a `3.3 nM` bloque l'etape terminale de cette regeneration.** Le candidat et sa cible travaillent en sens contraire.

**Le confondant inflammatoire s'y ajoute.** La voie p38/MK2 commande la production des cytokines inflammatoires : tout effet anti-inflammatoire observe serait attribue a p38, pas a la PGE2.

**Un point sur le petit nombre de mesures.** Avec 13 mesures seulement, ce candidat ressemble a une molecule peu caracterisee. **Il ne l'est pas : les 13 mesures disent exactement ce qu'il est.** C'est le troisieme cas de ce type dans mes audits, apres le lifirafenib (17 mesures) et l'AZ960 (46 mesures). **Le volume de donnees ChEMBL n'est pas un indicateur de risque, et un pipeline qui s'en servirait comme proxy se tromperait systematiquement.**

**Troisieme inhibiteur de p38 du vivier**, apres le **losmapimod** (phase 3, p38-alpha `7.2 nM`) et le **VX-702** (phase 2, MK2 `0.3 nM`), tous deux egalement declares `0 mesure`.

## Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683` ; recepteur EP2 indispensable aux cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id` ; les candidats BroadHub n'en ont pas, et sont donc **tous declares `0 mesure`**. Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` **avec repli sur le premier bloc de la cle** si la stereochimie n'est pas appariee, lire les bioactivites avec `parent_molecule_chembl_id`, **et interroger aussi `mechanism.json`**, qui contient la pharmacologie declaree absente des tables d'activites. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*