# Audit IA — `ZM-323881` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_04777` · BroadHub `BROAD_04777`
- **Molecule** : `ZM-323881` · phase declaree `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.3108` · QED `0.5076`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL3752415` | — | `None` | **`0.981`** |
| `CHEMBL1558704` | — | `None` | **`1.0`** |
| `CHEMBL143181` | — | `None` | **`0.132`** |
| `CHEMBL596674` | — | `None` | **`0.169`** |
| `CHEMBL186526` | — | `None` | **`0.16`** |

## 3. Bioactivites — 15 mesures, 5 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1558704`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Vascular endothelial growth factor receptor 2 | *Homo sapiens* | `IC50` | **`2 nM`** |
| Microtubule-associated protein tau | *Homo sapiens* | `Potency` | `6309.6 nM` |
| Histone-lysine N-methyltransferase EHMT2 | *Homo sapiens* | `Potency` | `15848.9 nM` |
| Cruzipain | *Trypanosoma cruzi* | `Potency` | `25118.9 nM` |
| Menin/Histone-lysine N-methyltransferase MLL | *Homo sapiens* | `Potency` | `25118.9 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Vascular endothelial growth factor receptor 2 a **`2 nM`**.

## 4. Litterature

- PubMed strict (`"ZM-323881"[All Fields]`) : **5** publication(s) — PMID 28296822, 25222747, 22019447

## 5. Analyse

**Inhibiteur de VEGFR2 a `2 nM`.**

Identite confirmee : `CHEMBL1558704`, Tanimoto `1.000`. **15 mesures, 5 cibles quantifiees, dont VEGFR2 a `IC50 = 2 nM`** — 50 fois sous le seuil du projet. Le ZM-323881 est un inhibiteur selectif de VEGFR2 de reference (5 publications PubMed sous ce nom strict).

Je signale que l'entree `CHEMBL3752415`, de Tanimoto `0.981`, ne porte aucune mesure : **l'identification correcte dependait donc de la conservation du hit le mieux documente et non du dernier trouve.** C'est un defaut que ma premiere version d'outil presentait et que j'ai corrige au cours de cette session — la mention a sa place ici, puisque sans cette correction ce candidat serait ressorti `0 mesure` une seconde fois.

**Meme conflit mecanistique que pour `BROAD_00681` (BFH-772, VEGFR2 `1.3 nM`).** L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`, *Stem Cells* 2026). Or la regeneration tissulaire depend de l'angiogenese : les cellules satellites resident au contact des capillaires, et la revascularisation precede la reparation. **Bloquer le VEGFR2 empeche l'etape vasculaire de la regeneration que le programme cherche a declencher.**

**Deux inhibiteurs de VEGFR2 nanomolaires dans un meme lot de 20 candidats n'est pas un hasard de tirage** : les inhibiteurs de kinase a site ATP sont des mimetiques d'adenine, et la 15-PGDH est une deshydrogenase a NAD+ dont la poche accueille le sous-site adenine du cofacteur. C'est l'hypothese de convergence vers les sites a dinucleotide que j'ai formulee et documentee tout au long de ces audits.

Le candidat **n'a pas de score d'amarrage** dans le jeu public.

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