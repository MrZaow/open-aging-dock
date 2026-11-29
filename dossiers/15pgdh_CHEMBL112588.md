# Audit IA — `CHEMBL112588` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL112588`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=c1[nH]c2[nH]c(-c3ccccc3)nc2c(=O)n1CCc1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.566 kcal/mol`** (conformations : `-10.756` / `-10.376` kcal/mol)
- Dispersion inter-conformations : `0.380 kcal/mol`
- Nouveaute : Tanimoto max `0.2121` · QED `0.6014`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 332.36` · `AlogP = 2.32` · `QED = 0.60` · `PSA = 83.54` · `HBA/HBD = 4/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Adenosine receptor A1 | Rattus norvegicus | `Ki` | **`190 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Adenosine receptor A1 a `190 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL112588` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Xanthine substituee : affinite A1 a `190 nM`, et une seule famille testee.**

Deux mesures seulement, dont une quantifiee : `Ki = 190 nM` sur le recepteur a l'adenosine A1 de rat (deplacement de [3H]N6-R-phenylisopropyladenosine, cortex). C'est au-dessus du seuil de `100 nM`, donc le filtre conclut `propre`.

**Pourquoi cette conclusion ne tient pas.** La molecule est une purine-2,6-dione, c'est-a-dire une **xanthine** — la classe de la cafeine et de la theophylline. Le pharmacophore xanthine est connu pour deux pharmacologies simultanees : l'antagonisme des recepteurs a l'adenosine (quatre sous-types, `A1`, `A2A`, `A2B`, `A3`) et l'inhibition des phosphodiesterases. **Une seule de ces cinq cibles a ete mesuree.** Un `Ki` de `190 nM` sur A1 n'autorise aucune conclusion sur A2A, dont les antagonistes sont souvent plus puissants sur ce chassis.

Le point est d'autant plus serieux que l'adenosine A2A et la voie du PGE2 convergent toutes deux sur l'AMP cyclique dans les cellules immunitaires et musculaires. Un candidat 15-PGDH qui serait aussi antagoniste A2A produirait des effets sur l'AMPc impossibles a attribuer a l'une ou l'autre voie.

Descripteurs : `MW = 332.4`, `cLogP = 2.32` — le moins lipophile du lot, ce qui est favorable — mais `QED = 0.601` et un seul contact polaire sur 14.

**Donnees requises : `Ki` sur A2A, A2B et A3, et un panel PDE (au minimum PDE4 et PDE3).** Tant qu'elles manquent, la seule mesure disponible ne couvre qu'un cinquieme de la pharmacologie attendue du chassis.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*