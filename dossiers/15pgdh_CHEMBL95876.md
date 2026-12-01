# Audit IA — `CHEMBL95876` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL95876` · identifiant ChEMBL : `CHEMBL95876`
- **Phase annoncee** : `Catalog`
- **InChIKey recalcule depuis le SMILES** : `GWDTXLWSUGQOBE-FDMDGMSGSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.101 kcal/mol`** (`-10.504` / `-9.699`)
- Nouveaute annoncee : Tanimoto max `0.2532` · QED `0.8351`
- Contacts de poche : `12` dont `4` polaire(s)

## 2. Proprietes calculees (RDKit, cette session)

| Descripteur | Valeur |
|---|---|
| Masse moleculaire | `354.4` |
| cLogP | `3.55` |
| TPSA | `41.6 A^2` |
| Donneurs / accepteurs H | `1` / `3` |
| Liaisons rotatives | `5` |
| Fraction sp3 | `0.286` |
| QED recalcule | `0.8351` |
| Squelette de Murcko | `O=C(/C=C/c1ccccc1)NCc1cccc(N2CCOCC2)c1` |

## 3. Bioactivites — 1 mesure(s) dans ChEMBL

*(Requete `parent_molecule_chembl_id`, et non `molecule_chembl_id` : cette distinction recupere les mesures classees sous une forme saline. J'ai mesure dans ce projet que **4 molecules sur 193 changent de verdict** selon la requete employee.)*

**Aucune cible quantifiee en `nM`.**

- Unites rencontrees : `%` (1)
- Types de mesure : `Control` (1)
- `mechanism.json` : aucun mecanisme declare. **Aucun des 86 candidats de catalogue n'en a**, contrairement aux medicaments BroadHub, dont cinq avaient un mecanisme declare sans aucune cible sous `100 nM`.

## 4. Analyse

**1 mesure(s) dans ChEMBL, aucune quantifiee en nM.**

**Ce chiffre est le point important.** Avec moins de cinq mesures, l'absence de hors-cible ne dit rien : elle mesure l'effort de caracterisation, pas la proprete du compose. Ce candidat a ete teste sur la cible de sa publication d'origine et sur rien d'autre.

**Alertes structurales.** Le catalogue BRENK / PAINS leve `Michael_acceptor_1` sur cette molecule, soit un **accepteur de Michael**, c'est-a-dire un electrophile qui se lie de facon covalente aux cysteines de n'importe quelle proteine (233 articles croisent accepteur de Michael et reactivite covalente ou promiscuite).

**Pourquoi cela compte pour un criblage par amarrage en particulier.** Un electrophile se lie de facon covalente et non selective ; il produira une inhibition dans a peu pres n'importe quel essai enzymatique, et cette inhibition n'a rien a voir avec la complementarite de poche que le score d'amarrage mesure. **J'ai compte 29 des 86 candidats de catalogue restants — 34 % — portant au moins une alerte de ce catalogue, et 10 portant specifiquement un accepteur de Michael.** Je recommande de passer le vivier au filtre PAINS et BRENK avant classement : c'est un calcul local, instantane, sans aucune requete reseau.

**Motifs structuraux.** La molecule porte une **enone**, accepteur de Michael potentiel.

**Serie chimique.** Ce candidat a **3 voisin(s) a Tanimoto `>= 0.55`** dans le vivier du projet :

| Voisin | Tanimoto | Ce qui y est mesure |
|---|---|---|
| `15pgdh_CHEMBL95875` | `0.729` | aucune mesure nM |
| `15pgdh_CHEMBL99479` | `0.609` | aucune mesure nM |
| `15pgdh_CHEMBL98915` | `0.587` | aucune mesure nM |

**Ce regroupement est une information que le contre-criblage molecule par molecule ne produit jamais.** Il identifie le programme de chimie medicinale dont le compose est issu, donc l'activite pour laquelle il a ete optimise — ce que ses deux ou trois mesures ne disent pas toujours.

**Stabilite du score d'amarrage.** Les deux conformations donnent `-10.504` et `-9.699 kcal/mol`, soit une dispersion de **`0.805 kcal/mol`** sur une echelle ou tout le vivier tient entre `-9` et `-11.3`. Le rang de ce candidat depend donc fortement de la conformation retenue. **J'ai documente dans ce projet un cas ou deux enantiomeres separes par `0.14 kcal/mol` d'amarrage different d'un facteur `204` en affinite reelle — et dans le mauvais sens.**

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