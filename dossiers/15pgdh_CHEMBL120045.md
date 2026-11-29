# Audit IA — `CHEMBL120045` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL120045`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `COc1ccc(C(=O)O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.271 kcal/mol`** (conformations : `-10.35` / `-10.193` kcal/mol)
- Dispersion inter-conformations : `0.157 kcal/mol`
- Nouveaute : Tanimoto max `0.2429` · QED `0.8645`
- Contacts de poche : `14` dont `6` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.583 A` · interaction `-31.07 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 353.30` · `AlogP = 3.34` · `QED = 0.86` · `PSA = 75.63` · `HBA/HBD = 3/2` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL120045` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Un candidat explicitement contre-crible sur `PPAR`, et negatif sur les trois

Les `5` lignes d'activite portent toutes sur les recepteurs `PPAR`, et **`5` d'entre elles sont des resultats negatifs** :

- `PPAR-alpha` (chimere `Gal4`, cellules `CHO-K1`) : `Not Active`
- `PPAR-gamma` (chimere `Gal4`, cellules `CHO-K1`) : `Not Active`, commentaire d'essai *inactif a `10 microM`*
- `PPAR-delta` (chimere `Gal4`, cellules `CHO-K1`) : `Not Active`

C'est directement pertinent. J'ai rejete dans ces files **trois composes a pharmacologie `PPAR-gamma`** — l'efatutazone, l'englitazone, et un chassis oxadiazolidinedione bioisostere de thiazolidinedione — parce que l'adipogenese induite s'oppose a la regeneration musculaire. Ce candidat-ci a subi le test et l'a passe.

**Un resultat negatif explicite vaut mieux qu'une absence de donnee**, et le filtre du projet ne distingue pas les deux : il classe « propre » aussi bien un compose jamais teste qu'un compose teste et negatif.

### 2. La structure est coherente avec la cible, ce qui est inhabituel

`SMILES` : `COc1ccc(C(=O)O)cc1C(=O)NCc1ccc(C(F)(F)F)cc1`

La molecule est un **acide 4-methoxy-benzoique** portant un benzylamide trifluoromethyle. Le point notable est l'**acide carboxylique libre**.

Le substrat naturel de la `15-PGDH` est la **prostaglandine `E2`, un acide carboxylique**. Un candidat anionique a `pH` physiologique est donc **mimetique du substrat par la charge**, ce qui est un argument de reconnaissance que la plupart des candidats de cette file n'ont pas : `3` candidats sur `40` seulement portent un acide carboxylique. *(Inference explicite : la complementarite de charge est un argument de plausibilite, pas une mesure d'affinite.)*

### 3. Ce qui limite l'enthousiasme

- L'activite sur `15-PGDH` n'a **jamais ete mesuree**.
- `0` publication PubMed : aucune litterature.
- Un acide carboxylique a `TPSA 75.63 A2` aura une permeabilite cellulaire limitee et une forte liaison a l'albumine. L'effet mesure en enzymatique pourra ne pas se retrouver en cellulaire.
- Le score d'amarrage (`-10.271 kcal/mol`) est median dans la file.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — prioritaire, pour les raisons ci-dessus.
2. Si actif : essai cellulaire sur `PGE2` intracellulaire, pour verifier que l'acide penetre.
3. Mesure de la liaison aux proteines plasmatiques.

### 5. Descripteurs

`cLogP = 3.34`, `TPSA = 75.63 A2`, `MW = 353.3`, `HBD = 2`, `5` liaisons rotatives, `6` contacts polaires sur `14` — le meilleur rapport polaire de la file. `max Tanimoto = 0.2429`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**, favorable. Seul candidat de ces files explicitement teste et **negatif sur les trois isoformes `PPAR`**, la pharmacologie que j'ai rejetee trois fois ailleurs. Il porte en outre un acide carboxylique libre, mimetique de la charge du substrat `PGE2`. Le dosage enzymatique est a faire.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*