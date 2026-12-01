# Audit IA — `ML193` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02833` · BroadHub `BROAD_02833`
- **Molecule** : `ML193` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `HTSLEZOTMYUPLU-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.666 kcal/mol`** (`-9.809` / `-9.523`)
- Dispersion inter-conformations : `0.286 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2317` · QED `0.2954`
- Contacts de poche : `13` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1310336`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 67 mesures, 43 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| G-protein coupled receptor 55 | *Homo sapiens* | `IC50` | `136 nM` |
| Unchecked | *?* | `IC50` | `220 nM` |
| Glucagon-like peptide 1 receptor | *Homo sapiens* | `Potency` | `1000 nM` |
| Dual specificity protein phosphatase 3 | *Homo sapiens* | `IC50` | `2730 nM` |
| Tyrosine-protein phosphatase non-receptor type 11 | *Homo sapiens* | `IC50` | `2950 nM` |
| Induced myeloid leukemia cell differentiation protein Mcl-1 | *Homo sapiens* | `IC50` | `4013.72 nM` |
| Plasmodium falciparum | *Plasmodium falciparum* | `Potency` | `4653.5 nM` |
| Guanine nucleotide-binding protein G(s) subunit alpha isoforms short | *Homo sapiens* | `Potency` | `5011.9 nM` |
| Serine/threonine-protein kinase PLK1 | *Homo sapiens* | `Potency` | `6701.6 nM` |
| RecQ-like DNA helicase BLM | *Homo sapiens* | `Potency` | `6806.1 nM` |
| DNA polymerase eta | *Homo sapiens* | `Potency` | `8492.1 nM` |
| DNA polymerase iota | *Homo sapiens* | `Potency` | `8912.5 nM` |

> **Aucune activite sous `100 nM`.** La plus puissante : G-protein coupled receptor 55 a `136 nM`.

## 4. Analyse

**Zero cible sous `100 nM` : le candidat passe le filtre. Mais quarante-trois cibles quantifiees sans rapport entre elles ne sont pas un gage de proprete.**

Identite confirmee par InChIKey exact : `CHEMBL1310336` (entree sans nom enregistre). **67 mesures, 43 cibles quantifiees, aucune sous `100 nM`** : la plus puissante est le **recepteur GPR55 a `IC50 = 136 nM`** — juste au-dessus du seuil —, puis une cible `Unchecked` a `220 nM`, le recepteur du GLP-1 a `1 000 nM`, et une longue serie de phosphatases et de cibles diverses entre `2` et `10 uM`.

**1. Le seuil, encore.** Le `ML193` est une sonde chimique dirigee contre le GPR55 ; `136 nM` est son activite de reference, pleinement pharmacologique. **Elle est invisible au filtre uniquement parce que `136 > 100`.** C'est le second cas de ce lot apres le `PF-04937319` (`174 nM` sur la glucokinase) et il renforce la meme recommandation : **ajouter un second seuil, a `1 uM`, declenchant un examen manuel plutot qu'un rejet.**

**2. Le confondant.** Le GPR55 est un recepteur apparente au systeme cannabinoide, implique dans la signalisation inflammatoire (100 articles croisent GPR55 et inflammation). Un antagoniste du GPR55 pourrait moduler la reponse inflammatoire **en amont de NLRP3**, par une voie distincte — le meme type de piege que l'antagoniste du P2X7 ou l'inhibiteur de FAAH que j'ai releves dans ce projet.

**3. Un profil etale.** Quarante-trois cibles quantifiees, toutes entre `136 nM` et `10 uM`, sans famille dominante : c'est la signature d'une molecule a activite faible et large. **Un compose qui touche faiblement quarante cibles n'est pas plus sur qu'un compose qui en touche une fortement ; il est seulement plus difficile a attribuer.**

**Pourquoi `UNCERTAIN_NEEDS_DATA`.** Aucune toxicite documentee, aucun echec clinique, aucune cible sous le seuil : **un rejet ne serait pas soutenable sur ces donnees.** Mais declarer prometteur un compose dont l'activite de reference est juste au-dessus du seuil et dont le profil est etale le serait tout autant. **Donnees necessaires** : mesure de liaison directe a NLRP3 ; essai d'inflammasome avec controle de detergent ; et un test de viabilite apparie.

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