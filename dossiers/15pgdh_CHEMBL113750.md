# Dossier d'audit IA — `CHEMBL113750` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL113750`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL113750` (Catalogue ChEMBL 37 — indole–propargyl–4-benzylpipéridine)
- **SMILES** : `C(#Cc1ccc2[nH]ccc2c1)CN1CCC(Cc2ccccc2)CC1`
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`PROMISING_NOVEL`** *(meilleure nouveauté du lot, seul hors-cible connu à `15 µM` — sous réserve de validation MD et de contre-criblage NLRP3)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-10,968 kcal/mol`** (seuil cible : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`) : **`-11,431 kcal/mol`**
  - Conformation 2 (`9PFM`) : **`-10,506 kcal/mol`**
  - *Écart inter-conformations* : **`0,925 kcal/mol`** — le plus élevé du lot, à surveiller
- **Nouveauté structurale** : Tanimoto max = **`0,1519`** — **la meilleure nouveauté des 6 candidats audités**
- **Profil physico-chimique** : **`QED = 0,7027`** (`MW = 328,46`, `cLogP = 4,47`, 0 alerte PAINS)
- **Contacts 3D** : **`17`** résidus, dont **`1`** seul contact polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `NAD302_A`, `PHE185_A`.
- **Contact avec le cofacteur** `NAD302_A` : présent
- **Soumis par** : nœud `MacBook-Air-de-Robin`

---

## 2. Revue bibliographique PubMed & ChEMBL

- **Lien `CHEMBL113750` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication**.
- **Activité biologique connue dans ChEMBL** — `3` mesures sur `1` seule cible :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | NMDA NR1 (`GluN1`) | *Homo sapiens* | `IC50 = 15 000 nM` |

- **Lecture** : c'est le profil hors-cible **le plus propre du lot**. Une `IC50` de `15 µM` sur NMDA est une activité résiduelle sans pertinence pharmacologique aux doses envisageables. Aucune activité nanomolaire annotée sur aucune cible.

---

## 3. Réserves à lever avant promotion

### 3.1 Promiscuité inter-cibles

`CHEMBL113750` est également `PASS_PEARL` sur **`NLRP3`** (`nlrp3_CHEMBL113750`, `consensus = -9,246 kcal/mol`, `11` contacts dont `1` polaire). Comme pour `CHEMBL95020`, ce croisement entre deux poches sans parenté structurale suggère un châssis lipophile généraliste (`cLogP = 4,47`). Le score `NLRP3` reste nettement plus faible que le score `15-PGDH` (`-9,25` contre `-10,97`), ce qui atténue la réserve sans l'annuler.

### 3.2 Dispersion inter-conformations

L'écart de `0,925 kcal/mol` entre `9PFL` et `9PFM` est le plus grand du lot. La pose n'est pas identiquement favorable dans les deux structures : c'est exactement le cas de figure que la validation MD à 310 K est conçue pour trancher.

### 3.3 Ancrage polaire minimal

Un seul contact polaire sur `17`. Le motif indole porte pourtant un NH donneur disponible — une optimisation orientée vers un pont hydrogène supplémentaire avec `SER138_A` ou `GLN148_A` serait le premier axe de chimie médicinale.

---

## 4. Justification du verdict (`PROMISING_NOVEL`)

1. **Nouveauté structurale maximale du lot (`Tanimoto = 0,1519`)** contre les `158` actifs connus — le composé n'est pas un analogue déguisé d'un inhibiteur publié.
2. **Profil hors-cible le plus propre** : aucune activité annotée sous le micromolaire, contrairement aux cinq autres candidats (D2 `29 nM`, AChE `3,6 nM`, NR2C `98 nM`, CDK2 `9 nM`, mGlu5 `55 nM`).
3. **Contact avec `NAD302_A`**, mécanistiquement cohérent pour une déshydrogénase NAD⁺-dépendante.
4. **Score élevé mais à confirmer** : le `-10,968 kcal/mol` dépasse largement le seuil, mais avec `AUROC = 0,768` et `EF10 = 1,97` sur cette cible, le protocole de docking n'enrichit que d'un facteur 2 — un score seul n'est pas une preuve.

**Prochaines étapes recommandées, dans l'ordre** :
1. **Validation MD GPU** : `tools/gpu_md_validate.py --target 15pgdh --mol-id CHEMBL113750 --ps 50` — priorité haute vu la dispersion inter-conformations.
2. **Contre-criblage NLRP3** pour écarter le statut de *frequent hitter*.
3. Si les deux passent : optimisation de l'ancrage polaire (exploiter le NH indolique) et mesure enzymatique `15-PGDH` réelle.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL113750
