# Audit IA — `CHEMBL109415` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL109415`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C[C@@]12CCCCC1=CC(=O)C(C(=O)Nc1ccccc1)C2`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.697 kcal/mol`** (conformations : `-10.788` / `-10.605` kcal/mol)
- Dispersion inter-conformations : `0.183 kcal/mol`
- Nouveaute : Tanimoto max `0.1757` · QED `0.8408`
- Contacts de poche : `14` dont `3` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `0.842 A` · interaction `-31.02 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 283.37` · `AlogP = 3.72` · `QED = 0.84` · `PSA = 46.17` · `HBA/HBD = 2/1` · `RotB = 2` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL109415` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. L'unique ligne d'activite est un resultat negatif

Le dump brut ne contient qu'une entree, et elle n'a pas de valeur : essai *The compound was tested for inhibition of HIV-1 replication in SW480 cells using HIV tat assay; Not active at 100 mM*. Autrement dit **inactif**, sur une cible sans rapport avec le projet. Le filtre hors-cible conclut « propre » ; c'est exact mais vide de sens, puisqu'il n'y a rien a filtrer.

`0` publication PubMed.

### 2. La structure, elle, porte deux alertes reelles

RDKit confirme sur cette molecule :

- un **1,3-dicarbonyle enolisable** (`1` occurrence) : un carbone porteur d'hydrogene encadre par une cetone cyclique et un anilide ;
- un motif **cyclohexenone** de type accepteur de Michael, et un **anilide**.

**Le 1,3-dicarbonyle est le point serieux.** Une 2-acylcyclohexanone est fortement enolisee a pH physiologique et forme un **chelate bidente des cations divalents** (`Mg2+`, `Zn2+`, `Fe2+`). C'est le pharmacophore des beta-dicetones chelatantes, et c'est une cause classique de faux positifs : le compose n'inhibe pas la cible, il sequestre le metal de l'essai ou se lie au metal catalytique de n'importe quelle metalloenzyme. Cette famille figure parmi les **frequent hitters** du criblage.

Le catalogue `PAINS` de RDKit ne le signale pas, et le catalogue `Brenk` relevait seulement *beta-keto/anhydride*. **Les deux catalogues sous-estiment ici le risque reel**, qui est un risque de chelation, pas de reactivite covalente.

**L'accepteur de Michael est le point que je nuance.** Le carbone beta de l'enone est a la jonction des deux cycles et porte un substituant quaternaire adjacent : l'encombrement reduit fortement l'addition conjuguee. **Je ne retiens donc pas l'alerte Michael comme disqualifiante**, contrairement a ce qu'une lecture automatique du `SMARTS` suggererait.

### 3. Pourquoi « incertain » et non « rejete »

Il n'y a aucune donnee de securite a opposer a ce compose : le rejeter serait rejeter une absence d'information. Mais il n'y a pas non plus de dossier a promouvoir. Le bon verdict est de nommer precisement l'experience qui tranche.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage `15-PGDH` avec et sans `EDTA`**, et avec `0,01 %` de Triton. Un signal qui disparait sous `EDTA` est un artefact de chelation ; un signal qui disparait sous detergent est un artefact d'agregation. Cette seule experience, en deux conditions, tranche les deux hypotheses.
2. **Piegeage au glutathion** suivi par `LC-MS`, pour confirmer ou infirmer l'inertie de l'enone encombree.
3. Si et seulement si les deux premiers sont propres : courbe dose-reponse et mesure de selectivite.

### 5. Descripteurs

`cLogP = 3.72`, `TPSA = 46.17 A2`, `MW = 283.4`, `HBD = 1`, `2` liaisons rotatives, `QED = 0.8408`. Amarrage `-10.697 kcal/mol` avec `3` contacts polaires sur `14`, `max Tanimoto = 0.1757`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Molecule sans aucune donnee exploitable, dont l'unique essai publie est negatif, mais qui porte un **1,3-dicarbonyle enolisable chelateur de metaux divalents** — un motif de faux positif que ni `PAINS` ni `Brenk` ne signalent correctement. L'experience qui tranche est un dosage avec et sans `EDTA`.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*