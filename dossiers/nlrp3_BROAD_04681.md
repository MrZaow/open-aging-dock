# Audit IA — `WAY-600` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_04681` · BroadHub `BROAD_04681`
- **Molecule** : `WAY-600` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `FPEIJQLXFHKLJV-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.768 kcal/mol`** (`-9.245` / `-10.291`)
- Dispersion inter-conformations : `1.046 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1868` · QED `0.3945`
- Contacts de poche : `12` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL583194`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 45 mesures, 5 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Serine/threonine-protein kinase mTOR | *Homo sapiens* | `IC50` | **`9 nM`** |
| Aurora kinase B | *Homo sapiens* | `IC50` | `250 nM` |
| Phosphatidylinositol 4,5-bisphosphate 3-kinase catalytic subunit alpha isoform | *Homo sapiens* | `IC50` | `1962 nM` |
| Zika virus | *Zika virus* | `EC50` | `2280 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `9430 nM` |

> **1 cible(s) sous le seuil de `100 nM`** sur 5 quantifiees. La plus puissante : Serine/threonine-protein kinase mTOR a **`9 nM`**.

## 4. Analyse

**Un inhibiteur de mTOR a `9 nM` : le candidat touche la voie de longevite la mieux etablie, ce qui rend tout resultat ininterpretable.**

Identite confirmee par InChIKey exact : `CHEMBL583194` (entree sans nom enregistre). **45 mesures, 5 cibles quantifiees, 1 sous `100 nM`** : **serine/threonine kinase mTOR, `IC50 = 9 nM`**, puis Aurora B a `250 nM` et PI3K-alpha a `1 962 nM`.

**C'est le second candidat de mes audits a se poser sur la voie canonique de la longevite**, apres le `NVP-ADW742` (recepteur de l'IGF-1 a `50 nM`). L'inhibition de mTOR par la rapamycine est l'intervention pharmacologique de prolongation de la duree de vie la mieux documentee : **1 662 articles croisent mTOR ou rapamycine avec duree de vie ou longevite.**

**Et c'est precisement pour cela qu'il faut l'ecarter de *ce* criblage.** Trois raisons, dans l'ordre de gravite.

**1. Non-interpretabilite.** Si ce candidat montrait un benefice dans un modele de vieillissement, **rien ne permettrait de l'attribuer a NLRP3** : l'inhibition de mTOR produirait le meme effet par une voie independante et mieux etablie. Un essai dont le resultat positif ne peut pas etre attribue a la cible n'est pas un essai.

**2. Le confondant de lecture est double.** mTOR controle l'autophagie, dont la defaillance est l'un des declencheurs de l'activation de NLRP3 : un inhibiteur de mTOR *module* l'inflammasome en amont, sans s'y lier. **C'est le meme piege que l'antagoniste du P2X7 de ce lot, par un autre chemin.**

**3. L'anti-efficacite musculaire.** mTORC1 commande la synthese proteique musculaire et l'hypertrophie (648 articles). **Un inhibiteur de mTOR a `9 nM` s'oppose directement au critere d'efficacite du programme** — c'est le compromis classique de la rapamycine, dont le benefice de longevite se paie en masse musculaire et en immunite.

**Recommandation generale.** Je recommande d'etablir une **liste de cibles de longevite canoniques — mTOR, IGF1R, AMPK, sirtuines, PI3K — dont toute modulation sub-micromolaire disqualifie un candidat**, non pour des raisons de securite mais parce qu'elle detruit l'attribution causale. Deux candidats de mes audits en relevent deja.

## Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se lit par la liberation d'IL-1beta, la formation de
*specks* ASC ou la mort pyroptotique. **Ces lectures s'effondrent des que la
cellule va mal ou des qu'une autre voie anti-inflammatoire est engagee** :
perte de viabilite (1 697 articles), atteinte mitochondriale, blocage de
l'amorcage NF-kB, perturbation de l'efflux potassique (198 articles).
**Un candidat cytotoxique, cytostatique, ou anti-inflammatoire par une autre
voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.** Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` (avec repli sur le premier bloc de la cle si la stereochimie n'est pas appariee), puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*