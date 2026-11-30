# Audit IA — `CHEMBL94717` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL94717`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C(#Cc1cn[nH]c1)CCN1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.936 kcal/mol`** (conformations : `-9.989` / `-9.882` kcal/mol)
- Dispersion inter-conformations : `0.107 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.8785`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, NAD302_A, PHE185_A, PRO183_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 293.41` · `AlogP = 3.11` · `QED = 0.88` · `PSA = 31.92` · `HBA/HBD = 2/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; Grin1/Grin2b | Rattus norvegicus | `IC50` | **`74 nM`** |
| Glutamate receptor ionotropic, NMDA 3A | Rattus norvegicus | `IC50` | **`67000 nM`** |
| Glutamate receptor ionotropic, NMDA 2C | Rattus norvegicus | `IC50` | **`100000 nM`** |

> Hors-cible le plus puissant : **Glutamate NMDA receptor; Grin1/Grin2b a `74 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL94717` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Profil : antagoniste NR2B a `74 nM`, et le meilleur `QED` du lot — encore une fois la meme configuration.**

| Sous-unite | Valeur |
|---|---|
| `NR1A/2B` (ovocyte de Xenope) | **`IC50 = 74 nM`** |
| `NR1A/2A` | `IC50 = 67000 nM` |
| `NR1A/2C` | `IC50 = 100000 nM` |

Sous le seuil de `100 nM`, avec une selectivite de sous-unite de **905** sur NR2A et **1 351** sur NR2C. **C'est l'un des rares candidats du vivier dont les trois sous-unites ont ete mesurees** — la plupart n'ont qu'une valeur sur `NR1A/2AB`, composition 10 a 35 fois moins sensible qui conduit regulierement a un verdict `propre` errone.

**Les descripteurs sont les meilleurs de ce lot et parmi les meilleurs du vivier :** `QED = 0.879`, `MW = 293.4`, `cLogP = 3.11`, aucune violation de Lipinski, aucune alerte PAINS, dispersion inter-conformations de `0.107 kcal/mol`. Sur toutes les colonnes que le pipeline affiche, ce candidat se presente excellemment. **L'information decisive — une activite centrale a `74 nM` — n'apparait dans aucune d'elles.** C'est la configuration que j'ai rencontree le plus souvent dans ce vivier, et elle est en soi le principal resultat de ces audits.

Structure : pyrazole relie par un bras butynyle a une **4-benzylpiperidine**. Comme pour les coumarines et les tetrahydropyridines de ce vivier, **la puissance est portee par le chassis** : ici le groupe terminal est un simple pyrazole sans decoration, et la molecule reste a `74 nM`.

**Bilan de la serie 4-benzylpiperidine, maintenant largement auditee.** Le vivier compte 26 porteurs de ce fragment (14 % des 183). Les valeurs NR2B mesurees parmi eux : `9 nM`, `11 nM`, `25 nM`, `28 nM`, `31 nM`, `74 nM`, `77 nM`, `98 nM`, `104 nM`, `120 nM`, `1100 nM`. **Deux ordres de grandeur, pour une fourchette de score d'amarrage de `1.5 kcal/mol`, et le seuil de verdict a `100 nM` qui tombe au milieu du nuage.** Le classement ne separe pas la molecule a `9 nM` de celle a `1100 nM` : seule la mesure le fait, et elle n'existe que pour onze des 26.

**Contexte mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) contre 28/132 (21 %) ailleurs — rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*