# Dossier d'audit IA — `CHEMBL114667` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL114667`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL114667` (Catalogue ChEMBL 37 — benzimidazolone–propargyl–4-benzylpipéridine)
- **SMILES** : `Cn1c(O)nc2ccc(C#CCN3CCC(Cc4ccccc4)CC3)cc21`
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`UNCERTAIN_NEEDS_DATA`** *(antagoniste NMDA NR2C à `98 nM` — liabilité CNS réelle mais circonscrite, série potentiellement optimisable)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-11,013 kcal/mol`** (seuil cible : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`) : **`-11,094 kcal/mol`**
  - Conformation 2 (`9PFM`) : **`-10,932 kcal/mol`**
  - *Écart inter-conformations* : `0,162 kcal/mol` — **la meilleure reproductibilité du lot audité**
- **Nouveauté structurale** : Tanimoto max = **`0,2093`**
- **Profil physico-chimique** : **`QED = 0,7269`** (`MW = 359,47`, `cLogP = 3,59`, 0 alerte PAINS)
- **Contacts 3D** : **`15`** résidus, dont **`1`** seul contact polaire — `ALA140_A`, `GLN148_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `SER138_A`.
- **Contact avec le cofacteur** `NAD302_A` : présent (pertinent — `15-PGDH` est NAD⁺-dépendante)
- **Soumis par** : nœud `MacBook-Air-de-Robin`

---

## 2. Revue bibliographique PubMed & ChEMBL

- **Lien `CHEMBL114667` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication**.
- **Activité biologique connue dans ChEMBL** — `3` mesures sur `2` cibles :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **NMDA NR2C** (`GluN2C`) | *Rattus norvegicus* | **`IC50 = 98 nM`** |
  | NMDA NR1 (`GluN1`) | *Homo sapiens* | `IC50 > 100 000 nM` |

- **Lecture** : sélectivité NR2C / NR1 supérieure à `1000×`. Le composé appartient à la série des antagonistes NMDA sous-unité-sélectifs de type ifenprodil (motif aryl-alkyl-pipéridine).

---

## 3. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

1. **Reproductibilité inter-conformations remarquable (`Δ = 0,162 kcal/mol`).** Contrairement aux autres candidats du lot, la pose est stable entre `9PFL` et `9PFM`, deux structures cristallographiques indépendantes. C'est l'argument le plus solide en faveur d'une complémentarité réelle plutôt que d'un artefact de lipophilie — d'autant que le `cLogP` (`3,59`) est le plus bas du lot.

2. **Contact avec `NAD302_A`.** La pose implique le cofacteur, ce qui est mécanistiquement cohérent pour une déshydrogénase NAD⁺-dépendante : un inhibiteur occupant l'interface substrat/cofacteur est un mode d'action plausible.

3. **Liabilité CNS à documenter (`NR2C` à `98 nM`).** Un antagoniste NMDA franchissant la barrière hémato-encéphalique expose à sédation, troubles cognitifs et effets dissociatifs. Cela dit, la sous-unité NR2C a une distribution plus restreinte (cervelet, interneurones) que NR2B, et le précédent interne `CHEMBL116224` (NR2B à `110 nM`) a reçu le même verdict d'attente plutôt qu'un rejet.

4. **Ancrage polaire faible (`1` contact polaire sur `15`).** Même réserve que pour le reste du lot.

**Prochaine étape recommandée** :
- **Validation MD GPU prioritaire** (`tools/gpu_md_validate.py --target 15pgdh --mol-id CHEMBL114667 --ps 50`) : c'est le meilleur candidat du lot pour un test de stabilité de pose à 310 K, grâce à sa reproductibilité inter-conformations.
- En cas de confirmation, concevoir des analogues **périphériques non perméants** (ajout de fonctions polaires ionisables) pour supprimer l'exposition cérébrale tout en conservant le contact `NAD`.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL114667
