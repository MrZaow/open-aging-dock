# Audit IA — `CHEMBL104445` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL104445`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CCc1ccc(C(F)(F)F)cc1)Nc1cccc2cnccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.133 kcal/mol`** (conformations : `-10.398` / `-9.868` kcal/mol)
- Dispersion inter-conformations : `0.530 kcal/mol`
- Nouveaute : Tanimoto max `0.2027` · QED `0.7368`
- Contacts de poche : `14` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.903 A` · interaction `-29.77 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 344.34` · `AlogP = 4.82` · `QED = 0.74` · `PSA = 41.99` · `HBA/HBD = 2/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transient receptor potential cation channel subfamily V member 1 | Homo sapiens | `IC50` | **`38 nM`** |

> Hors-cible le plus puissant : **Transient receptor potential cation channel subfamily V member 1 a `38 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL104445` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Mesure

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transient receptor potential cation channel subfamily V member 1 | Homo sapiens | `IC50` | **`38 nM`** |

`IC50 = 38 nM` en **antagonisme du recepteur vanilloide `TRPV1` humain** exprime en `HEK293`. `3` fois sous le seuil de `100 nM`.

### 2. Pourquoi l'antagonisme de `TRPV1` est une liabilite de classe, et pas un hors-cible banal

`TRPV1` est le canal de detection de la chaleur nocive et un integrateur de la thermoregulation. Les antagonistes developpes en clinique ont bute sur deux effets lies au mecanisme lui-meme :

- une **hyperthermie** a l'initiation du traitement ;
- une **elevation du seuil de douleur a la chaleur**, c'est-a-dire une perte de signal protecteur, avec risque de brulure non perçue.

Ces effets ne sont pas des toxicites de molecule : ils decoulent de l'inhibition de la cible. Un composé qui atteint `TRPV1` a `38 nM` les porte.

### 3. La structure est celle d'un antagoniste `TRPV1` canonique

Un **amide reliant un aryle trifluoromethyle a une isoquinoleine**, c'est-a-dire l'architecture tete aromatique / linker amide / queue heteroaromatique des antagonistes de cette classe. La pharmacologie mesuree et la lecture structurale concordent.

### 4. Pour le projet

L'inhibition de `15-PGDH` eleve la `PGE2`, qui **sensibilise** `TRPV1`. Le candidat agirait donc simultanement sur la voie en amont et sur l'un de ses effecteurs en aval, dans des sens opposes. Interpreter un resultat in vivo obtenu avec une telle molecule serait tres difficile — c'est une raison supplementaire de ne pas la retenir, independante du risque clinique.

### 5. Descripteurs

`cLogP = 4.82`, `TPSA = 41.99 A2`, `MW = 344.3`, `QED = 0.7368`, amarrage `-10.133 kcal/mol`, `max Tanimoto = 0.2027`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Antagoniste `TRPV1` a `38 nM`, portant les deux liabilites de classe (hyperthermie, perte du signal de douleur thermique), et agissant sur un effecteur en aval de la `PGE2` que la cible du projet vise a elever.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*