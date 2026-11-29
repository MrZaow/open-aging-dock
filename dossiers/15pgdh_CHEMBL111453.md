# Audit IA — `CHEMBL111453` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL111453`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1C(CCN2CCC(c3noc4cc(F)ccc34)CC2)CC2=CC=CC12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.641 kcal/mol`** (conformations : `-11.01` / `-10.272` kcal/mol)
- Dispersion inter-conformations : `0.738 kcal/mol`
- Nouveaute : Tanimoto max `0.1647` · QED `0.812`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `0.859 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 366.44` · `AlogP = 4.24` · `QED = 0.81` · `PSA = 46.34` · `HBA/HBD = 4/0` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 2A | Rattus norvegicus | `Ki` | **`1.738 nM`** |

> Hors-cible le plus puissant : **5-hydroxytryptamine receptor 2A a `1.738 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL111453` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Un hors-cible a `1.738 nM`

ChEMBL, interroge cette session : **`5-hydroxytryptamine receptor 2A`, `Ki = 1.738 nM`** (Rattus norvegicus).

`1.738 nM`, c'est **58 fois plus puissant que le seuil de `100 nM`** retenu par le projet comme disqualifiant. La regle `FAIL_KNOWN_OFFTARGET` ne se discute pas.

Pour situer : en classant les 32 candidats de cette file qui ont au moins une activite quantifiee, ce compose arrive **6e par puissance du hors-cible**, derriere un agoniste `PPAR-gamma` a `0.038 nM`, trois inhibiteurs de la recapture de la serotonine et un inhibiteur de `PERK`. Autrement dit, ce n'est pas un cas extreme : **c'est le regime ordinaire du haut de cette file.**

### 2. Le chassis est celui des antipsychotiques atypiques

Le `SMILES` est `O=C1C(CCN2CCC(c3noc4cc(F)ccc34)CC2)CC2=CC=CC12`. On y lit un fragment **6-fluoro-1,2-benzisoxazol-3-yl-piperidine**, relie par un bras ethyle a une cetone bicyclique.

Ce fragment benzisoxazole-piperidine fluore est le pharmacophore qui definit la famille **risperidone / paliperidone**. L'affinite `5-HT2A` a `1.738 nM` mesuree ici en est la signature fonctionnelle attendue : l'antagonisme `5-HT2A` puissant est precisement ce qui caracterise cette classe.

**Ce dossier valide retroactivement une inference faite ailleurs dans cette file.** En auditant `CHEMBL96246` dans la meme session, j'ai identifie le meme chassis benzisoxazole-piperidine sur la seule base de la structure, sans mesure pour l'etayer, et j'ai prudemment conclu `UNCERTAIN_NEEDS_DATA`. Le present candidat porte le meme fragment **et** une mesure de `1.738 nM` sur une cible aminergique centrale. L'inference structurale etait donc correcte, et le panel de selectivite aminergique que je recommandais pour `CHEMBL96246` devient d'autant plus necessaire.

### 3. Consequences pour la population visee

Un antagoniste `5-HT2A` a `1.738 nM`, administre **chroniquement a des sujets ages**, produit :

- **sedation** et ralentissement psychomoteur ;
- **hypotension orthostatique**, souvent par blocage `alpha-1` associe dans cette classe ;
- effets metaboliques (prise de poids, dyslipidemie) en usage prolonge.

Les trois convergent vers le **risque de chute**, c'est-a-dire exactement le critere de jugement que la restauration de la masse musculaire vise a ameliorer. Le compose annulerait le benefice recherche par un mecanisme independant.

Cette file contient par ailleurs deja quatre molecules a pharmacologie `alpha-1` et plusieurs composes aminergiques centraux. **La chimiotheque criblee est manifestement riche en psychotropes**, et ce n'est pas un hasard : ces chassis — amine basique, systeme aromatique etendu, bras flexible — remplissent bien les poches hydrophobes allongees, dont celle de `15-PGDH`.

### 4. Descripteurs

`cLogP = 4.24`, `TPSA = 46.34 A2`, `MW = 366.4`, **1 azote basique**. La combinaison azote basique + `cLogP 4.24` est celle qui est associee au blocage `hERG` et a l'accumulation lysosomale.

### 5. La pose

`-10.641 kcal/mol`, `14` contacts dont `2` polaires, dynamique `STABLE_BINDER` avec un `RMSD` moyen de `0.859 A` — la pose la plus stable de cette vague. `QED = 0.812`, `max Tanimoto = 0.1647`.

Tout cela est de bonne qualite et ne change rien : le score de nouveaute `0.1647` mesure la distance aux inhibiteurs connus de `15-PGDH`, pas la nouveaute pharmacologique. Un antipsychotique atypique est evidemment loin des inhibiteurs de `15-PGDH` — il franchit le filtre sans etre neuf.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Affinite `5-HT2A` a `1.738 nM`, soit 58 fois sous le seuil du projet, sur un chassis benzisoxazole-piperidine fluore qui est celui de la famille risperidone. Incompatible avec une administration chronique geriatrique.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*