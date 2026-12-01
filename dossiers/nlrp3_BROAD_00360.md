# Audit IA — `amuvatinib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_00360` · BroadHub `BROAD_00360`
- **Molecule** : `amuvatinib` · phase annoncee par la file : `Phase 2`
- **InChIKey recalcule depuis le SMILES** : `FOFDIMHVKGYHRU-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.518 kcal/mol`** (`-9.646` / `-9.391`)
- Dispersion inter-conformations : `0.255 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.16` · QED `0.4762`
- Contacts de poche : `10` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2103851`** (AMUVATINIB, **`max_phase = 2.0`**)

## 3. Bioactivites — 593 mesures, 296 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2103851`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mast/stem cell growth factor receptor Kit | *Homo sapiens* | `IC50` | **`10 nM`** |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | **`20 nM`** |
| DMS-153 | *Homo sapiens* | `IC50` | **`26 nM`** |
| Platelet-derived growth factor receptor alpha | *Homo sapiens* | `IC50` | **`40 nM`** |
| Unchecked | *?* | `Potency` | **`66.2 nM`** |
| DMS-114 | *Homo sapiens* | `IC50` | `230 nM` |
| A549 | *Homo sapiens* | `IC50` | `300 nM` |
| OVCAR-3 | *Homo sapiens* | `IC50` | `900 nM` |
| Tyrosine-protein kinase receptor UFO | *Homo sapiens* | `IC50` | `1000 nM` |
| NCI-H647 | *Homo sapiens* | `IC50` | `7860 nM` |
| Receptor-type tyrosine-protein kinase FLT3 | *Homo sapiens* | `IC50` | `8047 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `16774.4 nM` |
| AP2-associated protein kinase 1 | *Homo sapiens* | `Kd` | `30000 nM` |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `Kd` | `30000 nM` |

> **5 cible(s) sous le seuil de `100 nM` du projet** sur 296 quantifiees. La plus puissante : Mast/stem cell growth factor receptor Kit a **`10 nM`**.

## 4. Analyse

**KIT a `10 nM`, PDGFR-alpha a `40 nM` — et un mecanisme d'action qui vise directement la reparation de l'ADN.**

Identite confirmee par InChIKey exact : `CHEMBL2103851`, **`AMUVATINIB`** (`MP-470`), `max_phase = 2.0`. **593 mesures, 296 cibles quantifiees, 5 sous `100 nM`** : **KIT `IC50 = 10 nM`**, SARS-CoV-2 `20 nM`, lignee DMS-153 `26 nM`, **PDGFR-alpha `40 nM`**, une cible `Unchecked` a `66.2 nM` en `Potency`.

**Le hors-cible le plus genant n'est pas dans le tableau.** L'amuvatinib a ete developpe comme **suppresseur de la proteine RAD51**, c'est-a-dire comme inhibiteur de la recombinaison homologue — le mecanisme de reparation des cassures double-brin de l'ADN (24 articles PubMed). **Dans un programme de longevite, l'integrite genomique est l'une des marques fondatrices du vieillissement** : un candidat qui degrade activement la reparation de l'ADN s'oppose a la finalite du programme de la facon la plus frontale qui soit. Cette propriete n'apparait **dans aucune valeur d'affinite** — elle tient a une deplete de proteine, pas a une liaison de poche —, ce qui en fait une nouvelle illustration de ce qu'un contre-criblage par seuil nanomolaire ne peut pas voir.

**Les hors-cibles mesures, eux aussi, posent probleme.** L'inhibition de **KIT** frappe les progeniteurs hematopoietiques et les mastocytes (640 articles sur KIT et cellules souches hematopoietiques) ; celle du **PDGFR-alpha** frappe les progeniteurs fibro-adipogeniques, dont le soutien est necessaire a l'expansion des cellules satellites (35 articles). **C'est le troisieme candidat de ce seul lot a inhiber KIT et PDGFR** — avec le nilotinib et le toceranib —, ce qui confirme que le biais d'enrichissement en inhibiteurs de kinases n'est pas anecdotique.

**Et le confondant de lecture.** Une activite antiproliferative a `26 nM` sur lignee cellulaire suffit a supprimer l'IL-1beta d'un essai macrophagien sans aucune action sur NLRP3.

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