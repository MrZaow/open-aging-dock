# Dossier d'audit IA — `CHEMBL95020` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL95020`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL95020` (Catalogue ChEMBL 37 — oxindole–benzisoxazole–*N*-benzylpipéridine)
- **SMILES** : `O=C1Cc2c(ccc3c(CCC4CCN(Cc5ccccc5)CC4)noc23)N1`
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(inhibiteur d'acétylcholinestérase à `3,6 nM` — médicament à part entière sur une autre cible)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-11,073 kcal/mol`** (seuil cible : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`) : **`-10,884 kcal/mol`**
  - Conformation 2 (`9PFM`) : **`-11,262 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max = **`0,1818`** (très bonne nouveauté apparente)
- **Profil physico-chimique** : **`QED = 0,7272`** (`MW = 375,47`, `cLogP = 4,17`, 0 alerte PAINS)
- **Contacts 3D** : **`16`** résidus, dont **`3`** contacts polaires — `ALA140_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`.
- **Soumis par** : nœud `MacBook-Air-de-Robin`

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Interrogation directe de l'API ChEMBL et de PubMed E-utilities, 29/11/2026.)*

- **Lien `CHEMBL95020` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication**.
- **Activité biologique connue dans ChEMBL** — `7` mesures sur `3` cibles :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **Acétylcholinestérase** (`AChE`) | *Homo sapiens* | **`IC50 = 3,6 nM`** |
  | Butyrylcholinestérase (`BChE`) | *Homo sapiens* | `IC50 = 2 200 nM` |

- **Lecture structurale** : l'assemblage benzisoxazole + *N*-benzylpipéridine relié par un éthylène est le pharmacophore canonique des inhibiteurs d'AChE de type donépézil. La sélectivité mesurée `AChE / BChE ≈ 600×` confirme un composé optimisé pour la cholinestérase.

---

## 3. Signal de promiscuité inter-cibles

`CHEMBL95020` est également classé **`PASS_PEARL` sur `NLRP3`** dans la file du Desk (`submission_id` `nlrp3_CHEMBL95020`, `consensus = -9,497 kcal/mol`, `11` contacts dont `2` polaires).

Une même molécule qui atteint le seuil « perle » sur deux poches sans aucune parenté structurale — une oxydoréductase NAD-dépendante et un senseur inflammasomal — est le signal classique du *frequent hitter* : un châssis aminé lipophile (`cLogP = 4,17`) dont le score Vina suit la surface enfouie plutôt qu'une complémentarité spécifique. **Ce croisement doit être traité comme un argument contre, pas comme une confirmation.**

---

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Puissance hors-cible de rang clinique (`IC50 = 3,6 nM` sur AChE).** À cette puissance, le composé *est* un anticholinestérasique. Toute administration produirait d'abord des effets cholinergiques — bradycardie, syncopes, troubles digestifs, crampes — particulièrement problématiques chez le sujet âgé polymédiqué, qui est précisément la population cible d'une stratégie anti-sarcopénie.

2. **Rapport d'activité défavorable de plusieurs ordres de grandeur.** L'activité AChE est une mesure expérimentale nanomolaire ; l'activité `15-PGDH` est un score de docking non validé. Il n'existe aucun scénario de dosage où l'effet sur `15-PGDH` précéderait l'effet cholinergique.

3. **Confusion possible avec l'indication.** Un inhibiteur d'AChE améliore la performance cognitive et musculaire par un mécanisme totalement distinct. Tout signal d'efficacité observé *in vivo* avec ce composé serait inattribuable à `15-PGDH` — il contaminerait la lecture expérimentale.

4. **Promiscuité documentée** (section 3).

**Recommandation** : écarter définitivement. Ajouter le motif benzisoxazole-*N*-benzylpipéridine à une liste de contre-criblage AChE automatique avant soumission.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL95020
