# Audit IA — `GSK9027` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02051` · BroadHub `BROAD_02051`
- **Molecule** : `GSK9027` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `DXBJGDVBQPEMOB-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.134 kcal/mol`** (`-10.291` / `-9.978`)
- Dispersion inter-conformations : `0.313 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1698` · QED `0.2483`
- Contacts de poche : `11` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1086484`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 49 mesures, 4 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1086484`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| NON-PROTEIN TARGET | *?* | `IC50` | **`1.259 nM`** |
| Glucocorticoid receptor | *Homo sapiens* | `IC50` | **`10 nM`** |
| Androgen receptor | *Homo sapiens* | `IC50` | `10000 nM` |
| Progesterone receptor | *Homo sapiens* | `IC50` | `10000 nM` |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 4 quantifiees. La plus puissante : NON-PROTEIN TARGET a **`1.259 nM`**.

## 4. Analyse

**Un ligand du recepteur des glucocorticoides a `10 nM` propose comme candidat anti-inflammatoire : c'est le confondant parfait.**

Identite confirmee par InChIKey exact : `CHEMBL1086484` (entree sans nom enregistre). **49 mesures, 4 cibles quantifiees, 2 sous `100 nM`** : une cible `NON-PROTEIN TARGET` a `1.259 nM` et le **recepteur des glucocorticoides a `IC50 = 10 nM`**, avec une selectivite nette sur les autres recepteurs steroidiens (androgenes et progesterone a `10 000 nM`, soit un facteur `1 000`).

**L'identite est confirmee par la litterature primaire** : la seule publication qui nomme `GSK9027` est une etude de conception dirigee par la structure d'agonistes et d'antagonistes du recepteur des glucocorticoides a squelette 5-arylindazole (PMID `20469868`), et la seconde l'emploie dans un travail sur la perte de fonction glucocorticoide induite par les cytokines (PMID `25625944`).

**Pourquoi c'est disqualifiant, et pas seulement genant.**

**1. Le confondant est total.** La suppression de l'IL-1beta est *l'effet canonique* des glucocorticoides — 801 articles sur PubMed croisent `glucocorticoid` et `IL-1beta`. **Un candidat qui se lie au recepteur des glucocorticoides a `10 nM` fera chuter l'IL-1beta dans n'importe quel essai d'inflammasome, sans la moindre action sur NLRP3.** Ce n'est pas un risque de faux positif : c'est la garantie d'un faux positif. Et un criblage qui retient ce compose aura simplement redecouvert la corticotherapie.

**2. L'anti-efficacite est frontale.** Les glucocorticoides provoquent une **atrophie musculaire** (772 articles) — c'est la myopathie corticoide, l'un des effets indesirables les mieux etablis de la pharmacologie. **Dans un programme dont le critere d'efficacite est la fonction musculaire du sujet age, administrer un ligand du recepteur des glucocorticoides est exactement contre-productif.** S'y ajoutent, en exposition chronique, l'osteoporose, l'hyperglycemie, l'immunosuppression et l'amincissement cutane — soit la liste meme des manifestations que la medecine du vieillissement cherche a prevenir.

**Recommandation.** Ajouter le **recepteur des glucocorticoides** a une liste d'exclusion pour tout programme anti-inflammatoire : un candidat qui le touche ne peut pas etre evalue sur une lecture de cytokine.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*