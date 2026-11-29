# Audit IA — `BROAD_02338` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_02338`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Fc1ccc(CN2CCC(Nc3ccc(C(F)(F)F)nn3)CC2)cc1F`
- **Source** : BroadHub · windows-arm64 · phase `Phase 2`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.085 kcal/mol`** (conformations : `-9.918` / `-10.252` kcal/mol)
- Dispersion inter-conformations : `0.334 kcal/mol`
- Nouveaute : Tanimoto max `0.1842` · QED `0.8281`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ALA146_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.766 A` · interaction `-38.34 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `JNJ-37822681` : **16** publication(s) — PMID 40702669, 40562708, 36796500, 28443355, 27073203, 24105799

## 5. Analyse et justification du verdict

### Le contre-criblage est aveugle a toute la source `BroadHub`

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux. Le script de recherche interroge ChEMBL **par `molecule_chembl_id`**, et les candidats `BroadHub` n'en portent pas : ils ressortent donc tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai resolu le **nom** que la file transporte deja dans son champ `name`, puis verifie que la structure correspond (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee).

**Le bilan sur cette file est le suivant : `8` des `40` candidats viennent de `BroadHub`. Les `8` portent un nom. `5` ont une phase clinique declaree, jusqu'a la phase 3. Et le dossier automatique annonce `0` mesure pour les `8`.**

### 1. Ce candidat est le `JNJ-37822681`, antipsychotique de phase 2

Resolution : `CHEMBL3234237`, `pref_name` **`JNJ-37822681`**, `max_phase` `2.0`, Tanimoto Morgan **`1.000`**. `11` mesures, `3` cibles quantifiees, `15` publications sous le nom exact.

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| D(2) dopamine receptor | Homo sapiens | `Ki` | **`158 nM`** |
| D(3) dopamine receptor | Homo sapiens | `Ki` | **`1159 nM`** |
| SARS-CoV-2 | Severe acute respiratory syndrome coronavirus 2 | `IC50` | **`19952.6 nM`** |

### 2. La valeur passe le seuil, la pharmacologie non

`D(2) dopamine receptor` a **`158 nM`** : **au-dessus** du seuil de `100 nM`. Pris au pied de la lettre, le filtre `FAIL_KNOWN_OFFTARGET` ne se declencherait pas, meme si le compose avait un `molecule_chembl_id`.

C'est pourtant un **antagoniste `D2` developpe comme antipsychotique**, mene jusqu'en phase 2 chez l'homme. Le rapport `D2`/`D3` de `7.3` confirme la selectivite `D2` recherchee dans cette classe.

**Le seuil numerique et la realite pharmacologique divergent ici.** Un antagoniste `D2` a `158 nM` administre chroniquement produit les effets de classe connus : symptomes extrapyramidaux, hyperprolactinemie, prise de poids. Pour un traitement de longevite destine a etre pris des annees, c'est disqualifiant, que le chiffre soit a `158` ou a `58 nM`.

### 3. Lecture pour le projet

Ce cas montre que **le seuil de `100 nM` n'est pas le bon instrument quand la cible est un recepteur du `SNC` a forte reserve de recepteurs**. Un seuil fixe, identique pour une enzyme et pour un recepteur `GPCR` central, laisse passer des pharmacologies cliniquement actives.

C'est aussi, apres `CHEMBL119273` (`D2` a exactement `100 nM`), le **deuxieme candidat de cette file dont l'affinite `D2` se situe juste au bord du seuil**.

### 4. Descripteurs

`cLogP = 3.85`, `TPSA = 41.05 A2`, `MW = 372.3`, `4` liaisons rotatives, amarrage `-10.085 kcal/mol`, `max Tanimoto = 0.1842`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `JNJ-37822681`, antagoniste `D2` a `158 nM`, antipsychotique mene en phase 2. La valeur passe le seuil de `100 nM` sans que la pharmacologie cesse d'etre disqualifiante : un seuil fixe est inadapte aux recepteurs centraux.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*