# Audit IA — `CHEMBL54920` sur `15-PGDH` (`HPGD`)

- **Candidat** : `15pgdh_CHEMBL54920` (ChEMBL37 · `Catalog`)
- **SMILES** : `Cc1oc(-c2ccccc2)nc1C/C=C/c1ccc(CC2SC(=O)NC2=O)cc1`
- **InChIKey** : `HRZPJKZBVSIPLB-AATRIKPKSA-N` · **PubChem CID** : `14456683`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (pipeline OpenAgingLab)

- **Cible** : `15pgdh` (`CHEMBL1293255`, `9PFL`/`9PFM`, cutoff `-9.74 kcal/mol`).
- **Score consensus** : **`-10.242 kcal/mol`** (`-10.783` sur `9PFL` / **`-9.701` sur `9PFM`**).
- **Dispersion inter-conformations** : **`1.082 kcal/mol`** (`9PFM` ne passe pas le seuil `-9.74 kcal/mol`).
- **Contacts de poche** : `15` contacts dont `2` polaires (`ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`).
- **MD GPU** : non executee (`null`). Tanimoto max `0.274`.

## 2. Proprietes physicochimiques et alertes structurales (ChEMBL / PubChem)

| Descripteur | Valeur ChEMBL | Valeur PubChem |
|---|---|---|
| Formule / MW | `C23H20N2O3S` / `404.49` | `404.5` |
| Lipophilie (`ALogP` / `XLogP`) | `4.80` | `5.1` |
| `TPSA` / `RotB` | `72.20 A^2` / `6` | `97.5 A^2` / `6` |
| `HBD / HBA` / `QED` | `1 / 5 / 0.64` | `1 / 5` |
| Alertes structurales ChEMBL | **`1` alerte** : `thioester` (Dundee, noyau TZD `SC=O`) | — |

## 3. Pharmacologie connue : glitazone a haute puissance orale (ChEMBL / PubChem live)

L'interrogation de ChEMBL (`/activity.json`) et PubChem (`CID 14456683`) identifie cet analogue insature `(E)` de `CHEMBL55019` (`71.7%` sim.) et de la **Darglitazone** (`CHEMBL55624`, Phase 2) dans **PMID `1588563`** (*J Med Chem* 1992, `CHEMBL1126043`) :

- **Normalisation glycemique in vivo (souris `ob/ob`, voie orale)** : **`84.0%` a `0.5 mg/kg`** (`AID 123045`), **`74.0%` a `0.25 mg/kg`** (`AID 123044`) et **`29.0%` a `0.1 mg/kg`** (`AID 123043`).
- **Appartenance a la serie TZD Darglitazone** : les analogues proches (`CHEMBL59132`) activent **PPARgamma humain** a **`Ki = 4.27 nM` / `EC50 = 3.16 nM`**.

## 4. Justification du verdict (`REJECTED_CLINICAL_SAFETY`)

1. **Glitazone (TZD) a tres forte activite hypoglycemiante in vivo (`74%` a `0.25 mg/kg` p.o.)** : la pharmacologie de classe PPARgamma des TZD (oedemes, insuffisance cardiaque congestive, hepatotoxicite, osteopenie/perte osseuse et prise de poids) represente un risque clinique majeur et contre-productif pour une cible de regeneration musculo-squelettique liee au vieillissement.
2. **Alerte `thioester` (Dundee) sur TZD racemique**, lipophilie elevee (`ALogP 4.80` / `XLogP 5.1`), et echec de la conformation `9PFM` (`-9.701`) au seuil `-9.74 kcal/mol` (dispersion `1.082 kcal/mol`).

**Conclusion** : Rejet pour risque clinique lie a la classe glitazone PPARgamma.