# Audit IA — `CHEMBL3317530` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317530`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2noc3ccccc23)C(=O)N1c1ccc(Cl)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.537 kcal/mol`** (conformations : `-10.368` / `-10.705` kcal/mol)
- Dispersion inter-conformations : `0.337 kcal/mol`
- Nouveaute : Tanimoto max `0.2174` · QED `0.6758`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD301_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.427 A` · interaction `-24.85 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 326.74` · `AlogP = 3.53` · `QED = 0.68` · `PSA = 63.41` · `HBA/HBD = 4/0` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317530` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Deuxieme membre d'une serie anticonvulsivante deja presente dans cette file

Ce candidat et `CHEMBL3317532` sont le meme chassis — un **`N`-aryl-succinimide portant un benzo[d]isoxazole en position 3** — a un atome de chlore pres. Les deux sont dans la meme file.

| | Amarrage | `MED50` electrochoc, souris | Neurotoxicite rotarod, rat |
|---|---|---|---|
| `CHEMBL3317532` | `-11.355 kcal/mol` | `30 mg/kg` | `MTD 100 mg/kg` |
| `CHEMBL3317530` (ce candidat) | `-10.537 kcal/mol` | `300 mg/kg` | **`Not Determined`** |

### 2. Ce que montre la comparaison

Ce candidat est **`10` fois moins puissant** que son congenere comme anticonvulsivant, pour un score d'amarrage superieur de `0.818 kcal/mol` seulement. C'est une nouvelle illustration de ce que j'avais mesure sur la serie des naphtols : **le score ne discrimine pas a l'interieur d'une serie congenerique**, meme quand la pharmacologie varie d'un ordre de grandeur.

### 3. Pourquoi c'est un rejet, et sur quelle base exactement

Le compose est actif au niveau central : il protege contre l'electrochoc maximal et contre le pentylenetetrazol, donc il franchit la barriere hemato-encephalique et module l'excitabilite neuronale.

Sa propre neurotoxicite au rotarod est annotee **`Not Determined`** — non mesuree, ce qui n'est pas la meme chose qu'absente. Son congenere immediat, qui ne differe que par un chlore, la presente a `100 mg/kg`.

Je rejette donc sur la **pharmacologie centrale documentee** du compose lui-meme, et non sur une toxicite qu'il n'a pas. Pour un programme `15-PGDH` peripherique, toute l'activite mesuree de cette molecule est hors-cible et neurologique. La lecture de la serie renforce la conclusion sans la fonder.

### 4. Encore une fois, rien de cela n'est en `nM`

`6` lignes d'activite, **aucune en `nM`** : `mg/kg`, pourcentages, et deux `MTD` non determinees. Le filtre hors-cible du projet classe ce candidat « propre ».

### 5. Descripteurs

`cLogP = 3.53`, `TPSA = 63.41 A2`, `MW = 326.7`, `QED = 0.6758`, `max Tanimoto = 0.2174`. RDKit signale un `phthalimide` (Brenk) — en realite le succinimide `N`-aryle.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Anticonvulsivant actif par voie centrale a `300 mg/kg`, deuxieme membre dans cette meme file d'une serie dont le congenere presente une neurotoxicite au rotarod a `100 mg/kg`. Aucune de ses `6` mesures n'etant en `nM`, le contre-criblage le declare propre.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*