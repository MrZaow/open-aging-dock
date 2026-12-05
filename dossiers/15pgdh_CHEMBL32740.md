# Audit IA — `CHEMBL32740` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL32740` (ChEMBL37 · `Catalog`)
- **SMILES** : `Cc1cc2cc(C(=O)N3CCC(N4C(=O)OCc5ccccc54)CC3)ccc2[nH]1`
- **InChIKey** : `CBFKPANXJWRIIF-UHFFFAOYSA-N` · **PubChem CID** : `44279329`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.291 kcal/mol`** (`-11.362` sur `9PFL` / **`-9.221` sur `9PFM`**).
- **Dispersion inter-conformations** : **`2.141 kcal/mol`** (la conformation 2 est largement au-dessus du seuil de `-9.74 kcal/mol`).
- **Contacts de poche** : `12` contacts dont **`1` seul contact polaire** (`GLN148_A, GLY184_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A, THR247_A, TYR151_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.2911`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C23H23N3O3` / `389.45` | `389.4` |
| Lipophilie (`ALogP` / `XLogP`) | `4.24` | `3.5` |
| `TPSA` / `RotB` | `65.64 A^2` / `2` | `65.6 A^2` / `2` |
| `HBD / HBA` / `QED` | `1 / 3 / 0.71` | `1 / 3` |
| Alertes structurales ChEMBL | **`0`** | — |

## 3. Pharmacologie connue et analogues (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 44279329`) identifie cette molecule (`1-[1-(2-methyl-1H-indole-5-carbonyl)piperidin-4-yl]-4H-3,1-benzoxazin-2-one`) dans **PMID `11992786`** (*Bioorg Med Chem Lett* 2002, `CHEMBL1135944` — *Identification of potent and selective oxytocin antagonists. Part 1: indole and benzofuran derivatives*) :

- **Recepteur humain de l'ocytocine (`OXTR`, `CHEMBL2049`)** : **`Ki = 125.89 nM`** (`pChEMBL 6.90`, `Log Ki = -6.9`, deplacement `[3H]-oxytocin`, `AID 151808`).
- **Analogues directs** : `CHEMBL31241` (`74.2%` sim., indole non methyle : **`Ki = 199.53 nM`**, `pChEMBL 6.70`) et `CHEMBL287067` (`70.8%` sim., **`Ki = 794.33 nM`**, `pChEMBL 6.10`) sur le meme recepteur humain `OXTR`.

Aucune activite `15-PGDH` ni essai clinique n'est repertorie.

## 4. Justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Bien que la molecule soit depourvue d'alertes structurales ChEMBL et presente une bonne rigidite (`RotB = 2`), trois elements s'opposent a une promotion directe :
1. **Affinite sub-micromolaire presque nanomolaire sur le recepteur humain de l'ocytocine (`Ki = 125.89 nM`)** : a la limite du seuil critique (`100 nM`), l'antagonisme OXTR pose un risque endocrinien/metabolique et musculaire indesirable dans un programme de regeneration tissulaire liee au vieillissement.
2. **Forte divergence inter-conformations en amarrage (`2.141 kcal/mol`)** : `-11.362` kcal/mol sur `9PFL` contre seulement `-9.221` kcal/mol sur `9PFM` (echec au cutoff `-9.74`), avec **`1` seul contact polaire** et sans MD GPU.
3. **Absence de donnee experimentale `15-PGDH`**.

**Recommandation** : Exclure de la priorite sauf validation MD sur `9PFL`/`9PFM`, essai `15-PGDH` et contre-criblage OXTR confirmant une fenetre de selectivite >100x.