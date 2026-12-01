# Audit IA — `AMG-517` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00318` · BroadHub `BROAD_00318`
- **Molecule** : `AMG-517` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `YUTIXVXZQIQWGY-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.805 kcal/mol`** (`-9.485` / `-10.126`)
- Dispersion inter-conformations : `0.641 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2048` · QED `0.4612`
- Contacts de poche : `14` dont `5` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL229430`** (AMG-517, `max_phase = 1.0`)

## 3. Bioactivites — 132 mesures, 2 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL229430`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Transient receptor potential cation channel subfamily V member 1 | *Rattus norvegicus* | `IC50` | **`0.5 nM`** |
| Transient receptor potential cation channel subfamily V member 1 | *Homo sapiens* | `IC50` | **`0.6 nM`** |

> **2 cible(s) sous le seuil de `100 nM` du projet** sur 2 quantifiees. La plus puissante : Transient receptor potential cation channel subfamily V member 1 a **`0.5 nM`**.

## 4. Analyse

**Un antagoniste de TRPV1 a `0.5 nM` dont l'essai de phase 1 a du etre interrompu pour hyperthermie.**

Identite confirmee par InChIKey exact : `CHEMBL229430`, **`AMG-517`**, `max_phase = 1.0`. **132 mesures, 2 cibles quantifiees, les 2 sous `100 nM`** : **canal TRPV1, `IC50 = 0.5` et `0.6 nM`**. Le profil est remarquablement selectif — et c'est precisement ce qui le disqualifie, car la cible elle-meme porte le risque.

**Un risque de classe etabli en clinique.** Les antagonistes de TRPV1 provoquent une **elevation de la temperature corporelle** : 307 articles sur PubMed croisent TRPV1 et hyperthermie ou temperature corporelle, et 38 portent specifiquement sur l'`AMG-517`, dont le developpement s'est arrete a ce stade. Le TRPV1 participe a la thermoregulation centrale ; son blocage leve un frein tonique sur la production de chaleur.

**Un second risque de classe, distinct.** Le blocage de TRPV1 **emousse la perception de la chaleur nocive** (121 articles), ce qui expose a des brulures accidentelles. **Chez des sujets ages, dont la thermoregulation est deja alteree et qui sont surexposes a l'hyperthermie comme a l'hypothermie, ce double effet est inacceptable en prevention chronique.**

**Ce que ce cas apprend au pipeline.** Ni l'hyperthermie ni la perte de sensibilite thermique ne sont lisibles dans un tableau d'affinites : ce sont des consequences *physiologiques* d'une inhibition par ailleurs propre. **Un contre-criblage qui compte les cibles sous `100 nM` donnerait ici le meilleur score possible — deux cibles, une seule proteine, aucune promiscuite — alors que le compose a echoue en phase 1.** La selectivite n'est pas la securite. Je recommande de maintenir une liste de cibles a risque physiologique connu (TRPV1, hERG, canaux cardiaques, recepteurs thermoregulateurs) dont l'inhibition disqualifie quelle que soit la proprete du profil.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*