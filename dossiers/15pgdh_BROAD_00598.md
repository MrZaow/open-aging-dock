# Audit IA — `BAY-8002` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00598` · BroadHub `BROAD_00598`
- **Molecule** : `BAY-8002` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `CLAUJSRBKSRTGQ-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.974 kcal/mol`** (`-9.297` / `-10.651`)
- Dispersion inter-conformations : `1.354 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1806` · QED `0.6523`
- Contacts de poche : `14` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL5303435`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 41 mesures, 2 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL5303435`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Monocarboxylate transporter 1 | *Homo sapiens* | `Ki` | **`5.02 nM`** |
| Monocarboxylate transporter 4 | *Homo sapiens* | `IC50` | `50000 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet** sur 2 quantifiees. La plus puissante : Monocarboxylate transporter 1 a **`5.02 nM`**.

## 4. Analyse

**Un inhibiteur du transporteur du lactate MCT1 a `Ki = 5.02 nM` — dans un programme dont le critere est la fonction musculaire.**

Identite confirmee par InChIKey exact : `CHEMBL5303435` (entree sans nom enregistre ; 6 articles PubMed nomment `BAY-8002`). **41 mesures, 2 cibles quantifiees, 1 sous `100 nM`** : **transporteur monocarboxylate 1 (MCT1), `Ki = 5.02 nM`**, avec une selectivite de pres de `10 000` fois sur le MCT4 (`50 000 nM`).

**Pourquoi cette cible, precisement, est incompatible avec ce programme.** Le MCT1 est le principal importateur de lactate des fibres musculaires oxydatives (1 306 articles croisent MCT1 ou transporteur monocarboxylate avec muscle ou lactate). C'est le pivot de la **navette du lactate** (459 articles), par laquelle le lactate produit par les fibres glycolytiques est consomme comme carburant par les fibres oxydatives et par le coeur. **Bloquer le MCT1 a `5 nM` desorganise le metabolisme energetique du muscle a l'effort** — soit exactement la fonction que le programme mesure comme critere d'efficacite.

**Un effet qui serait lu a l'envers.** Si ce candidat etait teste, une baisse de performance musculaire serait enregistree comme un echec d'efficacite de l'inhibition de la 15-PGDH, alors qu'elle traduirait un blocage du transport du lactate. Le resultat serait non seulement negatif, mais **trompeur sur la cible**.

**Securite.** Au-dela du muscle, le MCT1 assure l'export du lactate des erythrocytes et son import par les neurones et les oligodendrocytes ; son inhibition systemique a des consequences hematologiques et neurologiques attendues. Le `BAY-8002` a ete developpe comme agent antitumoral exploitant la dependance au lactate des tumeurs glycolytiques — une logique d'oncologie, inapplicable en prevention chronique.

**Une remarque methodologique.** Avec `5.02 nM` sur une seule cible et une selectivite de `10 000` fois, ce candidat presente **le meilleur profil de selectivite de tout le lot**. C'est le troisieme exemple, avec l'`AMG-517` et le `larotrectinib`, ou **la proprete du profil ne protege de rien** : le risque tient a l'identite de la cible, pas au nombre de hors-cibles.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*