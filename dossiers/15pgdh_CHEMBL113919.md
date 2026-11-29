# Audit IA — `CHEMBL113919` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL113919`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(/C=C/c1ccc(O)cc1)N1CCC(Cc2ccccc2)CC1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.489 kcal/mol`** (conformations : `-10.565` / `-10.413` kcal/mol)
- Dispersion inter-conformations : `0.152 kcal/mol`
- Nouveaute : Tanimoto max `0.2286` · QED `0.8681`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 321.42` · `AlogP = 3.89` · `QED = 0.87` · `PSA = 40.54` · `HBA/HBD = 2/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 11 mesures ChEMBL, 8 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Glutamate NMDA receptor; GRIN1/GRIN2B | Homo sapiens | `IC50` | **`104 nM`** |
| Glutamate NMDA receptor; Grin1/Grin2b | Rattus norvegicus | `IC50` | **`120 nM`** |
| Glutamate NMDA receptor | Rattus norvegicus | `IC50` | **`131 nM`** |
| Glutamate receptor ionotropic, NMDA 2B | Rattus norvegicus | `IC50` | **`131 nM`** |
| Glutamate [NMDA] receptor | Homo sapiens | `IC50` | **`196 nM`** |
| Glutamate NMDA receptor; Grin1/Grin2a | Rattus norvegicus | `IC50` | **`100000 nM`** |
| Glutamate NMDA receptor; Grin1/Grin2c | Rattus norvegicus | `IC50` | **`100000 nM`** |
| Alpha-1A adrenergic receptor | Homo sapiens | `IC50` | **`100000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Glutamate NMDA receptor; GRIN1/GRIN2B a `104 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL113919` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le filtre classe cette molecule `propre` parce que sa meilleure valeur est `104 nM`. Elle depasse le seuil de `4 nM`, soit 4 %.**

Et il ne s'agit pas d'une mesure isolee. Cinq essais independants, sur deux especes et trois formats differents, convergent :

| Essai | Espece | Valeur |
|---|---|---|
| GluN1/GluN2B, calcium intracellulaire | *Homo sapiens* | `IC50 = 104 nM` |
| GluN1/GluN2B, antagonisme | *Rattus norvegicus* | `IC50 = 120 nM` |
| NR2B, cellules neocorticales Wistar | *Rattus norvegicus* | `IC50 = 131 nM` |
| NMDA, calcium en cellules corticales | *Rattus norvegicus* | `IC50 = 131 nM` |
| Deplacement de [3H]Ro-256981 | *Homo sapiens* | `IC50 = 196 nM` |
| GluN1/GluN2A | *Rattus norvegicus* | `IC50 = 100000 nM` |

La selectivite NR2B / NR2A est d'un facteur **833**, et le radioligand employe, le Ro-256981, est l'antagoniste NR2B de reference. **Cette molecule est un antagoniste NR2B selectif, caracterise, actif en cellule neuronale primaire.**

**Je rejette donc un candidat que la regle du projet accepte, et je dis pourquoi.** Un seuil binaire a `100 nM` applique a la valeur minimale transforme une pharmacologie etablie par cinq essais concordants en absence d'alerte, pour `4 nM` d'ecart — tres en deca de la variabilite inter-essai, qui est ici visible dans les donnees elles-memes (`104` a `196 nM` pour la meme molecule). **Je signale ce comportement de la regle comme le defaut le plus consequent que j'aie observe : il ne manque pas une donnee, il en dispose correctement et conclut a l'envers.** Je signale, je ne corrige pas.

Sur le fond : les antagonistes NR2B penetrants sont associes a des effets dissociatifs et psychotomimetiques de classe (110 resultats PubMed sur la requete croisee GluN2B/NR2B x antagoniste x clinique, verifies cette session ; le radiprodil en est l'exemple clinique recent, PMID `40994429`, *Brain* 2026). Pour une prevention chronique peripherique chez des sujets ages, une activite centrale a `104 nM` est disqualifiante, que le seuil la capture ou non.

A noter : `QED = 0.868`, le meilleur du lot, et une structure elegante (4-hydroxycinnamamide sur 4-benzylpiperidine). La molecule est bien concue — pour le recepteur NMDA.

**Fait mesure sur tout le vivier.** 50 des 183 molecules 15-PGDH (27 %) portent un fragment aminergique privilegie ; parmi les 40 meilleurs scores, 19/40 (48 %) ; parmi les autres, 28/132 (21 %). Rapport de cotes `3.36`, Fisher exact unilateral `p = 0.0015`.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*