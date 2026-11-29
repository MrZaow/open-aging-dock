# Dossier d'audit IA — `CHEMBL94811` sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_CHEMBL94811`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : `CHEMBL94811` (Catalogue ChEMBL 37 — 3-(pipéridin-3-yl)benzonitrile *N*-(3-phénylpropyl))
- **SMILES** : `N#Cc1cccc([C@@H]2CCCN(CCCc3ccccc3)C2)c1`
- **Statut clinique connu** : Préclinique (`Catalog`, aucune donnée clinique humaine)
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(ligand dopaminergique D2/D3 nanomolaire — profil antipsychotique incompatible avec une prévention gériatrique chronique)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-11,075 kcal/mol`** (seuil cible `pearl_affinity_cutoff` : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`, 1,65 Å, cofacteur `NAD302_A`) : **`-11,338 kcal/mol`**
  - Conformation 2 (`9PFM`, 1,88 Å, cofacteur `NAD301_A`) : **`-10,813 kcal/mol`**
  - *Écart inter-conformations* : `0,525 kcal/mol` (cohérent)
- **Nouveauté structurale** : Tanimoto max vs les `158` actifs `15-PGDH` connus = **`0,2727`** (`< 0,40`)
- **Profil physico-chimique** : **`QED = 0,8198`** (`MW = 304,44`, `cLogP = 4,37`, 0 alerte PAINS)
- **Contacts 3D dans la poche catalytique** : **`16`** résidus en contact, dont **`1`** seul contact polaire — `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`.
- **Soumis par** : nœud `MacBook-Air-de-Robin`

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Interrogation directe de l'API ChEMBL et de PubMed E-utilities, 29/11/2026.)*

- **Lien `CHEMBL94811` ↔ `15-PGDH` (`HPGD`) sur PubMed** : **0 publication**. Aucun lien publié entre ce composé et la cible.
- **Activité biologique connue dans ChEMBL** — `7` mesures sur `5` cibles, toutes **monoaminergiques centrales** :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | Récepteur dopaminergique **D2** | *Homo sapiens* | **`Ki = 29 nM`** |
  | Récepteur dopaminergique **D3** | *Homo sapiens* | **`Ki = 36 nM`** |
  | Récepteur dopaminergique **D2** | *Rattus norvegicus* | `Ki = 80 nM` |
  | Récepteur sérotoninergique **5-HT1A** | *Rattus norvegicus* | `Ki = 180 nM` |

- **Sécurité / ADME** : aucune donnée clinique humaine, toxicologique, hERG ou pharmacocinétique dans ChEMBL.

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Affinité D2 nanomolaire (`Ki = 29 nM`) — classe pharmacologique incompatible.** Un ligand D2/D3 à cette puissance est, par définition, un candidat neuroleptique. L'exposition chronique attendue d'un traitement préventif du vieillissement exposerait à des symptômes extrapyramidaux, à une hyperprolactinémie et à une sédation. Chez le sujet âgé, l'exposition prolongée aux antagonistes D2 est précisément la population où le rapport bénéfice/risque est le plus défavorable.

2. **Sélectivité inversée par rapport à l'objectif.** L'affinité documentée pour D2 (`29 nM`) est mesurée expérimentalement ; l'affinité pour `15-PGDH` n'est à ce stade qu'un score de docking (`-11,075 kcal/mol`), non une mesure. Rien ne garantit que l'activité sur la cible dépasse l'activité hors-cible — la présomption raisonnable est l'inverse.

3. **Ancrage polaire minimal (`1` contact polaire sur `16`).** La liaison prédite est presque exclusivement hydrophobe (`cLogP = 4,37`), configuration typique des faux positifs de docking où le score suit la lipophilie plutôt qu'une complémentarité réelle.

4. **Lecture à relativiser — performance du benchmark.** Le criblage de cette cible affiche `AUROC = 0,768` et `EF10 = 1,97`. Un facteur d'enrichissement inférieur à 2 signifie que le protocole ne concentre que modérément les vrais actifs : un score seul ne constitue pas une présomption d'activité.

**Recommandation** : écarter de la file d'audit. Le pharmacophore aminé lipophile 3-aryl-pipéridine est à considérer comme un motif « hors-cible CNS » à contre-cribler systématiquement dans les futures soumissions `15-PGDH`.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL94811
