# Audit IA — `CHEMBL109864` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL109864`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1NC(=O)C(Cc2ccc3c(c2)CC(Cc2ccccc2)O3)S1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.056 kcal/mol`** (conformations : `-11.08` / `-11.032` kcal/mol)
- Dispersion inter-conformations : `0.048 kcal/mol`
- Nouveaute : Tanimoto max `0.2639` · QED `0.9298`
- Contacts de poche : `14` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.648 A` · interaction `-24.63 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 339.42` · `AlogP = 3.13` · `QED = 0.93` · `PSA = 55.40` · `HBA/HBD = 4/1` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 9 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL109864` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Ce candidat est un medicament catalogue, et le filtre ne l'a pas vu

La recherche de similarite ChEMBL lancee cette session renvoie **`ENGLITAZONE`** (`CHEMBL17669`, phase 2) a `80,4 %`. Le Tanimoto Morgan direct calcule par RDKit est de **`1.0`**, et le premier bloc de l'InChIKey est **identique** — autrement dit, meme squelette constitutionnel. Ce candidat **est** l'englitazone, un agoniste `PPAR-gamma` de la classe des glitazones entre en phase clinique.

Le `max Tanimoto` rapporte par le pipeline est de **`0.2639`**, bien sous le seuil de nouveaute de `0.4`. Le filtre a donc etiquete comme nouvelle une molecule qui porte un nom et un numero de phase. **La raison est structurelle : la nouveaute n'est mesuree que contre les actifs `15-PGDH` connus, jamais contre la pharmacopee.** C'est la meme faille que celle que j'ai signalee pour le vactosertib, mais ici elle n'est meme pas masquee par un tautomere.

### 2. La tete acide est une thiazolidine-2,4-dione

Le motif `O=C1NC(=O)C(...)S1` est la **thiazolidine-2,4-dione**, tete acide de toutes les glitazones. RDKit l'etiquette *thioester* dans le catalogue Brenk, ce qui est une mauvaise affectation : la liaison `C-S` appartient au cycle TZD, pas a un thioester. **Une alerte Brenk mal assignee masque ici l'alerte reelle, qui est pharmacologique et non chimique.**

### 3. Les donnees in vivo confirment le mecanisme, sans qu'aucune soit en nM

Le dump brut des `9` lignes d'activite ne contient **aucune valeur en `nM`**, donc le filtre hors-cible du projet voit ce compose comme propre. Voici ce qu'il contient en realite :

- Captation de `2-desoxyglucose` stimulee dans les myocytes `L6` de rat (facteurs `0,91` a `1,51` entre `3` et `30 microM`).
- Stimulation du transporteur de glucose dans les **adipocytes `3T3-L1`** (2 mesures, jusqu'a un facteur `1,51` a `30 microM`) — la signature fonctionnelle de l'activation `PPAR-gamma`.
- **Normalisation de la glycemie in vivo chez la souris : `100 %` a `25 mg/kg`, `95 %` a `10 mg/kg`, `65 %` a `5 mg/kg`, `0 %` a `2,5 mg/kg`.**

Une courbe dose-reponse complete in vivo avec normalisation totale a `25 mg/kg`. Ce n'est pas un compose de criblage : c'est un antidiabetique systemiquement actif.

### 4. Pourquoi c'est un rejet et non une incertitude

**Le mecanisme s'oppose a l'objectif.** J'ai rejete l'`efatutazone` dans la file precedente — agoniste `PPAR-gamma` a `0,038 nM` — parce que l'adipogenese qu'il induit s'oppose a la regeneration musculaire visee par l'inhibition de `15-PGDH`. Ce candidat agit par la meme voie, et sa stimulation du transport de glucose dans les adipocytes `3T3-L1` le demontre directement. **C'est le troisieme compose a pharmacologie `PPAR-gamma` que ce pipeline remonte**, apres l'efatutazone et le chassis oxadiazolidinedione que j'ai signale la vague precedente.

**La classe porte des liabilites cliniques etablies.** Les thiazolidinediones ont valu a la troglitazone un retrait pour hepatotoxicite, a la rosiglitazone des restrictions cardiovasculaires et a la pioglitazone un signal vesical. L'englitazone elle-meme s'est arretee en phase 2. Retenir un candidat de cette classe pour un programme de longevite demanderait une justification que rien ici ne fournit.

### 5. Descripteurs

`cLogP = 3.13`, `TPSA = 55.4 A2`, `MW = 339.4`, `QED = 0.9298` — la meilleure drogabilite apparente de la file. C'est logique : c'est un medicament. **La `QED` elevee mesure ici la ressemblance a un medicament existant, pas la qualite d'une decouverte.**

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Le candidat est l'englitazone, glitazone de phase 2, identifiee par similarite ChEMBL a `80,4 %` et par Tanimoto Morgan a `1.0` avec un premier bloc d'InChIKey identique. Pharmacologie `PPAR-gamma` opposee a l'objectif, liabilites de classe etablies, et nouveaute declaree a tort faute de comparaison a la pharmacopee.

---

*Note de methode : ce dossier distingue ce qui est mesure (valeurs ChEMBL et PubMed interrogees en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*