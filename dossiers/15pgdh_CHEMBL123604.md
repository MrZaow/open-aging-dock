# Audit IA — `CHEMBL123604` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123604`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Oc1c(CCc2ccccc2)ccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.242 kcal/mol`** (conformations : `-10.376` / `-10.108` kcal/mol)
- Dispersion inter-conformations : `0.268 kcal/mol`
- Nouveaute : Tanimoto max `0.2321` · QED `0.7311`
- Contacts de poche : `14` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET213_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 248.33` · `AlogP = 4.33` · `QED = 0.73` · `PSA = 20.23` · `HBA/HBD = 1/1` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 3 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Polyunsaturated fatty acid 5-lipoxygenase | Rattus norvegicus | `IC50` | **`140 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Polyunsaturated fatty acid 5-lipoxygenase a `140 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123604` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**5-lipoxygenase a `140 nM` : au-dessus du seuil de 40 %, et quatrieme naphtol de la meme serie.**

Unique mesure quantifiee : `IC50 = 140 nM` sur la 5-lipoxygenase (preparation cytosolique brute). Le filtre conclut `propre`.

**La serie, elle, ne laisse guere de doute.** Le vivier contient une sous-serie de naphtols 1-substitues, et les quatre membres mesures sur la 5-LOX le sont ainsi : `CHEMBL122929` (`24 nM`), `CHEMBL123604` (celui-ci, `140 nM`), `CHEMBL123458` (`180 nM`) et `CHEMBL122335` (`7200 nM`). **Quatre mesures, quatre activites, etendues sur un facteur 300 — et le classement d'amarrage les separe de `0.06 kcal/mol`** (`-10.296` a `-10.236`). La fonction de score ne distingue ni le plus puissant ni le plus faible.

**Trois enzymes de la cascade des eicosanoides sont desormais touchees dans ce vivier** : la 5-LOX (quatre composes), la LTA4 hydrolase (`CHEMBL112522`, `55 nM`, confirmee en sang total) et les aldo-ceto-reductases AKR1B1/AKR1B10 (`CHEMBL3318218`, `98` et `20 nM`), l'AKR1B1 metabolisant elle-meme les prostaglandines. C'est encourageant quant au realisme de la poche modelisee, et redoutable pour l'interpretation de tout essai in vivo d'inflammation.

**Alerte de mecanisme.** Un naphtol est un phenol etendu : il inhibe les lipoxygenases a la fois en chelatant le fer non hemique du site actif et **en reduisant directement le radical lipidique**. Ce second mecanisme est une activite redox, non specifique par construction, et il rend suspect tout dosage d'oxydoreductase suivi par le NADH — dont celui de la 15-PGDH.

`TPSA = 20.2 A2`, aucun azote, aucune alerte PAINS.

**Donnees requises : 5-LOX sur enzyme recombinante purifiee (et non preparation brute), COX-1/COX-2, et dosage 15-PGDH en format orthogonal par detection du produit.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*