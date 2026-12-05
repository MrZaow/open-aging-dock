# Audit IA — `CHEMBL58099` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL58099` (ChEMBL37 · `Catalog`)
- **SMILES** : `O=C(c1ccc(F)cc1)N1CCN(Cc2ccc(-c3ccc(F)cc3)[nH]2)CC1`
- **InChIKey** : `ZKSNUHKBDLQEIL-UHFFFAOYSA-N` · **PubChem CID** : `14198567`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage et dynamique moleculaire (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.198 kcal/mol`** (`-10.402` / `-9.994` kcal/mol, dispersion `0.408 kcal/mol`).
- **Contacts de poche** : `15` contacts dont **`1` seul contact polaire** (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`).
- **MD GPU** : **`STABLE_BINDER`**, RMSD moyen `1.042 A`, energie d'interaction `-38.06 kcal/mol`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C22H21F2N3O` / `381.43` | `381.4` |
| Lipophilie (`ALogP` / `XLogP`) | `3.92` | `3.4` |
| `TPSA` / `RotB` | **`39.34 A^2`** / `4` | **`39.3 A^2`** / `4` |
| `HBD / HBA` / `QED` | `1 / 2 / 0.74` | `1 / 4` |
| Alertes structurales ChEMBL | **`0`** | — |

## 3. Pharmacologie connue : neuroleptique / antagoniste D2 SNC (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 14198567`) identifie ce derive `(4-fluorobenzoyl)piperazine` dans **PMID `2902226`** (*J Med Chem* 1988, `CHEMBL1123975` — *2-Phenylpyrroles as conformationally restricted benzamide analogues. A new class of potential antipsychotics. 2.*) :

- **Recepteur dopaminergique D2 (`DRD2`, *Rattus norvegicus*, `CHEMBL339`)** : **`Ki = 120.0 nM`** (`pChEMBL 6.92`, deplacement `[3H]-Spiperone` dans le striatum de rat, `AID 65884`).
- **Activite antipsychotique SNC in vivo par voie orale** : antagonisme du comportement d'escalade induit par l'apomorphine chez la souris (**`ED50 = 18.0 mg/kg` p.o.**, `AID 128671`) et suppression de l'evitement conditionne chez le rat (**`ED50 = 34.0 mg/kg` p.o.**, `AID 176663`).

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

Malgre une excellente stabilite MD GPU (`STABLE_BINDER`, RMSD `1.042 A`), `CHEMBL58099` presente un profil de securite clinique redhibitoire :
1. **Antipsychotique / neuroleptique actif in vivo par voie orale (`ED50 = 18 mg/kg` p.o.) et antagoniste D2 (`Ki = 120 nM`)** a forte penetration cerebrale (`TPSA 39.3 A^2`, piperazine tertiaire basique). L'antagonisme D2 central chez le sujet age expose a des syndromes extrapyramidaux, dyskinesies tardives, hyperprolactinemie, hypotension orthostatique et surmortalite associee aux neuroleptiques.
2. **Ancrage statique limite a `1` seul contact polaire** et absence de donnee sur `15-PGDH`.

**Conclusion** : Rejet definitif pour pharmacologie neuroleptique D2 centrale averee in vivo.