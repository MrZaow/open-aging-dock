# Audit IA — `CW-008` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_01278` · BroadHub `BROAD_01278`
- **Molecule** : `CW-008` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `KCIMKTNQCUDTFI-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.76 kcal/mol`** (`-9.652` / `-9.868`)
- Dispersion inter-conformations : `0.216 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2043` · QED `0.4609`
- Contacts de poche : `11` dont `5` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL4303707`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 6 mesures, 0 cible(s) quantifiee(s) en nM

Aucune mesure quantifiee en `nM`.

## 4. Analyse

**Six mesures, aucune cible quantifiee, aucun mecanisme declare. Mais la litterature primaire identifie ce compose — et son activite se trouve etre exactement la voie qui relie les deux cibles du projet.**

Identite confirmee par InChIKey exact : `CHEMBL4303707` (entree sans nom ni phase). **6 mesures, aucune cible quantifiee en nM.** Pour le contre-criblage, meme entierement corrige, ce candidat est vide.

**Deux articles seulement le nomment sur PubMed**, et l'un d'eux porte un titre qui suffit a l'identifier : *An activator of the cAMP/PKA/CREB pathway promotes osteogenesis from human mesenchymal stem cells*. **Le `CW-008` est un activateur de la voie AMPc / PKA / CREB.**

**Pourquoi cela compte precisement ici.** La voie AMPc/PKA **reprime l'inflammasome NLRP3**. Un activateur direct de cette voie fera donc baisser l'IL-1beta dans tout essai d'inflammasome, **sans se lier a NLRP3** — et il le fera par le meme mecanisme que celui par lequel la PGE2, cible de l'autre volet du projet, agit sur NLRP3. **Ce candidat est la demonstration vivante que les deux cibles du projet ne sont pas independantes.**

**Pourquoi `UNCERTAIN_NEEDS_DATA`.** Aucune toxicite n'est documentee, aucune mesure d'affinite n'existe, et l'identification repose sur deux articles. **Rejeter sur deux titres serait disproportionne ; accepter sur un score d'amarrage le serait davantage.** Ce qu'il faut est une mesure : (1) un dosage d'AMPc intracellulaire sous traitement, qui confirmerait ou infirmerait l'identification en une experience ; (2) une mesure de liaison directe a NLRP3 ; (3) un essai d'inflammasome en presence d'un inhibiteur de PKA, qui separerait les deux hypotheses.

## Les deux cibles du projet sont sur le meme axe

Un point que ce lot rend inevitable. Le projet poursuit deux cibles qu'il traite
comme independantes : la **15-PGDH**, inhibee pour elever la PGE2, et **NLRP3**,
inhibe pour eteindre l'inflammation. **Elles sont reliees.** La PGE2 agit sur les
recepteurs EP2 et EP4, qui sont couples a Gs ; ils elevent l'AMPc ; l'AMPc active
la PKA ; **et la voie AMPc/PKA reprime l'inflammasome NLRP3** (145 articles
croisent PGE2 et NLRP3 ; 22 traitent specifiquement de l'inhibition de NLRP3 par
l'AMPc ou la PKA).

**Consequence pratique.** Un inhibiteur de 15-PGDH efficace fera *aussi* baisser
l'activation de NLRP3, par cet axe. Et reciproquement, un composé qui eleve
l'AMPc paraitra inhiber NLRP3 sans s'y lier. **Les deux volets du projet ne
peuvent donc pas servir de controle l'un a l'autre, et un candidat actif dans les
deux criblages n'est pas une confirmation — c'est un signal qu'il agit sur
l'axe commun.** Je recommande de l'ecrire explicitement dans la documentation du
projet, et de prevoir au moins un controle d'AMPc intracellulaire dans tout essai
NLRP3.

## Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. Finalite **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3

L'activation de NLRP3 se lit par l'IL-1beta, les *specks* ASC ou la pyroptose.
**Ces lectures s'effondrent des que la cellule va mal ou qu'une autre voie
anti-inflammatoire est engagee** (1 697 articles croisent NLRP3 et viabilite
cellulaire ; 198 l'efflux potassique). Un candidat cytotoxique, cytostatique ou
anti-inflammatoire par une autre voie est **non interpretable**.

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id` ; les candidats BroadHub n'en ont pas, et sont donc **tous declares `0 mesure`**. Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` **avec repli sur le premier bloc de la cle** si la stereochimie n'est pas appariee, lire les bioactivites avec `parent_molecule_chembl_id`, **et interroger aussi `mechanism.json`**, qui contient la pharmacologie declaree absente des tables d'activites. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*