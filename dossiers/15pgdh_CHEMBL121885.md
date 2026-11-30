# Audit IA — `CHEMBL121885` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL121885`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc(Oc2ccc(-c3cc(C4CCNCC4)n[nH]3)cc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.907 kcal/mol`** (conformations : `-10.155` / `-9.659` kcal/mol)
- Dispersion inter-conformations : `0.496 kcal/mol`
- Nouveaute : Tanimoto max `0.2` · QED `0.752`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 319.41` · `AlogP = 4.34` · `QED = 0.75` · `PSA = 49.94` · `HBA/HBD = 3/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL121885` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Quatre mesures, toutes en `ug/mL`, toutes essentiellement negatives.**

| Organisme | MIC |
|---|---|
| *Staphylococcus aureus* FDA 209P | `64 ug/mL` |
| *Staphylococcus aureus* KMP9 (resistant) | `64 ug/mL` |
| *Escherichia coli* K 901 | `64 ug/mL` |
| *Escherichia coli* NIHJ JC-2 | `128 ug/mL` |

Le contre-criblage ne voit aucune de ces valeurs — l'unite est `ug/mL` — et conclut `propre`. **Ici le verdict est correct mais pour la mauvaise raison** : des MIC de `64-128 ug/mL` sont des resultats negatifs, la molecule n'a pas d'activite antibacterienne. C'est une information reelle, obtenue sur quatre souches, et le filtre la traite exactement comme s'il n'y avait rien.

**Le contraste avec `CHEMBL101765` de ce meme vivier est instructif** : cette derniere affiche des MIC de `1-4 ug/mL` sur cinq Gram-positives, signature d'un perturbateur de membrane, et le filtre la declare `propre` elle aussi. **Deux molecules aux resultats opposes recoivent le meme verdict, pour la meme raison : l'unite n'est pas lue.**

**Ce qui reste a caracteriser.** Aucune cible humaine n'a ete testee. La molecule est un **3-(piperidin-4-yl)pyrazole** portant un diphenyl ether : elle possede une **amine secondaire aliphatique libre**, donc protonee au pH physiologique, et deux aromatiques en position distale. C'est la topologie generique d'un ligand aminergique, et le vivier compte 50 molecules porteuses d'un tel fragment (27 %), dont celles que j'ai auditees sont actives de `0.36 nM` a `1100 nM` sur sigma, NR2B, l'AChE et les recepteurs dopaminergiques.

Le pyrazole NH apporte par ailleurs un donneur et un accepteur, ce qui est favorable : `QED = 0.752`, `cLogP = 4.34`, dispersion inter-conformations de `0.496 kcal/mol`.

**Donnees requises : panel aminergique de base (sigma-1, sigma-2, D2, 5-HT2A, hERG — l'amine basique et le cLogP eleve le justifient), et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*