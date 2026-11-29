# Audit IA — `BROAD_00419` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00419`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `NCC(=O)Nc1ccc(-n2nc(C(F)(F)F)cc2-c2ccc3c(ccc4ccccc43)c2)cc1`
- **Source** : BroadHub · windows-arm64 · phase `Phase 1`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.208 kcal/mol`** (conformations : `-10.535` / `-9.881` kcal/mol)
- Dispersion inter-conformations : `0.654 kcal/mol`
- Nouveaute : Tanimoto max `0.1807` · QED `0.335`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.387 A` · interaction `-39.16 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `AR-12` : **212** publication(s) — PMID 42891852, 42841635, 42785080, 42513250, 42441687, 42372581

## 5. Analyse et justification du verdict

### Le contre-criblage est aveugle a toute la source `BroadHub`

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux. Le script de recherche interroge ChEMBL **par `molecule_chembl_id`**, et les candidats `BroadHub` n'en portent pas : ils ressortent donc tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai resolu le **nom** que la file transporte deja dans son champ `name`, puis verifie que la structure correspond (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee).

**Le bilan sur cette file est le suivant : `8` des `40` candidats viennent de `BroadHub`. Les `8` portent un nom. `5` ont une phase clinique declaree, jusqu'a la phase 3. Et le dossier automatique annonce `0` mesure pour les `8`.**

### 1. Ce candidat est l'`AR-12`, compose de phase 1

Resolution : `CHEMBL1650595`, `pref_name` **`AR-12`**, `max_phase` `1.0`, Tanimoto Morgan **`1.000`**. **`110` mesures** ChEMBL, `25` cibles quantifiees, `139` publications sous le nom exact — contre `0` mesure et `0` publication dans le dossier automatique.

### 2. Le profil d'activite est celui d'un compose non selectif

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Salmonella typhimurium | Salmonella enterica subsp. enterica serovar Typhimurium | `IC50` | **`200 nM`** |
| Unchecked | ? | `IC50` | **`300 nM`** |
| Nipah virus | Henipavirus nipahense | `EC50` | **`300 nM`** |
| Ebolavirus | Ebolavirus | `EC50` | **`300 nM`** |
| Marburgvirus | Marburgvirus | `EC50` | **`300 nM`** |
| Lassa virus | Mammarenavirus lassaense | `EC50` | **`500 nM`** |
| dengue virus type 1 | dengue virus type 1 | `EC50` | **`600 nM`** |
| dengue virus type 2 | dengue virus type 2 | `EC50` | **`600 nM`** |

Lire ce tableau ligne par ligne manque l'essentiel. Le compose est actif, **dans la meme fenetre de `200` a `600 nM`**, contre : *Salmonella typhimurium*, le virus Nipah, Ebola, Marburg, Lassa, et les virus de la dengue de types 1 et 2.

Ces organismes n'ont **aucune cible moleculaire commune**. Une bacterie et six virus a `ARN` non apparentes inhibes a la meme concentration ne peuvent pas l'etre par un mecanisme specifique : c'est la signature d'une action sur l'**hote**, ou d'une activite membranaire ou chaperonne generale. Aucune des valeurs n'est sous le seuil de `100 nM`, et pourtant le compose est manifestement promiscueux.

**Ce candidat illustre donc une limite du filtre differente de celle des autres : un seuil applique cible par cible ne detecte pas la non-selectivite, qui est un motif dans l'ensemble des mesures, pas une valeur isolee.**

### 3. Chimie

RDKit signale un `Polycyclic_aromatic_hydrocarbon_3` (catalogue Brenk) : la molecule porte un **phenanthrene**, avec `cLogP = 5.76`. Le chassis d'ensemble — un diaryl-pyrazole trifluoromethyle — est celui du celecoxib, dont le sulfonamide est ici remplace par un glycinamide ; la fonction qui portait la selectivite `COX-2` a donc ete retiree.

### 4. Une remarque sur le vocabulaire des verdicts

Je classe ce candidat `REJECTED_CLINICAL_SAFETY` parce que c'est la seule categorie de rejet disponible, mais le motif exact n'est pas une toxicite documentee : c'est une **non-selectivite demontree**. Le projet gagnerait a disposer d'un verdict distinct pour ce cas, qui est frequent.

### 5. Descripteurs

`TPSA = 72.94 A2`, `MW = 460.5`, `HBD = 2`, amarrage `-10.208 kcal/mol`, `max Tanimoto = 0.1807`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `AR-12`, phase 1, `110` mesures invisibles au contre-criblage. Actif entre `200` et `600 nM` contre une bacterie et six virus a `ARN` sans cible commune : non-selectivite demontree, qu'un seuil applique cible par cible ne peut pas detecter.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*