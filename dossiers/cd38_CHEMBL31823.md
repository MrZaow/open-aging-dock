# Audit Primaire CD38 : CHEMBL31823

## 1. Resume Executif et Verdict
- **Verdict** : `UNCERTAIN_NEEDS_DATA`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Synthese** : `CHEMBL31823` (PubChem `CID 44279454`) presente un profil physicochimique propre (`QED = 0.6314`, `0` violation Ro5, `0` alerte structurale) et un docking consensuel `-10.667 kcal/mol`. Toutefois, sa stabilite MD est en limite stricte de seuil (`RMSD = 2.995 A` vs seuil `3.0 A`), la pose ne contacte ni `TRP125_A` ni `TRP189_A`, et le compose est un ligand **sub-micromolaire du recepteur humain de l'oxytocine (`hOT`, `Ki = 398.11 nM`, `PMID 11992786`)** issu d'une serie atteignant `39.8-63.1 nM` sur `hOT`.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.667 kcal/mol` (`4XJT` 2.6 A : `-10.462 kcal/mol` ; `4XJS` 2.8 A : `-10.872 kcal/mol`), `max_tanimoto = 0.1667`.
- **Contacts et poche catalytique** : 7 contacts (1 polaire) sur `ASP155_A`, `ASP219_A`, `GLU146_A`, `THR221_A`, `HSX402_A`, `LEU145_A`, `LYS129_A`, `SER186_A`, `SER193_A`, `SER224_A`. Absence notable de contact aromatique pi-pi avec les tryptophanes catalytiques `TRP125_A` et `TRP189_A` ainsi qu'avec `GLU226_A`.
- **Stabilite MD** : classe `STABLE_BINDER` mais a l'extreme limite (`RMSD = 2.995 A`, energie `-29.2 kcal/mol`).

## 3. Physicochimie et Pharmacologie Hors-Cible (ChEMBL / PubChem)
- **Structure et proprietes** : `CC(=O)NCCn1ccc2cc(C(=O)N3CCC(N4C(=O)OCc5ccccc54)CC3)ccc21` (InChIKey `SNEOBWULQLMUFJ-UHFFFAOYSA-N`). MW `460.53`, ALogP `3.54`, PSA `83.88 A2`, HBA `5`, HBD `1`, RTB `5`, `0` violation Ro5, `0` alerte structurale.
- **Activite directe (`CHEMBL1135944`, 2002, PMID `11992786`, DOI `10.1016/s0960-894x(02)00159-2`)** : deplacement de `[3H]oxytocin` sur recepteur humain `hOT` (`CHEMBL2049`) avec `Ki = 398.11 nM` (PubChem `AID 151808`, `1/1` actif).
- **Cousins (>=70% Tanimoto, tous issus de `PMID 11992786` sur `CHEMBL2049`)** : `CHEMBL30315` (`72.4%`, `Ki = 39.81 nM`), `CHEMBL286979` (`76.7%`, `Ki = 63.1 nM`), `CHEMBL287293` (`73.5%`, `Ki = 125.89 nM`), `CHEMBL285012` (`70.5%`, `Ki = 158.49 nM`), `CHEMBL286476` (`70.1%`, `Ki = 158.49 nM`), `CHEMBL285013` (`80.6%`, `Ki = 316.23 nM`).

## 4. Prochaines Etapes Requises
- Bien que `Ki = 398 nM` sur `hOT` reste superieur au seuil strict `<100 nM`, le risque de modulation GPCR oxytocique, la perte d'interaction `Trp125/Trp189` et le `RMSD 2.995 A` exigent une confirmation experimentale CD38 (`IC50`) et une comparaison de selectivite face a `hOT` (`CHEMBL2049`).