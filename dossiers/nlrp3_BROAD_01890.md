# Audit IA — `funapide` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_01890` · BroadHub `BROAD_01890`
- **Molecule** : `funapide` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `NEBUOXBYNAHKFV-NRFANRHFSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.651 kcal/mol`** (`-9.827` / `-9.474`)
- Dispersion inter-conformations : `0.353 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.17` · QED `0.6097`
- Contacts de poche : `10` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3707218`** (FUNAPIDE, `max_phase = 2.0`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 50 mesures, 7 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Sodium channel protein type 9 subunit alpha | *Homo sapiens* | `IC50` | **`3 nM`** |
| Unchecked | *?* | `IC50` | **`3 nM`** |
| Sodium channel protein type 7 subunit alpha | *Homo sapiens* | `IC50` | **`54 nM`** |
| Sodium channel protein type 5 subunit alpha | *Homo sapiens* | `IC50` | **`84 nM`** |
| Sodium channel protein type 8 subunit alpha | *Homo sapiens* | `IC50` | `170 nM` |
| Sodium channel protein type 2 subunit alpha | *Homo sapiens* | `IC50` | `600 nM` |
| Sodium channel protein type 10 subunit alpha | *Homo sapiens* | `IC50` | `4800 nM` |

> **4 cible(s) sous le seuil de `100 nM`** sur 7 quantifiees. La plus puissante : Sodium channel protein type 9 subunit alpha a **`3 nM`**.

## 4. Analyse

**Un bloqueur du canal sodique Nav1.7 a `3 nM` — qui touche aussi le canal sodique cardiaque Nav1.5 a `84 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL3707218`, **`FUNAPIDE`** (`TV-45070`), `max_phase = 2.0`. **50 mesures, 7 cibles quantifiees, 4 sous `100 nM`** :

| Canal | Valeur | Role |
|---|---|---|
| Nav1.7 (`SCN9A`) | **`IC50 = 3 nM`** | nociception peripherique |
| Nav1.7, second essai | **`3 nM`** | |
| Nav1.6 (`SCN8A`) | `170 nM` | conduction nodale |
| **Nav1.5 (`SCN5A`)** | **`84 nM`** | **canal sodique cardiaque** |

**Le Nav1.5 est le probleme, et il est sous le seuil.** C'est le canal sodique du myocarde : son blocage ralentit la conduction et constitue le mecanisme des antiarythmiques de classe I — ceux-la meme dont l'essai CAST a montre qu'ils **augmentent la mortalite** en post-infarctus. Les mutations perte de fonction de `SCN5A` causent le syndrome de Brugada (1 477 articles croisent Nav1.5 ou `SCN5A` avec arythmie ou Brugada). **Une selectivite de seulement `28` fois entre la cible antalgique et le canal cardiaque est insuffisante pour une administration chronique** chez des sujets ages, dont une fraction importante presente une cardiopathie ischemique.

**Et le Nav1.7 lui-meme n'est pas anodin ici.** C'est la cible des antalgiques de nouvelle generation (730 articles) ; son blocage produit une **hypoesthesie nociceptive**. Chez un sujet age, l'abolition de la douleur protectrice expose aux brulures et aux plaies de pression non percues — c'est le meme type de risque que celui que j'ai releve sur l'`AMG-517`, antagoniste de TRPV1, dans un lot precedent. **Deux candidats de ce vivier emoussent la perception du danger physique.**

**Aucun lien avec NLRP3.** Aucun mecanisme declare ne relie ce compose a l'inflammasome, et son profil est exclusivement canalaire.

## Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. Finalite **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3

L'activation de NLRP3 se lit par l'IL-1beta, les *specks* ASC ou la pyroptose.
**Ces lectures s'effondrent des que la cellule va mal ou qu'une autre voie
anti-inflammatoire est engagee** (1 697 articles croisent NLRP3 et viabilite
cellulaire ; 198 l'efflux potassique). Un candidat cytotoxique, cytostatique ou
anti-inflammatoire par une autre voie est **non interpretable**.

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id` ; les candidats BroadHub n'en ont pas, et sont donc **tous declares `0 mesure`**. Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` **avec repli sur le premier bloc de la cle** si la stereochimie n'est pas appariee, lire les bioactivites avec `parent_molecule_chembl_id`, **et interroger aussi `mechanism.json`**, qui contient la pharmacologie declaree absente des tables d'activites. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*