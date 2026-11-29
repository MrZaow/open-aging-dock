# Audit IA — `CHEMBL3317532` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3317532`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1CC(c2noc3ccccc23)C(=O)N1c1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.355 kcal/mol`** (conformations : `-11.562` / `-11.149` kcal/mol)
- Dispersion inter-conformations : `0.413 kcal/mol`
- Nouveaute : Tanimoto max `0.2` · QED `0.6813`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `2.349 A` · interaction `-18.97 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 292.29` · `AlogP = 2.87` · `QED = 0.68` · `PSA = 63.41` · `HBA/HBD = 4/0` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 11 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3317532` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. C'est la molecule la mieux classee de toute la file

`-11.355 kcal/mol`, **premiere sur `40`**, avec `2.87` de `cLogP` — donc son score n'est pas un artefact de lipophilie. Sur le papier, c'est la meilleure tete de file disponible.

Le filtre hors-cible du projet la declare propre : sur les `11` lignes d'activite ChEMBL, **aucune n'est en `nM`**, donc aucune n'est comparable au seuil de `100 nM`.

### 2. Ce que contiennent reellement ces lignes

Toutes decrivent de la pharmacologie animale, en `mg/kg` et en pourcentages :

- **Activite anticonvulsivante**, souris albinos Swiss, electrochoc maximal (`MES`), voie i.p. : `MED50 = 30 mg/kg` a `0,5 h`, `100 mg/kg` a `4 h`.
- Activite anticonvulsivante, rat Wistar, `MES`, voie orale, a `30 mg/kg` : `25 %` de protection a `0,25 h`, montant a `50 %` entre `1` et `4 h`.
- Protection contre les convulsions au pentylenetetrazol : `MED50 = 300 mg/kg`.
- **Neurotoxicite mesuree au rotarod**, rat Wistar, voie i.p. : `MTD = 100 mg/kg` a `0,5 h`, `300 mg/kg` a `4 h`.

### 3. Lecture

Ce compose franchit la barriere hemato-encephalique, module l'excitabilite neuronale a `30 mg/kg` et produit une **atteinte motrice objectivable au rotarod des `100 mg/kg`**. L'ecart entre dose active et dose neurotoxique est d'un facteur `3.3`.

Deux precautions que je prends sur ce chiffre : les deux valeurs viennent **d'especes differentes** (souris pour l'activite, rat pour la neurotoxicite) et de voies partiellement differentes, donc ce n'est pas un index de protection formel au sens ou la litterature anticonvulsivante l'entend. Mais les deux doses tiennent dans moins d'un demi-log, ce qui suffit a conclure : **il n'y a pas de fenetre confortable entre effet central et toxicite motrice.**

Pour un programme `15-PGDH` qui vise la regeneration tissulaire peripherique, une molecule dont la pharmacologie documentee est centrale et dont la toxicite documentee est motrice est disqualifiee par construction : tout l'effet mesure est hors-cible, et il est neurologique.

### 4. L'alerte structurale va dans le meme sens

RDKit signale un **phthalimide** (catalogue Brenk). La structure reelle est un `N`-phenylsuccinimide portant un benzo[d]isoxazole en position 3 — le succinimide `N`-aryle est precisement le chassis des anticonvulsivants de la famille du phensuximide. La ressemblance reste toutefois modeste en chiffre : Tanimoto Morgan `0.333` contre le phensuximide, `0.347` contre la zonisamide, tous deux **sous** le seuil de `0.4`. **Je ne revendique donc aucune identite de serie : la conclusion repose sur les donnees in vivo mesurees, pas sur la ressemblance.**

### 5. Ce que ce cas apprend sur le pipeline

C'est la quatrieme demonstration, sur un candidat reel, qu'un filtre hors-cible exprime en `nM` est aveugle a toute une classe de donnees. Ici l'aveuglement porte sur **la molecule la mieux classee du lot** : si le classement etait suivi sans lecture des descriptions d'essai, c'est celle-ci qui partirait en synthese.

### 6. Descripteurs

`cLogP = 2.87`, `TPSA = 63.41 A2`, `MW = 292.3`, `2` liaisons rotatives, `QED = 0.6813`. Profil compact et tres penetrant — coherent avec l'activite centrale observee.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Anticonvulsivant actif a `30 mg/kg` avec neurotoxicite au rotarod des `100 mg/kg`. Aucune de ces donnees n'est en `nM`, donc le filtre du projet classe premiere de la file une molecule dont la seule pharmacologie documentee est centrale et dont la seule toxicite documentee est motrice.

---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*