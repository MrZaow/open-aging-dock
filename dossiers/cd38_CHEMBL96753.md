# Audit Primaire CD38 : CHEMBL96753

## 1. Resume Executif et Verdict
- **Verdict** : `REJECTED_CLINICAL_SAFETY`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Motif critique de rejet** : Malgre un excellent comportement in silico sur CD38 (`consensus = -11.064 kcal/mol`, `STABLE_BINDER` a `1.998 A`, `QED = 0.6824`), `CHEMBL96753` (PubChem `CID 44326561`) est un ligand **sub-nanomolaire du recepteur serotoninergique 5-HT2B** (`-Log KB = 9.16`, soit `KB ~ 0.69 nM` dans `CHEMBL1129044`, PMID `8709108`). La modulation puissante de `5-HT2B` (<100 nM, ici <1 nM) et le profil pan-5-HT2 de la serie contre-indiquent formellement tout usage preventif chronique anti-age en geriatrie.

## 2. Profil In Silico sur CD38 (4XJT / 4XJS)
- **Docking** : consensus `-11.064 kcal/mol` (`4XJT` `-10.878 kcal/mol` ; `4XJS` `-11.249 kcal/mol`), superieur au seuil `-10.48 kcal/mol`. Nouveaute structurale `max_tanimoto = 0.1772`.
- **Contacts et MD** : 8 contacts (1 polaire), incluant `TRP125_A`, `TRP189_A`, `GLU146_A`, `ASP155_A`, `ASP156_A`, `THR221_A`, `LYS129_A`, `LYS190_A`, `SER186_A` et `HSX402_A` (`4XJS`). Trajectoire `STABLE_BINDER` avec RMSD moyen de `1.998 A` et energie d'interaction de `-33.85 kcal/mol`.
- **Physicochimie** : `Clc1ccc2c(c1)C1CCNC(Cc3cccc4ccccc34)C1N2` (InChIKey `SWAXUOIPNPGYRL-UHFFFAOYSA-N`), tetrahydro-gamma-carboline chloro-substituee portee par un naphtylmethyle. MW `348.88`, ALogP `4.98`, PSA `24.06 A2`, HBA `2`, HBD `2`, RTB `2`, `0` violation Ro5, `0` alerte structurale ChEMBL.

## 3. Donnees Experimentales Hors-Cible et Serie Chimique (ChEMBL / PubChem)
- **Activite directe ChEMBL** : 1 enregistrement issu de `CHEMBL1129044` (1996, PMID `8709108`, DOI `10.1021/jm960062t`) : essai fonctionnel sur le recepteur 5-hydroxytryptamine 2B (`CHEMBL323`, fundus gastrique de rat) rapportant `-Log KB = 9.16`, ce qui correspond a une constante de dissociation fonctionnelle `KB = 0.69 nM` (puissance sub-nanomolaire, >140 fois plus active que le seuil de vigilance `100 nM`).
- **Cousins (>=70% Tanimoto) dans la meme serie (`CHEMBL1129044`, PMID `8709108`)** :
  - `CHEMBL1202891` (`sim = 77.4%`) : `-Log KB = 9.75` (`0.18 nM`) sur `5-HT2B` (`CHEMBL323`), `Ki = 3.548 nM` sur `5-HT2A` (`CHEMBL322`, `-Log KB = 8.07`), `Ki = 2.089 nM` sur `5-HT2C` (`CHEMBL324`).
  - `CHEMBL96187` (`sim = 74.5%`) : `-Log KB = 9.65` (`0.22 nM`) sur `5-HT2B` (`CHEMBL323`).
  - `CHEMBL94661` (`sim = 77.4%`) : analogue methyle sans activite publiee dans ChEMBL (egalement present dans la file CD38).
  - `CHEMBL96483` (`sim = 71.9%`) : `-Log KB < 7.5` sur `5-HT2B`.
- **PubChem (`CID 44326561`)** : 1 bioessai repertorie (`0` actif en dehors de l'entree ChEMBL ci-dessus).

## 4. Analyse de Securite Clinique et Geriatrique
- L'engagement des recepteurs `5-HT2B` a concentration sub-nanomolaire (`0.69 nM`) avec exposition CNS tres probable (`PSA = 24.06 A2`, `ALogP = 4.98`) et risque d'activite croisee `5-HT2A/2C` (`2-4 nM` dans la serie) represente un risque majeur cardiaque/valvulaire, vasculaire et neuropsychiatrique en administration chronique chez le sujet age.
- Meme si le squelette tricyclique est stable dans la poche CD38, le candidat lui-meme est disqualifie (`REJECTED_CLINICAL_SAFETY`) pour le repositionnement.