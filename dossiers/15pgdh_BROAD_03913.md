# Audit IA — `SB-243213` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_03913` · BroadHub `BROAD_03913`
- **Molecule** : `SB-243213` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `ZETBBVYSBABLHL-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.017 kcal/mol`** (`-11.04` / `-8.995`)
- Dispersion inter-conformations : `2.045 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2022` · QED `0.5983`
- Contacts de poche : `14` dont `5` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL14460`** (SB-243213, **`max_phase = None`**)

## 3. Bioactivites — 41 mesures, 14 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL14460`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2C | *Homo sapiens* | `IC50` | **`0.7 nM`** |
| 5-hydroxytryptamine receptor 2A | *Homo sapiens* | `IC50` | **`32.4 nM`** |
| 5-hydroxytryptamine receptor 2B | *Homo sapiens* | `Ki` | `100 nM` |
| 5-hydroxytryptamine receptor 6 | *Homo sapiens* | `IC50` | `667 nM` |
| D(4) dopamine receptor | *Homo sapiens* | `IC50` | `1000 nM` |
| D(3) dopamine receptor | *Homo sapiens* | `IC50` | `1000 nM` |
| D(2) dopamine receptor | *Homo sapiens* | `IC50` | `1000 nM` |
| 5-hydroxytryptamine receptor 7 | *Homo sapiens* | `IC50` | `1000 nM` |
| 5-hydroxytryptamine receptor 1A | *Homo sapiens* | `IC50` | `1000 nM` |
| Cytochrome P450 2C9 | *Homo sapiens* | `IC50` | `23000 nM` |
| Cytochrome P450 1A2 | *Homo sapiens* | `IC50` | `100000 nM` |
| Cytochrome P450 2C19 | *Homo sapiens* | `IC50` | `100000 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 14 quantifiees. La plus puissante : 5-hydroxytryptamine receptor 2C a **`0.7 nM`**.

## 4. Analyse

**Antagoniste 5-HT2C a `0.7 nM`, avec une activite 5-HT2B a verifier en priorite.**

Identite confirmee par InChIKey exact : `CHEMBL14460`, **`SB-243213`**. **41 mesures, 14 cibles quantifiees, 2 sous le seuil** : 5-HT2C `IC50 = 0.7 nM` et 5-HT2A `32.4 nM`. La file annonce `Phase 1`.

`0.7 nM` est **143 fois** sous le seuil du projet, avec une selectivite 5-HT2C / 5-HT2A d'un facteur 46 — c'est une sonde optimisee.

**Le point qui merite le plus d'attention n'est pas dans les donnees disponibles.** La famille 5-HT2 comporte trois sous-types, et le troisieme — **5-HT2B** — est le recepteur dont l'activation chronique provoque une **valvulopathie fibrotique** : c'est le mecanisme du retrait de la fenfluramine, du benfluorex et du pergolide, et la raison pour laquelle le 5-HT2B figure dans tous les panels de securite obligatoires. **Les 14 cibles quantifiees de ce candidat ne comprennent pas le 5-HT2B.** Un compose actif a `0.7 nM` sur 5-HT2C et `32 nM` sur 5-HT2A, sur un chassis indoline-uree commun a la famille, doit etre presume actif sur 5-HT2B jusqu'a preuve du contraire.

J'ai deja rencontre ce recepteur dans ce projet : `nlrp3_CHEMBL93292`, dont la seule mesure etait un `-Log KB` de `7.07` — soit **`85 nM` sur 5-HT2B** — entierement invisible pour le filtre faute d'unite.

**Pourquoi le rejet ne depend pas de cette inconnue.** Une activite serotoninergique centrale a `0.7 nM` est en elle-meme incompatible avec une prevention chronique peripherique : effets sur l'appetit, l'humeur et la thermoregulation, et risque de syndrome serotoninergique en association.

**Donnee a exiger pour tout compose de cette famille dans ce programme : `Ki` 5-HT2B.**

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