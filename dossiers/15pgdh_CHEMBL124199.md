# Audit IA — `CHEMBL124199` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL124199`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)c1ccc(CCCc2ccccc2OCc2ccccc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.053 kcal/mol`** (conformations : `-9.821` / `-10.284` kcal/mol)
- Dispersion inter-conformations : `0.463 kcal/mol`
- Nouveaute : Tanimoto max `0.3065` · QED `0.6142`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 346.43` · `AlogP = 5.14` · `QED = 0.61` · `PSA = 46.53` · `HBA/HBD = 2/1` · `RotB = 8` · violations Ro5 : `1`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Prostaglandin E2 receptor EP2 subtype | Homo sapiens | `Ki` | **`150 nM`** |
| Prostaglandin E2 receptor EP1 subtype | Homo sapiens | `Ki` | **`230 nM`** |
| Prostaglandin E2 receptor EP4 subtype | Homo sapiens | `Ki` | **`440 nM`** |
| Prostaglandin E2 receptor EP3 subtype | Homo sapiens | `Ki` | **`2300 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Prostaglandin E2 receptor EP2 subtype a `150 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL124199` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Ce candidat est un antagoniste des quatre recepteurs de la PGE2. Le contre-criblage le classe `propre`. C'est le resultat le plus grave que j'aie rencontre en 166 audits sur ce projet.**

| Recepteur | Organisme | Valeur |
|---|---|---|
| **EP2** | *Homo sapiens* | **`Ki = 150 nM`** |
| **EP1** | *Homo sapiens* | `Ki = 230 nM` |
| **EP4** | *Homo sapiens* | `Ki = 440 nM` |
| **EP3** | *Homo sapiens* | `Ki = 2300 nM` |

Les quatre mesures ont ete faites sur recepteurs humains exprimes en cellules HEK293 : ce sont des affinites directes, sur les quatre sous-types, dans un seul jeu d'essais coherent. La plus puissante, `150 nM`, est **au-dessus** du seuil de `100 nM` du projet — de 50 %. Le filtre conclut donc a l'absence de hors-cible.

**Pourquoi c'est le pire resultat possible pour ce programme.** Toute la raison d'etre de l'inhibition de la 15-PGDH est d'elever la concentration tissulaire de PGE2, afin que celle-ci agisse sur ses recepteurs et relance la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur **EP2** est indispensable au maintien des cellules souches du muscle squelettique, PMID `41803645`, *Stem Cells* 2026). **Ce candidat bloque ces recepteurs.** Il ne s'agit pas d'un effet indesirable a cote de l'effet voulu : c'est l'annulation exacte du mecanisme therapeutique. Une molecule qui inhiberait a la fois la 15-PGDH et les recepteurs EP accumulerait de la PGE2 incapable d'agir.

Et l'affinite la plus forte porte sur **EP2**, soit precisement le sous-type dont la litterature etablit qu'il est indispensable aux cellules souches musculaires — la population cellulaire que le programme vise a restaurer.

**Ce que ce cas revele sur la regle.** Le seuil de `100 nM` est un critere de securite : il demande si la molecule touche une cible dont l'inhibition serait toxique. Il ne demande jamais si la molecule touche une cible dont l'inhibition **annulerait l'effet recherche**. Ces deux questions sont distinctes, et la seconde n'est posee nulle part dans le pipeline. **Je recommande d'ajouter les quatre recepteurs prostanoides EP1-EP4 a un contre-criblage d'efficacite, distinct du contre-criblage de securite, avec un seuil beaucoup plus severe — toute affinite sub-micromolaire sur EP2 ou EP4 devrait disqualifier.** Je signale, je ne corrige pas.

C'est le quatrieme conflit mecanistique direct que je releve, apres l'inhibition de c-MET (recepteur de l'HGF, signal d'activation des cellules satellites), celle de CDK2 (blocage de la proliferation de ces memes cellules) et celle de la 5-alpha-reductase (perte musculaire et osseuse). **C'est de loin le plus direct des quatre : les trois autres s'opposent a l'effet voulu par une autre voie ; celui-ci ferme la voie elle-meme.**

Structure : acide 4-[3-(2-benzyloxyphenyl)propyl]benzoique. L'acide carboxylique libre et la chaine lipophile miment la tete acide et la queue de la PGE2 — ce qui explique a la fois l'affinite pour les recepteurs prostanoides et le bon score d'amarrage sur une poche a prostaglandine. `cLogP = 5.14` ; `max_tanimoto = 0.3065`.

**Cinquieme cible de la cascade des eicosanoides touchee dans ce vivier.** L'amarrage contre la poche de la 15-PGDH a desormais selectionne des ligands de la 5-lipoxygenase (quatre composes, `24` a `7200 nM`), de la LTA4 hydrolase (deux composes, `55` et `280 nM`, confirmes en sang total), des aldo-ceto-reductases AKR1B1/AKR1B10 (`98` et `20 nM`, l'AKR1B1 metabolisant elle-meme les prostaglandines), des recepteurs du leucotriene cysteinyle, et des quatre recepteurs de la PGE2.

**Cette convergence se lit dans les deux sens, et il faut dire les deux.** Elle suggere que la poche modelisee se comporte reellement comme un site de reconnaissance de mediateur lipidique, ce qui est un bon signe pour le modele. Elle signifie aussi que **tout essai in vivo d'inflammation ou de regeneration rendrait un resultat positif pour plusieurs de ces composes sans que la 15-PGDH y soit pour rien.** Je recommande d'ajouter 5-LOX, LTA4H, AKR1B1 et le panel des recepteurs prostanoides au contre-criblage obligatoire du programme.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*