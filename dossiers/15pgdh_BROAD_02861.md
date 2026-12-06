# Audit IA — `mocetinostat` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_02861` · BroadHub `BROAD_02861`
- **Molecule** : `mocetinostat` · phase declaree `Phase 2`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.1728` · QED `None`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL272980` | MOCETINOSTAT | `2.0` | **`1.0`** |
| `CHEMBL481122` | MOCETINOSTAT DIHYDROBROMIDE | `-1.0` | **`0.981`** |

## 3. Bioactivites — 354 mesures, 49 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL272980`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Histone deacetylase 1 | *Homo sapiens* | `IC50` | **`0.15 nM`** |
| Histone deacetylase 3 | *Homo sapiens* | `IC50` | **`1.66 nM`** |
| Histone deacetylase 2 | *Homo sapiens* | `IC50` | **`22 nM`** |
| Histone deacetylase 3/NCoR1 | *Homo sapiens* | `IC50` | **`22 nM`** |
| ES-2 | *Homo sapiens* | `IC50` | **`25 nM`** |
| Histone deacetylase 3/Nuclear receptor corepressor 2 (HDAC3/NCoR2) | *Homo sapiens* | `IC50` | **`45 nM`** |
| DOHH-2 | *Homo sapiens* | `IC50` | **`74 nM`** |
| NON-PROTEIN TARGET | *?* | `IC50` | `142 nM` |
| Jurkat | *Homo sapiens* | `IC50` | `150 nM` |
| Kasumi 1 | *Homo sapiens* | `IC50` | `151 nM` |
| MV4-11 | *Homo sapiens* | `IC50` | `190 nM` |
| CAKI-1 | *Homo sapiens* | `IC50` | `265 nM` |

> **7 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Histone deacetylase 1 a **`0.15 nM`**.

## 4. Litterature

- PubMed strict (`"mocetinostat"[All Fields]`) : **156** publication(s) — PMID 43046632, 42747587, 42576054, 42498207, 42304476

## 5. Analyse

**Inhibiteur d'histone-desacetylase a `0.15 nM`, en phase 2 d'essai clinique.**

Identite confirmee : `CHEMBL272980`, `MOCETINOSTAT`, `max_phase = 2.0`, Tanimoto `1.000`. **354 mesures, 49 cibles quantifiees, 7 sous le seuil de `100 nM`** : HDAC1 `0.15 nM`, HDAC3 `1.66 nM`, HDAC2 `22 nM`, HDAC3/NCoR1 `22 nM`, plus des `IC50` antiproliferatives de `25` a `74 nM` sur lignees tumorales.

**C'est 667 fois sous le seuil du projet, et le contre-criblage annonce 0 mesure.**

**Pourquoi un inhibiteur d'HDAC est particulierement problematique ici.** Les HDAC de classe I sont des regulateurs transcriptionnels globaux : leur inhibition modifie l'expression de milliers de genes. Trois consequences pour ce programme :

1. **Toxicite de classe documentee** — thrombocytopenie, fatigue, troubles digestifs et surtout **allongement de l'intervalle QT**, qui a limite le developpement de cette famille. Incompatible avec une prevention chronique.
2. **Confusion mecanistique totale.** Un inhibiteur d'HDAC modifie l'expression de la 15-PGDH elle-meme, de la COX-2, des recepteurs EP et de la quasi-totalite des genes inflammatoires. **Tout effet observe sur la PGE2 serait transcriptionnel et non enzymatique** — et un dosage cellulaire ne ferait pas la difference.
3. **Le mocetinostat est de surcroit un benzamide**, chimiotype dont l'inhibition d'HDAC est lente et quasi irreversible : une `IC50` mesuree a un temps unique sous-estime la puissance reelle.

Le candidat **n'a pas de score d'amarrage** dans le jeu public : il figure dans la liste sans avoir ete evalue.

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