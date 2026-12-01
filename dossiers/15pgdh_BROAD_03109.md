# Audit IA — `NVP-ADW742` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_03109` · BroadHub `BROAD_03109`
- **Molecule** : `NVP-ADW742` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `LSFLAQVDISHMNB-AFARHQOCSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.959 kcal/mol`** (`-10.346` / `-9.572`)
- Dispersion inter-conformations : `0.774 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2195` · QED `0.4109`
- Contacts de poche : `15` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL399021`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 36 mesures, 3 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL399021`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Insulin-like growth factor 1 receptor | *Homo sapiens* | `IC50` | **`50 nM`** |
| Ebolavirus | *Ebolavirus* | `IC50` | `1000 nM` |
| Unchecked | *?* | `IC50` | `2800 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet** sur 3 quantifiees. La plus puissante : Insulin-like growth factor 1 receptor a **`50 nM`**.

## 4. Analyse

**Un inhibiteur du recepteur de l'IGF-1 a `50 nM` — et c'est le cas le plus ambigu de ce lot, parce que l'IGF-1 est a la fois un facteur de raccourcissement de la duree de vie et un facteur indispensable au muscle.**

Identite confirmee par InChIKey exact : `CHEMBL399021` (entree sans nom enregistre). **36 mesures, 3 cibles quantifiees, 1 sous `100 nM`** : **recepteur de l'IGF-1, `IC50 = 50 nM`**. 28 articles PubMed nomment ce compose. Le meme `BROAD_03109` figure **aussi dans la liste NLRP3** du vivier, ce qui en fait un candidat commun aux deux cibles.

**La tension, posee honnetement.** La reduction de la signalisation insuline / IGF-1 est l'une des interventions de longevite les mieux etablies — 1 643 articles croisent IGF-1 et longevite ou duree de vie. **On pourrait donc soutenir qu'inhiber l'IGF1R va dans le sens du programme.** Ce n'est pas mon avis, pour trois raisons.

**1. Le critere d'efficacite de ce programme est musculaire, et l'IGF-1 est le principal moteur anabolique du muscle** : 632 articles croisent IGF-1 et hypertrophie ou masse musculaire, 52 relient l'IGF1R aux cellules satellites et aux myoblastes. **Un inhibiteur de l'IGF1R a `50 nM` s'oppose directement a l'effet recherche par l'elevation de PGE2.** La restriction de la voie IGF-1 prolonge la duree de vie *en partie au prix* de la masse musculaire : ce n'est pas un compromis acceptable dans un programme dont la lecture est la fonction musculaire.

**2. Le benefice de longevite attribue a la voie IGF-1 concerne une reduction systemique, developpementale et de longue duree du signal** — pas un blocage pharmacologique aigu du recepteur chez un adulte age, dont les consequences (resistance a l'insuline, hyperglycemie) sont celles observees en oncologie avec les inhibiteurs de cette classe.

**3. Le confondant est insurmontable.** Si ce candidat montrait un benefice, on ne pourrait pas distinguer un effet 15-PGDH d'un effet IGF1R, puisque les deux voies convergent sur la meme lecture. **Un candidat qui touche la voie canonique de la longevite n'est pas evaluable dans un essai de longevite.**

**Verdict et reserve.** `REJECTED_CLINICAL_SAFETY`. Je signale toutefois que ce cas differe des autres : le rejet porte ici sur la **non-interpretabilite et l'anti-efficacite musculaire**, pas sur une toxicite. Si le projet se dotait un jour d'un verdict distinct pour « hors-cible confondant la lecture », ce candidat en releverait plutot. **Je recommande d'ajouter cette categorie** : elle a concerne, dans mes audits, au moins l'`AMG-837`, le `GSK9027`, le `YM-201636` et celui-ci.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*