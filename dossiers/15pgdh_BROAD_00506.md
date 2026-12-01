# Audit IA — `AZ-628` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00506` · BroadHub `BROAD_00506`
- **Molecule** : `AZ-628` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `ZGBGPEDJXCYQPH-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.771 kcal/mol`** (`-9.682` / `-9.861`)
- Dispersion inter-conformations : `0.179 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2644` · QED `0.4428`
- Contacts de poche : `16` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2144069`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 462 mesures, 366 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| ACN | *Homo sapiens* | `IC50` | **`0.1009 nM`** |
| Serine/threonine-protein kinase B-raf | *Homo sapiens* | `IC50` | **`0.6 nM`** |
| SH-4 | *Homo sapiens* | `IC50` | **`3.009 nM`** |
| LB2518-MEL | *Homo sapiens* | `IC50` | **`4.758 nM`** |
| A101D | *Homo sapiens* | `IC50` | **`5.819 nM`** |
| HT-144 | *Homo sapiens* | `IC50` | **`6.606 nM`** |
| SIG-M5 | *Homo sapiens* | `IC50` | **`9.455 nM`** |
| DU-4475 | *Homo sapiens* | `IC50` | **`10.23 nM`** |
| OCI-AML2 | *Homo sapiens* | `IC50` | **`17 nM`** |
| COLO-829 | *Homo sapiens* | `IC50` | **`25.65 nM`** |
| PSN1 | *Homo sapiens* | `IC50` | **`27.37 nM`** |
| UACC-257 | *Homo sapiens* | `IC50` | **`27.49 nM`** |

> **22 cible(s) sous le seuil de `100 nM`** sur 366 quantifiees. La plus puissante : ACN a **`0.1009 nM`**.

## 4. Analyse

**B-RAF a `0.6 nM` et vingt-deux cibles sous le seuil : le second inhibiteur de RAF du vivier, avec le meme risque agoniste de classe.**

Identite confirmee par InChIKey exact : `CHEMBL2144069` (entree sans nom enregistre). **462 mesures, 366 cibles quantifiees, 22 sous `100 nM`** : une lignee ACN a `0.1 nM`, **B-RAF `IC50 = 0.6 nM`**, puis une quinzaine de lignees de melanome entre `3` et `30 nM` — la signature d'un inhibiteur de RAF teste sur panel tumoral.

**1. L'activation paradoxale de la voie MAPK.** Les inhibiteurs de RAF induisent, dans les cellules a *RAS* sauvage, une **dimerisation de RAF et une activation paradoxale** de la voie MAPK au lieu de l'inhiber (106 articles croisent inhibiteur de B-RAF et `paradoxical`). La consequence clinique connue en est l'apparition de **keratoacanthomes et de carcinomes epidermoides cutanes secondaires**. **Chez des sujets sains traites en prevention, induire une proliferation epitheliale est inacceptable — et c'est un effet qu'un contre-criblage d'affinites ne peut structurellement pas detecter, puisqu'il s'agit d'un effet agoniste fonctionnel d'une molecule classee comme inhibiteur.**

**2. Vingt-deux cibles sous `100 nM` sur 366 quantifiees.** Ce candidat a ete profile largement, et il n'est pas propre. Le contre-criblage, aveugle a son identifiant BroadHub, perd la totalite de ces 462 mesures.

**Second inhibiteur de RAF du vivier**, apres le **lifirafenib** (B-RAF `23 nM`, phase 1/2) — lui aussi declare `0 mesure`. Deux composes, meme cible, meme risque de classe, tous deux invisibles : **la repetition est le signal.** Je recommande d'ajouter **B-RAF et C-RAF** a une liste d'exclusion dure pour tout programme de prevention, au meme titre que les cibles a risque physiologique connu.

## Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683` ; recepteur EP2 indispensable aux cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id` ; les candidats BroadHub n'en ont pas, et sont donc **tous declares `0 mesure`**. Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` **avec repli sur le premier bloc de la cle** si la stereochimie n'est pas appariee, lire les bioactivites avec `parent_molecule_chembl_id`, **et interroger aussi `mechanism.json`**, qui contient la pharmacologie declaree absente des tables d'activites. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*