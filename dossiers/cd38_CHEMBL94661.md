# Audit Primaire CD38 : CHEMBL94661

## 1. Resume Executif et Verdict
- **Verdict** : `REJECTED_CLINICAL_SAFETY`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Motif critique de rejet** : Bien que `CHEMBL94661` (PubChem `CID 44326578`) n'ait aucune activite directement rattachee a son identifiant dans ChEMBL, sa recherche par similarite identifie `CHEMBL1202891` avec une **similarite topologique de 100%** (`sim = 100`, meme connectivite 2D), lequel est un **antagoniste sub-nanomolaire du recepteur 5-HT2B** (`-Log KB = 9.75`, soit `KB ~ 0.18 nM`) et un ligand **nanomolaire des recepteurs 5-HT2C (`Ki = 2.089 nM`) et 5-HT2A (`Ki = 3.548 nM`)** (`PMID 8709108`). En outre, la trajectoire MD sur CD38 n'est que marginale (`MARGINAL_BINDER`, RMSD `3.242 A`).

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.862 kcal/mol` (`4XJT` 2.6 A : `-11.057 kcal/mol` ; `4XJS` 2.8 A : `-10.667 kcal/mol`), `max_tanimoto = 0.1772`, `QED = 0.7165`.
- **Contacts et MD** : 7 contacts (1 polaire) impliquant `TRP125_A`, `TRP189_A`, `GLU146_A`, `THR221_A`, `LEU145_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `SER193_A`, `VAL225_A` (sans `ASP155_A`). Cependant, la dynamique moleculaire classe le complexe `MARGINAL_BINDER` avec un RMSD moyen de `3.242 A` (> 3.0 A) malgre `-35.29 kcal/mol` d'energie d'interaction.

## 3. Physicochimie et Pharmacologie de Serie (ChEMBL / PubChem)
- **Structure et proprietes** : `Cc1ccc2c(c1)C1CCNC(Cc3cccc4ccccc34)C1N2` (InChIKey `UBWSICCCWLIMEQ-UHFFFAOYSA-N`), tetrahydro-gamma-carboline methylee portant un naphtylmethyle. MW `328.46`, ALogP `4.63`, PSA `24.06 A2`, HBA `2`, HBD `2`, RTB `2`, `0` violation Ro5, `0` alerte structurale.
- **Activites directes** : `0` activite sous `CHEMBL94661` et `0` bioessai PubChem (`CID 44326578`).
- **Cousins (>=70% Tanimoto, tous issus de `CHEMBL1129044`, 1996, PMID `8709108`, DOI `10.1021/jm960062t`)** :
  - `CHEMBL1202891` (`sim = 100`) : `-Log KB = 9.75` (`0.18 nM`) sur `5-HT2B` (`CHEMBL323`), `Ki = 3.548 nM` et `-Log KB = 8.07` sur `5-HT2A` (`CHEMBL322`), `Ki = 2.089 nM` sur `5-HT2C` (`CHEMBL324`).
  - `CHEMBL96187` (`sim = 77.8%`) : `-Log KB = 9.65` (`0.22 nM`) sur `5-HT2B`.
  - `CHEMBL96753` (`sim = 77.4%`) : `-Log KB = 9.16` (`0.69 nM`) sur `5-HT2B`.
  - `CHEMBL329076` (`sim = 70.2%`) : `-Log KB = 8.82` (`1.51 nM`) sur `5-HT2B`.

## 4. Securite Clinique et Geriatrique
- L'identite topologique (`sim = 100`) avec `CHEMBL1202891` et la conservation stricte du pharmacophore `5-HT2B` sub-nanomolaire (`0.18-1.51 nM`) / `5-HT2A/2C` (`2-4 nM`) associees a une tres forte penetration SNC predite (`PSA = 24.06 A2`, `ALogP = 4.63`) entrainent un risque cardiovasculaire/valvulaire et neuropsychiatrique majeur incompatible avec un usage chronique preventif.
- Rejet clair en `REJECTED_CLINICAL_SAFETY` (doublonne par une stabilite MD marginale a `3.242 A`).