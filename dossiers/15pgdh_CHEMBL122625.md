# Audit IA — `CHEMBL122625` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122625`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(Cc2ccncc2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.802 kcal/mol`** (conformations : `-9.915` / `-9.689` kcal/mol)
- Dispersion inter-conformations : `0.226 kcal/mol`
- Nouveaute : Tanimoto max `0.1692` · QED `0.7367`
- Contacts de poche : `12` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 235.29` · `AlogP = 3.53` · `QED = 0.74` · `PSA = 33.12` · `HBA/HBD = 2/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`140 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `140 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122625` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Septieme naphtol du vivier mesure sur la 5-lipoxygenase — et un isomere de position pur.**

`IC50 = 140 nM` sur la 5-lipoxygenase (preparation cytosolique brute). Au-dessus du seuil de `100 nM` — de 40 % — donc `propre` pour le filtre.

**La paire isomerique est parlante.** Cette molecule et `CHEMBL122747`, auditee dans un lot precedent, ont **la meme formule brute et la meme masse** (`235.29`) : ce sont les isomeres 4-pyridyl et 3-pyridyl du meme 1-(pyridylmethyl)-2-naphtol.

| Molecule | Pyridine | 5-LOX | Score |
|---|---|---|---|
| `CHEMBL122625` (celle-ci) | 4-pyridyle | `140 nM` | `-9.802` |
| `CHEMBL122747` | 3-pyridyle | `230 nM` | `-9.898` |

**Le deplacement d'un seul azote dans le cycle change l'activite d'un facteur 1.6 et le score de `0.096 kcal/mol` — et le classement met en tete le moins actif des deux.** L'ordre est inverse.

**La serie complete, maintenant auditee.** Les sept naphtols du vivier mesures sur la 5-LOX : `24`, `140`, `140`, `180`, `230`, `7200` et `40000 nM`. **Un facteur 1 667 entre les extremes, pour une fourchette de score d'amarrage de `0.49 kcal/mol`.**

**Alerte de mecanisme.** Un naphtol est un phenol etendu : il inhibe les lipoxygenases a la fois en chelatant le fer non hemique du site actif et en **reduisant directement le radical lipidique**. Ce second mecanisme est une activite redox, non specifique par construction, et il rend suspect tout dosage d'oxydoreductase suivi par l'apparition du NADH a 340 nm — le dosage standard de la 15-PGDH.

`MW = 235.3`, `cLogP = 3.53`, `QED = 0.737`, **2 contacts polaires sur 12**, dispersion inter-conformations de `0.226 kcal/mol`.

**Donnees requises : 5-LOX sur enzyme recombinante purifiee, et dosage 15-PGDH en format orthogonal par detection du produit plutot que suivi du cofacteur.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*