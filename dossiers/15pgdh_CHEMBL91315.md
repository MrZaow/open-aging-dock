# Audit IA — `CHEMBL91315` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL91315`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `CC(C(=O)O)c1ccc(Cc2ccc(F)cc2)c2ccccc12`
- **Source** : ChEMBL37 · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.912 kcal/mol`** (conformations : `-9.734` / `-10.089` kcal/mol)
- Dispersion inter-conformations : `0.355 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.7544`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A, PHE185_A, PRO144_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 308.35` · `AlogP = 4.76` · `QED = 0.75` · `PSA = 37.30` · `HBA/HBD = 1/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Prostaglandin G/H synthase 1 | Rattus norvegicus | `IC50` | **`2400 nM`** |
| Prostaglandin G/H synthase 2 | Rattus norvegicus | `IC50` | **`3500 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Prostaglandin G/H synthase 1 a `2400 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL91315` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Ce candidat est un anti-inflammatoire non steroidien. Il inhibe les cyclooxygenases, c'est-a-dire qu'il **supprime la synthese** de la prostaglandine que le projet cherche a preserver.**

| Cible | Organisme | Valeur |
|---|---|---|
| Prostaglandine G/H synthase 1 (**COX-1**) | *Rattus norvegicus* | `IC50 = 2400 nM` |
| Prostaglandine G/H synthase 2 (**COX-2**) | *Rattus norvegicus* | `IC50 = 3500 nM` |

Les deux valeurs sont micromolaires, donc **au-dessus** du seuil de `100 nM` : le contre-criblage conclut `propre`.

**Pourquoi c'est un contresens complet pour ce programme.** Les cyclooxygenases convertissent l'acide arachidonique en PGH2, precurseur obligatoire de **toutes** les prostaglandines, PGE2 comprise. Inhiber la 15-PGDH vise a empecher la **degradation** de la PGE2 pour en elever le niveau tissulaire (PMID `33303683`, *Science* 2021). Inhiber la COX empeche sa **production**. Un compose qui ferait les deux fermerait le robinet en meme temps qu'il bouche la bonde : le niveau de PGE2 ne monterait pas.

**Et la structure ne laisse aucun doute sur la classe.** C'est un acide 2-arylpropanoique porte par un naphtalene 4-(4-fluorobenzyle) — autrement dit un **profene**, la famille de l'ibuprofene, du naproxene et du ketoprofene. Le naproxene lui-meme est un acide 2-(naphtalen-2-yl)propanoique. La ressemblance n'est pas accidentelle : c'est le pharmacophore AINS canonique, acide carboxylique alpha-methyle porte par un systeme aromatique lipophile.

**Le piege est double, et c'est ce qui rend ce cas instructif.** Ce meme acide carboxylique libre est la raison pour laquelle la molecule s'amarre bien sur une poche a prostaglandine : il mime la tete acide de la PGE2. **La caracteristique qui donne le bon score est exactement celle qui donne la mauvaise pharmacologie.** C'est le cas le plus clair que j'aie rencontre ou la complementarite de forme et l'effet therapeutique recherche se contredisent.

**Sixieme conflit mecanistique direct releve dans ce projet**, apres c-MET (recepteur de l'HGF), CDK2 (proliferation des cellules satellites), deux inhibiteurs de 5-alpha-reductase (perte musculaire et osseuse) et surtout `CHEMBL124199`, antagoniste des quatre recepteurs de la PGE2. **Avec celui-ci, les trois etapes de la voie sont desormais representees dans le vivier et toutes declarees `propres` par le contre-criblage : la synthese (COX), la degradation (la cible elle-meme) et la reception du signal (EP1-EP4).**

**Je recommande d'ajouter COX-1 et COX-2 a un contre-criblage d'efficacite, distinct du contre-criblage de securite, avec un seuil beaucoup plus severe — toute activite micromolaire sur une COX devrait disqualifier un candidat 15-PGDH.** Je signale, je ne corrige pas.

Je note enfin que ce candidat figure parmi les trois molecules que le projet suivait comme `perles` dans sa file de soumission. `cLogP = 4.76`, 13 contacts de poche dont un seul polaire.

**Bilan de la cascade des eicosanoides dans ce vivier.** L'amarrage contre la poche de la 15-PGDH a selectionne des ligands de six acteurs de cette cascade : la **5-lipoxygenase** (six composes mesures, `24` a `40000 nM`), la **LTA4 hydrolase** (trois composes, `55`, `130` et `280 nM`, tous confirmes en sang total), les **aldo-ceto-reductases** AKR1B1/AKR1B10 (`98` et `20 nM`, l'AKR1B1 metabolisant elle-meme les prostaglandines), le **recepteur CysLT1** (`110 nM`), les **quatre recepteurs de la PGE2** (`CHEMBL124199`, EP2 `150 nM`) et les **cyclooxygenases** COX-1 et COX-2.

**Cette convergence a deux lectures, et il faut donner les deux.** Elle indique que la poche modelisee se comporte reellement comme un site de reconnaissance de mediateur lipidique, ce qui est un bon signe pour le modele. Et elle signifie que **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour plusieurs de ces composes sans que la 15-PGDH y soit pour rien.** Je recommande d'ajouter 5-LOX, LTA4H, COX-1/COX-2, AKR1B1 et le panel des recepteurs prostanoides au contre-criblage obligatoire du programme.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*