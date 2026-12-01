# Audit IA — `alectinib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_00257` · BroadHub `BROAD_00257`
- **Molecule** : `alectinib` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `KDGFLJKFZUIJMX-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.553 kcal/mol`** (`-10.772` / `-10.335`)
- Dispersion inter-conformations : `0.437 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.25` · QED `0.5821`
- Contacts de poche : `14` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1738797`** (ALECTINIB, **`max_phase = 4.0`**)

## 3. Bioactivites — 695 mesures, 329 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1738797`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| ALK tyrosine kinase receptor | *Homo sapiens* | `IC50` | **`0.59 nM`** |
| Unchecked | *?* | `IC50` | **`1 nM`** |
| EML4-ALK | *Homo sapiens* | `IC50` | **`2 nM`** |
| KARPAS-299 | *Homo sapiens* | `IC50` | **`3 nM`** |
| NON-PROTEIN TARGET | *?* | `Potency` | **`3.3 nM`** |
| SR | *Homo sapiens* | `IC50` | **`3.4 nM`** |
| NB1 | *Homo sapiens* | `IC50` | **`4.5 nM`** |
| Proto-oncogene tyrosine-protein kinase receptor Ret | *Homo sapiens* | `IC50` | **`4.8 nM`** |
| NCI-H2228 | *Homo sapiens* | `IC50` | **`6.5 nM`** |
| NCI-H3122 | *Homo sapiens* | `IC50` | **`9 nM`** |
| Cyclin-G-associated kinase | *Homo sapiens* | `IC50` | **`10 nM`** |
| SRSF protein kinase 1 | *Homo sapiens* | `IC50` | **`11 nM`** |
| SRSF protein kinase 2 | *Homo sapiens* | `IC50` | **`28.2 nM`** |
| Ephrin type-A receptor 1 | *Homo sapiens* | `Kd` | `193 nM` |

> **13 cible(s) sous le seuil de `100 nM` du projet** sur 329 quantifiees. La plus puissante : ALK tyrosine kinase receptor a **`0.59 nM`**.

## 4. Analyse

**Un troisieme medicament approuve dans ce seul lot, inhibiteur d'ALK a `0.59 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL1738797`, **`ALECTINIB`**, **`max_phase = 4.0`** — approuve (Alecensa, cancer bronchique ALK-positif). **695 mesures, 329 cibles quantifiees, 13 sous `100 nM`** : ALK `IC50 = 0.59 nM`, fusion EML4-ALK `2 nM`, **RET `4.8 nM`**, GAK `10 nM`, **SRPK1 `11 nM`**, SRPK2 `28.2 nM`, et cinq lignees tumorales entre `3` et `9 nM`.

**Securite en usage chronique preventif.** L'alectinib est associe en clinique a une **myalgie et a des elevations de la creatine phosphokinase** frequentes — un signal musculaire direct, particulierement mal venu dans un programme dont le critere d'efficacite est la fonction musculaire : **tout effet myotoxique serait lu comme un echec d'efficacite**, ou, pire, masquerait un benefice reel. S'y ajoutent une hepatotoxicite, une bradycardie et une photosensibilite.

**Hors-cibles structurants.** Le **RET a `4.8 nM`** est un recepteur de facteur neurotrophique (ligands de la famille GDNF), ce qui prolonge le probleme releve sur le larotrectinib de ce meme lot : **deux candidats du lot bloquent la signalisation neurotrophique**, voie dont depend le maintien de l'innervation musculaire. Les **kinases SRPK1/2 a `11` et `28 nM`** controlent l'epissage alternatif par phosphorylation des facteurs SR : leur inhibition a des consequences transcriptomiques larges, non circonscrites, qui rendraient ininterpretable toute lecture omique.

**Et le confondant.** Cinq lignees cellulaires inhibees sous `10 nM` : l'activite antiproliferative suffit a elle seule a faire chuter l'IL-1beta dans un essai sur macrophages, sans qu'aucune action sur NLRP3 ne soit requise.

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