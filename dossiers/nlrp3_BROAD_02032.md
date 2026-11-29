# Audit IA — `BROAD_02032` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_BROAD_02032`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `Cc1cccc(CC(=O)N2CCc3c2ccc(-c2cn(C)c4ncnc(N)c24)c3F)n1`
- **Source** : BroadHub · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.74 kcal/mol`** (conformations : `-9.995` / `-9.485` kcal/mol)
- Dispersion inter-conformations : `0.510 kcal/mol`
- Nouveaute : Tanimoto max `0.1532` · QED `0.554`
- Contacts de poche : `11` dont `1` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG351_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET408_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.939 A` · interaction `-26.17 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `GSK2656157` : **93** publication(s) — PMID 43059219, 42802286, 42330804, 42242328, 42075034, 41997516

## 5. Analyse et justification du verdict

### Le contre-criblage ne voit aucun compose BroadHub

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux, et la raison est structurelle : le script de recherche interroge ChEMBL **par `molecule_chembl_id`**. Les candidats issus de `BroadHub` n'en portent pas, donc ils ressortent tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai contourne la limite en resolvant le **nom** que la file transporte deja dans le champ `name`, puis en verifiant que la structure correspond bien (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee). Le resultat est sans ambiguite.

**Consequence generale : sur cette file, `8 candidats` proviennent de `BroadHub` et echappent donc integralement au filtre hors-cible `100 nM`** — y compris, comme ci-dessous, des sondes pharmacologiques de reference dont la cible est publiee.

### 1. Ce candidat est `GSK2656157`, un inhibiteur de `PERK` de reference

La file le nomme elle-meme `GSK2656157` (phase `Preclinical`). La recherche ChEMBL par ce nom renvoie `CHEMBL2441340`, **Tanimoto Morgan `1.000`** contre le candidat — meme structure. Cette entree porte **`90` mesures d'activite** et `12` cibles quantifiees, alors que le dossier automatique en annonce `0`.

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | ? | `IC50` | **`0.1 nM`** |
| Eukaryotic translation initiation factor 2-alpha kinase 3 | Homo sapiens | `IC50` | **`0.8 nM`** |
| Receptor-interacting serine/threonine-protein kinase 1 | Homo sapiens | `IC50` | **`69.1 nM`** |
| Eukaryotic translation initiation factor 2-alpha kinase 1 | Homo sapiens | `IC50` | **`460 nM`** |
| Interferon-induced, double-stranded RNA-activated protein kinase | Homo sapiens | `IC50` | **`905 nM`** |
| eIF-2-alpha kinase GCN2 | Homo sapiens | `IC50` | **`3388 nM`** |
| Cytochrome P450 3A4 | Homo sapiens | `IC50` | **`19700 nM`** |

**Deux cibles sous le seuil de `100 nM` du projet** : `PERK` (eIF2-alpha kinase 3) a **`0.8 nM`**, soit `125` fois dessous, et `RIPK` a `69.1 nM`. Une troisieme mesure a `0,1 nM` porte une cible non annotee.

### 2. La structure l'annonçait

RDKit confirme un motif **4-aminopyrrolo[2,3-d]pyrimidine** `N`-methyle, c'est-a-dire une **7-deazaadenine** : le mimetique d'adenine utilise comme charniere dans les inhibiteurs de kinases ATP-competitifs. Le candidat occupe donc un **site a nucleotide adenine**.

### 3. Pourquoi c'est un rejet

**Genetique humaine.** La perte de fonction de `EIF2AK3`/`PERK` chez l'homme cause le **syndrome de Wolcott-Rallison** : diabete neonatal, dysplasie squelettique, atteinte hepatique. Inhiber pharmacologiquement `PERK` a `0.8 nM` reproduit une perte de fonction pour laquelle il existe un avertissement genetique humain direct. PubMed interroge cette session renvoie `23` references croisant inhibiteur de `PERK` et pancreas, dont une de 2026 (`PMID 41686355`) montrant qu'un inhibiteur de `PERK` reproduit chez le poisson-zebre un phenotype compatible avec ce syndrome.

**`PERK` est un regulateur global de la traduction.** C'est le bras de la reponse integree au stress qui met en pause la synthese proteique. Le bloquer n'est pas une intervention ciblee sur l'inflammasome `NLRP3` : c'est une intervention sur le controle traductionnel de toutes les cellules.

### 4. Lecture pour le projet

C'est le **deuxieme inhibiteur de `PERK`** que je rencontre, apres une activite `PERK` a `0,4 nM` relevee dans la file precedente. Et c'est surtout le cas le plus net de la faille `BroadHub` : une sonde publiee, `93` publications sous son nom exact, `90` mesures dans ChEMBL — et le filtre du projet la classe « sans hors-cible connu ».

### 5. Descripteurs

`cLogP = 3.19`, `TPSA = 89.93 A2`, `MW = 416.5`, amarrage `-9.74 kcal/mol`, `max Tanimoto = 0.1532`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `GSK2656157`, inhibiteur de `PERK` a `0.8 nM` et de `RIPK` a `69.1 nM`, deux fois sous le seuil du projet. Le contre-criblage ne l'a pas vu parce qu'aucun candidat `BroadHub` n'est interrogeable par `molecule_chembl_id`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*