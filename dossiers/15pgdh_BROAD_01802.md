# Audit IA — `FIPI` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_BROAD_01802` · BroadHub `BROAD_01802`
- **Molecule** : `FIPI` · phase declaree `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- **Candidat non score** : aucune affinite consensus dans le jeu public (il figure dans la liste sans avoir ete amarre).
- Nouveaute annoncee : Tanimoto max `0.1778` · QED `0.4631`

## 2. Identite resolue par le nom (verifiee cette session)

| Entree ChEMBL | Nom | Phase | Tanimoto vs candidat |
|---|---|---|---|
| `CHEMBL398567` | — | `None` | **`1.0`** |

## 3. Bioactivites — 21 mesures, 3 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL398567`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phospholipase D1 | *Homo sapiens* | `IC50` | **`1 nM`** |
| Phospholipase D2 | *Homo sapiens* | `IC50` | **`17 nM`** |
| Phospholipase D1 | *Rattus norvegicus* | `IC50` | **`33 nM`** |

> **3 cible(s) sous le seuil de `100 nM` du projet.** La plus puissante : Phospholipase D1 a **`1 nM`**.

## 4. Litterature

- PubMed strict (`"FIPI"[All Fields]`) : **66** publication(s) — PMID 42735869, 42718655, 42320545

## 5. Analyse

**Inhibiteur de phospholipase D a `1 nM`.**

Identite confirmee : `CHEMBL398567`, Tanimoto `1.000`. **21 mesures, 3 cibles sous le seuil** : PLD1 `IC50 = 1 nM` et `33 nM` (deux essais), PLD2 `17 nM`. **66 publications PubMed.** Le FIPI est l'inhibiteur pan-PLD de reference, utilise comme outil pharmacologique standard.

**Pourquoi la cible est problematique au-dela du seuil.** Les phospholipases D hydrolysent la phosphatidylcholine en **acide phosphatidique**, second messager lipidique qui regule le trafic vesiculaire, le cytosquelette d'actine et l'activation de mTOR. Trois consequences :

1. **L'acide phosphatidique est un activateur direct de mTORC1**, voie centrale de la synthese proteique musculaire. **Inhiber la PLD reduit la signalisation mTOR, donc l'anabolisme musculaire** — exactement l'inverse de ce qu'un programme contre la sarcopenie recherche.
2. L'inhibition pan-PLD1/PLD2 touche une fonction cellulaire generale, pas une voie pathologique isolee.
3. **Confusion mecanistique** : la PLD participe a la liberation d'acide arachidonique, donc a la production des eicosanoides. Un inhibiteur de PLD modifie le flux en amont de la PGE2, et tout effet observe sur les prostaglandines serait ininterpretable quant a la 15-PGDH.

C'est la septieme fois dans ce projet qu'un candidat touche la cascade des eicosanoides — apres la 5-lipoxygenase (sept composes), la LTA4 hydrolase (quatre), les aldo-ceto-reductases, le recepteur CysLT1, les cyclooxygenases et les quatre recepteurs de la PGE2.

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