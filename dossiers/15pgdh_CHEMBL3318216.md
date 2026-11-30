# Audit IA — `CHEMBL3318216` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL3318216`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(NCCc1ccc(O)cc1)c1cc2ccccc2oc1=O`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.081 kcal/mol`** (conformations : `-10.367` / `-9.795` kcal/mol)
- Dispersion inter-conformations : `0.572 kcal/mol`
- Nouveaute : Tanimoto max `0.1867` · QED `0.7256`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 309.32` · `AlogP = 2.47` · `QED = 0.73` · `PSA = 79.54` · `HBA/HBD = 4/2` · `RotB = 4` · violations Ro5 : `0`

## 3. Bioactivites annotees — 5 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL3318216` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le filtre conclut `propre` : la molecule a 5 mesures, aucune en `nM`, et toutes decrivent une activite redox.**

Releve des cinq entrees ChEMBL, cette session :

| Mesure | Valeur | Essai |
|---|---|---|
| Constante de vitesse `K` | `25.66 /nM/s` | Piegeage du radical ABTS+ |
| Activite | `33.3 uM/s` | Vitesse initiale, ABTS |
| Activite | `76.4 %` | Oxydation de l'ADN induite par OH, a 150 uM |
| Temps | `0.0213 h` | Duree de protection, peroxydation Cu2+/GSH |
| Inhibition | non renseignee | Protection Cu2+/GSH |

**Alerte d'interference de dosage, et non de securite.** Les seules mesures enregistrees pour cette molecule sont des activites antioxydantes : piegeage du radical ABTS+ avec une constante de vitesse mesuree, protection contre l'oxydation de l'ADN induite par OH, protection contre la peroxydation induite par Cu2+/GSH. Aucune n'est un `IC50` en `nM`, donc le contre-criblage n'en voit aucune et conclut `propre`.

Or une molecule phenolique dont la propriete documentee est de reduire rapidement des radicaux est **redox-active par construction**. La 15-PGDH est une deshydrogenase dont le dosage standard suit l'apparition du NADH, par absorbance a 340 nm ou par fluorescence. Un compose redox-actif peut perturber cette lecture directement, sans jamais toucher a l'enzyme.

**Ce n'est donc pas un candidat a rejeter pour sa toxicite, c'est un candidat dont le resultat de dosage sera difficile a croire.** Il faudrait le tester avec un format orthogonal — detection du produit par spectrometrie de masse plutot que suivi du NADH — et verifier l'absence de dependance au temps de preincubation et a la concentration en agent reducteur.

Structure : coumarine-3-carboxamide portant une tyramine (4-hydroxyphenethylamine). C'est un hybride coumarine-phenol concu pour l'activite antioxydante — la pharmacologie observee est donc la pharmacologie voulue par ses auteurs, pas un artefact.

**Sa sous-serie, en revanche, porte une vraie cible.** Les trois coumarine-3-carboxamides du vivier sont `CHEMBL3318216` (celle-ci), `CHEMBL3318217` et `CHEMBL3318218`. Cette derniere, qui ne differe de celle-ci que par un hydroxyle supplementaire sur la coumarine, inhibe l'**aldo-ceto-reductase AKR1B10 a `20 nM` et l'AKR1B1 a `98 nM`**. Il est donc vraisemblable que celle-ci soit egalement active sur les AKR, simplement non testee. Je le pose comme une inference, pas comme un fait.

**Donnees requises : AKR1B1 et AKR1B10, puis un dosage 15-PGDH en format orthogonal (detection du produit, pas suivi du NADH).**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*