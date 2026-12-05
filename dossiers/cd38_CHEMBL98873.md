# Audit Primaire CD38 : CHEMBL98873

## 1. Resume Executif et Verdict
- **Verdict** : `REJECTED_CLINICAL_SAFETY`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Motif critique de rejet** : Bien que `CHEMBL98873` (PubChem `CID 44329395`) montre un docking consensuel favorable (`-10.915 kcal/mol`), une excellente rigidite/stabilite MD (`STABLE_BINDER`, RMSD `0.862 A`) et `QED = 0.7632`, toute son activite experimentale documentee dans ChEMBL releve exclusivement d'une **cytotoxicite multi-lignees sur cellules tumorales cerebrales humaines** (`LC50 = 20-25 uM`, PMID `9873641`), portee par une serie cytotoxique homogene (`LC50` jusqu'a `8 uM`), associee a un `PSA = 15.27 A2` fortement penetrant dans le SNC. Un agent cytotoxique penetrant la BHE sans marge therapeutique etablie est incompatible avec un usage preventif geriatrique chronique.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.915 kcal/mol` (`4XJT` 2.6 A : `-11.131 kcal/mol` ; `4XJS` 2.8 A : `-10.700 kcal/mol`, sous le seuil `-10.48 kcal/mol`). Nouveaute `max_tanimoto = 0.1373`.
- **Contacts et MD** : 8 contacts (1 polaire) impliquant `ASP155_A`, `ASP156_A`, `GLU146_A`, `THR221_A`, `TRP189_A`, `LEU145_A`, `LYS129_A`, `NA7402_A`, `SER186_A`, `VAL185_A` (absence de contact `TRP125_A` et `GLU226_A`). Trajectoire `STABLE_BINDER` tres rigide (`0` liaison rotatable) avec RMSD `0.862 A` et energie d'interaction `-24.94 kcal/mol`.

## 3. Physicochimie et Donnees Experimentales (ChEMBL / PubChem)
- **Structure et proprietes** : `Cc1ccc2c(c1)C(C)(C)[C@H]1CCN3Cc4ccccc4C[C@H]3[C@H]1N2` (InChIKey `BRTLEVLABXVZDI-NYVOZVTQSA-N`). MW `332.49`, ALogP `4.51`, PSA `15.27 A2`, HBA `2`, HBD `1`, RTB `0`, `0` violation Ro5, `0` alerte structurale ChEMBL.
- **Activites ChEMBL (`CHEMBL1131267`, 1998, PMID `9873641`, DOI `10.1016/s0960-894x(98)00506-x`)** :
  - Cytotoxicite sur medulloblastome humain `D283 Med` (`CHEMBL614476`) : `LC50 = 20000.0 nM` (`20.0 uM`).
  - Cytotoxicite sur glioblastome humain `A172` (`CHEMBL614512`) : `LC50 = 25000.0 nM` (`25.0 uM`).
  - Cytotoxicite sur glioblastome humain `T98G` (`CHEMBL614775`) : `LC50 = 20000.0 nM` (`20.0 uM`).
- **Cousins (>=70% Tanimoto) dans la meme publication (`PMID 9873641`)** :
  - `CHEMBL319074` (`78.8%`) : `LC50 = 8000 nM` (`D283 Med`), `22000 nM` (`A172`), `12000 nM` (`T98G`).
  - `CHEMBL329476` (`77.6%`) : `LC50 = 22000 nM` (`D283 Med`), `45000 nM` (`A172`), `14000 nM` (`T98G`).
  - `CHEMBL319088` (`75.9%`) : `LC50 = 25000-42000 nM`.
  - `CHEMBL95326` (`74.5%`) : `LC50 = 13000-20000 nM`.
- **PubChem (`CID 44329395`)** : 3 bioessais enregistres, `0` actif hors cytotoxicite ChEMBL.

## 4. Analyse de Securite Clinique et Geriatrique
- Toute la serie polycyclique indoline/isoquinoleine associee a `CHEMBL98873` a ete developpee comme serie cytotoxique antitumorale SNC (`LC50 8-25 uM`), sans aucune donnee de selectivite vis-a-vis de cellules saines ni d'essai enzymatique sur CD38. Son tres faible PSA (`15.27 A2`) et sa lipophilie (`ALogP 4.51`) maximisent le passage de la barriere hemato-encephalique et le risque de toxicite neurologique ou systemique en administration chronique.
- Verdict `REJECTED_CLINICAL_SAFETY` : non acceptable pour le repositionnement anti-age sans separation complete de l'activite cytotoxique.