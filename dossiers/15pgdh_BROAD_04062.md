# Audit IA — `solcitinib` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04062` · BroadHub `BROAD_04062`
- **Molecule** : `solcitinib` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `MPYACSQFXVMWNO-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.006 kcal/mol`** (`-9.866` / `-10.147`)
- Dispersion inter-conformations : `0.281 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.3077` · QED `0.743`
- Contacts de poche : `12` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3301606`** (SOLCITINIB, **`max_phase = 2.0`**)

## 3. Bioactivites — 40 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL3301606`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tyrosine-protein kinase JAK1 | *Homo sapiens* | `IC50` | **`6.6 nM`** |
| Tyrosine-protein kinase JAK2 | *Homo sapiens* | `IC50` | **`67 nM`** |
| Tyrosine-protein kinase JAK3 | *Homo sapiens* | `IC50` | `100 nM` |
| Non-receptor tyrosine-protein kinase TYK2 | *Homo sapiens* | `IC50` | `219 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `19952.6 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 5 quantifiees. La plus puissante : Tyrosine-protein kinase JAK1 a **`6.6 nM`**.

## 4. Analyse

**Inhibiteur de JAK1 a `6.6 nM`, avec une selectivite JAK1/JAK2 de seulement 10.**

Identite confirmee par InChIKey exact : `CHEMBL3301606`, **`SOLCITINIB`**, **`max_phase = 2.0`** (la file annonce `Phase 1`). **40 mesures, 5 cibles quantifiees, 2 sous le seuil** : JAK1 `IC50 = 6.6 nM` et JAK2 `67 nM`.

**Les deux valeurs sont sous le seuil de `100 nM`, et le rapport entre elles est le probleme.** Une selectivite JAK1 / JAK2 d'un facteur 10 seulement signifie qu'aux concentrations efficaces sur JAK1, JAK2 est substantiellement inhibee. **L'inhibition de JAK2 est precisement ce qui produit l'anemie, la neutropenie et la thrombopenie de la classe des jakinibs**, par blocage de la signalisation de l'erythropoietine et du GM-CSF.

**Pourquoi c'est redhibitoire pour ce programme.** Les inhibiteurs de JAK portent un avertissement de classe sur les infections graves — zona, tuberculose —, les evenements thrombotiques et la mortalite cardiovasculaire chez le sujet age. **La population visee par une prevention du vieillissement est exactement celle chez qui ces risques sont les plus eleves.** Le solcitinib a de surcroit ete interrompu en developpement apres des signaux hepatiques.

**Un confondant mecanistique s'y ajoute.** La voie JAK/STAT transmet la signalisation de l'IL-6 et de nombreuses cytokines inflammatoires. **Un inhibiteur de JAK1 produirait un effet anti-inflammatoire franc dans tout modele in vivo**, sans aucun rapport avec la 15-PGDH. C'est le meme piege que pour les inhibiteurs de 5-LOX, de LTA4 hydrolase et de COX que j'ai releves dans ce vivier — mais sur la voie des cytokines plutot que sur celle des eicosanoides.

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