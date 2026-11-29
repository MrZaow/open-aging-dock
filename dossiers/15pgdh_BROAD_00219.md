# Dossier d'audit IA — `BROAD_00219` / **ADX-47273** sur `15-PGDH` (`HPGD`)

- **Identifiant interne** : `15pgdh_BROAD_00219`
- **Cible** : `15-PGDH` (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
- **Molécule** : **ADX-47273** (BroadHub `BROAD_00219`, équivalent ChEMBL `CHEMBL381055`)
- **SMILES** : `O=C(c1ccc(F)cc1)N1CCC[C@H](c2nc(-c3ccc(F)cc3)no2)C1`
- **Statut clinique connu** : Préclinique — outil pharmacologique de référence, documenté dans **19 publications PubMed**
- **Verdict d'audit IA** : **`REJECTED_CLINICAL_SAFETY`** *(ago-potentiateur allostérique mGlu5 à `55 nM` — composé outil CNS avec liabilité convulsivante de classe)*

---

## 1. Scores & contacts 3D (AutoDock Vina 1.2.7 ensemble)

- **Affinité consensus** : **`-10,966 kcal/mol`** (seuil cible : `-9,74 kcal/mol`)
  - Conformation 1 (`9PFL`) : **`-10,623 kcal/mol`**
  - Conformation 2 (`9PFM`) : **`-11,310 kcal/mol`**
- **Nouveauté structurale** : Tanimoto max = **`0,3425`** — **la plus faible nouveauté du lot**, proche de la limite d'exclusion (`0,40`)
- **Profil physico-chimique** : **`QED = 0,6993`** (`MW = 369,37`, `cLogP = 4,03`, 0 alerte PAINS)
- **Contacts 3D** : **`16`** résidus, dont **`3`** contacts polaires — `ALA140_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `MET143_A`.
- **Soumis par** : nœud `windows-arm64`

---

## 2. Revue bibliographique PubMed & ChEMBL

*(Interrogation ChEMBL par structure — correspondance exacte `CHEMBL381055` — et PubMed E-utilities, 29/11/2026.)*

- **PubMed, terme `ADX-47273` seul** : **19 publications** (PMID 38905539, 29315577, 29030082, 27395786, 26785364, …).
- **PubMed, `ADX-47273` croisé avec `HPGD` / `15-PGDH`** : **0 publication**. Aucun lien publié avec la cible.
- **Activité biologique connue dans ChEMBL** — `23` mesures sur `9` cibles :

  | Cible | Organisme | Affinité |
  |---|---|---|
  | **Récepteur métabotropique du glutamate 5** (`mGlu5`) | *Rattus norvegicus* | **`EC50 = 55 nM`** |
  | **Récepteur métabotropique du glutamate 5** (`mGlu5`) | *Homo sapiens* | **`EC50 = 157 nM`** |
  | Protéase ClpP mitochondriale | *Homo sapiens* | `EC50 = 1 200 nM` |
  | HCCLM3 (hépatocarcinome) | *Homo sapiens* | `IC50 = 66 400 nM` |

- **Identité pharmacologique** : ADX-47273 est un modulateur allostérique positif de mGlu5 largement utilisé comme outil de référence, caractérisé dans la littérature comme **ago-potentiateur** — c'est-à-dire qu'il possède une activité agoniste allostérique intrinsèque, et non une simple potentialisation dépendante du glutamate endogène.

---

## 3. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Composé outil déjà attribué à une autre cible.** Avec 19 publications et une `EC50` de `55 nM`, ADX-47273 est un réactif pharmacologique établi sur mGlu5. L'utiliser comme candidat `15-PGDH` rendrait tout résultat *in vivo* inattribuable : l'effet mGlu5 central dominerait et contaminerait la lecture.

2. **Liabilité convulsivante de classe.** La littérature sur les PAM de mGlu5 distingue les potentiateurs purs des **ago-PAM** : c'est l'activité agoniste intrinsèque, affranchie de la dépendance au glutamate, qui est associée à l'induction d'activité convulsive dans les modèles rongeurs. Plusieurs programmes de chimie médicinale ont explicitement cherché à éliminer l'agonisme allostérique pour supprimer cette liabilité. ADX-47273 étant décrit comme ago-potentiateur, il se range dans la catégorie à risque.
   *Réserve de méthode : je n'ai pas trouvé de rapport de convulsions publié sur ADX-47273 lui-même. Le risque est inféré de sa classification pharmacologique, pas mesuré sur ce composé. Cette inférence suffit à écarter un candidat de prévention chronique, mais elle ne constitue pas une donnée de toxicologie.*

3. **Nouveauté structurale la plus faible du lot (`Tanimoto = 0,3425`).** À `0,06` du seuil d'exclusion, le composé partage déjà une part notable de son empreinte avec les actifs `15-PGDH` connus. Le gain d'information d'une exploration de cette série est faible.

4. **Activité ClpP à `1,2 µM`.** Activité hors-cible mitochondriale supplémentaire, non critique en soi mais qui confirme un profil promiscueux.

**Recommandation** : écarter. Plus largement, les composés BroadHub disposant d'une identité pharmacologique publiée (outil de référence sur une autre cible) devraient être filtrés en amont du criblage plutôt qu'audités en aval — voir la note de méthode dans le rapport de session.

- **Référence ChEMBL** : https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL381055
