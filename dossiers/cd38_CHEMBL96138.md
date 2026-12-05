# Audit Primaire CD38 : CHEMBL96138

## 1. Resume Executif et Verdict
- **Verdict** : `UNCERTAIN_NEEDS_DATA`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Synthese** : `CHEMBL96138` (PubChem `CID 44327616`, `136110895`) presente un docking consensuel solide (`-10.754 kcal/mol`), une dynamique moleculaire tres stable (`STABLE_BINDER`, RMSD `1.44 A`, energie `-38.73 kcal/mol`), `0` violation Ro5 (`QED = 0.6369`) et une faible activite hors-cible (`C3aR IC50 = 32.0 uM`, `0/1` essai actif PubChem). Neanmoins, la presence d'une alerte `Dundee imine` (`C=[N!R]`), l'absence de contacts avec `ASP155_A`/`GLU226_A`, l'absence d'analogues SAR (`0` cousin >=70%) et l'absence de mesure directe sur CD38 imposent une verification experimentale avant toute priorisation.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.754 kcal/mol` (`4XJT` 2.6 A : `-11.159 kcal/mol` ; `4XJS` 2.8 A : `-10.348 kcal/mol`), meilleur que le seuil `-10.48 kcal/mol`, avec nouveaute `max_tanimoto = 0.2027`.
- **Contacts et poche catalytique** : 9 contacts (1 polaire) incluant `TRP125_A`, `TRP189_A`, `GLU146_A`, `THR221_A`, `LEU145_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `SER224_A`, `VAL185_A`. Les residus `ASP155_A` et `GLU226_A`/`GLN226_A` ne sont pas engages.
- **Stabilite MD** : `STABLE_BINDER` avec RMSD moyen `1.44 A` et forte energie d'interaction (`-38.73 kcal/mol`).

## 3. Physicochimie, Alertes et Donnees Experimentales (ChEMBL / PubChem)
- **Structure et proprietes** : `CC(=O)Nc1ccc2c(c1)/C(=N\Cc1ccc(C)cc1)N=C2NCc1ccc(C)cc1` (InChIKey `LHOJPONVWDSHCT-UHFFFAOYSA-N`). MW `410.52`, ALogP `4.76`, PSA `65.85 A2`, HBA `3`, HBD `2`, RTB `5`, `0` violation Ro5, 3 cycles aromatiques, `QED = 0.6369`.
- **Alertes structurales** : 1 alerte `Dundee` (`imine`, SMARTS `C=[N!R]`) sur la fonction imino-isoindole exocyclique (risque d'hydrolyse ou de tautomerie).
- **Activites ChEMBL (`CHEMBL1133826`, 2001, PMID `11597407`, DOI `10.1016/s0960-894x(01)00522-4`)** : inhibition de liaison au recepteur C3a humain (`CHEMBL4761`) sur neutrophiles avec `IC50 = 32000.0 nM` (`32.0 uM`), soit ~8 fois moins actif que `CHEMBL94579` (`3.8 uM`).
- **Cousins (>=70% Tanimoto)** : `0` cousin retourne dans ChEMBL.
- **PubChem (`CID 44327616`)** : 1 bioessai repertorie, `0` actif.

## 4. Prochaines Etapes Requises
- Aucun hors-cible `<100 nM` ni cytotoxicite detecte, ce qui distingue favorablement `CHEMBL96138` des candidats a risque ; toutefois, la stabilite aqueuse du motif `imine` (LC-MS a pH 7.4) et la mesure d'`IC50` sur CD38 humain recombinant restent indispensables avant tout avancement.