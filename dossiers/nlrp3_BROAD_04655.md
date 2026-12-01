# Audit IA — `VU0364739` sur `NLRP3`

- **Candidat** : `nlrp3_BROAD_04655` · BroadHub `BROAD_04655`
- **Molecule** : `VU0364739` · phase annoncee par la file : `Preclinical`
- **InChIKey recalcule depuis le SMILES** : `MSTXJJGAXXJCBY-UHFFFAOYSA-N`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Amarrage (jeu publie du projet)

- Affinite consensus : **`-10.095 kcal/mol`** (`-10.064` / `-10.125`)
- Dispersion inter-conformations : `0.061 kcal/mol`
- Nouveaute annoncee : Tanimoto max `0.2143` · QED `0.6322`
- Contacts de poche : `16` dont `3` polaire(s)

## 2. Identite resolue (verifiee cette session)

- Methode : **InChIKey exact (recalcule depuis le SMILES)**
- Entree ChEMBL : **`CHEMBL1254577`** (sans nom enregistre, `max_phase = None`)

## 3. Bioactivites — 96 mesures, 9 cible(s) quantifiee(s) en nM

*(Requete `parent_molecule_chembl_id` sur `CHEMBL1254577`, effectuee pendant cette session.)*

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Phospholipase D2 | *Homo sapiens* | `IC50` | **`20 nM`** |
| Phospholipase D1 | *Homo sapiens* | `IC50` | `1500 nM` |
| Glucagon-like peptide 1 receptor | *Homo sapiens* | `Potency` | `7943.3 nM` |
| SARS-CoV-2 | *Severe acute respiratory syndrome coronavirus 2* | `IC50` | `11640 nM` |
| Alpha-synuclein | *Homo sapiens* | `Potency` | `14125.4 nM` |
| Isocitrate dehydrogenase [NADP] cytoplasmic | *Homo sapiens* | `Potency` | `14581 nM` |
| Unchecked | *?* | `Potency` | `20596.2 nM` |
| Tyrosyl-DNA phosphodiesterase 1 | *Homo sapiens* | `Potency` | `20596.2 nM` |
| Ataxin-2 | *Homo sapiens* | `Potency` | `31622.8 nM` |

> **1 cible(s) sous le seuil de `100 nM` du projet** sur 9 quantifiees. La plus puissante : Phospholipase D2 a **`20 nM`**.

## 4. Analyse

**Un inhibiteur allosterique selectif de la phospholipase D2 a `20 nM`. Le risque n'est pas la toxicite : c'est que la cible touchee controle le trafic membranaire dont depend l'activation de l'inflammasome.**

Identite confirmee par InChIKey exact : `CHEMBL1254577` (entree sans nom enregistre). **96 mesures, 9 cibles quantifiees, 1 sous `100 nM`** : **phospholipase D2, `IC50 = 20 nM`**, contre `1 500 nM` sur la phospholipase D1 — un facteur `75` de selectivite entre deux isoformes tres proches. L'identification est confirmee par la litterature primaire : l'unique article PubMed qui nomme `VU0364739` s'intitule *Development of a Selective, Allosteric PLD2 Inhibitor* (PMID `23762931`).

**Les sept autres cibles quantifiees sont du bruit de criblage haut debit** — recepteur du GLP-1 a `7.9 uM`, alpha-synucleine a `14 uM`, ataxine-2 a `32 uM` — et ne portent aucune information.

**Pourquoi `UNCERTAIN_NEEDS_DATA`.** Le profil ne revele **aucun risque de securite documente** : une cible sous le seuil, une selectivite d'isoforme nette, aucune toxicite d'organe connue, aucun echec clinique a citer. Un rejet pour securite ne serait pas soutenable sur ces donnees.

**Mais l'interpretation du resultat est menacee.** La phospholipase D produit l'acide phosphatidique, un lipide de signalisation qui gouverne la courbure membranaire, le trafic vesiculaire et l'autophagie (100 articles croisent phospholipase D avec autophagie ou trafic membranaire). **Or l'assemblage de l'inflammasome NLRP3 depend du trafic vesiculaire et de l'integrite des compartiments endolysosomaux.** Une inhibition de la PLD2 a `20 nM` peut donc moduler l'activation de NLRP3 **en amont et indirectement**, sans liaison a NLRP3. Je signale explicitement que **je n'ai trouve aucun article reliant directement PLD2 et inflammasome** — la requete rend zero resultat —, et je ne presente donc ce point que comme une hypothese mecanistique a tester, pas comme un fait etabli.

**Donnees qui trancheraient.** Une mesure de liaison directe a NLRP3 ; et un essai d'inflammasome compare a un second inhibiteur de PLD2 de serie chimique differente, pour separer l'effet de cible de l'effet de squelette.

## 5. Rappel de la premisse therapeutique

L'inhibition de NLRP3 vise a eteindre l'inflammation sterile chronique du vieillissement. La finalite est **preventive et chronique**, chez des sujets ages et globalement sains : le seuil de tolerance aux effets indesirables y est bien plus bas qu'en oncologie.

## Le confondant propre a NLRP3 : la lecture n'est pas specifique

L'activation de NLRP3 se mesure par la liberation d'IL-1beta, la formation de *specks* ASC ou la mort pyroptotique. **Ces trois lectures s'effondrent des que la cellule va mal, quelle qu'en soit la raison** : perte de viabilite (1 697 articles croisent NLRP3 et viabilite cellulaire), atteinte mitochondriale, blocage de l'amorcage NF-kB, ou perturbation de l'efflux potassique, qui est le signal d'activation lui-meme (198 articles). **Pour une cible dont la lecture est aussi facilement confondue, un candidat cytotoxique, cytostatique ou anti-inflammatoire par une autre voie n'est pas seulement risque : il est non interpretable.**

## L'angle mort BroadHub

Le contre-criblage interroge ChEMBL par `molecule_chembl_id`. Les candidats BroadHub n'en ont pas : leur identifiant `BROAD_xxxxx` n'existe pas dans ChEMBL, la requete rend vide, et le dossier conclut a l'absence de hors-cible. **Tous les candidats BroadHub sont declares `0 mesure`.**

**Correctif :** si `mol_id` ne commence pas par `CHEMBL`, recalculer l'InChIKey depuis le SMILES, interroger `molecule.json?molecule_structures__standard_inchi_key=<ik>` — avec un repli sur le **premier bloc** de la cle quand la stereochimie n'est pas appariee —, puis lire les bioactivites avec `parent_molecule_chembl_id`. Je signale, je ne corrige pas le code du projet.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs de bioactivite proviennent d'interrogations live de ChEMBL effectuees pendant cette session ; aucune n'est citee de memoire. Les affirmations mecanistiques ont ete verifiees par comptage PubMed avant redaction.*