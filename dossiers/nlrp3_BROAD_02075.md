# Audit IA — `GW-788388` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_02075` · BroadHub `BROAD_02075`
- **Molecule** : `GW-788388` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `SAGZIBJAQGBRQA-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.8 kcal/mol`** (`-9.78` / `-9.821`)
- Dispersion inter-conformations : `0.041 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2151` · QED `0.502`
- Contacts de poche : `13` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL202887`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 45 mesures, 5 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| TGF-beta receptor type-1 | *Homo sapiens* | `IC50` | **`18 nM`** |
| HepG2 | *Homo sapiens* | `IC50` | **`93 nM`** |
| Activin receptor type-1B | *Homo sapiens* | `IC50` | `1000 nM` |
| NON-PROTEIN TARGET | *?* | `Potency` | `2111.8 nM` |
| Mitogen-activated protein kinase 14 | *Homo sapiens* | `IC50` | `7280 nM` |

> **2 cible(s) sous le seuil de `100 nM`** sur 5 quantifiees. La plus puissante : TGF-beta receptor type-1 a **`18 nM`**.

## 4. Analyse

**Le second inhibiteur d'ALK5 de ce lot : deux candidats, meme cible, meme risque de classe.**

Identite confirmee par InChIKey exact : `CHEMBL202887` (entree sans nom enregistre). **45 mesures, 5 cibles quantifiees, 2 sous `100 nM`** : **recepteur du TGF-beta de type 1 (ALK5), `IC50 = 18 nM`**, et la lignee HepG2 a `93 nM`. La selectivite sur le recepteur de l'activine de type 1B est de `1 000 nM`, soit un facteur `55` — modeste pour deux kinases de la meme famille.

**Le meme raisonnement que pour le `LY2109761` s'applique integralement**, et je ne le repete pas : risque valvulaire de classe des inhibiteurs d'ALK5 (221 articles), faux positif d'efficacite musculaire par l'effet antifibrotique (185 articles), levee de la tolerance immunitaire.

**Ce que l'apparition de deux inhibiteurs d'ALK5 dans un meme lot signifie.** C'est la quatrieme fois dans ce projet qu'une cible apparait en plusieurs exemplaires parmi des candidats tous declares `0 mesure` : **cinq inhibiteurs de c-MET**, **quatre de VEGFR2**, **deux de p38** dans ce lot meme, et maintenant **deux d'ALK5**. **Ces repetitions ne sont pas des coincidences de tirage : elles mesurent la composition reelle de la chimiotheque BroadHub, qui est une bibliotheque de medicaments et de sondes antikinases.** Un criblage d'amarrage sur une poche a nucleotide y selectionne mecaniquement des inhibiteurs de kinases, et le contre-criblage, aveugle aux identifiants BroadHub, ne le voit jamais.

**La consequence pratique.** Tant que l'angle mort BroadHub n'est pas corrige, **le classement du projet mesure surtout la capacite d'un compose a se loger dans un site a nucleotide — et la chimiotheque est pleine de molecules optimisees pour cela.** Le correctif d'identification n'est donc pas un detail d'hygiene : il conditionne la validite du classement lui-meme.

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