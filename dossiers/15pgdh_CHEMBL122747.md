# Audit IA — `CHEMBL122747` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL122747`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(Cc2cccnc2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.898 kcal/mol`** (conformations : `-9.996` / `-9.8` kcal/mol)
- Dispersion inter-conformations : `0.196 kcal/mol`
- Nouveaute : Tanimoto max `0.1719` · QED `0.7367`
- Contacts de poche : `12` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, PRO183_A, SER138_A, TYR151_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 235.29` · `AlogP = 3.53` · `QED = 0.74` · `PSA = 33.12` · `HBA/HBD = 2/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`230 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `230 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL122747` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Sixieme naphtol du vivier mesure sur la 5-lipoxygenase.**

`IC50 = 230 nM` sur la 5-lipoxygenase (preparation cytosolique brute). Au-dessus du seuil de `100 nM` — de 130 % — donc `propre` pour le filtre.

**La serie complete, maintenant auditee.** Les six naphtols du vivier mesures sur la 5-LOX : `CHEMBL122929` (`24 nM`), `CHEMBL123604` (`140 nM`), `CHEMBL123458` (`180 nM`), **celui-ci (`230 nM`)**, `CHEMBL122335` (`7200 nM`) et `CHEMBL121928` (`40000 nM`). **Un facteur 1 667 entre les extremes, pour une fourchette de score d'amarrage de `0.40 kcal/mol`.** L'ordre du classement est approximativement le bon — ce qui merite d'etre note et n'est pas le cas de toutes les series de ce vivier — mais l'amplitude n'a aucun rapport : `0.40 kcal/mol` correspondrait a un facteur 2, pas 1 667.

**Bilan de la cascade des eicosanoides dans ce vivier.** L'amarrage contre la poche de la 15-PGDH a selectionne des ligands de six acteurs de cette cascade : la **5-lipoxygenase** (six composes mesures, `24` a `40000 nM`), la **LTA4 hydrolase** (trois composes, `55`, `130` et `280 nM`, tous confirmes en sang total), les **aldo-ceto-reductases** AKR1B1/AKR1B10 (`98` et `20 nM`, l'AKR1B1 metabolisant elle-meme les prostaglandines), le **recepteur CysLT1** (`110 nM`), les **quatre recepteurs de la PGE2** (`CHEMBL124199`, EP2 `150 nM`) et les **cyclooxygenases** COX-1 et COX-2.

**Cette convergence a deux lectures, et il faut donner les deux.** Elle indique que la poche modelisee se comporte reellement comme un site de reconnaissance de mediateur lipidique, ce qui est un bon signe pour le modele. Et elle signifie que **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour plusieurs de ces composes sans que la 15-PGDH y soit pour rien.** Je recommande d'ajouter 5-LOX, LTA4H, COX-1/COX-2, AKR1B1 et le panel des recepteurs prostanoides au contre-criblage obligatoire du programme.

**Alerte de mecanisme.** Un naphtol est un phenol etendu : il inhibe les lipoxygenases a la fois en chelatant le fer non hemique du site actif et **en reduisant directement le radical lipidique**. Ce second mecanisme est une activite redox, non specifique par construction, et il rend suspect tout dosage d'oxydoreductase suivi par l'apparition du NADH a 340 nm — c'est-a-dire le dosage standard de la 15-PGDH.

**Particularite de cette molecule.** C'est la seule des six ou le second aromatique est une **pyridine** et non un benzene. L'azote pyridinique abaisse le `cLogP` a `3.53` et ajoute un accepteur de liaison hydrogene — d'ou les 2 contacts polaires sur 12, au-dessus de la mediane du vivier. `MW = 235.3`, `QED = 0.737`, dispersion inter-conformations de `0.196 kcal/mol`.

**Donnees requises : 5-LOX sur enzyme recombinante purifiee plutot que preparation brute, et dosage 15-PGDH en format orthogonal par detection du produit.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*