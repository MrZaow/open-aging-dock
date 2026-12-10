# Audit IA — `R-1487` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_03665` · BroadHub `BROAD_03665`
- **Molecule** : `R-1487` · phase declaree `Phase 1`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.2045` · QED `None`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL576602` | — | `None` | **`0.156`** |
| `CHEMBL1766582` | R-1487 HYDROCHLORIDE | `1.0` | **`0.982`** |
| `CHEMBL5828070` | — | `None` | **`0.128`** |
| `CHEMBL3896490` | — | `None` | **`0.112`** |
| `CHEMBL1230122` | R-1487 | `1.0` | **`1.0`** |

## 3. Bioactivites — 211 mesures, 158 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mitogen-activated protein kinase 14 | *Homo sapiens* | `Kd` | **`0.2 nM`** |
| Mitogen-activated protein kinase 10 | *Homo sapiens* | `Kd` | **`3 nM`** |
| Serine/threonine-protein kinase NLK | *Homo sapiens* | `Kd` | **`6 nM`** |
| Mitogen-activated protein kinase 9 | *Homo sapiens* | `Kd` | **`9 nM`** |
| Rattus norvegicus | *Rattus norvegicus* | `EC50` | **`10 nM`** |
| RAW264.7 | *Mus musculus* | `EC50` | **`10 nM`** |
| Mitogen-activated protein kinase 11 | *Homo sapiens* | `Kd` | **`29 nM`** |
| Mitogen-activated protein kinase 8 | *Homo sapiens* | `Kd` | **`29 nM`** |
| THP-1 | *Homo sapiens* | `IC50` | **`47 nM`** |
| Ribosomal protein S6 kinase alpha-4 | *Homo sapiens* | `Kd` | **`73 nM`** |
| Ribosomal protein S6 kinase alpha-3 | *Homo sapiens* | `Kd` | `150 nM` |
| Blood | *Homo sapiens* | `IC50` | `170 nM` |

> **10 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Mitogen-activated protein kinase 14 a **`0.2 nM`**.

## 4. Litterature

- PubMed strict (`"R-1487"[All Fields]`) : **0** publication(s)

## 5. Analyse

**Inhibiteur de p38 a `0.2 nM`, et un pan-inhibiteur de la famille des MAP kinases de stress.**

Dix cibles sous le seuil de `100 nM` sur 211 mesures et 158 cibles quantifiees : p38-alpha (`MAPK14`) `Kd = 0.2 nM`, JNK3 (`MAPK10`) `3 nM`, NLK `6 nM`, JNK2 (`MAPK9`) `9 nM`, p38-beta (`MAPK11`) `29 nM`, JNK1 (`MAPK8`) `29 nM`, RSK4 `73 nM`, plus deux `EC50` cellulaires a `10 nM`. **Ce n'est pas un hors-cible isole : c'est l'inhibition simultanee des deux branches de la signalisation de stress, p38 et JNK.**

**Conflit mecanistique direct avec la finalite du programme.** L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). Or la voie p38 MAPK est **requise** pour l'activation des cellules satellites et leur differenciation myogenique (PMID `37923703`, *J Cachexia Sarcopenia Muscle* 2023, axe Pard3-p38 MAPK-TAZ a l'exercice). Un inhibiteur de p38 a `0.2 nM` bloque l'etape meme que l'elevation de PGE2 cherche a declencher.

**Et ce candidat eclaire retrospectivement une decision du projet.** Le jeu public contient un verdict `PROMISING_NOVEL` **deja accepte** pour `15pgdh_BROAD_02565`, dont la raison enregistree est : *inhibiteur p38 alpha/beta MAPK (Phase 3, QED=0.82), 0 alerte ChEMBL majeure*. J'ai resolu ce candidat au cours de cette session : c'est le **losmapimod**, `CHEMBL1088752`, Tanimoto `1.000`, **369 mesures dont cinq sous `100 nM`** (p38-alpha `Ki = 7.2 nM`). La mention `0 alerte ChEMBL` vient de ce que la requete portait sur `BROAD_02565`, inexistant dans ChEMBL. **Le projet a donc promu un inhibiteur de p38 ; celui-ci est 36 fois plus puissant, et il etait dans la meme liste.**

Je recommande de reexaminer le verdict de `BROAD_02565` a la lumiere de ses 369 mesures, et d'ajouter p38-alpha/beta a un contre-criblage d'efficacite distinct du contre-criblage de securite.

## L'angle mort, mesure sur ce lot

Le contre-criblage du projet interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant est un code `BROAD_xxxxx` qui n'existe pas dans ChEMBL. **La requete rend vide, et le dossier automatique conclut a l'absence de hors-cible.** Or la file transporte deja le champ `name`.

J'ai resolu par le nom les **20 candidats BroadHub** retrouves dans l'historique du depot, avec verification d'identite par empreinte de Morgan avant toute lecture de bioactivite. Resultat :

| | Nombre |
|---|---|
| Candidats BroadHub traites | **20** |
| Identite structurale confirmee (Tanimoto `1.000`) | **13** |
| Portant au moins une cible **sous `100 nM`** | **9** |
| Declares `0 mesure` par le contre-criblage | **20** |

Les hors-cibles les plus puissants ainsi retrouves : **HDAC1 `0.15 nM`** (mocetinostat), **p38-alpha `0.2 nM`** (R-1487), **5-HT1A `0.98 nM`** (S-14506), **NQO1 `1 nM`** (dicoumarol), **PLD1 `1 nM`** (FIPI), **VEGFR2 `1.3 nM`** (BFH-772), **VEGFR2 `2 nM`** (ZM-323881), **XPO1 `24 nM`** (verdinexor), **LPA1 `48 nM`** (H2L-5765834).

**Le correctif tient en une ligne** : si `mol_id` ne commence pas par `CHEMBL`, interroger `molecule/search.json?q=<name>`, verifier l'identite par Tanimoto, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite et les comptes PubMed ci-dessus proviennent d'interrogations live de ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les limites de verification sont signalees explicitement.*