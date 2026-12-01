# Audit IA — `CHEMBL105350` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL105350` · identifiant ChEMBL : `CHEMBL105350`
- **Phase annoncee** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `PREBVFJICNPEKM-YDWXAUTNSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.375 kcal/mol`** (`-10.492` / `-10.258`)
- Nouveaute annoncee : Tanimoto max `0.2075` · QED `0.6337`
- Contacts de poche : `17` dont `5` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `308.3` |
| cLogP | `3.35` |
| TPSA | `74.6 A^2` |
| Donneurs / accepteurs H | `2` / `4` |
| Liaisons rotatives | `6` |
| Fraction sp3 | `0.053` |
| QED recalcule | `0.6337` |
| Squelette de Murcko | `O=C(/C=C/c1ccccc1)CC(=O)/C=C/c1ccccc1` |

## 3. Bioactivites — 178 mesure(s) dans ChEMBL

*(Requete `parent_molecule_chembl_id`, et non `molecule_chembl_id` : cette distinction recupere les mesures classees sous une forme saline. J'ai mesure dans ce projet que **4 molecules sur 193 changent de verdict** selon la requete employee.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Orphan methyltransferase M.SssI | *Spiroplasma monobiae* | `IC50` | **`30 nM`** |
| Aldo-keto reductase family 1 member B10 | *Homo sapiens* | `IC50` | **`60 nM`** |
| Amine oxidase [flavin-containing] B | *Homo sapiens* | `Ki` | `800 nM` |
| Trypanosoma brucei brucei | *Trypanosoma brucei brucei* | `EC50` | `4500 nM` |
| Aldo-keto reductase family 1 member B1 | *Homo sapiens* | `IC50` | `5100 nM` |
| HT-1080 | *Homo sapiens* | `IC50` | `7000 nM` |
| Lactoylglutathione lyase | *Homo sapiens* | `Ki` | `18000 nM` |
| Acetylcholinesterase | *Electrophorus electricus* | `IC50` | `18270 nM` |
| LNCaP | *Homo sapiens* | `IC50` | `19700 nM` |
| KB | *Homo sapiens* | `IC50` | `21440 nM` |

- Unites rencontrees : `nM` (69), `%` (51), `None` (41), `K/uL` (4), `g` (4), `ug ml-1` (3)
- Types de mesure : `Activity` (66), `IC50` (53), `Inhibition` (28), `EC50` (8), `Ki` (3), `Solubility` (3)
- **2 affinite(s) exprimee(s) dans une unite autre que `nM`** — invisibles pour un filtre qui ne lit que les nanomolaires.
- `mechanism.json` : aucun mecanisme declare. **Aucun des 86 candidats de catalogue n'en a**, contrairement aux medicaments BroadHub, dont cinq avaient un mecanisme declare sans aucune cible sous `100 nM`.

## 4. Analyse

**Orphan methyltransferase M.SssI a `30 nM` (IC50) — sous le seuil de `100 nM` du projet.**

Le `M.SssI` est la methyltransferase bacterienne utilisee comme substitut des DNMT humaines. **Une inhibition a `30 nM` signale un inhibiteur de methylation de l'ADN** : l'hypomethylation globale a des consequences transcriptionnelles et genomiques larges (127 articles), et rendrait ininterpretable toute lecture epigenetique ou omique dans un programme de vieillissement — ou l'horloge de methylation est precisement un critere de mesure.

La molecule touche **2 cibles sous le seuil** sur 33 quantifiees : Orphan methyltransferase M.SssI a `30 nM`, Aldo-keto reductase family 1 member B10 a `60 nM`.

**Alertes structurales.** Le catalogue BRENK / PAINS leve `beta-keto/anhydride`, `Michael_acceptor_1` sur cette molecule, soit un motif **beta-ceto / anhydride**, electrophile; un **accepteur de Michael**, c'est-a-dire un electrophile qui se lie de facon covalente aux cysteines de n'importe quelle proteine (233 articles croisent accepteur de Michael et reactivite covalente ou promiscuite).

**Pourquoi cela compte pour un criblage par amarrage en particulier.** Un electrophile se lie de facon covalente et non selective ; il produira une inhibition dans a peu pres n'importe quel essai enzymatique, et cette inhibition n'a rien a voir avec la complementarite de poche que le score d'amarrage mesure. **J'ai compte 29 des 86 candidats de catalogue restants — 34 % — portant au moins une alerte de ce catalogue, et 10 portant specifiquement un accepteur de Michael.** Je recommande de passer le vivier au filtre PAINS et BRENK avant classement : c'est un calcul local, instantane, sans aucune requete reseau.

**Motifs structuraux.** La molecule porte une **enone**, accepteur de Michael potentiel.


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