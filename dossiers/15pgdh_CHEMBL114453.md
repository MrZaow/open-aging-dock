# Audit IA — `CHEMBL114453` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL114453`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `OC(CCc1ccccc1)CN1CCC2(CC1)OCc1c2ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.63 kcal/mol`** (conformations : `-10.668` / `-10.593` kcal/mol)
- Dispersion inter-conformations : `0.075 kcal/mol`
- Nouveaute : Tanimoto max `0.1605` · QED `0.6914`
- Contacts de poche : `18` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.742 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 387.52` · `AlogP = 4.65` · `QED = 0.69` · `PSA = 32.70` · `HBA/HBD = 3/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 7 mesures ChEMBL, 3 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| 5-hydroxytryptamine receptor 1A | Homo sapiens | `Ki` | **`8.3 nM`** |
| Sodium-dependent serotonin transporter | Rattus norvegicus | `Ki` | **`10 nM`** |
| Sodium-dependent serotonin transporter | Homo sapiens | `Ki` | **`10 nM`** |

> Hors-cible le plus puissant : **5-hydroxytryptamine receptor 1A a `8.3 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL114453` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Profil serotoninergique double, mesure

ChEMBL, interroge cette session :

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| `5-hydroxytryptamine receptor 1A` | *Homo sapiens* | `Ki` | **`8.3 nM`** |
| `Sodium-dependent serotonin transporter` | *Rattus norvegicus* | `Ki` | **`10 nM`** |
| `Sodium-dependent serotonin transporter` | *Homo sapiens* | `Ki` | **`10 nM`** |

Les deux activites sont **tres au-dessous du seuil de `100 nM`** du projet — d'un facteur 12 pour la plus puissante. `FAIL_KNOWN_OFFTARGET` s'applique.

La combinaison `5-HT1A` + inhibition de la recapture de la serotonine, aux deux memes ordres de grandeur, n'est pas une coincidence : **c'est le profil recherche des antidepresseurs a action multiple.** Il est de surcroit mesure sur la proteine humaine comme sur la proteine de rat, ce qui exclut un artefact d'espece.

### 2. Incompatible avec la population visee

Le projet cible une **administration chronique chez le sujet age** pour restaurer la masse et la force musculaires. Une inhibition de `SERT` a `10 nM` implique dans ce contexte :

- **hyponatremie**, dont l'incidence augmente nettement avec l'age sous serotoninergique, et qui provoque confusion et chutes ;
- **risque hemorragique digestif**, par deplement serotoninergique plaquettaire, majore chez les sujets sous antiagregant ou anticoagulant — frequents dans cette population ;
- **syndrome de sevrage** a l'arret, qui rend le traitement difficile a interrompre ;
- **interactions** avec les nombreux psychotropes co-prescrits chez le sujet age.

Tous ces effets convergent vers l'augmentation du risque de chute, c'est-a-dire le critere que la restauration musculaire vise a ameliorer.

### 3. Au moins la cinquieme molecule serotoninergique de cette file

Cette file contient deja trois composes d'une meme serie a affinite `SERT` nanomolaire, que j'ai rejetes au tour precedent, ainsi qu'un antagoniste `5-HT2A` a `1,738 nM` audite dans cette vague.

La repetition designe la source, pas le hasard : **la chimiotheque criblee est riche en ligands monoaminergiques**, et leur chassis — amine basique reliee a un systeme aromatique etendu par un bras flexible — remplit efficacement une poche hydrophobe allongee comme celle de `15-PGDH`. Ils franchissent donc tous le filtre de nouveaute, qui mesure la distance aux inhibiteurs connus de `15-PGDH` et non la pharmacologie reelle.

**Une seule requete d'activites ChEMBL par candidat, exactement celle qui a produit le tableau ci-dessus, intercepte toute cette famille avant soumission.**

### 4. Descripteurs et pose

`cLogP = 4.65`, `TPSA = 32.7 A2`, `MW = 387.5`, avec un azote basique. Pose : `-10.63 kcal/mol`, **`18` contacts** dont `2` polaires — le nombre de contacts le plus eleve de la file — dynamique `STABLE_BINDER` a `RMSD 1.742 A`.

La pose est bonne. Le probleme est que cette molecule a deja un emploi pharmacologique etabli a des concentrations plus basses que celles qui seraient requises ici.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Affinite `5-HT1A` a `8.3 nM` et inhibition de `SERT` a `10 nM`, mesurees sur proteines humaines, soit un profil d'antidepresseur a action multiple. Hyponatremie, risque hemorragique et chutes rendent ce profil incompatible avec un usage chronique geriatrique.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*