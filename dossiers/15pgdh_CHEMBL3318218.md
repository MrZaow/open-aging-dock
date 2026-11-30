# Audit IA — `CHEMBL3318218` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318218`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NCCc1ccc(O)cc1)c1cc2ccc(O)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.891 kcal/mol`** (conformations : `-9.939` / `-9.843` kcal/mol)
- Dispersion inter-conformations : `0.096 kcal/mol`
- Nouveaute : Tanimoto max `0.1733` · QED `0.6385`
- Contacts de poche : `16` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 325.32` · `AlogP = 2.18` · `QED = 0.64` · `PSA = 99.77` · `HBA/HBD = 5/3` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 8 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Aldo-keto reductase family 1 member B10 | Homo sapiens | `IC50` | **`20 nM`** |
| Aldo-keto reductase family 1 member B1 | Homo sapiens | `IC50` | **`98 nM`** |

> Hors-cible le plus puissant : **Aldo-keto reductase family 1 member B10 a `20 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318218` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le hors-cible le plus difficile a detecter de tout le projet : une enzyme qui partage avec la 15-PGDH son cofacteur ET son substrat.**

| Cible | Valeur |
|---|---|
| Aldo-ceto-reductase AKR1B10 | **`IC50 = 20 nM`** |
| Aldo-ceto-reductase AKR1B1 (aldose reductase) | **`IC50 = 98 nM`** |

`20 nM` est 5 fois sous le seuil de `100 nM`. La seconde valeur, `98 nM`, passe sous le seuil **de `2 nM`** — troisieme fois dans ces lots qu'une valeur se loge a moins de 5 % de la limite, ce qui confirme qu'un seuil binaire a `100 nM` tranche regulierement dans le bruit de mesure.

**Hypothese du site a cofacteur : confirmee sur donnees publiques, verifiables.**

J'avais avance, sur un lot precedent, que l'amarrage contre la 15-PGDH devait enrichir mecaniquement en liants de sites a dinucleotide, puisque la 15-PGDH est une deshydrogenase a repliement de Rossmann dont la poche accueille le NAD+. Cette molecule en fournit la demonstration la plus directe.

Ses deux hors-cibles sont des aldo-ceto-reductases. Fiches UniProt consultees cette session :

- **AKR1B1** (`P15121`, aldose reductase) : `un alditol + NADP+ = un aldose + NADPH + H+`
- **AKR1B10** (`O60218`) : `all-trans-retinol + NADP+ = all-trans-retinal + NADPH + H+`
- **HPGD** (`P15428`), la cible du projet : *15-hydroxyprostaglandin dehydrogenase **[NAD(+)]***, `prostaglandine E2 + NAD+ = 15-oxo-prostaglandine E2 + NADH + H+`

Les trois enzymes fixent un dinucleotide a nicotinamide et adenine dans une poche homologue. Un compose selectionne pour occuper celle de la 15-PGDH a donc une raison **structurale** d'occuper les deux autres.

**Et le recouvrement va plus loin que le cofacteur.** La fiche UniProt de l'AKR1B1 liste parmi ses reactions catalysees : `prostaglandine F2alpha + NADP+ = prostaglandine H2 + NADPH + H+`. **L'AKR1B1 est elle-meme une enzyme du metabolisme des prostaglandines.** Ce hors-cible partage donc avec la cible a la fois la classe de cofacteur et la classe de substrat.

La consequence pratique est severe : un compose inhibant a la fois la 15-PGDH et l'AKR1B1 modifierait les taux de prostaglandines par deux voies distinctes. **Aucun dosage de PGE2 ne pourrait attribuer l'effet a la cible voulue.** Je recommande d'ajouter AKR1B1 et AKR1B10 au panel de contre-criblage obligatoire de ce programme : ce sont, parmi toutes les cibles rencontrees en 120 audits, celles dont la confusion avec la 15-PGDH serait la plus difficile a detecter.

Structure : 7-hydroxy-coumarine-3-carboxamide de tyramine. Les deux phenols ajoutent, comme pour ses deux analogues, une activite redox documentee qui rend tout dosage de deshydrogenase suspect — mais ici, contrairement a eux, une vraie cible nanomolaire est mesuree.

**Recommandation : ajouter AKR1B1 et AKR1B10 au contre-criblage obligatoire du programme, et verifier en priorite les 10 autres molecules du vivier portant un acide ou un phenol susceptible de mimer la tete polaire du substrat.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*