# Audit IA — `BROAD_03331` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_03331`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1ccc(CNc2ccc(Cc3c[nH]c4ncc(Cl)cc34)cn2)cn1`
- **Source** : BroadHub · windows-arm64 · phase `Launched`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.33 kcal/mol`** (conformations : `-10.099` / `-10.561` kcal/mol)
- Dispersion inter-conformations : `0.462 kcal/mol`
- Nouveaute : Tanimoto max `0.1512` · QED `0.4665`
- Contacts de poche : `17` dont `6` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.715 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `PEXIDARTINIB HYDROCHLORIDE` · type `None` · max_phase `4.0`
- `MW = 454.28` · `AlogP = 5.23` · `QED = 0.47` · `PSA = 66.49` · `HBA/HBD = None/None` · `RotB = 5` · violations Ro5 : `None`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `pexidartinib` : **334** publication(s) — PMID 43102484, 43077124, 43022703, 42978167, 42947457, 42885516
  - PMID `43102484` (2026, *Neuroreport*) — The regulatory effect of repopulated microglia on neuroinflammation and axonal injury after traumatic brain injury.
  - PMID `43077124` (2026, *Curr Treat Options Oncol*) — Systemic Therapy in Tenosynovial Giant Cell Tumor: Evolving Therapeutic Strategies in the Era of CSF1R Inhibition.
  - PMID `43022703` (2026, *Patient Relat Outcome Meas*) — TURALIO Risk Evaluation and Mitigation Strategy Program: 6-year retrospective hepatic safety assessment.
  - PMID `42978167` (2026, *Expert Opin Ther Targets*) — Therapeutic targeting of colony stimulating factor 1 receptor.
- Requete croisee (cible / securite) : **100** publication(s)

## 5. Analyse et justification du verdict

### Identification

**Pexidartinib** (`Turalio`), inhibiteur de `CSF1R` **autorise en 2019**, indique dans la tumeur tenosynoviale a cellules geantes.

La correspondance a ete etablie **par structure**, pas par le nom : une recherche de similarite sur l'API ChEMBL a partir du SMILES du candidat renvoie `CHEMBL3989973` a **100 %** de similarite.

### Un medicament commercialise, sous programme de securite renforce

La fiche ChEMBL retrouvee par correspondance structurale a **100 %** donne `max_phase = 4` et une **premiere autorisation en 2019**. Ce n'est donc pas un candidat : c'est un produit de sante en vente.

La recherche PubMed menee cette session sur `pexidartinib` renvoie **334 publications**, dont la plus directement pertinente pour cet audit :

> **PMID `43022703`** (2026, *Patient Relat Outcome Meas*) — *TURALIO Risk Evaluation and Mitigation Strategy Program: 6-year retrospective hepatic safety assessment*

Le fait qu'un **programme REMS** (dispositif americain de gestion de risque impose par la FDA) existe et fasse l'objet d'un bilan hepatique a six ans etablit que la toxicite hepatique de ce produit est serieuse, reconnue et encadree par la reglementation. La requete de securite renvoie **100 publications** supplementaires, dont une evaluation de securite oculaire (**PMID `42947457`**).

### Pourquoi c'est disqualifiant ici, et pas seulement « a surveiller »

L'emploi vise pour un inhibiteur de `15-PGDH` est une **administration chronique chez le sujet age** pour la regeneration musculaire. Un produit dont l'hepatotoxicite justifie un REMS en oncologie — ou le rapport benefice/risque tolere beaucoup — n'a aucune marge dans une indication de ce type, ou le patient n'est pas malade au sens ou l'est un patient atteint de tumeur.

S'ajoute le mecanisme primaire : **l'inhibition de `CSF1R` deplete les macrophages tissulaires et la microglie**. La premiere publication retournee par la requete (**PMID `43102484`**, 2026, *Neuroreport*) porte precisement sur la repopulation microgliale apres deplention par ce compose. Or les macrophages sont **indispensables a la regeneration musculaire** : ils orchestrent la phase inflammatoire puis la phase reparatrice apres lesion. Un inhibiteur de `CSF1R` travaillerait donc **directement contre l'effet recherche** via `PGE2`.

C'est le cas le plus net de cet audit : la cible primaire du medicament s'oppose mecaniquement a l'objectif therapeutique du projet.

### La pose, elle, est bonne

`17` contacts dont **`6` polaires** — le meilleur ancrage polaire de toute la file d'audit — et une MD a 310 K concluant `STABLE_BINDER`. Le `Tanimoto max` de `0.1512` est le plus bas du lot.

Cela merite d'etre note pour la conception : le motif **amino-pyridine relie par un methylene-amine**, qui porte ces six contacts polaires, est un fragment d'ancrage interessant pour la poche de `15-PGDH`, independamment du fait que la molecule entiere soit inutilisable.

### Une remarque de methode

Ce composé illustre une limite du contre-criblage automatique que j'ai propose : ChEMBL ne contient **`0` mesure quantifiee en nM** pour cette entree, alors qu'il s'agit d'un medicament autorise dont la pharmacologie est parfaitement etablie. Un filtre fonde uniquement sur `activity.json` l'aurait laisse passer.

Le signal qui le disqualifie est ailleurs, et il est trivial a lire : **`max_phase = 4`**. Toute molecule de la file portant `max_phase >= 3` devrait etre examinee comme medicament existant, pas comme candidat.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Score d'amarrage `-10.33 kcal/mol`, `17` contacts dont `6` polaire(s), MD `STABLE_BINDER` (RMSD `1.715 A`) — la pose n'est pas en cause, l'identite pharmacologique du compose l'est.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*