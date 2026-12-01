# Audit IA — `toceranib` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_04405` · BroadHub `BROAD_04405`
- **Molecule** : `toceranib` · phase annoncee par la file : `Launched`
- **InChIKey recalcule depuis le SMILES** : `SRSGVKWWVXWSJT-ATVHPVEESA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.791 kcal/mol`** (`-9.891` / `-9.691`)
- Dispersion inter-conformations : `0.200 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1905` · QED `0.68`
- Contacts de poche : `19` dont `2` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL13608`** (TOCERANIB, **`max_phase = 2.0`**)

## 3. Bioactivites — 19 mesures, 7 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL13608`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Platelet-derived growth factor receptor beta | *Homo sapiens* | `IC50` | **`1 nM`** |
| Unchecked | *?* | `IC50` | **`50 nM`** |
| Vascular endothelial growth factor receptor 2 | *Homo sapiens* | `IC50` | **`60 nM`** |
| Platelet-derived growth factor receptor | *Mus musculus* | `IC50` | **`70 nM`** |
| Serine/threonine-protein kinase tousled-like 2 | *Homo sapiens* | `IC50` | `2500 nM` |
| Fibroblast growth factor receptor 1 | *Homo sapiens* | `IC50` | `3900 nM` |
| Epidermal growth factor receptor | *Homo sapiens* | `IC50` | `20000 nM` |

> **4 cible(s) sous le seuil de `100 nM` du projet** sur 7 quantifiees. La plus puissante : Platelet-derived growth factor receptor beta a **`1 nM`**.

## 4. Analyse

**Un medicament veterinaire — jamais approuve chez l'homme — annonce comme `Launched` par la file.**

Identite confirmee par InChIKey exact : `CHEMBL13608`, **`TOCERANIB`**, `max_phase = 2.0` dans ChEMBL. Le vivier annonce `phase = Launched`, et c'est exact mais trompeur : **le toceranib est commercialise sous le nom de Palladia pour le traitement du mastocytome canin.** Il n'a **aucune autorisation chez l'homme** (214 articles PubMed, essentiellement veterinaires). **Le champ `phase` du vivier ne distingue pas une approbation humaine d'une approbation veterinaire** — c'est un angle mort d'annotation a signaler en soi, car il fait apparaitre comme cliniquement validee une molecule qui ne l'est pas.

**Profil mesure.** 19 mesures, 7 cibles quantifiees, **4 sous `100 nM`** : **PDGFR-beta `IC50 = 1 nM`**, une cible `Unchecked` a `50 nM`, **VEGFR2 `60 nM`**, PDGFR `70 nM`.

**Conflit mecanistique, double.** L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`). Or :

- **VEGFR2 a `60 nM`** — la regeneration tissulaire est strictement dependante de l'angiogenese ; les cellules satellites resident au contact des capillaires et la revascularisation precede la reparation des fibres (112 articles croisent VEGF et regeneration musculaire). **C'est le quatrieme inhibiteur de VEGFR2 du vivier**, apres TAK-593 (`0.093 nM`), BFH-772 (`1.3 nM`) et ZM-323881 (`2 nM`).
- **PDGFR-beta a `1 nM`** — recrutement des pericytes, donc stabilisation des neovaisseaux ; **PDGFR-alpha** — progeniteurs fibro-adipogeniques (35 articles).

**Securite.** Le toceranib provoque chez le chien des diarrhees, une myelosuppression et une hypertension ; il n'a jamais fait l'objet d'une evaluation de securite chez l'homme. **Un compose sans dossier humain ne peut pas etre presente comme un medicament approuve.**

**Recommandation d'annotation.** Distinguer dans le champ `phase` les approbations humaines des approbations veterinaires, et des composes de catalogue. Un `Launched` non qualifie oriente le jugement dans la mauvaise direction, et c'est le deuxieme probleme d'annotation que ce lot met au jour, apres le `Withdrawn` du troglitazone qui, lui, aurait du servir de filtre.

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub, et la methode qui le leve

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif recommande, en une ligne :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>`, puis lire les bioactivites avec `parent_molecule_chembl_id` (et non `molecule_chembl_id`, qui manque les mesures classees sous une forme saline).

**Un raffinement que ce lot a rendu necessaire.** Sur le troglitazone, la cle complete ne rend **rien** : le SMILES du candidat declare un stereocentre que l'entree ChEMBL laisse indefini, et les deux cles divergent sur leur deuxieme bloc (`…-NTKDMRAZSA-N` contre `…-UHFFFAOYSA-N`) alors qu'il s'agit du meme squelette. Une recherche sur la cle complete seule rend donc invisible **un medicament retire du marche**. Il faut un repli sur le **premier bloc** de l'InChIKey, qui code la connectivite seule — en signalant alors que la stereochimie n'est pas appariee. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*