# Audit IA — `BROAD_03637` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_BROAD_03637`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `C[C@H]1CC[C@@]2(OC1)O[C@H]1C[C@H]3[C@@H]4CC[C@@H]5C[C@@H](O)CC[C@]5(C)[C@H]4CC[C@]3(C)[C@H]1[C@@H]2C`
- **Source** : BroadHub · phase `Phase 2`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.604 kcal/mol`** (conformations : `-9.92` / `-9.287` kcal/mol)
- Dispersion inter-conformations : `0.633 kcal/mol`
- Nouveaute : Tanimoto max `0.1067` · QED `0.5427`
- Contacts de poche : `9` dont `1` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, ILE411_A, LEU628_A, MET661_A, PHE575_A, PRO352_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.207 A` · interaction `-35.56 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `PYM50028` : **215** publication(s) — PMID 42753478, 42740376, 42698355, 42532183, 42530039, 30000872

## 5. Analyse et justification du verdict

### 1. Ce compose porte un identifiant de criblage, mais c'est un produit naturel catalogue

La recherche de similarite ChEMBL lancee cette session renvoie **deux** correspondances a `100 %` de similarite : **`SARSASAPOGENINE`** (`CHEMBL1171146`) et **`TIGOGENINE`** (`CHEMBL43871`).

Tanimoto Morgan direct contre la tigogenine : **`1.0`**. InChIKey du candidat `GMBQZIIUCVWOCD-WWASVFFGSA-N`, de la tigogenine `GMBQZIIUCVWOCD-MFRNJXNGSA-N` — **premier bloc identique, bloc stereochimique different**. Le candidat est donc un **spirostan-3-ol**, stereoisomere des sapogenines steroidiennes catalogue
es, et l'empreinte Morgan ne les distingue pas.

`max Tanimoto` rapporte par le pipeline : `0.1067`, soit « nouveau » au sens du filtre. **C'est faux au sens ordinaire du mot** : la molecule est repertoriee, etudiee, et PubMed renvoie `215` publications sur son nom.

### 2. Pourquoi son score est le plus mauvais de la file, et pourquoi c'est instructif

`-9.604 kcal/mol`, **dernier** de la file. Et pourtant : `0` liaison rotative, `cLogP = 5.79`, `9` contacts dont `1` polaire.

Un steroide spirocetalique est un bloc rigide, lipophile, sans donneur de liaison hydrogene utile hormis le `3-OH`. C'est exactement le profil qui obtient des scores flatteurs dans les fonctions de score empiriques, parce qu'une grande surface apolaire enfouie sans cout entropique de rotation est recompensee. **Qu'il finisse dernier ici est plutot rassurant sur la fonction de score** — et merite d'etre note, puisque j'avais mesure sur la file precedente une correlation negative entre qualite d'amarrage et polarite. Sur cette file-ci, cette correlation a largement disparu : `rho(qualite, cLogP) = -0,089`, `rho(qualite, TPSA) = -0,145`, contre `-0,390` sur la `TPSA` dans la file precedente. **Je corrige donc ma conclusion anterieure : le biais que j'avais mesure dependait de la composition du lot, il n'est pas une propriete stable de la fonction de score.**

### 3. Le vrai probleme, specifique a cette cible

Les sapogenines sont les aglycones des saponines steroidiennes. Deux reserves s'imposent avant tout test :

- **Interference d'essai.** Les saponines correspondantes sont tensioactives et hemolytiques. L'aglycone seul l'est beaucoup moins, mais un steroide a `cLogP 5.79` et `TPSA 38.69 A2` reste un candidat serieux a l'agregation colloidale, premiere cause de faux positifs en criblage enzymatique.
- **Metabolisme croise.** La cible `15-PGDH` appartient a la superfamille des **deshydrogenases/reductases a chaine courte (`SDR`)**, qui comprend les hydroxysteroides-deshydrogenases. Un `3-hydroxysteroide` est un **substrat** plausible pour les `3-alpha/3-beta-HSD`. Un compose qui ressemble au substrat d'enzymes voisines de la cible n'est pas un bon point de depart de selectivite. *(Inference de superfamille, explicite : je n'ai aucune mesure `HSD` sur ce compose.)*

### 4. Ce qu'il faut mesurer

1. **Dosage `15-PGDH`** avec et sans detergent (`0,01 %` Triton), pour trancher l'agregation.
2. **Contre-dosage sur `3-alpha-HSD` et `17-beta-HSD`**, impose par l'appartenance a la superfamille `SDR`.
3. **Resolution de l'identite exacte** : la stereochimie distingue tigogenine, sarsasapogenine et smilagenine, et l'empreinte Morgan n'y suffit pas. Un `RMN` ou une co-elution tranche.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Le candidat n'est pas une nouveaute : c'est une sapogenine steroidienne catalogue
e, a `100 %` de similarite ChEMBL avec la tigogenine et la sarsasapogenine, avec `215` publications. Le filtre de nouveaute ne l'a pas vu parce qu'il ne compare qu'aux actifs `15-PGDH`. Avant toute suite, il faut exclure l'agregation colloidale et le recouvrement avec les hydroxysteroides-deshydrogenases de la meme superfamille que la cible.

---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*