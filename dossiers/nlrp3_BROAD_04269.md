# Audit IA — `TC-S-7005` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_04269` · BroadHub `BROAD_04269`
- **Molecule** : `TC-S-7005` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `DAAGOCSHXCDWDY-ZDUSSCGKSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.518 kcal/mol`** (`-9.714` / `-9.322`)
- Dispersion inter-conformations : `0.392 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1753` · QED `0.5648`
- Contacts de poche : `12` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL522618`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 12 mesures, 4 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Serine/threonine-protein kinase PLK2 | *Homo sapiens* | `IC50` | **`4 nM`** |
| Serine/threonine-protein kinase PLK3 | *Homo sapiens* | `IC50` | **`24 nM`** |
| Serine/threonine-protein kinase PLK1 | *Homo sapiens* | `IC50` | `214 nM` |
| Molecular identity unknown | *?* | `IC50` | `7320 nM` |

> **2 cible(s) sous le seuil de `100 nM`** sur 4 quantifiees. La plus puissante : Serine/threonine-protein kinase PLK2 a **`4 nM`**.

## 4. Analyse

**Un inhibiteur des kinases Polo-like, avec une selectivite inversee par rapport a la classe — et aucune litterature sous ce nom.**

Identite confirmee par InChIKey exact : `CHEMBL522618` (entree sans nom enregistre). Une recherche PubMed sur `TC-S 7005` ne rend **aucun article**. **12 mesures, 4 cibles quantifiees, 2 sous `100 nM`** :

| Kinase | Valeur |
|---|---|
| **PLK2** | **`IC50 = 4 nM`** |
| **PLK3** | **`24 nM`** |
| PLK1 | `214 nM` |

**La selectivite est inversee par rapport a la classe.** Les inhibiteurs de kinases Polo-like developpes en oncologie visent **PLK1**, moteur de la mitose (975 articles croisent PLK1 et mitose). Ici, PLK1 est la cible **la moins** touchee, et les deux plus puissantes sont PLK2 et PLK3, dont les roles sont distincts — duplication des centrioles, reponse au stress. **C'est un profil inhabituel, qui demande a etre pris au serieux plutot qu'assimile a la classe.**

**Pourquoi `UNCERTAIN_NEEDS_DATA`.** Trois raisons de ne pas trancher. (1) **Douze mesures.** C'est trop peu pour savoir ce que ce compose touche ailleurs ; aucun panel kinase large n'a ete publie. (2) **Aucune litterature.** Je n'ai aucune source primaire pour confirmer l'identite, le mecanisme ou la selectivite — et `mechanism.json` ne declare rien. (3) **Aucune toxicite documentee.** Rejeter un compose dont on ne sait rien, au motif qu'il appartient a une famille de kinases mitotiques dont il ne presente justement pas le profil, serait un raisonnement par analogie que les donnees ne soutiennent pas.

**Mais l'accepter serait pire.** `214 nM` sur PLK1 reste une activite reelle aux concentrations d'essai usuelles, et une perturbation mitotique, meme partielle, suffit a faire chuter l'IL-1beta dans un essai sur macrophages. **C'est le confondant standard de cette cible.**

**Donnees necessaires, par ordre de priorite.** (1) Un **test de viabilite et de cycle cellulaire** sur le modele d'essai, qui est non negociable pour tout inhibiteur de kinase mitotique ; (2) un panel kinase large ; (3) une mesure de liaison directe a NLRP3.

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