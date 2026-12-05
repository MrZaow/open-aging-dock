# Audit IA — `AI_DES_7760a512` (`BZI-PHENOXY-ACID`) sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_AI_DES_7760a512` (`BZI-PHENOXY-ACID`, source `AI-Design · agent-8df1e0`)
- **SMILES** : `Cn1c(O)nc2ccc(C(=O)N3CCC(Oc4ccc(C(=O)O)cc4)CC3)cc21`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`, AUROC `0.7679`).
- **Score consensus** : **`-9.776 kcal/mol`** (**`-9.588` sur `9PFL`** / `-9.965` sur `9PFM`).
- **Marge par rapport au seuil** : **`0.036 kcal/mol`** seulement sous le cutoff `-9.74 kcal/mol`, avec **`9PFL` (`-9.588`) qui echoue individuellement au cutoff** (dispersion `0.377 kcal/mol`).
- **Contacts de poche** : `17` contacts dont `4` polaires (`ALA140_A, ASN95_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`).
- **Nouveaute & drug-likeness** : `QED = 0.7037` · **`max_tanimoto = 0.3623`** (le plus proche du seuil `0.40` parmi les candidats de ce lot).
- **MD GPU** : non executee (`null`).

## 2. Nouveaute chimique et voisinage ChEMBL / PubChem (live)

Les requetes live confirment qu'il s'agit d'une structure de novo absente des bases publiques :
- **ChEMBL similarite `>= 70%`** : **`0` molecule**.
- **PubChem SMILES exact** : **`CID 0`**.
- **ChEMBL similarite `>= 50%`** : `2` voisins faibles (`CHEMBL5008941` a `52.5%`, inactif anti-*Plasmodium* `-13%`; `CHEMBL115300` a `50.0%`, inactif sur 5-alpha-reductases `2–12%`).

## 3. Reserves et justification du verdict (`UNCERTAIN_NEEDS_DATA`)

Les points positifs sont reels : `4` contacts polaires incluant `NAD301_A` et `ASN95_A`, acide phenoxybenzoique peripherique (`-COOH`), piperidine acylee non basique et nouveaute ChEMBL (`0` voisin `>=70%`). Cependant, trois facteurs imposent la prudence avant promotion :
1. **Score d'amarrage marginal** : `-9.776 kcal/mol` n'est qu'a `0.036 kcal/mol` du cutoff `-9.74`, et la conformation `9PFL` (`-9.588 kcal/mol`) ne franchit pas le seuil, dans un protocole d'enrichissement modeste (`AUROC 0.7679`).
2. **Tautomerie du noyau 2-hydroxybenzimidazole** (`Cn1c(O)nc2...`) : la forme tautomere predominante en solution est la **1-methyl-1,3-dihydro-2H-benzimidazol-2-one** (`C=O` + `NH`), ce qui modifie l'etat donneur/accepteur H de l'ancre et doit etre re-amarre dans la forme tautomere majoritaire.
3. **Proximite relative aux actifs `15-PGDH` connus (`Tanimoto 0.3623`)** et absence de MD GPU ou de donnee experimentale.

**Recommandation** : Re-amarrer le tautomere benzimidazolone majoritaire, executer la MD GPU et comparer directement a `AI_DES_fbdd1794` et `AI_DES_050176fc` en essai `15-PGDH`.