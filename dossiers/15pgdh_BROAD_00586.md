# Audit IA — `BROAD_00586` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_00586`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1onc(-c2ccc(F)cc2)c1COc1ccc(C(=O)N2CCS(=O)(=O)CC2)cn1`
- **Source** : BroadHub · windows-arm64 · phase `Phase 2`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.03 kcal/mol`** (conformations : `-9.302` / `-10.759` kcal/mol)
- Dispersion inter-conformations : `1.457 kcal/mol`
- Nouveaute : Tanimoto max `0.2381` · QED `0.5948`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, ALA146_A, GLN147_A, GLN148_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.642 A` · interaction `None kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `BASMISANIL` · type `None` · max_phase `2.0`
- `MW = 445.47` · `AlogP = 2.63` · `QED = 0.59` · `PSA = 102.60` · `HBA/HBD = None/None` · `RotB = 5` · violations Ro5 : `None`

## 3. Bioactivites annotees — 49 mesures ChEMBL, 5 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Gamma-aminobutyric acid receptor subunit alpha-5 | Homo sapiens | `Ki` | **`4.4 nM`** |
| GABA-A receptor; alpha-5/beta-3/gamma-2 | Homo sapiens | `Ki` | **`4.4 nM`** |
| Gamma-aminobutyric acid receptor subunit alpha-3 | Homo sapiens | `Ki` | **`489 nM`** |
| Gamma-aminobutyric acid receptor subunit alpha-2 | Homo sapiens | `Ki` | **`502 nM`** |
| Gamma-aminobutyric acid receptor subunit alpha-1 | Homo sapiens | `Ki` | **`985 nM`** |

> Hors-cible le plus puissant : **Gamma-aminobutyric acid receptor subunit alpha-5 a `4.4 nM`** — sous le seuil de `100 nM` retenu par le projet.

## 4. Litterature PubMed (interrogee cette session)

- `basmisanil` : **19** publication(s) — PMID 43072485, 42939683, 41983730, 41648568, 39688538, 39240716
  - PMID `43072485` (2026, *Neurobiol Dis*) — Negative allosteric modulation of α5-GABA(A) receptors engages dynamic cortical glutamatergic and GABAergic mechanisms underlying adaptive behavior in mice.
  - PMID `42939683` (2026, *Biomolecules*) — Mechanism-Dependent Effects of the α5 GABA(A) Receptor Negative Allosteric Modulator Basmisanil on Spatial Memory.
  - PMID `41983730` (2026, *J Clin Psychiatry*) — A Phase 2b Multicenter Study to Evaluate Basmisanil as an Adjunctive Treatment in Patients With Cognitive Impairment Associated With Schizophrenia.
  - PMID `41648568` (2026, *bioRxiv*) — Negative allosteric modulation of α5-GABA(A) receptors engages dynamic cortical glutamatergic and GABAergic mechanisms underlying adaptive behavior in mice.
- Requete croisee (cible / securite) : **4** publication(s)

## 5. Analyse et justification du verdict

### Identification

**Basmisanil**, modulateur allosterique negatif selectif du recepteur `GABA-A alpha-5`, de phase 2.

La correspondance a ete etablie **par structure**, pas par le nom : une recherche de similarite sur l'API ChEMBL a partir du SMILES du candidat renvoie `CHEMBL3681419` a **100 %** de similarite.

### Une selectivite CNS nette, mesuree

L'entree ChEMBL (`BASMISANIL`, correspondance structurale **100 %**, `max_phase = 2`) porte **49 mesures**. Le profil est celui d'un compose soigneusement optimise pour le systeme nerveux central :

| Sous-unite GABA-A | Mesure | Valeur | Selectivite vs alpha-5 |
|---|---|---|---|
| **alpha-5** | `Ki` | **`4.4 nM`** | — |
| alpha-3 | `Ki` | `489 nM` | `111x` |
| alpha-2 | `Ki` | `502 nM` | `114x` |
| alpha-1 | `Ki` | `985 nM` | `224x` |

Une affinite de `4.4 nM` sur `alpha-5` avec un facteur de selectivite superieur a `100` sur les trois autres sous-unites : c'est le resultat d'un programme de chimie medicinale abouti, pas une activite accessoire.

### Pourquoi le rejet

Le recepteur `GABA-A alpha-5` est **concentre dans l'hippocampe** et implique dans la memoire et la cognition. Basmisanil a ete evalue cliniquement dans des troubles cognitifs — un modulateur negatif de ce recepteur est, par construction, un agent **psychoactif central**.

Pour une administration chronique chez le sujet age visant le muscle, cela pose trois problemes :

1. **Effets cognitifs attendus**, favorables ou defavorables, mais en tout cas presents et non souhaites dans cette indication ;
2. **Risque convulsivant propre a la classe** : la modulation negative de la transmission GABAergique abaisse le seuil epileptogene. Je signale ce point comme **inference de classe** fondee sur le mecanisme, et non comme mesure faite sur ce compose ;
3. **Confusion experimentale** : un compose central actif a `4.4 nM` rendrait ininterpretable toute mesure de force ou de performance chez l'animal, puisque la composante comportementale ne pourrait pas etre separee de l'effet musculaire.

### Element favorable a noter

Le profil physico-chimique est, lui, bon : `cLogP` de `2.63`, le plus bas des composes BroadHub de cette file, `MW 445.47`. Et l'ecart inter-conformations de `1.457 kcal/mol` (`-9.302` contre `-10.759`) est en revanche **le plus grand de toute la file** — la pose depend fortement de la structure retenue, ce qui aurait de toute facon justifie une validation dynamique avant toute conclusion.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Score d'amarrage `-10.03 kcal/mol`, `14` contacts dont `3` polaire(s), MD `STABLE_BINDER` (RMSD `1.642 A`) — la pose n'est pas en cause, l'identite pharmacologique du compose l'est.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*