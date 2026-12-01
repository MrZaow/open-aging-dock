# Audit IA — `I-BRD9` sur `HPGD (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_02159` · BroadHub `BROAD_02159`
- **Molecule** : `I-BRD9` · phase annoncee : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `WRUWGLUCNBMGPS-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-9.741 kcal/mol`** (`-10.395` / `-9.088`)
- Dispersion inter-conformations : `1.307 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.1935` · QED `0.4163`
- Contacts de poche : `15` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL3769507`** (sans nom enregistre, `max_phase = None`)
- `mechanism.json` : **aucun mecanisme declare** pour cette entree.

## 3. Bioactivites — 305 mesures, 18 cible(s) quantifiee(s) en nM

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Bromodomain-containing protein 9 | *Homo sapiens* | `Kd` | **`1.995 nM`** |
| G-401 | *Homo sapiens* | `IC50` | **`8 nM`** |
| Chromatin remodeling regulator CECR2 | *Homo sapiens* | `Kd` | `140 nM` |
| Bromodomain-containing protein 7 | *Homo sapiens* | `Kd` | `148 nM` |
| MV4-11 | *Homo sapiens* | `IC50` | `384.83 nM` |
| Kasumi 1 | *Homo sapiens* | `IC50` | `453.47 nM` |
| CREB-binding protein | *Homo sapiens* | `Kd` | `740 nM` |
| Histone acetyltransferase p300 | *Homo sapiens* | `Kd` | `770 nM` |
| BT-12 | *Homo sapiens* | `IC50` | `940 nM` |
| SU-DHL-6 | *Homo sapiens* | `IC50` | `1213.4 nM` |
| MOLM-13 | *Homo sapiens* | `IC50` | `1219 nM` |
| SU-DHL-2 | *Homo sapiens* | `IC50` | `1589.33 nM` |

> **2 cible(s) sous le seuil de `100 nM`** sur 18 quantifiees. La plus puissante : Bromodomain-containing protein 9 a **`1.995 nM`**.

## 4. Analyse

**Un inhibiteur de bromodomaine tres selectif — et un article unique suggere que sa cible regule l'enzyme de synthese de la PGE2, ce qui en ferait un confondant direct pour ce programme.**

Identite confirmee par InChIKey exact : `CHEMBL3769507` (entree sans nom enregistre ; 16 articles PubMed nomment `I-BRD9`). **305 mesures, 18 cibles quantifiees, 2 sous `100 nM`** : **bromodomaine BRD9, `Kd = 1.995 nM`**, et la lignee G-401 a `8 nM`. Les bromodomaines voisins sont a `140` et `148 nM` (CECR2, BRD7), soit une selectivite de `70` a `75` fois — c'est une sonde chimique bien construite.

**Le point qui touche directement ce programme.** Un article relie le BRD9 a la **PTGES**, c'est-a-dire a la prostaglandine E synthase microsomale — l'enzyme qui produit la PGE2 (PMID `42349121`, *Redirected T-cell cytotoxicity identifies BRD9-PTGES axis...*). **Si ce lien se confirme, un inhibiteur de BRD9 modifierait la production de PGE2 par voie transcriptionnelle — c'est-a-dire agirait sur la meme molecule que la cible du projet, par un autre bout de la chaine.** Un resultat positif serait inattribuable a l'inhibition de la 15-PGDH.

**Je pese ce point avec prudence : il repose sur un seul article.** Une requete PubMed croisant `BRD9` et `PTGES` ou `prostaglandine` rend **exactement une reference**. Ce n'est pas un fait etabli ; c'est une piste, et je la presente comme telle.

**Pourquoi `UNCERTAIN_NEEDS_DATA` et non un rejet.** Le compose n'a aucune toxicite documentee, aucun echec clinique, et un profil de selectivite exemplaire. **Rejeter une sonde chimique propre sur une hypothese tiree d'un seul article serait infonde.** Mais l'inhibition d'un lecteur de chromatine a `2 nM` a des consequences transcriptionnelles larges — le BRD9 est une sous-unite du complexe ncBAF de remodelage de la chromatine (90 articles) —, et **toute lecture omique sous ce compose serait difficile a interpreter**.

**Donnees necessaires.** (1) Mesure directe de l'inhibition de la 15-PGDH ; (2) dosage de la PGE2 et de l'expression de `PTGES` sous traitement, qui trancherait l'hypothese de l'axe BRD9-PTGES en une experience ; (3) transcriptome compare a un second inhibiteur de BRD9 de serie differente.

## Rappel de la premisse therapeutique

L'inhibition de la 15-PGDH vise a elever la PGE2 tissulaire pour relancer la regeneration (PMID `33303683` ; recepteur EP2 indispensable aux cellules souches musculaires, PMID `41803645`).

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id` ; les candidats BroadHub n'en ont pas, et sont donc **tous declares `0 mesure`**. Correctif : recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` **avec repli sur le premier bloc de la cle** si la stereochimie n'est pas appariee, lire les bioactivites avec `parent_molecule_chembl_id`, **et interroger aussi `mechanism.json`**, qui contient la pharmacologie declaree absente des tables d'activites. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Valeurs issues d'interrogations live de ChEMBL pendant cette session ; affirmations mecanistiques verifiees par comptage PubMed ; aucune valeur citee de memoire.*