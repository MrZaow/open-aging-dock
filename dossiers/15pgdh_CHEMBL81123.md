# Audit IA — `CHEMBL81123` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL81123`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `Cc1ccc(S(=O)(=O)NC(=O)Nc2ccc(Cl)c(C(F)(F)F)c2)cc1`
- **Source** : ChEMBL37 · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.024 kcal/mol`** (conformations : `-10.231` / `-9.817` kcal/mol)
- Dispersion inter-conformations : `0.414 kcal/mol`
- Nouveaute : Tanimoto max `0.1667` · QED `0.8225`
- Contacts de poche : `17` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 392.79` · `AlogP = 4.18` · `QED = 0.82` · `PSA = 75.27` · `HBA/HBD = 3/2` · `RotB = 3` · violations Ro5 : `0`

## 3. Bioactivites annotees — 2 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL81123` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Deux mesures, aucune en `nM`, et un chassis de sulfonyluree qui merite une verification ciblee.**

| Mesure | Valeur | Essai |
|---|---|---|
| Inhibition | `18 %` | Activite antitumorale in vivo, lymphosarcome 6C3HED |
| `IC50` | `18.6 ug/mL` | Inhibition de croissance, lignee leucemique CCRF-CEM |

Aucune n'est exploitable par le contre-criblage, qui conclut `propre`. Sur le fond, `18.6 ug/mL` (soit environ `47 uM`) est une cytotoxicite faible, et `18 %` d'inhibition tumorale in vivo n'est pas un resultat. **Il n'y a donc pas de motif de rejet — mais il n'y a pas non plus de profil.**

**Ce que la structure indique.** C'est une **N-aryl-N'-arylsulfonyluree** : un tosylurée portant un 4-chloro-3-(trifluoromethyl)phenyle. Ce chassis est celui des sulfonylurees diaryliques antitumorales etudiees dans les annees 1990, dont le mecanisme implique un **decouplage de la phosphorylation oxydative mitochondriale** — les sulfonylurees lipophiles sont des transporteurs de protons a travers la membrane interne. C'est le meme pharmacophore qui, decore autrement, donne les sulfonylurees hypoglycemiantes agissant sur le canal KATP (SUR1).

**Deux verifications s'imposent donc, et aucune n'a ete faite :**

1. **Decouplage mitochondrial** — mesure de la consommation d'oxygene et du potentiel de membrane. Un decouplant produit une perte de poids et une amelioration metabolique apparente chez l'animal, ce qui serait lu a tort comme un effet de longevite.
2. **Activite sur le canal KATP / SUR1** — un effet hypoglycemiant, meme faible, serait grave en administration chronique chez des sujets ages.

**Elements favorables, et ils sont notables.** `QED = 0.823` ; **4 contacts polaires sur 17**, l'un des meilleurs rapports du vivier ; `max_tanimoto = 0.1667`, donc structurellement eloigne des actifs 15-PGDH connus ; `cLogP = 4.18`. Le groupe acylsulfonamide est par ailleurs un **bioisostere acide d'acide carboxylique**, ce qui en fait une tete de reconnaissance plausible pour une enzyme dont le substrat, la PGE2, porte un carboxylate.

**Donnees requises : respiration mitochondriale (Seahorse ou equivalent), activite sur SUR1/KATP, et dosage 15-PGDH direct.** Avec ses contacts polaires et son bioisostere acide, ce candidat fait partie des quelques-uns de ce vivier pour lesquels le dosage direct me parait justifie.

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*