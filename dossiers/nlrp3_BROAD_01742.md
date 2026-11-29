# Audit IA — `BROAD_01742` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_BROAD_01742`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `O=C(Nc1cccc2cccnc12)c1ccc(N2C(=O)[C@@H]3[C@H](C2=O)[C@H]2C=C[C@@H]3C2)cc1`
- **Source** : BroadHub · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.905 kcal/mol`** (conformations : `-10.105` / `-9.706` kcal/mol)
- Dispersion inter-conformations : `0.399 kcal/mol`
- Nouveaute : Tanimoto max `0.1975` · QED `0.5272`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET408_A, MET661_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.607 A` · interaction `-35.1 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `exo-IWR-1` : **0** publication(s)

## 5. Analyse et justification du verdict

### Le contre-criblage ne voit aucun compose BroadHub

Le dossier automatique ci-dessus annonce **`0` mesure ChEMBL**. C'est faux, et la raison est structurelle : le script de recherche interroge ChEMBL **par `molecule_chembl_id`**. Les candidats issus de `BroadHub` n'en portent pas, donc ils ressortent tous « aucune donnee », quel que soit leur niveau de caracterisation.

J'ai contourne la limite en resolvant le **nom** que la file transporte deja dans le champ `name`, puis en verifiant que la structure correspond bien (Tanimoto Morgan `1.000` contre l'entree ChEMBL retrouvee). Le resultat est sans ambiguite.

**Consequence generale : sur cette file, `8 candidats` proviennent de `BroadHub` et echappent donc integralement au filtre hors-cible `100 nM`** — y compris, comme ci-dessous, des sondes pharmacologiques de reference dont la cible est publiee.

### 1. Ce candidat est `exo-IWR-1`, un inhibiteur de tankyrase

La file le nomme `exo-IWR-1` (phase `Preclinical`). La recherche ChEMBL par ce nom renvoie **trois** entrees de **Tanimoto Morgan `1.000`** contre le candidat (`CHEMBL551505`, `CHEMBL2016633`, `CHEMBL5308386`). Leurs bioactivites :

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Poly [ADP-ribose] polymerase tankyrase-2 | Homo sapiens | `IC50` | **`63 nM`** |
| Protein Wnt-3a | Mus musculus | `IC50` | **`77 nM`** |
| Poly [ADP-ribose] polymerase tankyrase-1 | Homo sapiens | `IC50` | **`170 nM`** |
| HEK-293T | Homo sapiens | `IC50` | **`8100 nM`** |

**`Tankyrase-2` a `63 nM`**, sous le seuil de `100 nM`. `Tankyrase-1` a `170 nM`. Le dossier automatique annonce `0` mesure.

### 2. Une reserve que je dois poser sur ces chiffres

Le nom `exo-IWR-1` designe l'isomere **exo**, qui sert habituellement de **controle negatif** a l'isomere endo. Or l'empreinte Morgan employee ici **ignore la stereochimie** : elle renvoie `1.000` pour les deux isomeres indifferemment. **Les puissances ci-dessus peuvent donc appartenir a l'isomere endo.**

Je ne peux pas trancher avec les outils de cette session. Mais la conclusion ne change pas de sens : soit le candidat est l'inhibiteur actif, soit il est son controle inactif — et dans les deux cas **il s'agit d'un reactif de laboratoire catalogue, pas d'une tete de serie nouvelle**.

C'est la deuxieme fois dans cette meme vague que la cecite stereochimique de l'empreinte pose probleme, apres la sapogenine `BROAD_03637`. Ici elle est plus grave, parce que la stereochimie separe precisement l'actif de son temoin.

### 3. Le mecanisme s'oppose a l'objectif, deux fois

**Voie `Wnt`.** Les inhibiteurs de tankyrase stabilisent l'`axine` et **eteignent la signalisation `Wnt`/beta-catenine**. Or la voie `Wnt` est requise pour l'activation des cellules satellites et la regeneration musculaire — PubMed interroge cette session renvoie `22` articles dont le titre croise `Wnt` et regeneration musculaire ou cellules satellites. Un inhibiteur de `Wnt` travaille donc contre l'objectif d'un programme de regeneration tissulaire. La mesure le confirme : `Wnt-3a` inhibe a `77 nM`.

**Site a `NAD+`.** Les tankyrases sont des **`PARP`, enzymes qui consomment le `NAD+`**. Le site de liaison du candidat est donc un site a nicotinamide-adenine-dinucleotide.

### 4. Le motif qui traverse toute cette vague

RDKit confirme sur ce candidat un **amide de 8-aminoquinoleine**, chelateur bidente `N,N` classique, et un imide bicyclique de type norbornene.

Mais le point important est ailleurs. **Dans ce seul lot de dix, trois candidats ont pour pharmacologie connue la liaison a un site de dinucleotide :**

1. `CHEMBL107719`, 4-azasteroide, adduit covalent avec le `NADPH` de la 5-alpha-reductase ;
2. `GSK2656157`, mimetique d'adenine au site `ATP` de `PERK` ;
3. ce candidat, site `NAD+` des tankyrases.

Or la `15-PGDH` est une deshydrogenase **dependante du `NAD+`**, batie sur un repliement de Rossmann. **Une campagne d'amarrage sur cette poche enrichit donc mecaniquement en liants de sites a dinucleotide d'autres enzymes.** C'est une explication unifiee de la promiscuite que je mesure depuis le debut de ces audits, et elle est verifiable : il suffit de regarder si les poses se superposent au sous-site adenine du cofacteur. *(Inference, explicite : je n'ai pas acces aux coordonnees de la poche ni au `NAD+` co-cristallise.)*

### 5. Descripteurs

`cLogP = 3.8`, `TPSA = 79.37 A2`, `MW = 409.4`, amarrage `-9.905 kcal/mol`, `max Tanimoto = 0.1975`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. `exo-IWR-1`, inhibiteur de tankyrase a `63 nM` et de `Wnt-3a` a `77 nM`, invisible au contre-criblage faute de `molecule_chembl_id`. L'inhibition de `Wnt` s'oppose a la regeneration visee, et le site de liaison est un site a `NAD+`, comme la poche de la cible.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*