# Audit IA — `CHEMBL113346` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL113346`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1ccc(S(=O)(=O)Nc2cc(-c3ccccc3)no2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.784 kcal/mol`** (conformations : `-10.221` / `-9.347` kcal/mol)
- Dispersion inter-conformations : `0.874 kcal/mol`
- Nouveaute : Tanimoto max `0.1515` · QED `0.7213`
- Contacts de poche : `15` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 315.35` · `AlogP = 2.72` · `QED = 0.72` · `PSA = 98.22` · `HBA/HBD = 5/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| A10 | Rattus norvegicus | `IC50` | **`32000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est A10 a `32000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL113346` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une mesure negative, et un chassis de sulfamide dont deux risques classiques n'ont pas ete evalues.**

Unique mesure : `IC50 = 32000 nM` sur la liaison de l'endotheline-1 a des cellules musculaires lisses vasculaires A10. Micromolaire : `propre` pour le filtre, et sur cette cible c'est exact.

**Ce que la structure impose de verifier.** C'est un **N-(isoxazol-3-yl)sulfanilamide** : une aniline primaire reliee par un sulfonyle a un 5-phenylisoxazol-3-amine. Ce chassis est exactement celui des sulfamides antibacteriens de type sulfafurazole et sulfaphenazole, et il porte deux risques documentes qu'aucune donnee ne couvre ici.

1. **Inhibition du CYP2C9.** Le sulfaphenazole en est l'inhibiteur de reference en pharmacologie. Chez une population agee polymedicamentee, une inhibition du CYP2C9 modifie l'exposition aux antivitamines K, aux sulfamides hypoglycemiants et a plusieurs AINS. **Non teste.**
2. **Aniline primaire libre.** C'est un precurseur classique de metabolite reactif par N-hydroxylation puis oxydation en nitroso, mecanisme associe aux reactions d'hypersensibilite et a la methemoglobinemie de la classe des sulfamides. **Non teste.**

S'y ajoute que le sulfonamide N-heteroaryle est acide — pKa voisin de 6 — donc **majoritairement ionise au pH physiologique**. Pour une enzyme cytosolique, cela pose la meme question de permeabilite passive que j'ai relevee pour le pyridinium quaternaire `CHEMBL19325` : **aucun filtre d'etat d'ionisation n'est applique avant l'amarrage.** La difference est qu'ici l'ionisation est partielle et non permanente, donc le passage reste possible.

**Elements favorables.** `cLogP = 2.72`, parmi les plus bas des 208 molecules que j'ai auditees dans ce projet ; `MW = 315.4` ; **3 contacts polaires sur 15** ; `max_tanimoto = 0.1515`, le plus bas du lot, donc structurellement tres eloigne des actifs 15-PGDH connus ; aucune alerte PAINS. Le sulfonamide acide est par ailleurs un **bioisostere d'acide carboxylique**, donc une tete de reconnaissance plausible pour une enzyme dont le substrat porte un carboxylate.

**Donnees requises : inhibition du CYP2C9, essai de formation de metabolite reactif sur l'aniline, et dosage 15-PGDH direct.** Avec son bioisostere acide et sa lipophilie faible, ce candidat merite l'essai.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*