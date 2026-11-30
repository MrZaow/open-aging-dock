# Audit IA — `CHEMBL19325` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL19325`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1c[n+](CC(N)=O)ccc1/C=C/c1cccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.841 kcal/mol`** (conformations : `-10.278` / `-9.405` kcal/mol)
- Dispersion inter-conformations : `0.873 kcal/mol`
- Nouveaute : Tanimoto max `0.1757` · QED `0.7397`
- Contacts de poche : `12` dont `1` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 430.29` · `AlogP = 3.09` · `QED = 0.74` · `PSA = 46.97` · `HBA/HBD = 1/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL19325` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Un cation quaternaire permanent : il ne peut pas atteindre une enzyme cytosolique, et c'est un analogue structural du MPP+.**

Aucune mesure dans ChEMBL, y compris apres interrogation par `parent_molecule_chembl_id` — j'ai verifie les deux requetes. Le dossier est donc vide, et le contre-criblage conclut a l'absence de donnee.

**Mais la structure suffit a trancher, et pour deux raisons independantes.**

**1. La molecule porte une charge positive permanente.** C'est un **sel de pyridinium** quaternaire (`[n+]`), N-alkyle par un acetamide. Un ammonium quaternaire aromatique est ionise a tout pH physiologique : il ne traverse pas les membranes par diffusion passive. **Or la 15-PGDH est une enzyme cytosolique.** Le candidat ne peut donc pas atteindre sa cible, quelle que soit son affinite calculee. `MW = 430.3` compte d'ailleurs le contre-ion.

Je signale ce point comme une lacune du pipeline distincte de toutes les precedentes : **aucun filtre de permeabilite n'est applique avant l'amarrage.** Un cation permanent, un acide fort ou une molecule de masse trop elevee peuvent obtenir un excellent score sur une poche a laquelle ils n'auront jamais acces. Le correctif est un filtre de charge formelle au pH 7.4, applique avant le calcul — il ne coute rien et il est en amont de tout.

**2. C'est un analogue du MPP+.** Le squelette est un **4-styryl-pyridinium N-alkyle**, c'est-a-dire un pyridinium porteur d'un substituant aryle conjugue en position 4. Le MPP+ — 1-methyl-4-phenylpyridinium — est le metabolite toxique du MPTP, poison du complexe I mitochondrial concentre dans les neurones dopaminergiques par le transporteur de la dopamine (PMID `11837540`). **Cette molecule est deja sous la forme pyridinium : elle n'a pas besoin d'etre bioactivee.**

Ce constat prend un relief particulier dans ce vivier, qui contient par ailleurs **11 tetrahydropyridines de type MPTP** — les precurseurs — et **8 coumarines inhibitrices nanomolaires de la MAO-B**, l'enzyme qui realise la conversion. La chimiotheque criblee contient donc les trois elements du systeme : les protoxines, l'enzyme activatrice et, ici, le produit toxique lui-meme.

Les cations lipophiles delocalises de ce type s'accumulent par ailleurs dans la matrice mitochondriale sous l'effet du potentiel de membrane — c'est le principe des sondes de type TPP+ — ce qui concentre la molecule precisement la ou le complexe I se trouve.

**Je rejette sur une base structurale, en l'absence totale de mesure, et je le dis explicitement : aucun essai ne montre que cette molecule est toxique. Mais un cation permanent qui ne peut pas atteindre une cible cytosolique n'a aucune chance de fonctionner, et le squelette qu'il porte est l'un des rares dont la neurotoxicite soit etablie au point de servir a fabriquer un modele animal de maladie de Parkinson.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*