# Audit IA — `BROAD_01735` sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`

- **Candidat** : `nlrp3_BROAD_01735`
- **Cible** : `nlrp3` (NACHT, LRR and PYD domains-containing protein 3 (NLRP3), ChEMBL `CHEMBL1741208`)
- **SMILES** : `Cc1cccc(-c2nc(CNc3ccccc3F)[nH]c2-c2ccc3ncnn3c2)n1`
- **Source** : BroadHub · phase `Phase 2`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.828 kcal/mol`** (conformations : `-9.834` / `-9.821` kcal/mol)
- Dispersion inter-conformations : `0.013 kcal/mol`
- Nouveaute : Tanimoto max `0.1923` · QED `0.4618`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, MET661_A, PHE410_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.547 A` · interaction `None kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `EW-7197` : **91** publication(s) — PMID 42782774, 42481476, 42359757, 42264120, 41898343, 41757675
  - PMID `42782774` (2026, *Cells*) — Targeting TGFBR1 with the Investigational Inhibitor TP-6379 Improves Hematopoiesis in Low-Risk MDS Ex Vivo.
  - PMID `42481476` (2026, *Nat Commun*) — Vactosertib plus pembrolizumab in patients with non-microsatellite instability-high metastatic colorectal or gastric cancer: a multicenter, phase Ib/IIa study.
  - PMID `42359757` (2026, *Radiol Oncol*) — Vactosertib enhances radiotherapy efficacy by modulating radiation-induced tumor microenvironment remodeling in breast cancer.
  - PMID `42264120` (2026, *Exp Cell Res*) — Vactosertib reverses ABCG2-mediated multidrug resistance through dual inhibition of drug efflux and transporter expression.
- Requete croisee (cible / securite) : **16** publication(s)

## 5. Analyse et justification du verdict

### 1. Identification : c'est le vactosertib, et l'identification a failli echouer

Ce candidat est le seul de la file dirige contre une autre cible que `15-PGDH` : il est amarre sur **`NACHT, LRR and PYD domains-containing protein 3 (NLRP3)`**, en phase declaree `Phase 2`.

Les metadonnees du projet le nomment `EW-7197`. J'ai voulu verifier cette identification plutot que m'y fier, et le resultat merite d'etre rapporte en detail.

- Recherche de similarite ChEMBL a `100 %` : **aucun resultat**.
- A `90 %` : **aucun resultat**.
- A `80 %` : deux resultats a `87,1 %`, dont **`CHEMBL3260567` — `VACTOSERTIB`, `max_phase = 2`**.

A ce stade, un filtre automatique aurait conclu « analogue a 87 %, pas d'identite ». J'ai donc compare les structures canoniques :

```
candidat : Cc1cccc(-c2nc(CNc3ccccc3F)[nH]c2-c2ccc3ncnn3c2)n1
ChEMBL   : Cc1cccc(-c2[nH]c(CNc3ccccc3F)nc2-c2ccc3ncnn3c2)n1
```

Les deux `SMILES` different par **la position du proton sur l'imidazole** — `c2nc(...)[nH]c2` contre `c2[nH]c(...)nc2`. C'est un tautomere.

Et la verification est sans appel : **les deux `InChIKey` sont identiques, `FJCDSQATIJKQKA-UHFFFAOYSA-N`.** Ce n'est pas un analogue a `87 %`. **C'est exactement la meme molecule.**

### 2. Le bug a signaler : l'identification par empreinte de Morgan est sensible au tautomere

C'est le resultat methodologique le plus net de cette vague, et il a deux consequences qui depassent ce candidat.

**Sur l'identification des hors-cibles.** Une recherche d'identite structurale fondee sur le Tanimoto d'empreintes ECFP peut chuter de `100 %` a `87 %` pour une simple difference d'ecriture du proton. Tout seuil place au-dessus de `87 %` manque alors le compose. Les heterocycles tautomeres — imidazoles, pyrazoles, triazoles, amides et lactames, hydroxypyridines — sont omnipresents dans les chimiotheques.

**Sur le filtre de nouveaute, et c'est plus grave.** Le score `max_tanimoto` compare chaque candidat aux actifs `15-PGDH` connus. Si un actif connu est depose dans un tautomere et le candidat ecrit dans l'autre, **leur similarite est sous-estimee et le candidat parait plus nouveau qu'il ne l'est.** Le filtre peut donc declarer « nouveau » un compose deja connu sur la cible meme.

La correction est simple et peu couteuse :

- pour l'**identite** : comparer les `InChIKey` — un seul appel RDKit, reponse binaire, insensible au tautomere ;
- pour la **similarite** : canonicaliser les tautomeres (`rdMolStandardize.TautomerEnumerator`) avant de calculer les empreintes.

Je signale, je ne corrige pas.

### 3. Sur le fond : un compose de phase 2, mais dont le mecanisme va dans le bon sens

Le `vactosertib` est un inhibiteur du recepteur de type 1 du `TGF-beta` (`ALK5`), developpe en oncologie. PubMed, interroge cette session : **91 publications**, dont plusieurs essais cliniques recents.

Il faut etre honnete sur un point qui distingue ce candidat des autres rejets de cette file : **son mecanisme n'est pas oppose a l'objectif du projet, il lui est plutot favorable.** La signalisation `TGF-beta`, dont la myostatine est un membre, **reprime** la croissance musculaire, et les inhibiteurs d'`ALK5` reduisent la fibrose musculaire. C'est l'inverse du `pexidartinib`, de l'`efatutazone`, de l'`EVP4593` ou de l'inhibiteur de `CDK2`, dont la pharmacologie annule l'effet recherche.

Le rejet repose donc sur d'autres motifs, qui restent suffisants :

- **Ce n'est pas une decouverte.** C'est un medicament en developpement clinique, avec un proprietaire, une propriete intellectuelle et un programme en cours. Il n'a pas sa place dans une file de candidats a evaluer.
- **La toxicite de classe est connue et serieuse.** Les inhibiteurs de la voie `TGF-beta` ont montre en toxicologie reglementaire des lesions valvulaires cardiaques et des anomalies aortiques, ce qui a impose des schemas d'administration intermittents en oncologie. *(Contexte de classe, bien etabli mais non mesure par moi sur ce compose precis.)* Un tel profil est incompatible avec une **administration chronique preventive chez des sujets ages en bonne sante relative**, ou le benefice attendu ne justifie pas un risque cardiovasculaire structurel.
- **`0` activite quantifiee dans ChEMBL** pour ce compose, malgre 91 publications. C'est le cinquieme cas de ce type dans cette file, apres le `pexidartinib`, l'`indoramine`, l'`URB597` et l'`EVP4593`. Le filtre par activites ne voit rien ; `max_phase` et le nombre de publications voient tout, pour un cout de requete nul.

### 4. Descripteurs et pose

`cLogP = 4.24`, `TPSA = 83.79 A2`, `MW = 399.4`, `QED = 0.4618`. Pose sur `NACHT, LRR and PYD domains-containing protein 3 (NLRP3)` : `-9.828 kcal/mol` (`-9.834` / `-9.821`), **ecart inter-conformations de `0.013 kcal/mol`** — le plus faible que j'aie observe, donc une pose remarquablement reproductible d'une conformation a l'autre — `13` contacts dont `2` polaires, dynamique `STABLE_BINDER` a `RMSD 1.547 A`.

La pose est de bonne qualite. Elle ne compense pas le fait que la molecule est un medicament en essai clinique.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Le candidat est le **vactosertib** (`CHEMBL3260567`, `max_phase = 2`), etabli ici par identite d'`InChIKey` apres qu'une recherche de similarite l'ait manquee a `100 %` et `90 %` pour une simple difference de tautomere. Compose en developpement clinique, avec une toxicite cardiovasculaire de classe incompatible avec un usage chronique preventif. Le bug d'identification par empreinte sensible au tautomere est signale, non corrige.
---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct, descripteurs et sous-structures RDKit calcules) de ce qui est infere. Les inferences sont signalees comme telles.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*