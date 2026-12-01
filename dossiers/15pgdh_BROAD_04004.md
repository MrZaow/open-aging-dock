# Audit IA — `SGX523` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_04004` · BroadHub `BROAD_04004`
- **Molecule** : `SGX523` · phase annoncee par la file : `Phase 1`
- **InChIKey recalcule depuis le SMILES** : `BCZUAADEACICHN-UHFFFAOYSA-N`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.825 kcal/mol`** (`-9.597` / `-10.054`)
- Dispersion inter-conformations : `0.457 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1566` · QED `0.4924`
- Contacts de poche : `16` dont `1` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1236107`** (SGX-523, `max_phase = 1.0`)

## 3. Bioactivites — 801 mesures, 484 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1236107`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Hepatocyte growth factor receptor | *Homo sapiens* | `Kd` | **`0.19 nM`** |
| NON-PROTEIN TARGET | *?* | `Potency` | **`2.1 nM`** |
| Unchecked | *?* | `Potency` | **`4.2 nM`** |
| NCI-H1993 | *Homo sapiens* | `IC50` | **`25 nM`** |
| Ribosyldihydronicotinamide dehydrogenase [quinone] | *Homo sapiens* | `Kd` | `124 nM` |
| Dual specificity tyrosine-phosphorylation-regulated kinase 1A | *Homo sapiens* | `Kd` | `780 nM` |
| Dual specificity tyrosine-phosphorylation-regulated kinase 1B | *Homo sapiens* | `Kd` | `1800 nM` |
| Mitogen-activated protein kinase 10 | *Homo sapiens* | `Kd` | `1900 nM` |
| Phosphodiesterase 3 | *Homo sapiens* | `IC50` | `3000 nM` |
| Phosphatidylinositol 5-phosphate 4-kinase type-2 gamma | *Homo sapiens* | `Kd` | `3300 nM` |
| Tyrosine-protein kinase ABL1 | *Homo sapiens* | `Kd` | `3400 nM` |
| Mitogen-activated protein kinase 8 | *Homo sapiens* | `Kd` | `4200 nM` |

> **4 cible(s) sous le seuil de `100 nM` du projet** sur 484 quantifiees. La plus puissante : Hepatocyte growth factor receptor a **`0.19 nM`**.

## 4. Analyse

**Le cinquieme inhibiteur de c-MET du vivier — et son developpement clinique a ete arrete pour toxicite renale.**

Identite confirmee par InChIKey exact : `CHEMBL1236107`, **`SGX-523`**, `max_phase = 1.0`. **801 mesures, 484 cibles quantifiees, 4 sous `100 nM`** : **c-MET, recepteur du facteur de croissance hepatocytaire, `Kd = 0.19 nM`**, une cible `NON-PROTEIN TARGET` a `2.1 nM`, une cible `Unchecked` a `4.2 nM`, et la lignee MET-dependante NCI-H1993 a `25 nM`. Juste au-dessus du seuil, la **NQO2 (`Kd = 124 nM`)**.

**1. Conflit mecanistique.** Le c-MET est le recepteur de l'HGF, le signal qui sort les cellules satellites de quiescence — l'evenement initial de toute regeneration musculaire (112 articles). Bloquer le c-MET a `0.19 nM` empeche precisement l'etape que l'elevation de PGE2 cherche a declencher.

**2. Un echec clinique documente.** Le developpement du SGX-523 a ete interrompu en phase 1 pour une **toxicite renale** : son metabolite quinoleine-2-one, peu soluble, precipite dans les tubules renaux (20 articles PubMed portent sur ce compose). **C'est encore une toxicite de metabolite** — invisible pour un contre-criblage d'affinite, comme l'etait l'hepatotoxicite du troglitazone et comme l'etait la liberation d'ethinylestradiol par le quinestrol, tous deux releves dans le lot precedent. **Trois mecanismes de disqualification sur une vingtaine de candidats tiennent au metabolisme, pas a la liaison.**

**3. Le compte des anti-c-MET.** `SGX-523` est le **cinquieme** inhibiteur de c-MET que je releve dans ce projet, apres le **capmatinib** (`0.13 nM`, approuve), le **merestinib** (`1.9 nM`), `JNJ-38877605` (`0.95 nM`) et le **tivantinib**. **Les cinq etaient declares `0 mesure`.** Cinq inhibiteurs d'une meme cible, tous cliniques, tous invisibles : la chimiotheque BroadHub est une bibliotheque de medicaments et de sondes, et l'amarrage sur une poche a cofacteur y selectionne massivement des antikinases.

**Un detail qui prolonge un fil.** La `NQO2` touchee a `124 nM` est une **quinone reductase dependante du dinucleotide de nicotinamide riboside** — une enzyme a cofacteur de plus, dans la lignee des aldo-ceto-reductases a NADPH, des amine oxydases a FAD, de la NQO1 a `1 nM` du dicoumarol et de la DHODH du brequinar que j'ai relevees au fil de ces audits. **La 15-PGDH etant une deshydrogenase a NAD+ a repliement de Rossmann, cette convergence est structurelle, et elle devrait etre traitee comme un biais connu du criblage.**

## 5. Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683`, *Science* 2021 ; le recepteur EP2 du PGE2 est indispensable au maintien des cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*