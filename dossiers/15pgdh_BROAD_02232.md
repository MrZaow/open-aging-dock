# Audit IA — `INC-280` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02232` · BroadHub `BROAD_02232`
- **Molecule** : `INC-280` · phase annoncee par la file : `Phase 3`
- **InChIKey recalcule depuis le SMILES** : `LIOLIMKSCNQPLV-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.717 kcal/mol`** (`-10.251` / `-11.183`)
- Dispersion inter-conformations : `0.932 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.163` · QED `0.4889`
- Contacts de poche : `15` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3188267`** (CAPMATINIB, **`max_phase = 4.0`**)

## 3. Bioactivites — 354 mesures, 289 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL3188267`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Hepatocyte growth factor receptor | *Homo sapiens* | `IC50` | **`0.13 nM`** |
| BaF3 | *Mus musculus* | `EC50` | **`0.2 nM`** |
| EBC-1 | *Homo sapiens* | `IC50` | **`1.2 nM`** |
| NCI-H1993 | *Homo sapiens* | `IC50` | **`2.3 nM`** |
| SNU-5 | *Homo sapiens* | `IC50` | **`2.7 nM`** |
| Unchecked | *?* | `EC50` | **`3.3 nM`** |
| Cyclin-dependent kinase-like 5 | *Homo sapiens* | `Kd` | `2042 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `9432.9 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |
| AP2-associated protein kinase 1 | *Homo sapiens* | `Kd` | `30000 nM` |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `Kd` | `30000 nM` |
| Tyrosine-protein kinase ABL2 | *Homo sapiens* | `Kd` | `30000 nM` |

> **6 cible(s) sous le seuil de `100 nM` du projet** sur 289 quantifiees. La plus puissante : Hepatocyte growth factor receptor a **`0.13 nM`**.

## 4. Analyse

**Un medicament approuve, inhibiteur de c-MET a `0.13 nM`, declare sans donnee par le contre-criblage — et c'est le resultat le plus grave de ce lot.**

Identite confirmee par InChIKey exact : `CHEMBL3188267`, **`CAPMATINIB`**, **`max_phase = 4.0`** — c'est-a-dire un medicament **approuve et commercialise** (Tabrecta, cancer bronchique a mutation MET). La file annonce `Phase 3` ; ChEMBL enregistre une approbation.

**354 mesures, 289 cibles quantifiees, 6 sous le seuil de `100 nM`**, dont le recepteur du facteur de croissance hepatocytaire (**c-MET**) a `IC50 = 0.13 nM` et quatre lignees cellulaires MET-dependantes entre `0.2` et `3.3 nM`.

**Pourquoi c'est le conflit mecanistique le plus direct du projet.** L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). **Le c-MET est le recepteur de l'HGF, et l'HGF est le signal qui sort les cellules satellites de quiescence** — l'evenement initial de toute regeneration musculaire. Un inhibiteur de c-MET a `0.13 nM` bloque cet evenement. **Le candidat empeche precisement l'etape que l'elevation de PGE2 cherche a declencher.**

**Et ce n'est pas un cas isole : c'est le troisieme inhibiteur de c-MET que je releve dans ce projet**, apres `JNJ-38877605` (c-MET `0.95 nM`, phase 1) et le **tivantinib** (phase 3, 306 mesures). **Les trois etaient declares `0 mesure` par le contre-criblage.** Trois inhibiteurs d'une meme cible, tous cliniques, tous invisibles — ce n'est plus un accident de tirage, c'est une propriete de la chimiotheque BroadHub, qui est une bibliotheque de composes cliniques et de sondes pharmacologiques.

**Recommandation.** Ajouter **c-MET** a un contre-criblage d'efficacite distinct du contre-criblage de securite, avec un seuil severe : toute affinite sub-micromolaire sur c-MET devrait disqualifier un candidat 15-PGDH. Et, plus largement, traiter l'ensemble de la source BroadHub comme une bibliotheque de medicaments, dont l'identite doit etre resolue avant tout classement.

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

J'ai compare trois methodes de resolution sur les 32 candidats BroadHub que j'ai traites dans ce projet :

| Methode | Resultat |
|---|---|
| par **nom** (`molecule/search.json?q=`) | echoue des que le synonyme n'est pas indexe (flubendazole, A-674563, BIBR-1532 : aucun resultat) |
| par **similarite** de SMILES | echoue silencieusement : `0` voisin a 90 % pour un medicament commercialise |
| par **InChIKey exact**, recalcule localement depuis le SMILES | **resout tous les cas ou la molecule existe dans la base** |

**La methode change le verdict, pas seulement la commodite.** Le radiprodil en est la preuve : la recherche par nom rend une entree de Tanimoto `1.000` **sans aucune mesure**, et seul l'InChIKey retrouve celle qui porte les 43 mesures et le NR2B a `3.162 nM`.

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline). Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire.*