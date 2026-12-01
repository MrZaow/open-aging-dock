# Audit IA — `larotrectinib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02457` · BroadHub `BROAD_02457`
- **Molecule** : `larotrectinib` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `NYNZQNWKBKUAII-KBXCAEBGSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.342 kcal/mol`** (`-9.388` / `-9.296`)
- Dispersion inter-conformations : `0.092 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2088` · QED `0.6701`
- Contacts de poche : `10` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3889654`** (LAROTRECTINIB, **`max_phase = 4.0`**)

## 3. Bioactivites — 341 mesures, 16 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL3889654`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| NT-3 growth factor receptor | *Homo sapiens* | `IC50` | **`0.2 nM`** |
| BDNF/NT-3 growth factors receptor | *Homo sapiens* | `IC50` | **`0.33 nM`** |
| High affinity nerve growth factor receptor | *Homo sapiens* | `IC50` | **`0.4 nM`** |
| BaF3 | *Mus musculus* | `IC50` | **`1 nM`** |
| KM12 | *Homo sapiens* | `IC50` | **`1.9 nM`** |
| Unchecked | *?* | `IC50` | **`2 nM`** |
| Molecular identity unknown | *?* | `IC50` | **`20 nM`** |
| Proto-oncogene tyrosine-protein kinase ROS | *Homo sapiens* | `IC50` | **`23.5 nM`** |
| Activated CDC42 kinase 1 | *Homo sapiens* | `IC50` | `576 nM` |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `IC50` | `1000 nM` |
| Sphingomyelin phosphodiesterase 3 | *Homo sapiens* | `IC50` | `2600 nM` |
| EKVX | *Homo sapiens* | `IC50` | `7330 nM` |
| A549 | *Homo sapiens* | `IC50` | `10000 nM` |
| MCF7 | *Homo sapiens* | `IC50` | `10000 nM` |

> **8 cible(s) sous le seuil de `100 nM` du projet** sur 16 quantifiees. La plus puissante : NT-3 growth factor receptor a **`0.2 nM`**.

## 4. Analyse

**Un medicament approuve qui bloque les trois recepteurs des neurotrophines sous `0.5 nM` — dont le recepteur du BDNF.**

Identite confirmee par InChIKey exact : `CHEMBL3889654`, **`LAROTRECTINIB`**, **`max_phase = 4.0`** — approuve (Vitrakvi, tumeurs a fusion *NTRK*). **341 mesures, 16 cibles quantifiees, 8 sous `100 nM`** :

| Cible | Valeur |
|---|---|
| TrkC (recepteur de la NT-3) | **`IC50 = 0.2 nM`** |
| **TrkB (recepteur du BDNF)** | **`IC50 = 0.33 nM`** |
| TrkA (recepteur du NGF) | **`IC50 = 0.4 nM`** |
| ROS1 | **`23.5 nM`** |

**La selectivite est ici le probleme, pas la solution.** Avec 16 cibles quantifiees seulement, le larotrectinib est un inhibiteur remarquablement propre — mais ce qu'il touche proprement est la voie des neurotrophines dans son integralite, les trois recepteurs a la fois.

**Conflit avec la finalite du programme.** Le BDNF et son recepteur TrkB sont requis au maintien de la **jonction neuromusculaire** (115 articles croisent TrkB/BDNF et jonction neuromusculaire) et interviennent dans la regeneration musculaire elle-meme (14 articles). **La degradation de la jonction neuromusculaire est l'un des mecanismes centraux de la sarcopenie** : un candidat de longevite qui bloque TrkB a `0.33 nM` agit precisement sur le mecanisme qu'il devrait preserver. Le blocage de TrkA ajoute une alteration de la nociception, deja observee en clinique sous inhibiteurs de Trk.

**Verdict.** Ce n'est pas un hors-cible tolerable avec surveillance : c'est une contre-indication mecanistique. Je recommande d'ajouter **TrkA, TrkB et TrkC** a une liste de cibles d'anti-efficacite pour tout programme touchant au muscle vieillissant.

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