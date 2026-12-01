# Audit IA — `YM-201636` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_04733` · BroadHub `BROAD_04733`
- **Molecule** : `YM-201636` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `YBPIBGNBHHGLEB-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.005 kcal/mol`** (`-10.29` / `-9.721`)
- Dispersion inter-conformations : `0.569 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2121` · QED `0.4073`
- Contacts de poche : `11` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2178735`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 1000 mesures, 1 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2178735`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `4730 nM` |

> **Aucune activite sous `100 nM`.** La plus puissante : SARS-CoV-2 a `4730 nM`.

## 4. Analyse

**Mille mesures dans ChEMBL. Cinq seulement sont en nanomolaire. Les 920 autres sont un panel de cytotoxicite — et elles montrent une molecule franchement toxique. Le filtre du projet ne lit que les nanomolaires et conclut : propre.**

Identite confirmee par InChIKey exact : `CHEMBL2178735` (entree sans nom enregistre), **1 000 mesures**. Le contre-criblage, corrige de l'angle mort BroadHub, trouverait **1 cible quantifiee en nM, aucune sous `100 nM`** (SARS-CoV-2 a `4 730 nM`) et conclurait a un candidat propre et bien documente. **Ce serait faux.**

**J'ai compte les unites des 1 000 mesures :**

| Unite | Nombre |
|---|---|
| **`%`** | **920** |
| champ vide | 75 |
| `nM` | **5** |

**Ce que contiennent les 920 pourcentages.** Ce n'est pas du bruit : c'est un panel d'imagerie haut contenu sur 46 conditions, avec les categories `Population Healthy Nuclei (%)`, `Population Fragmented Nuclei (%)`, `Population Pyknosed Nuclei (%)`, `Population Membrane Permeable-Phenotype (%)` et `Population Mitochondria Different-Phenotype (%)`, chacune accompagnee de son controle DMSO apparie. **J'ai compare les medianes du compose a celles de son propre controle :**

| Lecture | Controle DMSO | Sous `YM-201636` |
|---|---|---|
| Noyaux sains | `65 %` | **`28 %`** |
| Noyaux fragmentes | `9 %` | **`28 %`** |
| Noyaux pycnotiques | `16 %` | **`26 %`** |
| Membrane permeabilisee | `5 %` | **`12 %` (max `100 %`)** |
| Phenotype mitochondrial anormal | `9 %` | **`46 %` (max `100 %`)** |

**Les noyaux sains tombent de 65 a 28 %, les noyaux fragmentes triplent, et pres de la moitie des cellules presentent un phenotype mitochondrial anormal.** C'est le profil d'un compose cytotoxique, etabli sur 46 conditions independantes.

**Pourquoi c'est redhibitoire pour cette cible precisement.** L'activation de NLRP3 se lit par la liberation d'IL-1beta ou la mort pyroptotique. Une molecule qui fragmente les noyaux d'un tiers des cellules et derange les mitochondries de la moitie **supprimera l'IL-1beta sans toucher NLRP3**. Le resultat ne serait pas seulement faux : il serait positif, et donc retenu.

**La lecon generale, chiffree.** C'est la demonstration la plus nette, parmi toutes celles que j'ai reunies dans ce projet, que **le nombre de mesures ChEMBL ne dit rien de la qualite d'un candidat** — ici, `1 000` mesures et `0` hors-cible detecte. **Recommandation : lire aussi les mesures dont `standard_units` vaut `%`, et traiter les categories `Fragmented Nuclei`, `Pyknosed Nuclei`, `Membrane Permeable` et `Mitochondria Different-Phenotype` comme un critere d'exclusion a part entiere, independant de toute affinite.** Avec les dix varietes d'angle mort que j'ai deja documentees (`Unchecked`, `ug/mL`, `mg/kg`, rapports sans unite, valeurs censurees, unites vides, formes salines, `standard_type = Potency`, `mmHg`, `-Log KB`), cela fait une treizieme.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*