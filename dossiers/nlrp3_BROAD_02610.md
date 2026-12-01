# Audit IA — `LY2801653` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02610` · BroadHub `BROAD_02610`
- **Molecule** : `LY2801653` · phase annoncee par la file : `Phase 2`
- **InChIKey recalcule depuis le SMILES** : `QHADVLVFMKEIIP-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.494 kcal/mol`** (`-9.993` / `-8.995`)
- Dispersion inter-conformations : `0.998 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1875` · QED `0.2739`
- Contacts de poche : `12` dont `4` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3545307`** (MERESTINIB, **`max_phase = 2.0`**)

## 3. Bioactivites — 358 mesures, 309 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL3545307`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase receptor UFO | *Homo sapiens* | `IC50` | **`0.5 nM`** |
| Tyrosine-protein kinase Mer | *Homo sapiens* | `IC50` | **`0.5 nM`** |
| Macrophage-stimulating protein receptor | *Homo sapiens* | `IC50` | **`1.2 nM`** |
| Hepatocyte growth factor receptor | *Homo sapiens* | `IC50` | **`1.9 nM`** |
| MAP kinase-interacting serine/threonine-protein kinase 1 | *Homo sapiens* | `IC50` | **`7 nM`** |
| MAP kinase-interacting serine/threonine-protein kinase 2 | *Homo sapiens* | `IC50` | **`7 nM`** |
| BaF3 | *Mus musculus* | `EC50` | **`7.8 nM`** |
| NCI-H1993 | *Homo sapiens* | `IC50` | **`9.28 nM`** |
| Unchecked | *?* | `EC50` | **`25 nM`** |
| NCI-H1703 | *Homo sapiens* | `IC50` | **`72.9 nM`** |
| Epithelial discoidin domain-containing receptor 1 | *Homo sapiens* | `Kd` | `174 nM` |
| Receptor-type tyrosine-protein kinase FLT3 | *Homo sapiens* | `Kd` | `309 nM` |
| Vascular endothelial growth factor receptor 2 | *Homo sapiens* | `IC50` | `341 nM` |
| A549 | *Homo sapiens* | `IC50` | `627.6 nM` |

> **10 cible(s) sous le seuil de `100 nM` du projet** sur 309 quantifiees. La plus puissante : Tyrosine-protein kinase receptor UFO a **`0.5 nM`**.

## 4. Analyse

**Le quatrieme inhibiteur de c-MET que je releve dans ce projet — et il bloque en plus les deux recepteurs qui commandent le nettoyage des debris par les macrophages.**

Identite confirmee par InChIKey exact : `CHEMBL3545307`, **`MERESTINIB`** (`LY2801653`), `max_phase = 2.0`. **358 mesures, 309 cibles quantifiees, 10 sous `100 nM`** :

| Cible | Valeur |
|---|---|
| **AXL** (recepteur UFO) | **`IC50 = 0.5 nM`** |
| **MerTK** | **`IC50 = 0.5 nM`** |
| RON (recepteur de la MSP) | **`1.2 nM`** |
| **c-MET** (recepteur de l'HGF) | **`1.9 nM`** |
| MNK1 / MNK2 | **`7 nM`** / **`7 nM`** |

**Deux conflits mecanistiques independants, tous deux centraux.**

**1. c-MET.** Le c-MET est le recepteur de l'HGF, le signal qui sort les cellules satellites de quiescence — l'evenement initial de toute regeneration musculaire (112 articles croisent c-MET/HGF et cellules satellites). **C'est le quatrieme inhibiteur de c-MET du vivier**, apres le capmatinib (`0.13 nM`, approuve), `JNJ-38877605` (`0.95 nM`) et le tivantinib. Les quatre etaient declares `0 mesure`.

**2. AXL et MerTK : l'efferocytose.** Ces deux recepteurs TAM commandent l'ingestion des cellules mortes par les macrophages — l'**efferocytose** (369 articles). Dans le muscle lese, c'est l'efferocytose des debris qui declenche la bascule des macrophages du phenotype inflammatoire vers le phenotype reparateur, et cette bascule conditionne la reparation (389 articles croisent macrophages et regeneration musculaire ; 246 croisent efferocytose et regeneration). **Bloquer AXL et MerTK a `0.5 nM` bloque la resolution de l'inflammation** — c'est-a-dire exactement ce qu'un candidat anti-NLRP3 est cense obtenir. Le candidat et sa cible travaillent en sens contraire.

**Un point qui depasse ce dossier.** Avec les quatre anti-c-MET, les trois anti-VEGFR2, les anti-PDGFR et maintenant les anti-TAM, le vivier accumule des candidats qui bloquent chacun une etape obligatoire de la reparation tissulaire. **Ce n'est pas un hasard : l'amarrage sur des poches a nucleotide selectionne des inhibiteurs de kinases, et la chimiotheque BroadHub est pleine de medicaments antikinases cliniques.** Le biais est structurel, pas accidentel.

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