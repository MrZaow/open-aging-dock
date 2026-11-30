# Audit IA — `CHEMBL100212` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL100212`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C1C[C@H](Cc2ccccc2)N1C(=O)NCCc1ccccc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.809 kcal/mol`** (conformations : `-10.195` / `-9.424` kcal/mol)
- Dispersion inter-conformations : `0.771 kcal/mol`
- Nouveaute : Tanimoto max `0.2154` · QED `0.8635`
- Contacts de poche : `16` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 308.38` · `AlogP = 2.78` · `QED = 0.86` · `PSA = 49.41` · `HBA/HBD = 2/1` · `RotB = 5` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Human rhinovirus A protease | Human rhinovirus sp. | `IC50` | **`24000 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Human rhinovirus A protease a `24000 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL100212` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Un beta-lactame — donc un agent d'acylation — et une incoherence d'annotation dans la seule mesure disponible.**

Deux entrees ChEMBL, dont une quantifiee : `IC50 = 24000 nM`. Micromolaire, donc `propre` pour le filtre.

**Je signale d'abord une incoherence que j'ai verifiee et que je ne peux pas resoudre.** Le champ `target_pref_name` de cette mesure vaut *Human rhinovirus A protease*, tandis que le descriptif d'essai du meme enregistrement indique *inhibitory activity against human cytomegalovirus (HCMV) protease*. **Les deux champs du meme enregistrement ne designent pas la meme enzyme** — ni le meme virus. Je n'ai pas de moyen de trancher depuis les donnees publiques. C'est une variete d'erreur distincte des angles morts d'unite que j'ai releves jusqu'ici : ici la donnee est lisible, mais elle est contradictoire. Un filtre automatique retiendrait silencieusement le champ structure et ignorerait le texte qui le contredit.

**La reserve de fond est structurale.** La molecule est une **azetidin-2-one** — un **beta-lactame**, comme les penicillines. Le cycle a quatre chainons est tendu, et son carbonyle est attaque par les nucleophiles : c'est le mecanisme par lequel les beta-lactames acylent de facon covalente la serine catalytique des transpeptidases bacteriennes, et par lequel les azetidinones monocycliques inhibent l'elastase et plusieurs proteases virales. **Cette molecule est donc un agent d'acylation latent**, et sa cible annotee — une protease — le confirme.

Trois consequences : la selectivite d'un agent acylant ne s'etablit pas par un panel d'affinites mais par profilage proteomique ; une `IC50` mesuree a un seul temps d'incubation sous-estime ou surestime arbitrairement un covalent ; et un dosage de la 15-PGDH pourrait rendre une inhibition apparente par acylation non specifique.

**C'est le quatrieme chimiotype covalent que je releve dans ce vivier**, apres les carbamates actives inhibiteurs de FAAH, l'ester sulfonique de N-hydroxyquinazolinedione (inactivateur d'elastase) et la cyclopropylamine (inactivateur des amine oxydases a FAD). **Aucun ne declenche d'alerte PAINS ni Brenk ; aucun n'est detectable par un seuil d'affinite.**

Descripteurs par ailleurs favorables : `cLogP = 2.78`, `QED = 0.864`, `MW = 308.4`, dispersion inter-conformations de `0.771 kcal/mol`.

**Donnees requises : stabilite du beta-lactame en tampon et en plasma, profilage ABPP des serine-hydrolases, et dosage 15-PGDH avec controle de dependance au temps de preincubation.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*