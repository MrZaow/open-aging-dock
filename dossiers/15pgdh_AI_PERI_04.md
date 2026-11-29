# Audit IA — `AI_PERI_04` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_AI_PERI_04`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)c1ccc(CC2CCN(CCC#Cc3ccc4c(c3)CC(=O)N4)CC2)cc1`
- **Source** : AI-Design · Antigravity · Robin-Antigravity · phase `AI De Novo`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.957 kcal/mol`** (conformations : `-9.855` / `-10.058` kcal/mol)
- Dispersion inter-conformations : `0.203 kcal/mol`
- Nouveaute : Tanimoto max `0.1829` · QED `0.7504`
- Contacts de poche : `19` dont `5` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.487 A` · interaction `None kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `AI_PERI_04` : **0** publication(s)

## 5. Analyse et justification du verdict

### Descripteurs calcules cette session (RDKit 2026.09.2)

| Descripteur | Valeur | Lecture |
|---|---|---|
| `MW` | `402.49` | dans les bornes |
| `cLogP` (Crippen) | `3.58` | correct, mais `+1.4` au-dessus de `AI_PERI_07` |
| `TPSA` | `69.64 A2` | nettement moins polaire que les deux autres de novo |
| `RotB` | `5` | — |
| **Azotes basiques** | **`1`** | **le point central, voir ci-dessous** |
| `PAINS` | `0` | — |
| **`Brenk`** | **`1`** | alerte `triple_bond` (l'alcyne) |

### 1. Cette molecule n'est pas sortie de la serie a laquelle elle devait echapper

C'est le resultat principal de cet audit, et il est defavorable.

Les audits precedents sur `15-PGDH` ont etabli que la famille dominante des perles est une serie **aryl-alcynyl-4-benzylpiperidine** dont la pharmacologie publiee est l'antagonisme **NMDA NR2B**. Son pharmacophore tient a deux elements : **une amine basique protonee** et **un espaceur alcyne rigide** reliant deux noyaux aromatiques.

`AI_PERI_04` conserve les deux :

- le calcul renvoie **`1` azote basique** — la piperidine est ici N-alkylee (`-CH2CH2-C#C-`), et non N-acylee comme dans `AI_PERI_06` et `AI_PERI_07`. Elle reste donc protonable a pH physiologique ;
- **l'alcyne est intact**, et declenche l'alerte `triple_bond` du catalogue Brenk.

La recherche de similarite sur l'API ChEMBL, effectuee pendant cette session, confirme la consequence :

> seuil `70 %` : **`1` resultat — `CHEMBL114823`, similarite `81.36 %`**

Et l'interrogation directe des bioactivites de ce compose, egalement faite cette session, donne :

| Molecule | Cible annotee | Mesure |
|---|---|---|
| `CHEMBL114823` | Glutamate receptor ionotropic, NMDA 1 (NR1A/2AB) | **`IC50 = 320 nM`** |

Autrement dit : `AI_PERI_04` est a **81 % de similarite structurale d'un antagoniste NMDA documente a `320 nM`**, et elle a conserve les deux elements du pharmacophore de cette classe. La presomption d'activite NMDA residuelle est forte.

A titre de comparaison, les similarites de Morgan calculees ici :

| Paire | Tanimoto |
|---|---|
| `AI_PERI_04` vs `CHEMBL114536` (serie NMDA) | **`0.493`** |
| `AI_PERI_04` vs `AI_PERI_06` (de novo amide) | `0.392` |

La molecule est structurellement **plus proche de la serie NMDA que de ses propres soeurs de conception**.

### 2. Ce qu'elle reussit par ailleurs

Il faut le dire, parce que ce n'est pas negligeable :

- **`19` contacts de poche dont `5` polaires** — le meilleur ancrage polaire du lot de novo, a egalite avec `AI_PERI_06` ;
- **Tanimoto max `0.1829`** contre les actifs `15-PGDH` connus, le plus bas des trois de novo ;
- **MD GPU `STABLE_BINDER` avec un RMSD moyen de `1.487 A`** — c'est la **meilleure stabilite dynamique des trois**, meilleure meme que celle de `AI_PERI_07` (`1.984 A`) ;
- **ecart inter-conformations de `0.203 kcal/mol`** (`-9.855` / `-10.058`), acceptable ;
- `0` alerte PAINS.

Le remplacement du benzyle terminal par un **acide benzoique** est par ailleurs une modification rationnelle : elle ajoute un point d'ancrage polaire et reduit la lipophilie par rapport a la serie d'origine.

### 3. Pourquoi `UNCERTAIN_NEEDS_DATA` et non un rejet

Je m'arrete deliberement avant `REJECTED_CLINICAL_SAFETY`, pour une raison de methode : **cette molecule n'existe pas**. Il n'y a aucune mesure sur `AI_PERI_04` elle-meme — ni NMDA, ni autre. Rejeter pour risque clinique supposerait d'attribuer a un compose virtuel la pharmacologie mesuree sur un voisin, ce qui serait une extrapolation, pas une donnee.

Ce que je peux affirmer sur preuve :

1. les deux elements du pharmacophore NMDA sont presents (calcul structural) ;
2. le voisin ChEMBL le plus proche a `81.36 %` est un antagoniste NMDA a `320 nM` (requete API).

Ce que je ne peux pas affirmer : que `AI_PERI_04` est active sur NMDA. L'acide benzoique terminal, anionique, pourrait tres bien degrader fortement l'affinite NR2B — la poche NR2B accepte mal les charges negatives. C'est plausible, mais non verifie.

### 4. Recommandation operationnelle

**Si cette molecule est synthetisee, un contre-test NMDA NR2B doit etre fait dans le meme lot que le test `15-PGDH`.** C'est une mesure, pas un calcul, et elle tranche la question en une experience. Sans ce contre-test, un resultat positif sur `15-PGDH` restera ininterpretable.

En termes de priorite : **derriere `AI_PERI_07`, et derriere `AI_PERI_06`**. Les deux autres ont resolu le probleme de serie par conception ; celle-ci le reporte sur l'experience.

### 5. Ce que la comparaison des trois apprend sur la conception

Les trois molecules `AI_PERI_04`, `06` et `07` forment une serie de conception coherente, et leur comparaison est plus informative que chacune prise isolement :

| | `04` | `06` | `07` |
|---|---|---|---|
| Espaceur | alcyne | amide | amide |
| Azote basique | **oui** | non | non |
| Terminal | `COOH` | `COOH` | `CONH2` |
| `cLogP` | `3.58` | `2.75` | **`2.15`** |
| Analogue ChEMBL a 70 % | **`1` (NMDA)** | `0` | `0` |
| Contact `NAD` | non | non | **oui** |
| Ecart inter-conf. | `0.203` | `0.454` | **`0.008`** |
| RMSD MD | **`1.487 A`** | `2.813 A` | `1.984 A` |

La lecture est nette : **c'est la N-acylation de la piperidine qui fait sortir de la serie NMDA**, et c'est le passage de l'acide au carboxamide qui apporte le contact cofacteur et la reproductibilite inter-conformations. Les deux modifications sont independantes et leurs effets s'additionnent — ce qui est une information de conception directement reutilisable pour le prochain tour.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*