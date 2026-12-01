# Audit IA — `PF-3845` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03367` · BroadHub `BROAD_03367`
- **Molecule** : `PF-3845` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `NBOJHRYUGLRASX-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.117 kcal/mol`** (`-10.647` / `-9.588`)
- Dispersion inter-conformations : `1.059 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2169` · QED `0.529`
- Contacts de poche : `12` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1651524`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 42 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1651524`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Fatty-acid amide hydrolase 1 | *Homo sapiens* | `IC50` | **`2 nM`** |
| Fatty-acid amide hydrolase 1 | *Rattus norvegicus* | `IC50` | **`11.5 nM`** |
| Unchecked | *?* | `Potency` | `263.5 nM` |
| Fatty-acid amide hydrolase 2 | *Homo sapiens* | `IC50` | `10000 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `10490.4 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 5 quantifiees. La plus puissante : Fatty-acid amide hydrolase 1 a **`2 nM`**.

## 4. Analyse

**Une sonde propre et selective, mais dont l'activite principale suffit a produire un faux positif sur cette cible. Je ne rejette pas pour la securite ; je signale que le resultat serait ininterpretable.**

Identite confirmee par InChIKey exact : `CHEMBL1651524` (entree sans nom enregistre). **42 mesures, 5 cibles quantifiees, 2 sous `100 nM`** : **hydrolase des amides d'acides gras (FAAH1), `IC50 = 2 nM` et `11.5 nM`**, avec une selectivite nette sur la FAAH2 (`10 000 nM`, soit un facteur `5 000`).

**Pourquoi `UNCERTAIN_NEEDS_DATA` et non un rejet.** Le profil de securite est, en l'etat des donnees publiques, **sans signal alarmant** : deux cibles sous le seuil, qui sont la meme enzyme mesuree deux fois, et une selectivite de `5 000` fois sur l'isoforme voisine. Il n'y a ici ni toxicite d'organe documentee, ni risque de classe du niveau de ceux que j'ai releves sur les autres candidats de ce lot. **Prononcer `REJECTED_CLINICAL_SAFETY` serait excessif, et je m'y refuse : la calibration des verdicts compte autant que leur contenu.**

**Mais le resultat ne serait pas interpretable.** L'inhibition de la FAAH eleve les taux d'anandamide et d'autres amides d'acides gras, qui sont des modulateurs endogenes de l'inflammation : 70 articles croisent FAAH ou anandamide avec inflammasome ou IL-1beta. **Un inhibiteur de FAAH a `2 nM` fera donc baisser l'IL-1beta par une voie endocannabinoide, distincte de NLRP3.** Si ce candidat sortait positif d'un criblage d'inflammasome, on ne pourrait pas conclure.

**Une convergence de substrat a signaler.** La FAAH est une **hydrolase qui degrade un mediateur lipidique bioactif**. La 15-PGDH est une **deshydrogenase qui degrade un mediateur lipidique bioactif**, la PGE2. Les deux enzymes terminent la signalisation d'un lipide ; leurs poches accueillent des chaines lipidiques de geometrie voisine. **Qu'une sonde anti-FAAH se classe bien contre une poche de 15-PGDH n'est donc pas un hasard, et cette parente de substrat merite d'etre traitee comme un biais connu du criblage, au meme titre que la convergence vers les sites a cofacteur nucleotidique que j'ai documentee par ailleurs.**

**Donnees qui leveraient l'incertitude.** Un essai d'inflammasome en presence d'un antagoniste CB1/CB2, qui separerait l'effet endocannabinoide d'un effet NLRP3 direct ; et une mesure directe de liaison a NLRP3.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*