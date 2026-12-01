# Audit IA — `PLX647` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_03507` · BroadHub `BROAD_03507`
- **Molecule** : `PLX647` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `NODCQQSEMCESEC-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.323 kcal/mol`** (`-10.367` / `-10.278`)
- Dispersion inter-conformations : `0.089 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1667` · QED `0.5001`
- Contacts de poche : `17` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL4224714`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 12 mesures, 2 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL4224714`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mast/stem cell growth factor receptor Kit | *Homo sapiens* | `IC50` | **`16 nM`** |
| Macrophage colony-stimulating factor 1 receptor | *Homo sapiens* | `IC50` | **`28 nM`** |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 2 quantifiees. La plus puissante : Mast/stem cell growth factor receptor Kit a **`16 nM`**.

## 4. Analyse

**Inhibiteur double de KIT et de CSF1R, les deux sous `30 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL4224714`. **12 mesures, 2 cibles quantifiees, et les deux sont sous le seuil** : KIT `IC50 = 16 nM` et le recepteur du facteur stimulant les colonies de macrophages (**CSF1R**) `IC50 = 28 nM`. Le PLX647 est une sonde de reference pour l'inhibition duale KIT/CSF1R.

**Pourquoi la cible CSF1R est particulierement mal choisie ici.** Le CSF1R gouverne la survie, la proliferation et la differenciation des **macrophages**. Or la regeneration musculaire depend de facon critique de l'infiltration macrophagique : les macrophages pro-inflammatoires nettoient le tissu lese, puis leur passage au phenotype reparateur declenche la differenciation des cellules satellites. **Deplete les macrophages, et la regeneration musculaire echoue.**

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). **Ce candidat supprime le compartiment cellulaire qui execute la reparation que le programme cherche a stimuler.** C'est, avec les inhibiteurs de c-MET, de VEGFR2 et de PDGFR de ce meme lot, le quatrieme mecanisme distinct par lequel un candidat BroadHub bloque une etape obligatoire de la regeneration tissulaire.

L'inhibition conjointe de KIT ajoute une toxicite propre : KIT gouverne l'hematopoiese precoce, les mastocytes et les cellules interstitielles de Cajal du tube digestif — d'ou les troubles digestifs et hematologiques de la classe.

**Observation sur la couverture des donnees.** Douze mesures seulement pour une sonde de reference : le dossier ChEMBL est mince, mais les deux valeurs qu'il contient suffisent a trancher. **La resolution d'identite ne necessite pas un dossier volumineux pour changer le verdict — ici, deux mesures suffisent a faire passer le candidat de `propre` a rejete.**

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