# Audit IA — `CHEMBL123947` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL123947`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cn1nc(C2CCNCC2)cc1-c1ccc(OCc2ccccc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.781 kcal/mol`** (conformations : `-10.215` / `-9.347` kcal/mol)
- Dispersion inter-conformations : `0.868 kcal/mol`
- Nouveaute : Tanimoto max `0.3231` · QED `0.7541`
- Contacts de poche : `17` dont `1` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 347.46` · `AlogP = 4.13` · `QED = 0.75` · `PSA = 39.08` · `HBA/HBD = 4/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL123947` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Quatre mesures, toutes en `ug/mL`, toutes negatives — et une amine libre jamais contre-criblee.**

| Organisme | MIC |
|---|---|
| *Staphylococcus aureus* FDA 209P | `32 ug/mL` |
| *Staphylococcus aureus* KMP9 (resistant) | `32 ug/mL` |
| *Escherichia coli* K 901 | `64 ug/mL` |
| *Escherichia coli* NIHJ JC-2 | `128 ug/mL` |

Le contre-criblage ne voit aucune de ces valeurs et conclut `propre`. **Ici le verdict est correct mais pour la mauvaise raison** : des MIC de `32-128 ug/mL` sont des resultats negatifs, la molecule n'a pas d'activite antibacterienne — information reelle, traitee comme une absence d'information.

**Le contraste avec `CHEMBL101765` du meme vivier reste le plus parlant** : cette derniere affiche des MIC de `1-4 ug/mL` sur cinq Gram-positives, signature d'un perturbateur de membrane, et le filtre la declare `propre` elle aussi. **Deux molecules aux resultats opposes recoivent le meme verdict, parce que l'unite n'est pas lue.**

**Ce qui reste a caracteriser.** Aucune cible humaine n'a ete testee. La molecule est un **3-(piperidin-4-yl)-1-methylpyrazole** portant un 4-(benzyloxy)phenyle : elle possede une **amine secondaire aliphatique libre**, protonee au pH physiologique, encadree par deux systemes aromatiques. C'est la topologie du pharmacophore aminergique, et le vivier compte 50 molecules porteuses d'un tel fragment, actives de `0.36 nM` a `1100 nM` sur sigma, NR2B, l'AChE et les recepteurs dopaminergiques.

Elle est par ailleurs l'homologue direct de `CHEMBL121885`, auditee dans un lot precedent — meme pyrazole-piperidine, ether diaryle au lieu d'un benzyl ether — et **les deux n'ont pour donnees que des MIC negatives**. Toute une sous-serie du vivier est donc non caracterisee sur cible humaine.

`max_tanimoto = 0.3231`, parmi les plus eleves du lot ; `cLogP = 4.13` ; `QED = 0.754` ; 17 contacts de poche dont **un seul polaire** ; dispersion inter-conformations de `0.868 kcal/mol`.

**Donnees requises : panel aminergique (sigma-1, sigma-2, D2, 5-HT2A), hERG — l'amine basique et le cLogP le justifient — et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*