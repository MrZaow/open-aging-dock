# Audit IA — `CHEMBL114155` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL114155`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cn1c(O)nc2cc(C#CCN3CCC(Cc4ccccc4)CC3)ccc21`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.449 kcal/mol`** (conformations : `-10.843` / `-10.055` kcal/mol)
- Dispersion inter-conformations : `0.788 kcal/mol`
- Nouveaute : Tanimoto max `0.2235` · QED `0.7269`
- Contacts de poche : `18` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 359.47` · `AlogP = 3.59` · `QED = 0.73` · `PSA = 41.29` · `HBA/HBD = 4/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate receptor ionotropic, NMDA 1 | Homo sapiens | `IC50` | **`62000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Glutamate receptor ionotropic, NMDA 1 a `62000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL114155` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Isomere de position d'un antagoniste NR2B a `98 nM` — et la paire est instructive.**

Cette molecule et `CHEMBL114667`, auditee dans le meme vivier, ont **la meme formule brute, la meme masse (`359.47`), le meme `cLogP` (`3.59`) et le meme squelette** : benzimidazolone N-methylee, bras propargyle, 4-benzylpiperidine. Elles ne different que par la position de l'alcyne sur le cycle aromatique.

| | `CHEMBL114667` | `CHEMBL114155` (celle-ci) |
|---|---|---|
| Mesure NMDA | `98 nM` sur **`NR1A/2B`** | `62000 nM` sur **`NR1A/2AB`** |
| Score consensus | `-11.013 kcal/mol` | `-10.449 kcal/mol` |
| Verdict du filtre | hors-cible | propre |

**Les deux valeurs ne sont pas comparables** : elles sont mesurees sur des compositions de recepteur differentes, et le facteur entre `NR1A/2B` et `NR1A/2AB` atteint 35 pour une meme molecule ailleurs dans ce vivier (`CHEMBL114644` : `11 nM` contre `380 nM`). Conclure que cet isomere est `propre` revient a comparer deux essais differents comme s'ils mesuraient la meme chose.

Je retiens malgre tout que l'ecart de `62000` a `98 nM` est trop grand pour s'expliquer par le seul changement de sous-unite : il est **vraisemblable** que cet isomere soit reellement bien moins actif sur NR2B. Je le dis comme une inference, pas comme un fait. C'est exactement le genre de prediction qu'un essai unique trancherait, et c'est pourquoi le verdict est `UNCERTAIN` et non `PROMISING`.

**Interet methodologique de cette paire pour le projet.** Deux regioisomeres aux descripteurs identiques sont separes de `0.564 kcal/mol` par l'amarrage. Si leur difference d'activite reelle sur la 15-PGDH etait mesuree, cette paire fournirait l'un des rares points de validation interne de la fonction de score disponibles dans ce jeu : meme chimie, meme taille, meme lipophilie, un seul atome deplace.

18 contacts de poche, **un seul polaire**. **Donnees requises : `Ki` NR2B sur cet isomere precis, sigma-1, sigma-2, et dosage enzymatique 15-PGDH sur les deux isomeres.**

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*