# Audit IA — `JNJ-38877618` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02340` · BroadHub `BROAD_02340`
- **Molecule** : `JNJ-38877618` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `KOAWAWHSMVKCON-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.326 kcal/mol`** (`-10.049` / `-10.604`)
- Dispersion inter-conformations : `0.555 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1818` · QED `0.4794`
- Contacts de poche : `16` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL5095255`** (JNJ-38877618, **`max_phase = 1.0`**)

## 3. Bioactivites — 0 mesures, 0 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL5095255`, effectuee pendant cette session.)*

Aucune mesure quantifiee en `nM` pour cette molecule.

## 4. Analyse

**Un candidat de phase 1 present dans ChEMBL avec zero mesure — et un nom qui designe une serie dont un autre membre est a `0.95 nM`.**

Identite confirmee par InChIKey exact : `CHEMBL5095255`, **`JNJ-38877618`**, `max_phase = 1.0`. **Zero mesure dans ChEMBL**, y compris apres interrogation par `parent_molecule_chembl_id`. Le verdict `propre` du contre-criblage est donc, pour une fois, **juste** — mais il reposait sur l'absence d'identifiant, pas sur l'absence de donnees.

**Ce que le code de laboratoire indique.** `JNJ-38877618` appartient a la meme serie numerotee que **`JNJ-38877605`**, que j'ai audite dans ce projet : `CHEMBL2029342`, **360 mesures, 298 cibles, et un c-MET a `0.95 nM`**. Les deux codes ne different que par les deux derniers chiffres, ce qui designe deux composes issus du meme programme de chimie medicinale — chez Johnson & Johnson, le programme d'inhibiteurs de c-MET.

**Je pose cela comme une inference de nomenclature interne, et je la signale comme telle.** Elle n'est pas verifiable a partir des donnees publiques : aucune mesure n'existe pour ce compose precis.

**Pourquoi cela compte neanmoins.** Ce projet contient desormais **trois inhibiteurs de c-MET identifies** — le capmatinib (`0.13 nM`, approuve), le JNJ-38877605 (`0.95 nM`) et le tivantinib (phase 3) — tous initialement declares `0 mesure`. **Le c-MET est le recepteur de l'HGF, signal d'activation des cellules satellites**, donc la cible dont l'inhibition s'oppose le plus directement a la finalite du programme. Si ce quatrieme compose appartient bien a la serie, il partage ce profil.

**Donnees requises, et elles sont indispensables : `IC50` sur c-MET, puis panel de kinases.** Tant qu'elles manquent, ce candidat n'est pas propre — il est non caracterise, ce qui n'est pas la meme chose.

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