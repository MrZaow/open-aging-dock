# Audit IA — `CHEMBL112522` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL112522`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `c1ccc(Cc2ccc(OCCN3CCCCC3)cc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.418 kcal/mol`** (conformations : `-10.423` / `-10.413` kcal/mol)
- Dispersion inter-conformations : `0.010 kcal/mol`
- Nouveaute : Tanimoto max `0.3167` · QED `0.7938`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 295.43` · `AlogP = 4.14` · `QED = 0.79` · `PSA = 12.47` · `HBA/HBD = 2/0` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 2 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Leukotriene A-4 hydrolase | Homo sapiens | `IC50` | **`55 nM`** |
| Homo sapiens | Homo sapiens | `IC50` | **`170 nM`** |

> Hors-cible le plus puissant : **Leukotriene A-4 hydrolase a `55 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL112522` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le candidat le plus instructif des trois lots : son hors-cible est une enzyme de la meme voie metabolique que la cible.**

| Cible | Valeur |
|---|---|
| **Leucotriene A4 hydrolase** | `IC50 = 55 nM` |
| Production de LTB4, sang total humain | `IC50 = 170 nM` |

`55 nM` est sous le seuil de `100 nM` du projet, et la confirmation en sang total a `170 nM` etablit que l'inhibition est effective en milieu physiologique — ce qui est rare dans ce vivier.

**Pourquoi ce resultat compte au-dela du rejet.** La LTA4 hydrolase et la 15-PGDH sont deux enzymes de la cascade des eicosanoides : la premiere convertit le LTA4 en LTB4 pro-inflammatoire, la seconde degrade la PGE2. Toutes deux reconnaissent un lipide a 20 carbones dans un **tunnel hydrophobe allonge**. Qu'un amarrage sur la poche de la 15-PGDH selectionne un inhibiteur nanomolaire de la LTA4H n'est donc pas un hasard : **c'est la premiere indication, dans ce projet, que la poche modelisee se comporte bien comme un tunnel a lipide**, et non comme une cavite quelconque. C'est un resultat partiellement encourageant pour la validite du modele, et je le signale comme tel.

**Mais c'est aussi le pire confondant possible pour ce programme.** Un inhibiteur de LTA4H est anti-inflammatoire in vivo dans les modeles classiques (PMID `9617756`, *Eur J Pharmacol* 1998, SA6541 dans l'oedeme au carraghenane ; 79 resultats PubMed sur la requete LTA4 hydrolase x inhibiteur). Teste dans un modele de regeneration ou d'inflammation chronique, ce compose **donnerait un resultat positif, et ce resultat ne dirait rien de la 15-PGDH**. Un candidat qui marche pour la mauvaise raison coute plus cher a un programme qu'un candidat qui echoue.

Structure : 4-benzylphenol O-alkyle par une ethylpiperidine. `MW = 295.4`, `QED = 0.794`, `max_tanimoto = 0.3167` — le plus eleve du lot, donc le moins `nouveau` au sens du projet. Dispersion inter-conformations de `0.010 kcal/mol` : le score le plus reproductible de tout le lot.

**Recommandation concrete : si un seul compose de ces trois lots devait etre contre-crible sur la LTA4H avant tout essai in vivo, c'est celui-la — et il faudrait verifier que les autres benzylphenols du vivier ne partagent pas cette activite.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*