# Audit IA — `NVP-ADW742` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03109` · BroadHub `BROAD_03109`
- **Molecule** : `NVP-ADW742` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `LSFLAQVDISHMNB-AFARHQOCSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.479 kcal/mol`** (`-9.477` / `-9.482`)
- Dispersion inter-conformations : `0.005 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1589` · QED `0.4109`
- Contacts de poche : `14` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL399021`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 36 mesures, 3 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Insulin-like growth factor 1 receptor | *Homo sapiens* | `IC50` | **`50 nM`** |
| Ebolavirus | *Ebolavirus* | `IC50` | `1000 nM` |
| Unchecked | *?* | `IC50` | `2800 nM` |

> **1 cible(s) sous le seuil de `100 nM`** sur 3 quantifiees. La plus puissante : Insulin-like growth factor 1 receptor a **`50 nM`**.

## 4. Analyse

**Le meme compose figure dans les deux listes de candidats du projet — et c'est un inhibiteur du recepteur de l'IGF-1, c'est-a-dire de la voie canonique de la longevite.**

Identite confirmee par InChIKey exact : `CHEMBL399021` (entree sans nom enregistre ; 28 articles PubMed nomment `NVP-ADW742`). **36 mesures, 3 cibles quantifiees, 1 sous `100 nM`** : **recepteur de l'IGF-1, `IC50 = 50 nM`**.

**Un doublon inter-cibles, a signaler comme tel.** Cet identifiant BroadHub `BROAD_03109` apparait **a la fois sous `15pgdh_BROAD_03109` et sous `nlrp3_BROAD_03109`**, avec des scores d'amarrage differents (`-9.959` et `-9.479 kcal/mol`) puisqu'il a ete amarre contre deux poches. **Le meme compose occupe donc deux places dans la file d'audit et comptera deux fois dans toute statistique de resultats.** Je le signale sans le corriger : c'est une propriete du schema de donnees, pas une erreur de calcul, mais elle fausse les denombrements.

**La tension scientifique, posee honnetement.** La reduction de la signalisation insuline / IGF-1 est l'une des interventions de longevite les mieux etablies — 1 643 articles croisent IGF-1 et longevite ou duree de vie. **On pourrait donc soutenir qu'inhiber l'IGF1R sert le programme.** Je ne le pense pas, pour trois raisons.

**1. Non-interpretabilite.** Un benefice observe ne pourrait pas etre attribue a NLRP3 : l'inhibition de l'IGF1R produirait le meme effet par une voie independante et mieux documentee. **C'est le meme probleme que le `WAY-600` (mTOR `9 nM`) d'un lot precedent : deux candidats sur la voie canonique de la longevite.**

**2. L'anti-efficacite musculaire.** L'IGF-1 est le principal moteur anabolique du muscle (632 articles croisent IGF-1 et hypertrophie ou masse musculaire ; 52 relient l'IGF1R aux cellules satellites). Le benefice de longevite de la restriction IGF-1 se paie en partie en masse musculaire.

**3. Le blocage pharmacologique aigu n'est pas la restriction developpementale** a laquelle le benefice de longevite est attribue ; ses consequences connues en oncologie sont l'hyperglycemie et la resistance a l'insuline.

**Recommandation.** Etablir une liste de **cibles de longevite canoniques — mTOR, IGF1R, AMPK, sirtuines, PI3K — dont toute modulation sub-micromolaire disqualifie**, non pour la securite mais parce qu'elle detruit l'attribution causale.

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