# Audit IA — `ML365` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02848` · BroadHub `BROAD_02848`
- **Molecule** : `ML365` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `UTAJHKSGYJSZBR-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.237 kcal/mol`** (`-10.451` / `-10.023`)
- Dispersion inter-conformations : `0.428 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2794` · QED `0.7035`
- Contacts de poche : `16` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1081188`** (sans nom enregistre, **`max_phase = None`**)

## 3. Bioactivites — 61 mesures, 7 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1081188`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Potassium channel subfamily K member 3 | *Homo sapiens* | `IC50` | **`4 nM`** |
| Potassium channel subfamily K member 3 | *Rattus norvegicus* | `IC50` | **`12 nM`** |
| Potassium channel subfamily K member 9 | *Homo sapiens* | `IC50` | `260 nM` |
| Metabotropic glutamate receptor 5 | *Rattus norvegicus* | `IC50` | `1350 nM` |
| Potassium voltage-gated channel subfamily KQT member 2 | *Homo sapiens* | `IC50` | `30000 nM` |
| Voltage-gated inwardly rectifying potassium channel KCNH2 | *Homo sapiens* | `IC50` | `30000 nM` |
| Inward rectifier potassium channel 2 | *Homo sapiens* | `IC50` | `30000 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 7 quantifiees. La plus puissante : Potassium channel subfamily K member 3 a **`4 nM`**.

## 4. Analyse

**Inhibiteur de TASK-1 a `4 nM` — et la confirmation d'une serie que j'avais signalee sans pouvoir la nommer.**

Identite confirmee par InChIKey exact : `CHEMBL1081188`. **61 mesures, 7 cibles quantifiees, 2 sous le seuil** : canal potassique K2P3.1 (**TASK-1**) `IC50 = 4 nM` et `12 nM` sur deux essais independants. Le ML365 est la sonde de reference de l'inhibition de TASK-1.

**Ce candidat confirme une observation que j'avais faite sur deux autres molecules du vivier.** `CHEMBL3317848` et `CHEMBL3317853`, audites plus tot, sont deux bis-anilides mesures a `3000 nM` sur TASK-1 — je les avais classes `UNCERTAIN` en signalant que la cible meritait d'etre nommee malgre une puissance micromolaire. **Avec le ML365 a `4 nM`, le vivier contient desormais trois ligands de TASK-1, dont un sub-dizaine-nanomolaire.** La convergence n'etait donc pas fortuite.

**Pourquoi c'est disqualifiant.** TASK-1 est un canal potassique a deux domaines P exprime dans le **myocarde auriculaire**, les corps carotidiens et les motoneurones. Son blocage prolonge la duree du potentiel d'action auriculaire — c'est le mecanisme vise par les antiarythmiques auriculo-selectifs — et il module la **reponse ventilatoire a l'hypoxie** via les corps carotidiens. Chez des sujets ages, dont la prevalence de fibrillation auriculaire et d'apnees du sommeil est elevee, une pharmacologie cardiaque et respiratoire a `4 nM` est inacceptable en prevention chronique.

Aucune donnee hERG n'existe pour ce candidat, ce qui serait le minimum requis pour un bloqueur de canal potassique.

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