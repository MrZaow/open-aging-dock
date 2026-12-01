# Audit IA — `GSK429286A` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02045` · BroadHub `BROAD_02045`
- **Molecule** : `GSK429286A` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `OLIIUAHHAZEXEX-AWEZNQCLSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.805 kcal/mol`** (`-9.471` / `-10.139`)
- Dispersion inter-conformations : `0.668 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2444` · QED `0.5415`
- Contacts de poche : `11` dont `5` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **bloc 1 de l'InChIKey (meme squelette, stereochimie non appariee) — repli apres echec de la cle complete**
- Entree ChEMBL : **`CHEMBL375312`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 1000 mesures, 4 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Rho-associated protein kinase 1 | *Homo sapiens* | `IC50` | **`14 nM`** |
| Thoracic aorta | *Rattus norvegicus* | `IC50` | `190 nM` |
| Ribosomal protein S6 kinase alpha-1 | *Homo sapiens* | `IC50` | `780 nM` |
| Ribosomal protein S6 kinase beta-1 | *Homo sapiens* | `IC50` | `1940 nM` |

> **1 cible(s) sous le seuil de `100 nM`** sur 4 quantifiees. La plus puissante : Rho-associated protein kinase 1 a **`14 nM`**.

## 4. Analyse

**Mille mesures cachees derriere un descripteur de stereochimie — et un inhibiteur de ROCK1 a `14 nM` qui abaisse la pression arterielle.**

**Un angle mort de resolution, pour la deuxieme fois.** L'InChIKey recalcule depuis le SMILES du candidat ne rend **aucun resultat** dans ChEMBL : le SMILES du projet declare une stereochimie que l'entree ChEMBL laisse indefinie. **Il a fallu le repli sur le premier bloc de la cle pour retrouver `CHEMBL375312` et ses 1 000 mesures.** C'est le second cas apres le **troglitazone** — un medicament retire du marche — et cela confirme que le repli n'est pas une precaution theorique : **sans lui, une correction du pipeline laisserait encore des candidats a 1 000 mesures declares a `0 mesure`.**

**Profil mesure.** 1 000 mesures, 4 cibles quantifiees, **1 sous `100 nM`** : **ROCK1 (kinase associee a Rho) `IC50 = 14 nM`**, puis une preparation d'aorte thoracique a `190 nM`, RSK1 a `780 nM` et S6K1 a `1 940 nM`. La litterature primaire confirme l'identite : cinq articles nomment le `GSK429286`, dont *Anti-asthmatic effect of ROCK inhibitor, GSK429286 A* et *Selective ROCK Inhibitor Enhances Blood Flow Recovery after Hindlimb Ischemia*.

**Pourquoi rejeter.** La voie Rho/ROCK commande le tonus vasculaire : son inhibition produit une **vasodilatation et une baisse de pression arterielle** (203 articles croisent ROCK ou Rho kinase avec tonus vasculaire ou hypotension ; la mesure sur aorte thoracique a `190 nM` dans le dossier meme du compose le confirme). **Chez des sujets ages, souvent deja hypotendus au lever et sous traitement antihypertenseur, une vasodilatation chronique est un facteur direct de chutes.** C'est le troisieme candidat de mes audits a porter ce risque, apres le dapiprazole (alpha-1 a `4 nM`) et le VX-702 (kinase des chaines legeres de myosine a `3 nM`).

**Et le confondant.** ROCK regule le cytosquelette d'actine, donc la motilite et la fusion des myoblastes (1 624 articles croisent Rho kinase et muscle) : l'effet sur la reparation musculaire serait inattribuable.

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