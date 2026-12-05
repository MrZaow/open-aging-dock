# Audit IA — `AI_DES_050176fc` (`BIARYL-CPA`) sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_AI_DES_050176fc` (`BIARYL-CPA`, source `AI-Design · agent-8df1e0`)
- **SMILES** : `Cc1cccc(-c2ccc(CC(=O)NC3(C(=O)O)CC3)cc2)c1`
- **Verdict** : **`PROMISING_NOVEL`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL` 1.65 A / `9PFM` 1.88 A, cutoff `-9.74 kcal/mol`, AUROC `0.7679`).
- **Score consensus** : **`-10.053 kcal/mol`** (`-10.269` sur `9PFL` / `-9.836` sur `9PFM` — les deux conformations passent le seuil `-9.74 kcal/mol`).
- **Dispersion inter-conformations** : `0.433 kcal/mol`.
- **Contacts de poche** : `13` contacts dont `2` polaires (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`).
- **Qualite drug-like** : **`QED = 0.8922`** · Tanimoto max vs actifs `15-PGDH` = `0.2308`.
- **MD GPU** : non executee (`null`).

## 2. Nouveaute chimique et voisinage ChEMBL / PubChem (live)

Les requetes live effectuees sur ChEMBL et PubChem confirment une **nouveaute chimique complete** :
- **ChEMBL similarite `>= 70%`** : **`0` molecule** trouvee dans ChEMBL.
- **PubChem SMILES exact** : **`CID 0`** (absente de PubChem).
- **ChEMBL similarite `>= 50%`** : une seule entree marginale a exactement `50.0%` (`CHEMBL5931665`, serie Wnt-3a non apparentee).

Structuralement, `BIARYL-CPA` associe un coeur biphenyle methyle compact a un amide de **1-aminocyclopropane-1-carboxylique (`-COOH`)** :
1. **Restriction peripherique** : la fonction acide carboxylique (`-COOH`, anionique a pH physiologique) limite la permeation cerebrale pour une cible peripherique (`15-PGDH` musculaire/tissulaire).
2. **Rigidification geminale** : le cyclopropyle 1,1-disubstitue reduit la flexibilite entropique de la tete polaire et protege le lien peptidique vis-a-vis des peptidases.
3. **Absence d'amine basique** et d'alertes evidentes de type Michael acceptor, thiocarbamate ou quinone.

## 3. Reserves et justification du verdict (`PROMISING_NOVEL`)

1. **Convergence favorable** : les deux conformations cristallographiques (`9PFL`/`9PFM`) franchissent `-9.74 kcal/mol`, interaction directe avec `NAD302_A` et `ASN95_A`/`GLN148_A`, **`QED 0.8922`** parmi les plus eleves du lot, et nouveaute absolue (`0` voisin `>=70%`, `CID 0`).
2. **Reserves** : molecule 100% calculatoire sans donnee experimentale ni MD GPU encore executee ; seulement `2` contacts polaires recenses ; le noyau biaryle lipophile pourrait necessiter un heteroatome (ex. pyridine) si la solubilite cinetique ou la clairance CYP s'averait limitante.

**Recommandation** : Prioriser pour validation **MD GPU** puis synthese et test enzymatique `15-PGDH`.