# Audit IA — `CHEMBL124589` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL124589`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Nc1cc(Cl)nc(NCc2ccc3ccccc3c2)n1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.867 kcal/mol`** (conformations : `-10.099` / `-9.634` kcal/mol)
- Dispersion inter-conformations : `0.465 kcal/mol`
- Nouveaute : Tanimoto max `0.1765` · QED `0.7229`
- Contacts de poche : `15` dont `2` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 284.75` · `AlogP = 3.48` · `QED = 0.72` · `PSA = 63.83` · `HBA/HBD = 4/2` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL124589` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Deux mesures, toutes deux negatives, et un chassis d'antifolate que personne n'a verifie.**

| Mesure | Valeur | Essai |
|---|---|---|
| Inhibition | `9 %` | Transcriptase inverse du VIH-1 (sauvage) |
| Inhibition | `17 %` | Transcriptase inverse du VIH-1 (mutant) |

Les deux sont des pourcentages, donc invisibles pour le filtre, et les deux sont negatives : la molecule n'inhibe pas la transcriptase inverse. **Information reelle, traitee comme une absence d'information.**

**Ce que la structure impose de verifier.** C'est une **2,4-diaminopyrimidine chloree** N-substituee par un naphtylmethyle — c'est-a-dire le pharmacophore des **antifolates** : pyrimethamine, trimethoprime, et plus largement les inhibiteurs de la dihydrofolate reductase. La 2,4-diaminopyrimidine mime le cycle pteridine du folate et se lie au site du substrat de la DHFR.

**La DHFR n'a pas ete testee.** C'est la lacune centrale de ce dossier, et elle compte doublement ici : la DHFR est une **oxydoreductase a NADPH**, donc elle appartient a la famille d'enzymes vers laquelle j'ai constate que ce criblage converge — aldo-ceto-reductases (`20` et `98 nM`), amine oxydases a FAD (huit coumarines entre `0.9` et `9.8 nM`), DHODH, LDHA, ACMSD. **La 15-PGDH etant elle-meme une deshydrogenase a NAD+ a repliement de Rossmann, un mime de dinucleotide a toutes les raisons structurales de toucher les deux.**

Une inhibition de la DHFR humaine serait par ailleurs une toxicite serieuse en administration chronique : myelosuppression, toxicite digestive.

Descripteurs plutot favorables : `cLogP = 3.48`, `MW = 284.8`, `QED = 0.723`, **2 contacts polaires sur 15**, aucune alerte PAINS. La diaminopyrimidine apporte quatre donneurs/accepteurs, ce qui est une chimie de reconnaissance plausible pour une poche a cofacteur.

**Donnees requises, par ordre de priorite : DHFR humaine et bacterienne, thymidylate synthase, puis dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*