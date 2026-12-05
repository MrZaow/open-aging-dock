# Audit Primaire CD38 : CHEMBL39033

## 1. Resume Executif et Verdict
- **Verdict** : `REJECTED_CLINICAL_SAFETY`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Motif critique de rejet** : Malgre un bon profil physicochimique apparent (`QED = 0.6646`, `0` violation Ro5) et une stabilite MD (`STABLE_BINDER`, `2.597 A`), `CHEMBL39033` (PubChem `CID 21224938`) presente une **cytotoxicite sub-micromolaire directe sur lignees cancereuses humaines** (`A549 IC50 = 440 nM`, `SK-OV-3 IC50 = 560 nM`, `PMID 9873387`) et appartient a une serie d'**inhibiteurs antimitotiques de la beta-tubuline** (`CHEMBL3186`, `IC50 = 1.5-3.5 uM`) dont les proches analogues (`87.7%` et `77.0%`) tuent les cellules a `10-80 nM` (`PMID 15546733`).

## 2. Evaluation 3D sur CD38
- **Docking** : consensus `-10.669 kcal/mol` (`4XJT` 2.6 A : `-10.679 kcal/mol` ; `4XJS` 2.8 A : `-10.660 kcal/mol`), `max_tanimoto = 0.1442`.
- **Contacts et MD** : 9 contacts (3 polaires) incluant `TRP125_A`, `TRP189_A`, `GLU146_A`, `THR221_A`, `ASP156_A`, `LYS129_A`, `NA7402_A`, `SER186_A`, `VAL185_A` ; RMSD `2.597 A`, energie `-20.79 kcal/mol`.

## 3. Physicochimie, Activites et Serie Antimitotique (ChEMBL / PubChem)
- **Structure et proprietes** : `O=C(c1ccccc1)N1CCc2cc(S(=O)(=O)N3CC(c4ccccc4)NC3=O)ccc21` (InChIKey `OXCLENVMHHTHLI-UHFFFAOYSA-N`). MW `447.52`, ALogP `3.34`, PSA `86.79 A2`, HBA `4`, HBD `1`, RTB `4`, `0` violation Ro5, 1 alerte `MLSMR Hetero_hetero` (sulfonamide `S-N`).
- **Activites directes (`CHEMBL1131388`, 1998, PMID `9873387`, DOI `10.1016/s0960-894x(98)00261-3`) et PubChem (`CID 21224938`, `3/3` actifs)** :
  - `A549` (carcinome pulmonaire humain) : `IC50 = 440.0 nM` (`0.44 uM`, `AID 8666`).
  - `SK-OV-3` (adenocarcinome ovarien humain) : `IC50 = 560.0 nM` (`0.56 uM`, `AID 202502`).
  - `K562` (leucemie myeloide chronique humaine) : `IC50 = 4120.0 nM` (`4.12 uM`, `AID 94802`).
- **Cousins (>=70% Tanimoto)** :
  - `CHEMBL39830` (`87.7%`, `PMID 9873387`) : `A549 IC50 = 200 nM`, `K562 440 nM`, perte de poids in vivo (`-1.0 g`).
  - `CHEMBL186524` (`87.7%`, `PMID 15546733`) : `Beta tubulin` (`CHEMBL3186`) `IC50 = 1500 nM` ; `HCT-116` / `MCF7` `GI50 = 10 nM`, `A549` / `NCI-H460` `GI50 = 20 nM`.
  - `CHEMBL188453` (`77.0%`, `PMID 15546733`) : `Beta tubulin IC50 = 1600 nM` ; `GI50 = 10-30 nM`.
  - `CHEMBL5195199` (`83.3%`, `PMID 35671593`) : agoniste `STING` (`CHEMBL4523377`) `EC50 = 180 nM`.

## 4. Securite Clinique et Geriatrique
- Cytotoxicite directe sub-micromolaire (`440-560 nM`) liee a une serie de poisons antimitotiques de la beta-tubuline (`10-80 nM` sur analogues) et potentiellement immunostimulante (`STING`) : totalement proscrit pour un repositionnement chronique anti-age (`REJECTED_CLINICAL_SAFETY`).