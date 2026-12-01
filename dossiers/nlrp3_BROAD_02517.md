# Audit IA — `lifirafenib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02517` · BroadHub `BROAD_02517`
- **Molecule** : `lifirafenib` · phase annoncee par la file : `Phase 1/Phase 2`
- **InChIKey recalcule depuis le SMILES** : `NGFFVZQXSRKHBM-FKBYEOEOSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.443 kcal/mol`** (`-10.602` / `-10.284`)
- Dispersion inter-conformations : `0.318 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1739` · QED `0.4175`
- Contacts de poche : `15` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL4209157`** (LIFIRAFENIB, **`max_phase = 2.0`**)

## 3. Bioactivites — 17 mesures, 2 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL4209157`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | *?* | `IC50` | **`8.8 nM`** |
| Serine/threonine-protein kinase B-raf | *Homo sapiens* | `IC50` | **`23 nM`** |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 2 quantifiees. La plus puissante : Unchecked a **`8.8 nM`**.

## 4. Analyse

**Un inhibiteur de B-RAF a `23 nM` — et les inhibiteurs de RAF portent un risque de classe qui n'est visible dans aucun profil d'affinite.**

Identite confirmee par InChIKey exact : `CHEMBL4209157`, **`LIFIRAFENIB`** (`BGB-283`), `max_phase = 2.0`. Le dossier ChEMBL est mince — **17 mesures, 2 cibles quantifiees, les 2 sous `100 nM`** : une cible `Unchecked` a `8.8 nM` et **B-RAF a `23 nM`**.

**Un cas ou le petit nombre de mesures est trompeur.** Avec 17 mesures, ce candidat ressemble a une molecule peu caracterisee — le genre de profil qui pousserait vers un `UNCERTAIN_NEEDS_DATA`. **Mais ce qui est mesure suffit a trancher**, parce que l'identite pharmacologique est connue : le lifirafenib est un inhibiteur de RAF de deuxieme generation entre en phase 1/2 (14 articles PubMed), et c'est son **appartenance de classe**, non l'etendue de son profil, qui porte le risque.

**L'activation paradoxale de la voie MAPK.** Les inhibiteurs de RAF induisent, dans les cellules a *RAS* sauvage, une **dimerisation de RAF et une activation paradoxale de la voie MAPK** au lieu de l'inhiber (106 articles PubMed croisent inhibiteur de B-RAF et `paradoxical`). La consequence clinique en est connue et frequente : **apparition de keratoacanthomes et de carcinomes epidermoides cutanes secondaires** chez les patients traites. **Chez des sujets sains traites en prevention chronique, induire une proliferation epitheliale est inacceptable** — et c'est un risque que le contre-criblage par affinite ne peut structurellement pas detecter, puisqu'il s'agit d'un effet *agoniste fonctionnel* d'une molecule classee comme inhibiteur.

**Verdict.** `REJECTED_CLINICAL_SAFETY`, non pas malgre le faible nombre de mesures mais independamment de lui. Je signale au passage que **le nombre de mesures ChEMBL n'est pas une mesure du risque** : le lifirafenib avec 17 mesures est plus clairement disqualifie que bien des candidats a plusieurs centaines de mesures.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement — l'*inflammaging* (679 articles sur PubMed associent NLRP3 au vieillissement). La finalite est donc **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou simple perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles).

**Un inhibiteur multikinase nanomolaire arrete ou tue le macrophage.** Il supprimera donc l'IL-1beta sans toucher NLRP3, et le criblage l'enregistrera comme un *hit*. C'est exactement le mecanisme que j'ai documente sur `nlrp3_CHEMBL78150` — la **tyrphostine A9**, un decoupleur mitochondrial qui presente 108 mesures sub-micromolaires sur 87 cibles sans rapport. **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique ou cytostatique n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline).

**Un raffinement que ce lot a rendu necessaire.** Sur le troglitazone, la cle complete ne rend **rien** : le SMILES du candidat declare un stereocentre que l'entree ChEMBL laisse indefini, et les deux cles divergent sur leur deuxieme bloc (`…-NTKDMRAZSA-N` contre `…-UHFFFAOYSA-N`) alors qu'il s'agit du meme squelette. Une recherche sur la cle complete seule rend donc invisible **un medicament retire du marche**. Il faut un repli sur le **premier bloc** de l'InChIKey, qui code la connectivite seule — en signalant alors que la stereochimie n'est pas appariee. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*