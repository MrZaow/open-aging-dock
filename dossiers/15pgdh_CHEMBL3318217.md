# Audit IA — `CHEMBL3318217` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318217`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NCCc1ccccc1)c1cc2ccc(O)cc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.803 kcal/mol`** (conformations : `-9.89` / `-9.716` kcal/mol)
- Dispersion inter-conformations : `0.174 kcal/mol`
- Nouveaute : Tanimoto max `0.2206` · QED `0.7256`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, SER138_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 309.32` · `AlogP = 2.47` · `QED = 0.73` · `PSA = 79.54` · `HBA/HBD = 4/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 6 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318217` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Meme situation que son analogue `CHEMBL3318216` : six mesures, aucune en `nM`, toutes redox — et un signal de cytotoxicite conditionnelle que le filtre ignore.**

| Mesure | Valeur | Essai |
|---|---|---|
| Constante de vitesse `K` | `2.77 /nM/s` | Piegeage du radical ABTS+ |
| Activite | `3.6 uM/s` | Vitesse initiale, ABTS |
| Activite | `75.3 %` | Oxydation de l'ADN induite par OH, a 150 uM |
| `PC50` | `100 uM` | Activite **antiausteritaire**, PANC-1 en milieu carence |
| Activite | non renseignee | Cytotoxicite PANC-1, milieu riche |

**Alerte d'interference de dosage, et non de securite.** Les seules mesures enregistrees pour cette molecule sont des activites antioxydantes : piegeage du radical ABTS+ avec une constante de vitesse mesuree, protection contre l'oxydation de l'ADN induite par OH, protection contre la peroxydation induite par Cu2+/GSH. Aucune n'est un `IC50` en `nM`, donc le contre-criblage n'en voit aucune et conclut `propre`.

Or une molecule phenolique dont la propriete documentee est de reduire rapidement des radicaux est **redox-active par construction**. La 15-PGDH est une deshydrogenase dont le dosage standard suit l'apparition du NADH, par absorbance a 340 nm ou par fluorescence. Un compose redox-actif peut perturber cette lecture directement, sans jamais toucher a l'enzyme.

**Ce n'est donc pas un candidat a rejeter pour sa toxicite, c'est un candidat dont le resultat de dosage sera difficile a croire.** Il faudrait le tester avec un format orthogonal — detection du produit par spectrometrie de masse plutot que suivi du NADH — et verifier l'absence de dependance au temps de preincubation et a la concentration en agent reducteur.

**Le `PC50` merite une mention particuliere.** Il mesure la capacite a tuer des cellules pancreatiques PANC-1 **privees de nutriments** — un essai dit antiausteritaire, concu pour detecter les composes qui bloquent les voies de survie en carence. La valeur, `100 uM`, est faible. Mais le mecanisme vise par ce type d'essai, l'interference avec la reponse a la privation de nutriments, touche precisement les voies AMPK et autophagie qui sont centrales en biologie du vieillissement. Pour un programme de longevite, une activite de ce type, meme faible, meriterait d'etre caracterisee plutot qu'ignoree parce que l'unite est en `uM`.

Par rapport a `CHEMBL3318216`, cette molecule perd le phenol de la tyramine (phenethylamide simple) : sa constante de piegeage du radical chute d'un facteur **9** (`2.77` contre `25.66 /nM/s`), ce qui confirme que l'activite redox vient bien des phenols et non de la coumarine.

**Donnees requises : AKR1B1 et AKR1B10 (son analogue hydroxyle y est a `20` et `98 nM`), et un dosage 15-PGDH en format orthogonal.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*