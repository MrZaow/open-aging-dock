# Audit IA — `CHEMBL30882` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL30882`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(CN1CCCCC1)Nc1c2c(nc3ccccc13)N(Cc1ccccc1)CC2`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.099 kcal/mol`** (conformations : `-9.163` / `-11.035` kcal/mol)
- Dispersion inter-conformations : `1.872 kcal/mol`
- Nouveaute : Tanimoto max `0.2329` · QED `0.6966`
- Contacts de poche : `13` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 400.53` · `AlogP = 4.22` · `QED = 0.70` · `PSA = 48.47` · `HBA/HBD = 4/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 7 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL30882` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Sept mesures, aucune en `nM`, et l'une d'elles decrit une inhibition de la glycoproteine P.**

| Mesure | Valeur | Essai |
|---|---|---|
| Rapport | **`18`** | Antagonisme de la **Pgp**, survie des cellules NCI/ADR |
| Rapport | `1.1` | Antagonisme de **MRP1**, cellules MCF-7/VP |
| Rapport | `16` | Rapport Pgp / MRP1 |
| Activite | `9` | Antagonisme, gamme large, Pgp |
| Toxicite | `0 %` | Cellules MCF-7 a 10 uM |
| Toxicite | `14 uM` | Toxicite chez la souris |

Toutes ces valeurs sont des rapports sans unite ou des pourcentages : le contre-criblage les ignore et conclut `propre`.

**Ce qu'elles disent pourtant.** C'est un inhibiteur selectif de la glycoproteine P — facteur 16 sur MRP1 — c'est-a-dire du transporteur d'efflux qui gouverne l'absorption intestinale, l'elimination biliaire et renale, et surtout la barriere hemato-encephalique, d'un tres grand nombre de medicaments. **Pour une population agee polymedicamentee, l'inhibition de la Pgp est l'un des mecanismes d'interaction medicamenteuse les plus consequents qui soient** : elle augmente l'exposition systemique et cerebrale de co-traitements comme la digoxine ou les anticoagulants oraux directs.

Le point notable est qu'il ne s'agit pas d'une liability sur la molecule elle-meme mais sur **tout ce que le patient prend par ailleurs** — une categorie de risque qu'un contre-criblage par affinite ne peut structurellement pas capturer.

**Verdict `UNCERTAIN` et non `REJECTED`, et je dis pourquoi.** Un rapport de survie cellulaire de `18` n'est pas une `IC50` : il ne permet pas de situer la puissance d'inhibition, donc pas de juger si l'effet survient a des concentrations atteignables. La donnee signale un risque, elle ne le quantifie pas. **Donnee requise : `IC50` d'inhibition de la Pgp en essai de transport (Caco-2 bidirectionnel ou calceine-AM), plus le classement BCS de la molecule.**

**Signal supplementaire sur le score.** Les deux conformations donnent `-9.163` et `-11.035 kcal/mol`, soit **`1.872 kcal/mol` d'ecart** — la deuxieme dispersion la plus forte que j'aie relevee dans ce vivier. Le consensus de `-10.099` est la moyenne de deux resultats incompatibles, et ne devrait pas etre lu comme une affinite estimee.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*