# Audit IA — `CHEMBL97979` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL97979` · identifiant ChEMBL : `CHEMBL97979`
- **Phase annoncee** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `KVNPCTLYRRUZDP-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.434 kcal/mol`** (`-10.03` / `-10.838`)
- Nouveaute annoncee : Tanimoto max `0.2024` · QED `0.6404`
- Contacts de poche : `14` dont `1` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `402.6` |
| cLogP | `5.85` |
| TPSA | `23.6 A^2` |
| Donneurs / accepteurs H | `0` / `2` |
| Liaisons rotatives | `4` |
| Fraction sp3 | `0.519` |
| QED recalcule | `0.6404` |
| Squelette de Murcko | `O=C1Cc2ccccc2N1C1CCN(Cc2ccc(C3CCCCC3)cc2)CC1` |

## 3. Bioactivites — 7 mesure(s) dans ChEMBL

*(Requete `parent_molecule_chembl_id`, et non `molecule_chembl_id` : cette distinction recupere les mesures classees sous une forme saline. J'ai mesure dans ce projet que **4 molecules sur 193 changent de verdict** selon la requete employee.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Mu-type opioid receptor | *Homo sapiens* | `Ki` | `210 nM` |
| Nociceptin receptor | *Homo sapiens* | `Ki` | `253 nM` |
| Kappa-type opioid receptor | *Homo sapiens* | `Ki` | `3869 nM` |
| Neuronal acetylcholine receptor; alpha3/beta4 | *Rattus norvegicus* | `Ki` | `10000 nM` |
| Neuronal acetylcholine receptor; alpha4/beta2 | *Rattus norvegicus* | `Ki` | `10000 nM` |

- Unites rencontrees : `nM` (7)
- Types de mesure : `Ki` (6), `EC50` (1)
- `mechanism.json` : aucun mecanisme declare. **Aucun des 86 candidats de catalogue n'en a**, contrairement aux medicaments BroadHub, dont cinq avaient un mecanisme declare sans aucune cible sous `100 nM`.

## 4. Analyse

**7 mesure(s) dans ChEMBL, 5 cible(s) quantifiee(s) en nM, aucune sous le seuil ; la plus puissante est Mu-type opioid receptor a `210 nM`.**

**Motifs structuraux.** La molecule porte une **amine tertiaire basique**. Associee a une lipophilie moyenne, elle fait de la molecule un **cation amphiphile** : profil associe au blocage de hERG, a la liaison sigma-1 et a la phospholipidose. J'ai mesure que **27 % du vivier 15-PGDH porte un fragment aminergique privilegie**, avec un enrichissement significatif dans le haut du classement (odds ratio `3.36`, test exact de Fisher unilateral `p = 0.0015`).

**Stabilite du score d'amarrage.** Les deux conformations donnent `-10.03` et `-10.838 kcal/mol`, soit une dispersion de **`0.808 kcal/mol`** sur une echelle ou tout le vivier tient entre `-9` et `-11.3`. Le rang de ce candidat depend donc fortement de la conformation retenue. **J'ai documente dans ce projet un cas ou deux enantiomeres separes par `0.14 kcal/mol` d'amarrage different d'un facteur `204` en affinite reelle — et dans le mauvais sens.**

**Donnees qui leveraient l'incertitude**, par ordre de cout croissant : (1) **une mesure directe d'inhibition de la 15-PGDH** — jamais faite sur ce compose, et c'est pourtant la seule activite que le projet recherche ; (2) un panel de selectivite sur les recepteurs et enzymes des eicosanoides, qui sont les hors-cibles les plus probables pour cette poche ; (3) un test de viabilite cellulaire et un controle de detergent, indispensables pour tout compose portant une alerte d'electrophilie.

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