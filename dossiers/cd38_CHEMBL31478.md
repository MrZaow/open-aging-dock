# Audit Primaire CD38 : CHEMBL31478

## 1. Resume Executif et Verdict
- **Verdict** : `PROMISING_NOVEL`
- **Cible evaluee** : `CD38` (`CHEMBL4660`, UniProt `P28907`).
- **Conclusion** : `CHEMBL31478` (PubChem `CID 44279363`) combine une forte drug-likeness (`QED = 0.8184`, `0` violation Ro5, MW `350.47`), `0` alerte structurale ChEMBL, un amarrage consensuel favorable (`-10.761 kcal/mol`, jusqu'a `-11.405 kcal/mol` sur `4XJT`), une trajectoire MD tres stable (`STABLE_BINDER`, RMSD `0.903 A`, energie `-34.0 kcal/mol`) et un profil biologique propre : inactif dans tous les essais antiplaquettaires testes (`PMID 11378363`) et `0/3` essai actif dans PubChem.

## 2. Evaluation 3D, Poche Catalytique et Dynamique Moleculaire
- **Scores d'amarrage** : consensus `-10.761 kcal/mol` (`4XJT` 2.6 A : `-11.405 kcal/mol` ; `4XJS` 2.8 A : `-10.116 kcal/mol`), au-dessus du critere `-10.48 kcal/mol`, avec nouveaute `max_tanimoto = 0.1486`.
- **Contacts et poche catalytique** : 9 contacts (1 polaire) couvrant `TRP125_A`, `TRP189_A`, `GLU146_A`, `THR221_A`, `LYS190_A`, `NA7402_A`, `SER186_A`, `VAL185_A`, `VAL225_A` (contacts `ASP155_A` et `GLU226_A` non observes dans la pose).
- **Stabilite MD** : `STABLE_BINDER` tres ferme avec RMSD moyen de `0.903 A` et energie d'interaction `-34.0 kcal/mol`.

## 3. Physicochimie, Alertes et Profil Experimental (ChEMBL / PubChem)
- **Structure et proprietes** : `c1ccc2c(c1)OC(N1CCCCC1)c1cnc(N3CCCCC3)nc1-2` (InChIKey `SXOSCHBMYCQFMR-UHFFFAOYSA-N`), benzopyranopyrimidine bis-piperidinylylee. MW `350.47`, ALogP `4.01`, PSA `41.49 A2`, HBA `5`, HBD `0`, RTB `2`, `0` violation Ro5, 2 cycles aromatiques, `0` alerte structurale.
- **Activites ChEMBL (`CHEMBL1134079`, 2001, PMID `11378363`, DOI `10.1016/s0960-894x(01)00221-9`)** :
  - Inhibition de l'agregation plaquettaire chez le cobaye (`CHEMBL369`) induite par le collagene, l'ADP et l'acide arachidonique : inhibition `<50%`, `IC50` non calculable (inactif).
- **Cousins (>=70% Tanimoto)** : `CHEMBL31709` et `CHEMBL30675` (`sim = 100`, inactifs `<50%` ou `IC50 = 90 uM` sur plaquettes, PMID `11378363`) ; `CHEMBL288323` (`97.6%`, `IC50 = 80-200 uM` antiplaquettaire, `GI50 = 24.3-45.2 uM` faible en NCI-60) ; `CHEMBL31710` (`85.1%`, `80-430 uM` antiplaquettaire, `GI50 = 15.8-74.1 uM`) ; `CHEMBL1974869` (`72.9%`, `GI50 = 100 uM` inactif en NCI-60).
- **PubChem (`CID 44279363`)** : 3 bioessais enregistres, `0` actif.

## 4. Securite Geriatrique et Protocole 48h Recommande
- Aucun hors-cible `<100 nM`, aucune cytotoxicite directe ni alerte toxique. Point technique a verifier en developpement : la fonction aminal/N,O-acetal `O-CH-N(piperidine)` sur le cycle pyrane peut presenter une sensibilite hydrolytique a pH acide (gastrique).
- **Test enzymatique 48h recommande** : mesurer l'`IC50` sur CD38 humain recombinant (`epsilon-NAD+` / `NGD+` avec `0.01%` Triton X-100) et verifier en parallele la stabilite chimique a pH `2.0` et `7.4` sur 24h.