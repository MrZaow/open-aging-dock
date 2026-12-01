# Audit IA — `LY2109761` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02595` · BroadHub `BROAD_02595`
- **Molecule** : `LY2109761` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `IHLVSLOZUHKNMQ-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.341 kcal/mol`** (`-9.42` / `-9.263`)
- Dispersion inter-conformations : `0.157 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1771` · QED `0.4533`
- Contacts de poche : `13` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL260015`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 89 mesures, 7 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Unchecked | *?* | `Potency` | **`2.1 nM`** |
| TGF-beta receptor type-1 | *Homo sapiens* | `IC50` | **`3.7 nM`** |
| NON-PROTEIN TARGET | *?* | `IC50` | `180 nM` |
| TGF-beta receptor type-2 | *Homo sapiens* | `IC50` | `190 nM` |
| NIH3T3 | *Mus musculus* | `IC50` | `210 nM` |
| Mus musculus | *Mus musculus* | `EC50` | `236 nM` |
| Tyrosine-protein kinase Yes | *Homo sapiens* | `Potency` | `8665.8 nM` |

> **2 cible(s) sous le seuil de `100 nM`** sur 7 quantifiees. La plus puissante : Unchecked a **`2.1 nM`**.

## 4. Analyse

**Un inhibiteur double des recepteurs du TGF-beta : une classe que la toxicite cardiaque preclinique a durablement freinee.**

Identite confirmee par InChIKey exact : `CHEMBL260015` (entree sans nom enregistre). **89 mesures, 7 cibles quantifiees, 2 sous `100 nM`** : une cible `Unchecked` a `2.1 nM` en `Potency`, et le **recepteur du TGF-beta de type 1 (ALK5) a `IC50 = 3.7 nM`**, avec le **type 2 a `190 nM`** — c'est un inhibiteur double TbetaRI/TbetaRII.

**1. Le risque de classe.** Les inhibiteurs d'ALK5 ont produit en toxicologie reglementaire des **lesions valvulaires et aortiques** chez plusieurs especes, ce qui a impose des schemas d'administration intermittents et a freine la classe entiere (221 articles croisent recepteur du TGF-beta ou ALK5 avec toxicite ou atteinte cardiaque). **Une administration chronique preventive, chez des sujets ages, est incompatible avec un risque valvulaire de classe.** Je note que j'ai deja releve dans ce projet un candidat a `85 nM` sur le **5-HT2B**, le recepteur de la valvulopathie medicamenteuse : **c'est le second mecanisme valvulaire distinct que je rencontre dans ce vivier.**

**2. Le confondant est serieux, et dans les deux sens.** Le TGF-beta est le moteur de la **fibrose musculaire** et son inhibition ameliore la regeneration dans des modeles de lesion (185 articles croisent TGF-beta avec fibrose ou regeneration musculaire). **Un inhibiteur du TGF-beta ameliorerait donc probablement la fonction musculaire — par une voie qui n'a rien a voir avec l'inflammasome.** C'est un piege symetrique de celui du P2X7 : au lieu de fausser la lecture inflammatoire, il fausserait la lecture d'efficacite.

**3. L'immunite.** Le TGF-beta est un regulateur central de la tolerance immunitaire ; son blocage chronique favorise l'auto-immunite et leve une suppression tumorale physiologique.

**Verdict.** Rejet, sur le risque de classe valvulaire en premier lieu.

## Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se lit par la liberation d'IL-1beta, la formation de
*specks* ASC ou la mort pyroptotique. **Ces lectures s'effondrent des que la
cellule va mal ou des qu'une autre voie anti-inflammatoire est engagee** :
perte de viabilite (1 697 articles), atteinte mitochondriale, blocage de
l'amorcage NF-kB, perturbation de l'efflux potassique (198 articles).
**Un candidat cytotoxique, cytostatique, ou anti-inflammatoire par une autre
voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.** Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` (avec repli sur le premier bloc de la cle si la stereochimie n'est pas appariee), puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*