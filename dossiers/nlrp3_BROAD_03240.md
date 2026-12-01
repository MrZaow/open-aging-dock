# Audit IA — `palbociclib` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_03240` · BroadHub `BROAD_03240`
- **Molecule** : `palbociclib` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `AHJRHEGDXFFMBM-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.499 kcal/mol`** (`-9.395` / `-9.603`)
- Dispersion inter-conformations : `0.208 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1798` · QED `0.5754`
- Contacts de poche : `13` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL189963`** (PALBOCICLIB, **`max_phase = 4.0`**)

## 3. Bioactivites — 1000 mesures, 857 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL189963`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Cyclin-dependent kinase 4/cyclin D1 | *Homo sapiens* | `IC50` | **`2 nM`** |
| CDK6/cyclin D1 | *Homo sapiens* | `IC50` | **`3.76 nM`** |
| CDK6/cyclin D2 | *Homo sapiens* | `IC50` | **`9 nM`** |
| Cyclin-dependent kinase 2 | *Homo sapiens* | `IC50` | **`10 nM`** |
| Cyclin-dependent kinase 4/cyclin D | *Homo sapiens* | `IC50` | **`11 nM`** |
| Cyclin-dependent kinase 4 | *Homo sapiens* | `IC50` | **`11 nM`** |
| Cyclin-dependent kinase 6 | *Homo sapiens* | `IC50` | **`16 nM`** |
| Dual specificity protein kinase CLK4 | *Homo sapiens* | `Ki` | **`19.95 nM`** |
| CDK6/cyclin D3 | *Homo sapiens* | `Ki` | **`27 nM`** |
| COLO 205 | *Homo sapiens* | `IC50` | **`36 nM`** |
| Tyrosine-protein kinase JAK3 | *Homo sapiens* | `IC50` | **`63.1 nM`** |
| MOLM-13 | *Homo sapiens* | `IC50` | **`96 nM`** |
| P12-Ichikawa | *Homo sapiens* | `IC50` | **`96.04 nM`** |
| Dual specificity tyrosine-phosphorylation-regulated kinase 1B | *Homo sapiens* | `Ki` | `100 nM` |

> **13 cible(s) sous le seuil de `100 nM` du projet** sur 857 quantifiees. La plus puissante : Cyclin-dependent kinase 4/cyclin D1 a **`2 nM`**.

## 4. Analyse

**Un medicament approuve dont l'effet pharmacologique principal est d'*induire* la senescence cellulaire — dans un programme dont la finalite est de la combattre. C'est le resultat le plus important de ce lot.**

Identite confirmee par InChIKey exact : `CHEMBL189963`, **`PALBOCICLIB`**, **`max_phase = 4.0`** — approuve et commercialise (Ibrance, cancer du sein HR+/HER2-). **1 000 mesures, 857 cibles quantifiees, 13 sous `100 nM`** : **CDK4/cycline D1 `IC50 = 2 nM`**, CDK6/cycline D1 `3.76 nM`, CDK2 `10 nM`, CDK6 `16 nM`, CLK4 `Ki = 19.95 nM`, JAK3 `63.1 nM`.

**Le conflit n'est pas un effet indesirable : c'est l'effet recherche du medicament.** L'inhibition de CDK4/6 bloque la phosphorylation de Rb, arrete le cycle en G1 et **declenche un arret de proliferation qui evolue en senescence etablie**. C'est un fait si bien documente que les inhibiteurs de CDK4/6 servent d'**outil standard pour fabriquer des cellules senescentes en laboratoire** : 149 articles sur PubMed croisent explicitement `palbociclib` et `senescence`, 277 pour la classe entiere.

**Pourquoi c'est disqualifiant ici, et pas seulement genant.** La senescence cellulaire est l'une des sources reconnues de l'inflammation sterile du vieillissement : les cellules senescentes secretent un phenotype inflammatoire (SASP) riche en IL-1beta et IL-6, et c'est **par la boucle NLRP3 / IL-1beta** qu'elles l'entretiennent. **Un candidat anti-NLRP3 qui fabrique des cellules senescentes alimente la source meme qu'il est cense tarir.** 95 articles relient deja l'approche senolytique a la fonction musculaire, et 135 la senescence a la regeneration musculaire : le lien n'est pas theorique.

**Et le confondant de lecture est total.** Un arret de cycle en G1 a `2 nM` supprime la proliferation des monocytes et des macrophages utilises dans les essais d'inflammasome. Toute baisse d'IL-1beta observee serait **indiscernable d'un effet NLRP3**, alors qu'elle ne traduirait qu'un arret de proliferation. 57 articles croisent CDK4/CDK6 et myogenese : l'arret du cycle touche aussi les cellules satellites, dont l'expansion proliferative conditionne la reparation.

**Recommandation.** Un **contre-criblage d'anti-efficacite** est necessaire, distinct du contre-criblage de securite. Pour un programme de longevite, toute affinite sub-micromolaire sur **CDK4, CDK6 ou CDK2** devrait disqualifier d'emblee, quel que soit le score d'amarrage : ce ne sont pas des hors-cibles tolerables, ce sont des inducteurs de l'etat pathologique vise.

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