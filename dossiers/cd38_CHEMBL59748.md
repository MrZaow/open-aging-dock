# Audit Primaire CD38 : CHEMBL59748

## 1. Resume Executif et Verdict
- **Verdict** : `REJECTED_CLINICAL_SAFETY`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Motif critique de rejet** : `CHEMBL59748` (PubChem `CID 44303712`) est un **inhibiteur dual actif par voie orale des voies cyclooxygenase (`COX`, `IC50 = 7.2 uM`) et 5-lipoxygenase (`5-LOX`, `IC50 = 2.8 uM`)** demontre **in vivo (`43%` d'inhibition de l'oedeme de la patte chez le rat a `33 mg/kg p.o.`, `PMID 2113951`)**, porteur en outre d'une alerte structurale reactive `[Dundee] beta-keto/anhydride` et d'un score asynchroniquement faible sur `4XJS` (`-9.922 kcal/mol`, sous le seuil `-10.48 kcal/mol`). L'inhibition chronique de COX/eicosanoides comporte un risque digestif, renal et cardiovasculaire majeur en geriatrie.

## 2. Evaluation 3D sur CD38
- **Docking** : consensus `-10.662 kcal/mol`, mais tres asymetrique entre `4XJT` 2.6 A (`-11.402 kcal/mol`) et `4XJS` 2.8 A (`-9.922 kcal/mol`, en dessous du cutoff `-10.48 kcal/mol`). `max_tanimoto = 0.2`, `QED = 0.7081`.
- **Contacts et MD** : 7 contacts (3 polaires) incluant `ASP155_A`, `GLU146_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `LYS129_A`, `NA7402_A`, `SER186_A`, `SER220_A`, `SER224_A` ; trajectoire `STABLE_BINDER` (`RMSD = 1.489 A`, energie `-22.03 kcal/mol`).

## 3. Physicochimie, Alertes et Pharmacologie Anti-Inflammatoire (ChEMBL / PubChem)
- **Structure et proprietes** : `Cc1cc(NC(=O)C2C(=O)N3c4ccc(F)cc4Cc4cccc2c43)no1` (InChIKey `YIULFJPGIVINAZ-UHFFFAOYSA-N`). MW `363.35`, ALogP `3.43`, PSA `75.44 A2`, HBA `4`, HBD `1`, RTB `2`, `0` violation Ro5.
- **Alertes structurales** : `[Dundee] beta-keto/anhydride` (`[C,c](=O)[CX4,CR0X3,O][C,c](=O)`, proton methine acide beta-dicarbonyle en C2 susceptible d'enolisation/ouverture) et `[MLSMR] Dye 11`.
- **Activites directes (`CHEMBL1125134`, 1990, PMID `2113951`, DOI `10.1021/jm00169a035`) et PubChem (`3/4` actifs)** :
  - `CHEMBL312` (`5-lipoxygenase`, cellules RBL-1) : `IC50 = 2800.0 nM` (`2.8 uM`, `AID 6824`).
  - `CHEMBL2095157` (`Cyclooxygenase` / prostaglandine G/H synthase, cellules RBL-1) : `IC50 = 7200.0 nM` (`7.2 uM`, `AID 160880`).
  - Essai in vivo rat (`CHEMBL376`, oedeme de patte) : `43.0%` d'inhibition a `33 mg/kg` per os.
- **Cousins (>=70% Tanimoto, `PMID 2113951`)** : `CHEMBL444828` (`81.4%`, `5-LOX IC50 = 1.2 uM`, `COX IC50 = 6.4 uM`, `45%` RFE) et `CHEMBL64304` (`72.6%`, `COX 7.5 uM`, `5-LOX 13.0 uM`).

## 4. Securite Geriatrique
- L'inhibition orale demontree de la cyclooxygenase/5-LOX (`PMID 2113951`) expose les sujets ages a une nephrotoxicite, des ulcerations/hemorragies digestives et une hypertension en prise chronique, s'ajoutant a l'alerte beta-dicarbonyle et a l'echec sur `4XJS` (`-9.922 kcal/mol`). Verdict : `REJECTED_CLINICAL_SAFETY`.