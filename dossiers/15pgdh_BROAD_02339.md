# Audit IA — `BROAD_02339` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_02339`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cn1cc(-c2ccc3nnc(C(F)(F)c4ccc5ncccc5c4)n3n2)cn1`
- **Source** : BroadHub · windows-arm64 · phase `Phase 1`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.264 kcal/mol`** (conformations : `-10.083` / `-10.445` kcal/mol)
- Dispersion inter-conformations : `0.362 kcal/mol`
- Nouveaute : Tanimoto max `0.172` · QED `0.4827`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, MET213_A, NAD301_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.154 A` · interaction `-38.2 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `JNJ-38877605` : **23** publication(s) — PMID 41190648, 37175792, 31881189, 30284817, 30224486, 29046141

## 5. Analyse et justification du verdict

### Le contre-criblage est aveugle a toute la source `BroadHub`

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux. Le script de recherche interroge ChEMBL **par `molecule_chembl_id`**, et les candidats `BroadHub` n'en portent pas : ils ressortent donc tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai resolu le **nom** que la file transporte deja dans son champ `name`, puis verifie que la structure correspond (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee).

**Le bilan sur cette file est le suivant : `8` des `40` candidats viennent de `BroadHub`. Les `8` portent un nom. `5` ont une phase clinique declaree, jusqu'a la phase 3. Et le dossier automatique annonce `0` mesure pour les `8`.**

### 1. Ce candidat est `JNJ-38877605`, inhibiteur de `c-MET` de phase 1

Resolution : `CHEMBL2133806`, `pref_name` **`JNJ-38877605`**, `max_phase` `1.0`, Tanimoto Morgan **`1.000`**. Cette entree porte **`360` mesures** et `298` cibles quantifiees — contre `0` dans le dossier automatique. `16` publications sous le nom exact.

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Hepatocyte growth factor receptor | Homo sapiens | `IC50` | **`0.95 nM`** |
| EBC-1 | Homo sapiens | `IC50` | **`8.4 nM`** |
| TPR/MET fusion protein | Mus musculus | `IC50` | **`8.6 nM`** |
| NON-PROTEIN TARGET | ? | `IC50` | **`9.5 nM`** |
| BaF3 | Mus musculus | `IC50` | **`17.6 nM`** |
| MKN-45 | Homo sapiens | `IC50` | **`18.6 nM`** |
| Phosphatidylinositol 5-phosphate 4-kinase type-2 gamma | Homo sapiens | `Kd` | **`320 nM`** |

**`Hepatocyte growth factor receptor` (`c-MET`) a `0.95 nM`** : `105` fois sous le seuil de `100 nM`. Les lignes suivantes sont des lignees cellulaires dependantes de `MET` (`EBC-1`, `MKN-45`, fusion `TPR/MET`) inhibees entre `8` et `19 nM` — l'effet cellulaire suit.

### 2. La cible touchee est precisement celle que le projet veut stimuler

C'est le point decisif, et il est specifique a ce programme.

`c-MET` est le recepteur du **facteur de croissance hepatocytaire (`HGF`)**. Dans le muscle, le couple `HGF`/`MET` est le **signal d'activation des cellules satellites** : l'`HGF` libere de la matrice au moment de la lesion sort les cellules satellites de quiescence et declenche leur entree en cycle. C'est l'evenement initial de la regeneration musculaire.

L'inhibition de `15-PGDH` vise a elever la `PGE2` pour **stimuler** l'expansion de ces memes cellules. Un inhibiteur de `MET` a `0.95 nM` **bloque le signal en amont** de ce que le programme cherche a amplifier. Les deux interventions ne sont pas seulement differentes : elles sont antagonistes sur la meme population cellulaire.

C'est, parmi tous les candidats que j'ai audites, l'opposition de mecanisme la plus directe.

### 3. Le reste du profil

`298` cibles quantifiees incluent `PIP4K2` a `320 nM` et la `NQO2` a `323 nM` — le compose n'est pas mono-cible. Le developpement clinique s'est arrete en phase 1.

### 4. Descripteurs

`cLogP = 3.21`, `TPSA = 73.79 A2`, `MW = 377.4`, amarrage `-10.264 kcal/mol`, `max Tanimoto = 0.172` — declare nouveau alors qu'il s'agit d'un compose clinique nomme.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `JNJ-38877605`, inhibiteur de `c-MET` a `0.95 nM`, phase 1, `360` mesures ChEMBL invisibles au contre-criblage. `MET` est le recepteur de l'`HGF`, signal d'activation des cellules satellites : l'inhiber s'oppose frontalement a la regeneration que le projet vise.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*