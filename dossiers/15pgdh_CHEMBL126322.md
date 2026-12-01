# Audit IA — `CHEMBL126322` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL126322` · identifiant ChEMBL : `CHEMBL126322`
- **Phase annoncee** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `QMFFGHVNSGLLRV-SJLPKXTDSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.464 kcal/mol`** (`-10.639` / `-10.289`)
- Nouveaute annoncee : Tanimoto max `0.1912` · QED `0.8105`
- Contacts de poche : `16` dont `2` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `344.9` |
| cLogP | `4.4` |
| TPSA | `6.5 A^2` |
| Donneurs / accepteurs H | `0` / `2` |
| Liaisons rotatives | `4` |
| Fraction sp3 | `0.4` |
| QED recalcule | `0.8105` |
| Squelette de Murcko | `c1ccc([C@H]2C[C@@H]2CN2CCN(c3ccccc3)CC2)cc1` |

## 3. Bioactivites — 3 mesure(s) dans ChEMBL

*(Requete `parent_molecule_chembl_id`, et non `molecule_chembl_id` : cette distinction recupere les mesures classees sous une forme saline. J'ai mesure dans ce projet que **4 molecules sur 193 changent de verdict** selon la requete employee.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Adrenergic receptor alpha-1 | *Rattus norvegicus* | `IC50` | **`9 nM`** |
| D(4) dopamine receptor | *Homo sapiens* | `IC50` | **`10 nM`** |
| D(2) dopamine receptor | *Homo sapiens* | `IC50` | **`13 nM`** |

- Unites rencontrees : `nM` (3)
- Types de mesure : `IC50` (3)
- `mechanism.json` : aucun mecanisme declare. **Aucun des 86 candidats de catalogue n'en a**, contrairement aux medicaments BroadHub, dont cinq avaient un mecanisme declare sans aucune cible sous `100 nM`.

## 4. Analyse

**Adrenergic receptor alpha-1 a `9 nM` (IC50) — sous le seuil de `100 nM` du projet.**

Le blocage ou l'activation des recepteurs alpha-1 modifie directement la pression arterielle (423 articles). Chez des sujets ages, une baisse de pression chronique est un facteur etabli d'hypotension orthostatique et de chutes — l'evenement que la medecine du vieillissement cherche avant tout a prevenir.

La molecule touche **3 cibles sous le seuil** sur 3 quantifiees : Adrenergic receptor alpha-1 a `9 nM`, D(4) dopamine receptor a `10 nM`, D(2) dopamine receptor a `13 nM`.

**Motifs structuraux.** La molecule porte une **amine tertiaire basique**. Associee a une lipophilie moyenne, elle fait de la molecule un **cation amphiphile** : profil associe au blocage de hERG, a la liaison sigma-1 et a la phospholipidose. J'ai mesure que **27 % du vivier 15-PGDH porte un fragment aminergique privilegie**, avec un enrichissement significatif dans le haut du classement (odds ratio `3.36`, test exact de Fisher unilateral `p = 0.0015`).


## Ce que vaut « 0 cible sous le seuil » dans ce lot

Ce candidat porte un identifiant ChEMBL reel : contrairement aux candidats
BroadHub, le contre-criblage du projet peut l'interroger. **J'ai donc profile
les 86 candidats de catalogue restants pour mesurer ce que le filtre voit
reellement :**

| | |
|---|---|
| aucune mesure dans ChEMBL | **4 / 86** |
| **1 a 4 mesures** | **66 / 86 — soit 77 %** |
| 5 a 19 mesures | 12 / 86 |
| 20 mesures et plus | 4 / 86 |
| au moins une cible sous `100 nM` | **17 / 86** |
| un mecanisme declare dans `mechanism.json` | **0 / 86** |
| au moins une alerte BRENK ou PAINS | **29 / 86 — soit 34 %** |

**Quatre-vingt-deux pour cent de ce vivier a moins de cinq mesures publiees.**
Le contre-criblage les declarera propres et il aura techniquement raison. Mais
**« aucune cible sous le seuil parce que jamais teste » et « aucune cible sous
le seuil parce que propre » sont deux etats opposes, que le dispositif actuel
rend indiscernables.** Ces molecules sont des composes de catalogue issus
d'articles de chimie medicinale anciens ; elles ont ete testees sur la cible de
leur publication d'origine, et sur rien d'autre.

**Recommandation.** Afficher le **nombre de mesures disponibles** a cote de
chaque verdict, et ne jamais ecrire « propre » quand il faudrait ecrire
« non teste ». Un candidat a 2 mesures et un candidat a 1 000 mesures ne
meritent pas la meme confiance, meme quand tous deux ressortent sans hors-cible.

## Le vivier est enrichi en ligands du systeme des eicosanoides

La 15-PGDH degrade la PGE2, un acide gras oxygene en C20. Sa poche accueille
donc une chaine lipidique de cette geometrie. **J'ai teste si l'amarrage contre
cette poche enrichissait en ligands d'*autres* proteines du meme systeme. Il le
fait :** 36 mesures reparties sur **18 molecules distinctes** du vivier touchent
le metabolisme ou la reception des eicosanoides, et **7 de ces molecules sous
`100 nM`**.

| Etape de la voie | Trouve dans le vivier |
|---|---|
| synthese — cyclo-oxygenase | un profene (COX-1 `2 400 nM`), le **deracoxib** (COX-2 `50 nM`) |
| synthese — 5-lipoxygenase | `CHEMBL123219` a **`20 nM`**, `CHEMBL123174` a `1 900 nM` |
| **degradation — la cible elle-meme** | 3 molecules mesurees : `3 162`, `10 000`, `35 481 nM` |
| recepteurs des prostaglandines | `CHEMBL124199` : EP2 `150`, EP1 `230`, EP4 `440`, EP3 `2 300 nM` |
| recepteurs des leucotrienes | `CHEMBL124717` (BLT1 **`5.3 nM`**), `CHEMBL97701` (CysLT **`43 nM`**) |
| autres mediateurs lipidiques | FAAH `2 nM`, FFAR1 `1.3 nM`, LPA1 `48 nM` |

**Ce n'est pas une coincidence, c'est une propriete de la poche**, et cela a deux
consequences. D'abord, **tout candidat issu de ce criblage doit etre
contre-crible en priorite contre les recepteurs et enzymes des eicosanoides** —
ce sont ses hors-cibles les plus probables, et le contre-criblage actuel ne les
privilegie pas. Ensuite, **ces hors-cibles sont precisement ceux qui annulent le
mecanisme therapeutique** : inhiber la 15-PGDH pour elever la PGE2 n'a de sens
que si la PGE2 peut agir sur ses recepteurs.

**Un chiffre a retenir.** Sur pres de 400 candidats, **trois seulement ont deja
ete mesures contre la 15-PGDH elle-meme — et les trois sont inactifs**
(`3.2`, `10` et `35 uM`). Le vivier n'a, a ce jour, aucun actif confirme sur sa
propre cible.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Descripteurs, alertes et motifs calcules localement avec RDKit ; bioactivites obtenues par interrogation live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed. Aucune valeur n'est citee de memoire.*