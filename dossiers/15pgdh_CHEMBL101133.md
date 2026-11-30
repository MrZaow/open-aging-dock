# Audit IA — `CHEMBL101133` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL101133`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCN1CCC(Cc2ccccc2)CC1)Nc1ccccc1F`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.971 kcal/mol`** (conformations : `-10.003` / `-9.938` kcal/mol)
- Dispersion inter-conformations : `0.065 kcal/mol`
- Nouveaute : Tanimoto max `0.1857` · QED `0.8582`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 340.44` · `AlogP = 4.11` · `QED = 0.86` · `PSA = 32.34` · `HBA/HBD = 2/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Histamine H1 receptor | Cavia porcellus | `IC50` | **`832 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Histamine H1 receptor a `832 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL101133` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**`QED = 0.858`, une seule mesure, et un chassis dont onze congeneres du meme vivier sont actifs au nanomolaire.**

Unique mesure : `IC50 = 832 nM` en antagonisme du recepteur H1 de l'histamine (ileon isole de cobaye). Micromolaire, donc `propre` pour le filtre.

**Ce que ce verdict ignore.** La molecule est une **4-benzylpiperidine** reliee par une chaine propanamide a une 2-fluoroaniline. C'est la paire directe de `CHEMBL101790` (H1 `1071 nM`), audite dans un lot precedent, qui porte le meme fragment avec un bras ethylenediamine et un o-toluamide. **Les deux ont ete testees sur H1 et sur rien d'autre.**

**Bilan de la serie 4-benzylpiperidine, maintenant largement auditee.** Le vivier compte 26 porteurs de ce fragment (14 % des 183). Les valeurs NR2B mesurees parmi eux : `9 nM`, `11 nM`, `25 nM`, `28 nM`, `31 nM`, `74 nM`, `77 nM`, `98 nM`, `104 nM`, `120 nM`, `1100 nM`. **Deux ordres de grandeur, pour une fourchette de score d'amarrage de `1.5 kcal/mol`, et le seuil de verdict a `100 nM` qui tombe au milieu du nuage.** Le classement ne separe pas la molecule a `9 nM` de celle a `1100 nM` : seule la mesure le fait, et elle n'existe que pour onze des 26.

Parmi les 26 porteurs de ce fragment, les valeurs mesurees incluent par ailleurs sigma-1 a `2.6 nM`, l'acetylcholinesterase a `3.6 nM`, sigma-2 a `11 nM` et D3 a `0.36 nM`. **Aucune de ces cibles n'a ete testee sur cette molecule-ci.** Une mesure H1 negative ne renseigne en rien sur sigma, NR2B, l'AChE ou les recepteurs dopaminergiques — ce sont des familles sans parente.

Le point est d'autant plus net que les descripteurs sont excellents : `QED = 0.858`, `cLogP = 4.11`, `MW = 340.4`, aucune alerte PAINS, dispersion inter-conformations de `0.065 kcal/mol` — l'un des scores les plus reproductibles du vivier. **Sur les colonnes publiees, c'est un bon candidat ; les colonnes qui trancheraient sont vides.**

Je note tout de meme **2 contacts polaires sur 16**, soit un rapport superieur a la mediane de ce vivier, et un amide secondaire capable d'engager la poche — le mode de liaison propose est un peu plus credible que la moyenne.

**Donnees requises : panel aminergique (sigma-1, sigma-2, D2, D3, 5-HT2A), AChE, NR2B, puis dosage 15-PGDH direct.** Tant qu'il manque, `propre` signifie `non teste`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*