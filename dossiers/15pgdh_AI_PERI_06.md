# Audit IA — `AI_PERI_06` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_AI_PERI_06`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1`
- **Source** : AI-Design · Antigravity · Robin-Antigravity · phase `AI De Novo`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.121 kcal/mol`** (conformations : `-9.894` / `-10.348` kcal/mol)
- Dispersion inter-conformations : `0.454 kcal/mol`
- Nouveaute : Tanimoto max `0.3182` · QED `0.7415`
- Contacts de poche : `19` dont `5` polaire(s)
- Residus contactes : `ALA140_A, ALA146_A, ASN95_A, GLN147_A, GLN148_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.813 A` · interaction `None kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `AI_PERI_06` : **0** publication(s)

## 5. Analyse et justification du verdict

### Descripteurs calcules cette session (RDKit 2026.09.2)

| Descripteur | `AI_PERI_06` (acide) | `AI_PERI_07` (amide, jumelle) |
|---|---|---|
| `MW` | `364.41` | `363.42` |
| `cLogP` (Crippen) | `2.75` | `2.15` |
| `TPSA` | `99.18 A2` | `104.97 A2` |
| `RotB` | `4` | `4` |
| Azotes basiques | **`0`** | **`0`** |
| `PAINS` / `Brenk` | `0` / `0` | `0` / `0` |
| Analogues ChEMBL a 70 % | **`0`** | **`0`** |

Similarite de Morgan entre les deux : **`0.827`**. Ce sont les deux memes molecules a une fonction pres — carboxylate ici, carboxamide primaire la.

### 1. Ce que cette molecule reussit

Comme sa jumelle, `AI_PERI_06` **sort du pharmacophore NMDA NR2B** qui domine les perles de cette cible : la piperidine est N-acylee, donc `0` azote basique, et l'espaceur alcyne est remplace par un amide plan. La recherche de similarite sur l'API ChEMBL ne renvoie **aucun analogue a 85 % ni a 70 %** : la nouveaute est absolue, pas seulement relative a `15-PGDH`.

Le profil physico-chimique est excellent — `cLogP 2.75`, `RotB 4`, pas une seule alerte structurale — et les `5` contacts polaires sur `19` repondent a l'objection recurrente du contact polaire unique relevee sur la majorite des perles de cette cible.

### 2. Pourquoi je ne lui donne pas le meme verdict qu'a sa jumelle

Compare terme a terme a `AI_PERI_07`, ce candidat est en retrait sur **quatre mesures independantes** :

| Critere | `AI_PERI_06` | `AI_PERI_07` | Ecart |
|---|---|---|---|
| Affinite consensus | `-10.121 kcal/mol` | `-10.641 kcal/mol` | `0.52` en faveur de l'amide |
| Ecart inter-conformations | `0.454 kcal/mol` (`-9.894` / `-10.348`) | `0.008 kcal/mol` | **57x** |
| RMSD moyen en MD | `2.813 A` | `1.984 A` | `0.83 A` |
| Contact avec le cofacteur `NAD` | **aucun** | `NAD301_A` | — |

L'ecart de `0.454 kcal/mol` entre les deux conformations de la proteine signifie que la pose depend de la structure choisie, ce qui est exactement le signal qui m'a fait demander une validation dynamique sur d'autres candidats. Et un RMSD moyen de `2.813 A` est a la limite haute de ce qu'on peut appeler un complexe stable : la molecule bouge sensiblement plus dans la poche que sa jumelle.

L'absence de contact avec `NAD` est le point le plus parlant sur le plan mecanistique. `15-PGDH` est une **oxydoreductase NAD+-dependante cytosolique** : un inhibiteur competitif du site actif devrait raisonnablement interagir avec le nicotinamide ou son voisinage immediat. `AI_PERI_07` le fait, `AI_PERI_06` non, alors que les deux molecules ne different que par un groupement terminal.

### 3. Le carboxylate est une vraie contrainte, pas un detail

A pH physiologique, l'acide benzoique de `AI_PERI_06` est **ionise a plus de 99 %**. Pour une cible **cytosolique** comme `HPGD`, cela compte directement :

- la permeabilite passive d'un anion permanent est faible, et l'acces au compartiment ou se trouve l'enzyme n'est pas acquis ;
- les acides carboxyliques aromatiques sont des substrats reconnus des transporteurs d'anions organiques (`OAT`) et sont sujets a la glucuronidation, avec le risque de metabolites acyl-glucuronides reactifs ;
- la liaison aux proteines plasmatiques des acides lipophiles est typiquement elevee, ce qui reduit la fraction libre disponible.

Ces trois points sont des proprietes generales et bien etablies de la fonction acide carboxylique — je les signale comme **inference de classe**, pas comme mesure faite sur cette molecule, qui n'existe pas encore.

Le carboxamide de `AI_PERI_07` evite tout cela en conservant une polarite comparable (`TPSA 105` contre `99 A2` ici).

### 4. Ce que cette paire vaut, prise ensemble

L'interet principal de `AI_PERI_06` n'est pas son potentiel propre : c'est d'etre le **controle d'une paire appariee**. Acide et amide ne different que par un atome, mais le pipeline leur donne des poses differentes, un contact `NAD` dans un cas et pas dans l'autre, et un ecart d'affinite de `0.52 kcal/mol`.

Si les deux molecules sont synthetisees et testees ensemble, le resultat tranche une question nette : **le site de reconnaissance exige-t-il un donneur de liaison hydrogene neutre a cette position, ou un accepteur charge convient-il ?** C'est une information de conception qui vaut plus qu'un test isole, et elle est peu couteuse a obtenir puisque les deux composes partagent la meme voie de synthese jusqu'a la derniere etape.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. La molecule est reellement nouvelle, propre et bien profilee, mais elle perd sur quatre criteres independants contre sa jumelle amide, elle ne touche pas le cofacteur, et sa fonction acide pose un probleme d'acces a une enzyme cytosolique.

Recommandation : **ne pas la prioriser seule, mais la synthetiser en meme temps que `AI_PERI_07`** comme controle apparie. Si une seule des deux doit etre faite, que ce soit l'amide.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*