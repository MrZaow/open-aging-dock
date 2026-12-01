# Audit IA — `nilotinib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03022` · BroadHub `BROAD_03022`
- **Molecule** : `nilotinib` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `HHZIURLSWUIHRB-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.566 kcal/mol`** (`-10.411` / `-10.72`)
- Dispersion inter-conformations : `0.309 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2755` · QED `0.2659`
- Contacts de poche : `12` dont `5` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL255863`** (NILOTINIB, **`max_phase = 4.0`**)

## 3. Bioactivites — 1000 mesures, 837 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL255863`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Epithelial discoidin domain-containing receptor 1 | *Homo sapiens* | `Kd` | **`1.1 nM`** |
| NON-PROTEIN TARGET | *?* | `IC50` | **`1.54 nM`** |
| KU812 cell line | *Homo sapiens* | `IC50` | **`2.477 nM`** |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `IC50` | **`2.54 nM`** |
| Platelet-derived growth factor receptor alpha | *Homo sapiens* | `IC50` | **`2.54 nM`** |
| Discoidin domain-containing receptor 2 | *Homo sapiens* | `IC50` | **`2.54 nM`** |
| EM-2 | *Homo sapiens* | `IC50` | **`4.099 nM`** |
| Carbonic anhydrase 2 | *Homo sapiens* | `Ki` | **`4.1 nM`** |
| LAMA-84 | *Homo sapiens* | `IC50` | **`4.9 nM`** |
| K562 | *Homo sapiens* | `IC50` | **`6.5 nM`** |
| Mast/stem cell growth factor receptor Kit | *Homo sapiens* | `IC50` | **`10 nM`** |
| BV-173 | *Homo sapiens* | `IC50` | **`10.89 nM`** |
| Mitogen-activated protein kinase kinase kinase 20 | *Homo sapiens* | `Kd` | **`11 nM`** |
| Platelet-derived growth factor receptor beta | *Homo sapiens* | `Kd` | **`16 nM`** |

> **27 cible(s) sous le seuil de `100 nM` du projet** sur 837 quantifiees. La plus puissante : Epithelial discoidin domain-containing receptor 1 a **`1.1 nM`**.

## 4. Analyse

**Vingt-sept cibles sous `100 nM`, et une mise en garde encadree sur la mort subite.**

Identite confirmee par InChIKey exact : `CHEMBL255863`, **`NILOTINIB`**, **`max_phase = 4.0`** — approuve (Tasigna, leucemie myeloide chronique). **1 000 mesures, 837 cibles quantifiees, 27 sous `100 nM`** : DDR1 `Kd = 1.1 nM`, ABL1 `2.54 nM`, **PDGFR-alpha `2.54 nM`**, DDR2 `2.54 nM`, **anhydrase carbonique II `Ki = 4.1 nM`**, **KIT `10 nM`**, MAP3K20 `11 nM`, **PDGFR-beta `16 nM`**, et une dizaine de lignees leucemiques entre `2.5` et `25 nM`.

**Securite.** Le nilotinib porte une mise en garde encadree pour **allongement de l'intervalle QT et mort subite** (32 articles PubMed sur `nilotinib` et le QT), et une toxicite vasculaire bien caracterisee : **arteriopathie peripherique occlusive et evenements atherothrombotiques** sous traitement prolonge (56 articles). Pour un usage **chronique et preventif chez des sujets ages**, population deja exposee au risque cardiovasculaire et souvent polymediquee, c'est redhibitoire. 238 articles traitent de la cardiotoxicite des inhibiteurs de tyrosine kinase en general.

**Anti-efficacite.** Au-dela du risque, le profil touche directement la reparation tissulaire : **PDGFR-alpha a `2.54 nM`** (les progeniteurs fibro-adipogeniques, indispensables au soutien des cellules satellites, en dependent — 35 articles), **PDGFR-beta a `16 nM`** (recrutement des pericytes, donc stabilisation des neovaisseaux) et **KIT a `10 nM`** (640 articles sur KIT et cellules souches hematopoietiques ; l'inhibition de KIT frappe les progeniteurs hematopoietiques et les mastocytes).

**Et le confondant de lecture, encore.** Le nilotinib tue les lignees myeloides a `2.5-25 nM`. Dans un essai d'inflammasome sur macrophages, la suppression d'IL-1beta qu'il produirait ne dirait rien de NLRP3.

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