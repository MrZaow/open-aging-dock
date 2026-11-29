# Audit IA — `CHEMBL116406` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL116406`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1[nH]c(=O)n(C/C=C/c2cc(OCc3ccc(Cl)c(Cl)c3)ccc2Cl)o1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.393 kcal/mol`** (conformations : `-10.334` / `-10.451` kcal/mol)
- Dispersion inter-conformations : `0.117 kcal/mol`
- Nouveaute : Tanimoto max `0.2838` · QED `0.6331`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.348 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 427.67` · `AlogP = 4.38` · `QED = 0.63` · `PSA = 77.23` · `HBA/HBD = 5/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Tissue-type plasminogen activator | Homo sapiens | `IC50` | **`3800 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Tissue-type plasminogen activator a `3800 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL116406` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. La cible annotee n'est pas celle que le libelle suggere

Le tableau agrege de ChEMBL rattache ce compose a **`Tissue-type plasminogen activator`, `IC50 = 3800 nM`**. Lu tel quel, cela suggere une inhibition de l'activateur tissulaire du plasminogene — ce qui serait preoccupant, le `tPA` etant la protease de la fibrinolyse.

La ligne brute, recuperee cette session, dit autre chose :

> *In vitro concentration required for inhibition of tissue type plasminogen activator by plasminogen activator inhibitor-1 at concentration 25 um*

L'essai mesure **l'inhibition du `tPA` par l'inhibiteur de l'activateur du plasminogene de type 1 (`PAI-1`)**, en presence du compose. La valeur rapportee est donc la concentration a laquelle le compose **empeche le `PAI-1` de neutraliser le `tPA`**.

Autrement dit, ce compose n'inhibe pas le `tPA` : **c'est un inhibiteur du `PAI-1`**, qui restaure l'activite fibrinolytique. Le sens de l'effet est inverse de ce que le libelle agrege laisse croire.

C'est un troisieme type d'erreur d'annotation rencontre dans cette vague, apres la cible `Unchecked` et les unites non molaires : ici le champ `target_pref_name` nomme **la proteine mesuree dans l'essai, pas la cible du compose**. Un filtre automatique conclurait a une activite dangereuse la ou la pharmacologie est en realite favorable.

### 2. Et cette pharmacologie va dans le sens du projet

C'est, apres une quarantaine d'audits sur cette file, **le premier cas ou la pharmacologie connue d'un candidat est alignee avec l'objectif plutot qu'opposee.**

Le `PAI-1` (`SERPINE1`) est l'un des marqueurs les mieux etablis du phenotype secretoire associe a la senescence. Son elevation accompagne le vieillissement tissulaire, la fibrose et la perte de capacite regeneratrice, et son inhibition est etudiee comme strategie anti-age a part entiere. *(Contexte de domaine, bien documente, mais que je n'ai pas mesure ici : ce que j'ai verifie, c'est l'identite de la cible dans la description d'essai.)*

Un compose qui serait a la fois inhibiteur de `15-PGDH` et inhibiteur du `PAI-1` combinerait donc deux leviers qui poussent dans le meme sens — contrairement au `pexidartinib`, a l'`efatutazone`, a l'`EVP4593`, a l'inhibiteur de `CDK2` et a l'inhibiteur de 5-alpha-reductase, tous rejetes dans cette file precisement parce qu'ils poussaient en sens contraire.

### 3. Pourquoi je ne promeus pas pour autant

Trois raisons, et elles sont dirimantes en l'etat :

- **L'activite est faible.** `3.8 microM` sur le `PAI-1`. C'est un point de depart de criblage, pas une sonde pharmacologique.
- **Le dossier est mince** : `1` mesure au total, `0` publication PubMed. Rien ne documente la selectivite.
- **La serie est presente en double dans la file.** Ce compose et `CHEMBL117669` partagent le meme chassis — un **1,2,4-oxadiazolidine-3,5-dione** portant un ether benzylique sur un noyau styrylique — et la meme activite (`5800 nM` pour l'autre membre). Le filtre de nouveaute les compte comme deux decouvertes independantes.

Le chassis appelle d'ailleurs une verification supplementaire : la **1,2,4-oxadiazolidine-3,5-dione est un bioisostere reconnu de la thiazolidinedione**, tete acide des agonistes `PPAR-gamma`. Or j'ai rejete dans cette file l'`efatutazone`, agoniste `PPAR-gamma` a `0,038 nM`, parce que l'adipogenese qu'il induit s'oppose a la regeneration musculaire. **Un contre-dosage `PPAR-gamma` sur ce chassis est donc indispensable** avant toute suite. *(Inference structurale explicite : je constate le bioisostere, je n'ai aucune mesure `PPAR-gamma` sur ce compose.)*

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — l'activite sur la cible n'a jamais ete mesuree.
2. **Contre-dosage `PPAR-gamma`**, impose par le bioisostere de thiazolidinedione.
3. **Confirmation de l'activite `PAI-1`** et mesure de selectivite sur les autres serpines.

Si la `15-PGDH` est touchee sous le micromolaire et le `PPAR-gamma` propre, ce chassis devient le plus interessant de la file apres les molecules de novo : il serait le seul a porter deux pharmacologies convergentes.

### 5. Descripteurs et pose

`cLogP = 4.38`, `TPSA = 77.23 A2`, `MW = 427.7`, `3` contacts polaires sur `16` — l'un des meilleurs rapports de la file. Pose : `-10.393 kcal/mol`, dynamique `STABLE_BINDER` a `RMSD 1.348 A`. `max Tanimoto = 0.2838`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. L'annotation agregee designe le `tPA` comme cible, mais la description d'essai montre qu'il s'agit en realite d'un **inhibiteur du `PAI-1`** — une pharmacologie alignee avec l'objectif anti-age, ce qui est inedit dans cette file. L'activite reste faible (`3.8 microM`), le dossier quasi vide, et le chassis oxadiazolidinedione impose un contre-dosage `PPAR-gamma`.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*