# Audit IA — `naltriben` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02952` · BroadHub `BROAD_02952`
- **Molecule** : `naltriben` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `ZHVWWEYETMPAMX-IFKAHUTRSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.458 kcal/mol`** (`-9.616` / `-9.3`)
- Dispersion inter-conformations : `0.316 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1735` · QED `0.6659`
- Contacts de poche : `11` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL100940`** (NALTRIBEN, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 75 mesures, 17 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Delta-type opioid receptor | *Homo sapiens* | `Ki` | **`0.013 nM`** |
| Mu-type opioid receptor | *Cavia porcellus* | `Ki` | **`19 nM`** |
| Kappa-type opioid receptor | *Cavia porcellus* | `Ki` | `152 nM` |
| Geminin | *Homo sapiens* | `Potency` | `206 nM` |
| Kappa-type opioid receptor | *Homo sapiens* | `IC50` | `500 nM` |
| Histone acetyltransferase KAT2A | *Homo sapiens* | `Potency` | `707.9 nM` |
| Serine-protein kinase ATM | *Homo sapiens* | `Potency` | `1000 nM` |
| Plasmodium falciparum | *Plasmodium falciparum* | `Potency` | `1471.6 nM` |
| Transcriptional regulator ERG | *Homo sapiens* | `Potency` | `1584.9 nM` |
| HepG2 | *Homo sapiens* | `Potency` | `12589.3 nM` |
| Unchecked | *?* | `Potency` | `14125.4 nM` |
| Glutaminase kidney isoform, mitochondrial | *Homo sapiens* | `Potency` | `19952.6 nM` |

> **2 cible(s) sous le seuil de `100 nM`** sur 17 quantifiees. La plus puissante : Delta-type opioid receptor a **`0.013 nM`**.

## 4. Analyse

**Treize picomolaires sur le recepteur opioide delta : l'affinite la plus elevee que j'aie rencontree dans tout ce vivier.**

Identite confirmee par InChIKey exact : `CHEMBL100940`, **`NALTRIBEN`**. **75 mesures, 17 cibles quantifiees, 2 sous `100 nM`** : **recepteur opioide delta `Ki = 0.013 nM`** et **recepteur opioide mu `Ki = 19 nM`**, le recepteur kappa suivant a `152 nM`.

**`0.013 nM` — soit treize picomolaires.** C'est plus puissant encore que le `5'-GNTI` (`0.03 nM` sur kappa) du lot precedent et que la paroxetine (`0.04 nM` sur SERT). **Aucune dose administrable ne laisserait le systeme opioide intact.**

**Pourquoi c'est disqualifiant, en etant precis sur le sens de l'effet.** Le naltriben est un **antagoniste** derive de la naltrexone, et non un agoniste : le risque n'est donc pas la depression respiratoire mais l'inverse. **L'antagonisme mu a `19 nM` precipite un syndrome de sevrage chez toute personne exposee aux opioides** — et la population visee par un programme de longevite, celle des sujets ages, est precisement celle ou la prescription d'antalgiques opioides est la plus frequente. S'y ajoute le blocage de la signalisation opioide **endogene**, qui participe a la modulation de la douleur, de l'humeur et de la reponse immunitaire.

**Deuxieme ligand opioide de ce vivier, et meme famille chimique.** Avec le `5'-GNTI`, cela fait deux derives du squelette **naltrindole** — lui-meme derive de la naltrexone — classes haut contre NLRP3 avec des Tanimoto de nouveaute autour de `0.17`. **Le filtre de nouveaute, qui ne compare qu'aux actifs connus de la cible, ne reconnait pas qu'une molecule appartient au squelette morphinane, l'un des plus caracterises de toute la pharmacologie.** C'est le meme defaut que j'ai documente sur la serie 4-benzylpiperidine : le filtre mesure la distance a la mauvaise reference.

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