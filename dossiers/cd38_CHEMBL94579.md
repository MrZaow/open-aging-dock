# Audit Primaire CD38 : CHEMBL94579

## 1. Resume Executif et Verdict
- **Verdict** : `UNCERTAIN_NEEDS_DATA`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Synthese** : `CHEMBL94579` (PubChem `CID 44327928`, `136110890`) presente un bon amarrage consensuel (`-10.893 kcal/mol`), une excellente stabilite MD (`STABLE_BINDER`, RMSD `1.119 A`, energie `-38.13 kcal/mol`) et `0` violation Ro5 (`QED = 0.6014`, `max_tanimoto = 0.1447`). Toutefois, une alerte `Dundee imine`, l'absence d'engagement de `TRP125_A`/`GLU226_A`, une activite antagoniste micromolaire sur le recepteur humain du complement `C3aR` (`IC50 = 3.8 uM` dans `PMID 11597407`) et l'absence de donnees sur CD38 ou de cousins proches (`0` cousin >=70%) imposent une verification experimentale avant priorisation.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.893 kcal/mol` (`4XJT` 2.6 A : `-11.234 kcal/mol` ; `4XJS` 2.8 A : `-10.552 kcal/mol`), au-dela du seuil `-10.48 kcal/mol`.
- **Contacts et poche catalytique** : 9 contacts (1 polaire) sur `ASP155_A`, `GLU146_A`, `THR221_A`, `TRP189_A`, `LEU145_A`, `LYS129_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `VAL185_A`. Le ligand ne contacte toutefois ni `TRP125_A` ni `GLU226_A`/`GLN226_A`.
- **Stabilite MD** : `STABLE_BINDER` avec RMSD moyen `1.119 A` et forte energie d'interaction (`-38.13 kcal/mol`), malgre `7` liaisons rotables.

## 3. Physicochimie, Alertes et Profil Experimental (ChEMBL / PubChem)
- **Structure et proprietes** : `COc1ccc2c(c1)/C(=N/CCc1ccc(C)cc1)N=C2NCCc1ccc(C)cc1` (InChIKey `FZBLHXZTCWYRSV-UHFFFAOYSA-N`). MW `411.55`, ALogP `4.89`, PSA `45.98 A2`, HBA `3`, HBD `1`, RTB `7`, `0` violation Ro5, 3 cycles aromatiques, `QED = 0.6014`.
- **Alertes structurales** : 1 alerte `Dundee` (`imine`, SMARTS `C=[N!R]`) liee au motif imino-isoindole exocyclique potentiellement sensible a l'hydrolyse ou a la tautomerie en milieu aqueux.
- **Activites ChEMBL (`CHEMBL1133826`, 2001, PMID `11597407`, DOI `10.1016/s0960-894x(01)00522-4`)** :
  - `CHEMBL4761` (recepteur anaphylatoxine `C3a` humain, neutrophiles) : `IC50 = 12550.0 nM` (`12.55 uM`).
  - `CHEMBL372` (`Homo sapiens`, mobilisation calcique induite par C3a dans les neutrophiles humains) : `IC50 = 3800.0 nM` (`3.8 uM`, PubChem `AID 91166`).
  - Chimiotactisme des eosinophiles humains induit par C3a a `25 uM` : `37.0%` d'inhibition.
- **Cousins (>=70% Tanimoto)** : `0` analogue retourne dans ChEMBL.
- **PubChem (`CID 44327928`)** : 3 essais enregistres, `1` actif (`AID 91166` ci-dessus).

## 4. Analyse de Securite et Plan de Verification
- Aucun hors-cible `<100 nM` ni cytotoxicite rapportee ; l'antagonisme `C3aR` reste micromolaire (`3.8-12.55 uM`), mais module potentiellement la signalisation immunitaire innée (neutrophiles/eosinophiles) en cas d'exposition micromolaire chronique.
- **Etapes requises** : verifier la stabilite chimique en tampon pH 7.4 (risque d'hydrolyse du motif imine), mesurer l'`IC50` sur CD38 humain recombinant et contre-cribler `C3aR` pour verifier une marge de selectivite >30x.