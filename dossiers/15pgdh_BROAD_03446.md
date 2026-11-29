# Audit IA — `BROAD_03446` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_03446`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1nccc(-c2ccc3noc(-c4ccc(Cl)cc4)c3c2)n1`
- **Source** : BroadHub · windows-arm64 · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.866 kcal/mol`** (conformations : `-11.078` / `-10.654` kcal/mol)
- Dispersion inter-conformations : `0.424 kcal/mol`
- Nouveaute : Tanimoto max `0.1714` · QED `0.5985`
- Contacts de poche : `12` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A, THR247_A, TYR151_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.039 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `None` · max_phase `None`
- `MW = 322.76` · `AlogP = 4.19` · `QED = 0.60` · `PSA = 77.83` · `HBA/HBD = None/None` · `RotB = 2` · violations Ro5 : `None`

## 3. Bioactivites annotees — 33 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Serine/threonine-protein kinase pim-1 | Homo sapiens | `Ki` | **`91 nM`** |

> Hors-cible le plus puissant : **Serine/threonine-protein kinase pim-1 a `91 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `PIM-1-Inhibitor-2` : **1** publication(s) — PMID 38139172
  - PMID `38139172` (2023, *Int J Mol Sci*) — Epigenomic Profiling Advises Therapeutic Potential of Leukotriene Receptor Inhibitors for a Subset of Triple-Negative Breast Tumors.
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Identification : c'est un inhibiteur de kinase connu

Le candidat arrive sans fiche ChEMBL (identifiant interne `BroadHub`). Je l'ai identifie **par recherche de structure** sur l'API ChEMBL : correspondance a **`100%` de similarite** avec **`CHEMBL409038`**, dont le nom usuel est **`PIM-1-Inhibitor-2`**.

Activite annotee, verifiee cette session : **`Serine/threonine-protein kinase pim-1`, `Ki = 91 nM`** (Homo sapiens).

`91 nM` est sous le seuil de `100 nM` du projet. La regle `FAIL_KNOWN_OFFTARGET` s'applique : ce n'est pas un candidat neuf, c'est un **outil pharmacologique dont la cible declaree est une autre proteine**.

### 2. Pourquoi une inhibition de `PIM1` est disqualifiante ici

Les kinases `PIM` sont anti-apoptotiques et fortement exprimees dans la lignee hematopoietique. Leur inhibition chronique est associee a des cytopenies — c'est le profil de toxicite limitant connu de cette classe en oncologie, ou elle est acceptee parce que le benefice attendu est la survie.

Le projet vise une **administration chronique preventive chez des sujets ages en bonne sante relative**. Le rapport benefice/risque qui rend une inhibition de `PIM1` acceptable en oncologie est exactement inverse ici.

### 3. Ce cas confirme une hypothese que j'avais soulevee

En auditant `GSK2606414` au tour precedent, j'avais avance que le site de `15-PGDH`, qui loge un cofacteur nucleotidique (`NAD`), pourrait **enrichir mecaniquement le haut du classement en inhibiteurs de kinases competitifs de l'ATP** — qui sont justement optimises pour reconnaitre un site a adenine.

Ce candidat en est une deuxieme occurrence. La recherche de sous-structure RDKit faite ici confirme la presence du motif **2-aminopyrimidine**, qui est le groupe charniere canonique des inhibiteurs de kinases competitifs de l'ATP : il mime les liaisons hydrogene de l'adenine.

L'hypothese n'est pas demontree par deux cas, mais elle est maintenant assez etayee pour meriter une verification systematique : **compter les motifs charniere connus en fonction du rang dans le classement**. Si l'enrichissement existe, il signale que la fonction de score reconnait le site a nucleotide plutot que la poche d'inhibition, et le filtre correspondant est trivial a ajouter en amont.

### 4. Descripteurs et pose

`cLogP = 4.19`, `TPSA = 77.83 A2`, `MW = 322.8`. Pose : `-10.866 kcal/mol`, `12` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.039 A`.

A noter : les residus contactes — `GLN148_A, GLY184_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A, THR246_A, THR247_A, TYR151_A` — different de ceux du reste de la file. On y trouve `SER138_A`, `THR246_A`, `THR247_A` et `TYR151_A`, c'est-a-dire une sous-poche nettement plus polaire. C'est coherent avec un chassis concu pour une charniere de kinase, et c'est le point techniquement interessant de ce dossier : **la pose est credible, le probleme est l'identite de la molecule.**

### Mesure commune : le classement d'amarrage est anti-polaire

Avant d'entrer dans le cas particulier, une mesure faite sur **l'ensemble des 40 molecules de la file d'audit**, descripteurs RDKit calcules pendant cette session, correlation de Spearman entre la qualite d'amarrage (`-consensus_kcal`) et chaque descripteur :

| Variable | rho |
|---|---|
| Surface polaire topologique (`TPSA`) | **`-0.390`** |
| Nombre de contacts polaires dans la pose | **`-0.402`** |
| Lipophilie calculee (`cLogP`) | `+0.249` |
| Nombre total de contacts | `+0.060` |

Deux choses a en tirer, et elles comptent pour interpreter n'importe quel score de cette file :

1. **Le nombre de contacts n'explique rien** (`rho = +0.060`, soit zero). Le classement n'est donc pas porte par la complementarite de forme.
2. **La polarite est penalisee**, deux fois : par la surface polaire de la molecule (`-0.390`) et par le nombre de liaisons polaires effectivement formees dans la pose (`-0.402`). Plus une molecule fait de liaisons hydrogene dans le site, plus son score se degrade.

C'est la signature classique d'une fonction de score qui sous-estime le cout de desolvatation : enfouir une surface apolaire ne coute presque rien au score, enfouir un donneur de liaison hydrogene coute cher en realite et pas assez dans le calcul. `26/40` molecules de la file ont un `cLogP > 4`.

Consequence pratique : **le haut de ce classement selectionne de la graisse, pas de la reconnaissance moleculaire.** Et le candidat que j'ai juge le plus prometteur de toute la file au tour precedent, `AI_PERI_07` (`TPSA = 104.97`), n'arrive qu'en **15e position sur 40** — le classement travaille contre les molecules les plus plausibles.


### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Inhibiteur de `PIM1` identifie par structure a `100%` (`CHEMBL409038`), `Ki = 91 nM`, sous le seuil du projet. Profil de toxicite hematologique incompatible avec un usage chronique preventif. Deuxieme inhibiteur de kinase a charniere nucleotidique repere en haut de cette file.
---

*Note de methode : ce dossier distingue explicitement ce qui est mesure (valeurs ChEMBL/PubMed interrogees en direct, descripteurs RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*