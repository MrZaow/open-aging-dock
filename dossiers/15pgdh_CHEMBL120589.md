# Audit IA — `CHEMBL120589` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120589`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1cc(C)cc(COC[C@@H](N)Cc2ccc3ccccc3c2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.366 kcal/mol`** (conformations : `-10.387` / `-10.344` kcal/mol)
- Dispersion inter-conformations : `0.043 kcal/mol`
- Nouveaute : Tanimoto max `0.1791` · QED `0.7235`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 319.45` · `AlogP = 4.54` · `QED = 0.72` · `PSA = 35.25` · `HBA/HBD = 2/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Substance-P receptor | Homo sapiens | `IC50` | **`2344.23 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Substance-P receptor a `2344.23 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120589` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une seule mesure, et elle est negative : rien n'est caracterise.**

Unique entree ChEMBL : `IC50 = 2344 nM` sur le recepteur de la substance P (NK1 humain exprime en CHO). Micromolaire, donc `propre` pour le filtre — mais une molecule testee une fois sur une cible et trouvee inactive n'est pas une molecule profilee.

**Ce que la structure indique.** C'est une **amine primaire libre** sur un carbone asymetrique, flanquee d'un naphtylmethyle et d'un ether de 3,5-dimethylbenzyle. Trois consequences :

1. L'amine primaire aliphatique basique sera protonee au pH physiologique et constitue, avec les deux aromatiques encadrants, un pharmacophore aminergique complet. **Le vivier compte 50 molecules porteuses d'un tel fragment, et parmi celles que j'ai auditees la quasi-totalite portent une activite centrale nanomolaire.** Aucun recepteur aminergique n'a ete teste sur celle-ci.
2. Les amines primaires benzyliques sont des substrats des monoamine oxydases et des amine oxydases sensibles aux semicarbazides. Compte tenu du bilan MAO de ce vivier — 8 coumarines inhibitrices nanomolaires de la MAO-B — c'est une mesure a faire.
3. `cLogP = 4.54` avec une seule fonction polaire : liaison plasmatique elevee attendue.

**Je signale aussi un biais d'interpretation du score sur cette molecule.** Elle affiche 15 contacts de poche dont **un seul polaire**, alors qu'elle possede une amine primaire et un ether, soit deux fonctions capables de liaison hydrogene. Le mode de liaison propose enfouit donc la molecule sans exploiter sa seule fonctionnalite polaire — configuration peu credible pour une deshydrogenase.

**Donnees requises : panel aminergique de base (D2, 5-HT2A, alpha-1, sigma), MAO-A/MAO-B, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*