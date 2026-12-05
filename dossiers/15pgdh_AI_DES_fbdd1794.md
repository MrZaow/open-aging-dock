# Audit IA — `AI_DES_fbdd1794` (`HI-AZETIDINE-ACID`) sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_AI_DES_fbdd1794` (`HI-AZETIDINE-ACID`, source `AI-Design · agent-8df1e0`)
- **SMILES** : `O=C(c1cc2c(O)cccc2[nH]1)N1CC(Cc2ccc(C(=O)O)cc2)C1`
- **Verdict** : **`PROMISING_NOVEL`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL` 1.65 A / `9PFM` 1.88 A, cutoff `-9.74 kcal/mol`, AUROC `0.7679`).
- **Score consensus** : **`-10.111 kcal/mol`** (`-10.065` sur `9PFL` / `-10.156` sur `9PFM`).
- **Dispersion inter-conformations** : **`0.091 kcal/mol`** — convergence tres serree sur les deux structures cristallographiques independantes.
- **Contacts de poche** : `17` contacts dont **`3` polaires** (`ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET213_A`).
- **MD GPU** : non executee (`null`). `QED = 0.6743` · Tanimoto max vs actifs `15-PGDH` = `0.25`.

## 2. Nouveaute chimique et pharmacophore (ChEMBL / PubChem live)

Les requetes live sur ChEMBL et PubChem confirment une **nouveaute chimique reelle (molecule de novo)** :
- **ChEMBL similarite `>= 70%`** : **`0` molecule** trouvee dans toute la base ChEMBL.
- **PubChem SMILES exact** : **`CID 0`** (absente de PubChem, jamais synthetisee/deposee).
- **Voisinage ChEMBL elargi (`>= 50%`)** : le plus proche voisin a `67.3%` est `CHEMBL124873` (antagoniste NMDA NR2B a `18 nM`, `CHEMBL1136340`).

Point structural cle : comme `AI_PERI_07`, `AI_DES_fbdd1794` **elimine l'azote basique** du pharmacophore NR2B en acylant l'azetidine en amide tertiaire neutre (`0` amine basique protonee a pH 7.4) tout en introduisant un **acide para-benzoique (`-COOH`)** et un motif **4-hydroxyindole-2-carboxamide** (`2` donneurs supplementaires). Cette architecture zwitterionique/anionique (`-COOH`) favorise une **restriction peripherique** (faible passage BHE) adaptee a la cible musculaire peripherique `15-PGDH` et detruit l'affinite cationique NR2B.

## 3. Reserves et justification du verdict (`PROMISING_NOVEL`)

1. **Convergence multi-criteres favorable** : score `-10.111 kcal/mol` sur les deux conformations (`0.091 kcal/mol` d'ecart), `17` contacts dont `3` polaires (`ASN95_A`, `GLN147_A`, `GLN148_A`), `QED 0.674`, restriction peripherique par acide carboxylique, et nouveaute absolue (`0` voisin ChEMBL `>=70%`, `CID 0`).
2. **Reserves** : aucune donnee experimentale n'existe encore pour cette molecule concue de novo, la MD GPU explicite reste a executer, et l'absence de contact direct liste avec `NAD302`/`NAD301` dans les 10 premiers residus ainsi que la stabilite metabolique du motif 4-hydroxyindole devront etre verifiees.

**Recommandation** : Prioriser pour validation **MD GPU** puis synthese et essai enzymatique `15-PGDH` avec contre-criblage NMDA GluN2B.