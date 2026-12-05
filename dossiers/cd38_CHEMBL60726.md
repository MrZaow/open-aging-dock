# Audit Primaire CD38 : CHEMBL60726

## 1. Resume Executif et Verdict
- **Verdict** : `UNCERTAIN_NEEDS_DATA`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Synthese** : `CHEMBL60726` (PubChem `CID 14969519`) presente un docking consensuel solide (`-10.636 kcal/mol`), une bonne couverture de la poche CD38 (`8` contacts dont `3` polaires) et une trajectoire MD stable (`STABLE_BINDER`, `RMSD = 1.744 A`). Neanmoins, il porte un **groupement nitro aromatique non substitue** declenchant trois alertes structurales (`[Dundee] nitro group`, `[Dundee] Oxygen-nitrogen single bond`, `[MLSMR] Dye 16 (1)` — risque mutagenique/hepatotoxique connu), ainsi qu'une activite antagoniste micromolaire sur le recepteur `V1a` de la vasopressine (`IC50 = 3.1 uM`, `PMID 8393113`), sans donnee experimentale sur CD38.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.636 kcal/mol` (`4XJT` 2.6 A : `-10.657 kcal/mol` ; `4XJS` 2.8 A : `-10.616 kcal/mol`), `max_tanimoto = 0.1591`, `QED = 0.6056`.
- **Contacts et poche catalytique** : 8 contacts dont 3 liaisons polaires sur `ASP155_A`, `ASP156_A`, `GLU146_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `LYS129_A`, `NA7402_A`, `SER186_A`, `VAL185_A` (sans `GLU226_A`).
- **Stabilite MD** : `STABLE_BINDER` (`RMSD = 1.744 A`, energie `-29.72 kcal/mol`).

## 3. Physicochimie, Alertes et Profil Hors-Cible (ChEMBL / PubChem)
- **Structure et proprietes** : `O=C(c1cccc([N+](=O)[O-])c1)N1CCC(N2C(=O)CCc3ccccc32)CC1` (InChIKey `ZOJINEROEAFDJA-UHFFFAOYSA-N`). MW `379.42`, ALogP `3.18`, PSA `83.76 A2`, HBA `4`, HBD `0`, RTB `3`, `0` violation Ro5.
- **Alertes structurales (3)** : `[Dundee] nitro group` (`[N+](=O)[O-]`), `[Dundee] Oxygen-nitrogen single bond`, `[MLSMR] Dye 16 (1)`.
- **Activites directes (`CHEMBL1126733`, 1993, PMID `8393113`, DOI `10.1021/jm00066a010`)** :
  - Recepteur vasopressine `V1a` (`CHEMBL2868`, foie de rat) : `IC50 = 3100.0 nM` (`3.1 uM`, PubChem `AID 217060`, `1/2` actif).
  - Recepteur vasopressine `V2` (`CHEMBL3766`) : `IC50 > 100000.0 nM` (`>100 uM`).
- **Cousins (>=70% Tanimoto, `PMID 8393113`)** : `CHEMBL60262` (`71.4%`, `V1a 1.3 uM`), `CHEMBL59947` (`71.2%`, `V1a 1.9 uM`), `CHEMBL61688` (`79.6%`, `V1a 2.0 uM`), `CHEMBL64434` (`71.4%`, `V1a 4.4 uM`), `CHEMBL60312` (`72.7%`, `V1a 6.3 uM`).

## 4. Prochaines Etapes et Remplacement Bioisosterique
- L'alerte nitro-aromatique (risque de nitroreduction hepatique/mutagenicite Ames) et l'antagonisme `V1a` (`3.1 uM`) empechent l'avancement direct de la molecule mere ; mesurer l'`IC50` sur CD38 et, en cas d'activite confirmee, remplacer le `3-nitrophenyle` par un bioisostere non-nitro (`CN`, `SO2Me`, `CF3`) tout en contre-criblant `V1a`.