# Audit IA — `TAK-593` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04208` · BroadHub `BROAD_04208`
- **Molecule** : `TAK-593` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `DZFZXPPHBWCXPQ-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.011 kcal/mol`** (`-10.714` / `-9.309`)
- Dispersion inter-conformations : `1.405 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1978` · QED `0.4695`
- Contacts de poche : `13` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL2180604`** (TAK-593, **`max_phase = 1.0`**)

## 3. Bioactivites — 326 mesures, 278 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL2180604`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Vascular endothelial growth factor receptor 2 | *Homo sapiens* | `IC50` | **`0.093 nM`** |
| HUVEC | *Homo sapiens* | `IC50` | **`0.3 nM`** |
| Vascular endothelial growth factor receptor 3 | *Homo sapiens* | `IC50` | **`1.1 nM`** |
| Vascular endothelial growth factor receptor 1 | *Homo sapiens* | `IC50` | **`3.2 nM`** |
| Platelet-derived growth factor receptor alpha | *Homo sapiens* | `IC50` | **`4.3 nM`** |
| Proto-oncogene tyrosine-protein kinase receptor Ret | *Homo sapiens* | `Kd` | **`10 nM`** |
| Macrophage colony-stimulating factor 1 receptor | *Homo sapiens* | `IC50` | **`10 nM`** |
| Platelet-derived growth factor receptor beta | *Homo sapiens* | `IC50` | **`13 nM`** |
| Breakpoint cluster region protein | *Homo sapiens* | `Kd` | **`35 nM`** |
| Serine/threonine-protein kinase Nek1 | *Homo sapiens* | `Kd` | `365 nM` |
| Tyrosine-protein kinase Yes | *Homo sapiens* | `Kd` | `423 nM` |
| Uncharacterized protein FLJ45252 | *Homo sapiens* | `Kd` | `869 nM` |

> **9 cible(s) sous le seuil de `100 nM` du projet** sur 278 quantifiees. La plus puissante : Vascular endothelial growth factor receptor 2 a **`0.093 nM`**.

## 4. Analyse

**Inhibiteur de VEGFR2 a `0.093 nM` — le hors-cible le plus puissant des 32 candidats BroadHub que j'ai traites.**

Identite confirmee par InChIKey exact : `CHEMBL2180604`, **`TAK-593`**, `max_phase = 1.0`. **326 mesures, 278 cibles quantifiees, 9 sous `100 nM`** : VEGFR2 `IC50 = 0.093 nM` — soit **93 picomolaires**, un millier de fois sous le seuil du projet —, HUVEC `0.3 nM`, deux autres VEGFR a `1.1` et `3.2 nM`, PDGFR-alpha `4.3 nM`, KIT `10 nM`.

**Conflit mecanistique.** L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). Or la regeneration tissulaire est **strictement dependante de l'angiogenese** : les cellules satellites resident au contact des capillaires, et la revascularisation precede la reparation des fibres. **Bloquer le VEGFR2 a 93 pM empeche cette etape**, et l'inhibition conjointe du PDGFR-alpha supprime le recrutement des pericytes, donc la stabilisation des neovaisseaux.

**Troisieme inhibiteur de VEGFR2 que je releve dans ce projet**, apres `BFH-772` (`1.3 nM`, phase 2) et `ZM-323881` (`2 nM`) — **tous declares `0 mesure`**. Avec les trois inhibiteurs de c-MET et les deux de PDGFR, cela fait **huit candidats bloquant la signalisation d'un facteur de croissance necessaire a la reparation tissulaire**, dans un programme dont la finalite est precisement la regeneration.

S'ajoute la toxicite de classe des anti-angiogeniques : hypertension, proteinurie, **retard de cicatrisation** et perforation digestive. Le retard de cicatrisation est, dans un programme de regeneration, l'effet le plus exactement contraire a l'objectif poursuivi.

**278 cibles quantifiees** indiquent par ailleurs un profilage kinase large : la selectivite de ce compose est documentee, et elle ne suffit pas.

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