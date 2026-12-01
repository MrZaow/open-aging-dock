# Audit IA — `NVP-BSK805` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03114` · BroadHub `BROAD_03114`
- **Molecule** : `NVP-BSK805` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `IBPVXAOOVUAOKJ-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.329 kcal/mol`** (`-9.509` / `-9.15`)
- Dispersion inter-conformations : `0.359 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1792` · QED `0.4525`
- Contacts de poche : `8` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1092926`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 57 mesures, 8 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase JAK2 | *Homo sapiens* | `IC50` | **`0.48 nM`** |
| Non-receptor tyrosine-protein kinase TYK2 | *Homo sapiens* | `IC50` | **`10.76 nM`** |
| Tyrosine-protein kinase JAK3 | *Homo sapiens* | `IC50` | **`18.68 nM`** |
| Tyrosine-protein kinase JAK1 | *Homo sapiens* | `IC50` | **`31.63 nM`** |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `IC50` | **`80 nM`** |
| Tyrosine-protein kinase Yes | *Homo sapiens* | `Potency` | `307.5 nM` |
| Unchecked | *?* | `Potency` | `14818 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `29565.9 nM` |

> **5 cible(s) sous le seuil de `100 nM`** sur 8 quantifiees. La plus puissante : Tyrosine-protein kinase JAK2 a **`0.48 nM`**.

## 4. Analyse

**Un inhibiteur pan-JAK : les quatre kinases de la famille sous `35 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL1092926` (entree sans nom enregistre). **57 mesures, 8 cibles quantifiees, 5 sous `100 nM`** :

| Kinase | Valeur |
|---|---|
| JAK2 | **`IC50 = 0.48 nM`** |
| TYK2 | **`10.76 nM`** |
| JAK3 | **`18.68 nM`** |
| JAK1 | **`31.63 nM`** |
| ABL1 | **`80 nM`** |

**Ce n'est pas un inhibiteur selectif de JAK2 : c'est un pan-JAK.** La difference compte, parce que chaque isoforme porte sa propre toxicite — JAK1 et TYK2 pour les infections et la signalisation des interferons, JAK3 pour l'immunite lymphocytaire, JAK2 pour l'hematopoiese. **Les toucher toutes les quatre cumule les risques au lieu de les repartir.**

**Le risque de classe.** Les inhibiteurs de JAK portent des mises en garde pour evenements thrombotiques, infections graves et seconds cancers ; 163 articles croisent inhibiteur de JAK et thrombose. L'inhibition de JAK2 a `0.48 nM` touche la transduction de l'erythropoietine et de la thrombopoietine (580 articles sur JAK2 et hematopoiese), d'ou anemie et thrombopenie. **En prevention chronique chez des sujets ages, c'est redhibitoire.**

**Le confondant.** La voie JAK/STAT transduit la signalisation de nombreuses cytokines inflammatoires : tout effet anti-inflammatoire observe serait attribuable a cette voie plutot qu'a NLRP3.

**Second inhibiteur de JAK du vivier**, apres l'`AZ960` (JAK2 `Ki = 0.45 nM`), lui aussi declare `0 mesure`. **Avec les cinq anti-c-MET, les quatre anti-VEGFR2, les trois anti-p38, les deux anti-ALK5 et les deux anti-RAF que j'ai releves, cela porte a six le nombre de familles de kinases representees en plusieurs exemplaires parmi des candidats tous invisibles au contre-criblage.**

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