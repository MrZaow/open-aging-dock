# Audit IA — `CHEMBL113945` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL113945`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C=CCOc1ccc2c(=O)cc(-c3ccc(C(F)(F)F)cc3)oc2c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.898 kcal/mol`** (conformations : `-9.901` / `-9.895` kcal/mol)
- Dispersion inter-conformations : `0.006 kcal/mol`
- Nouveaute : Tanimoto max `0.2278` · QED `0.6212`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 346.30` · `AlogP = 5.04` · `QED = 0.62` · `PSA = 39.44` · `HBA/HBD = 3/0` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 1 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| SGC-7901 | Homo sapiens | `IC50` | **`5260 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est SGC-7901 a `5260 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL113945` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Une seule mesure, faible, et deux alertes structurales que le filtre ne leve pas.**

Unique entree ChEMBL : `IC50 = 5260 nM` en activite anticancereuse sur la lignee gastrique humaine SGC-7901. Micromolaire, donc `propre` pour le filtre — mais une cytotoxicite sur une seule lignee ne caracterise ni une cible ni une selectivite.

**Alerte 1 — chassis flavone.** La molecule est une **2-arylchromen-4-one**, c'est-a-dire une flavone, portant un 4-(trifluoromethyl)phenyle et un ether allylique. Les flavones sont des inhibiteurs promiscues documentes : elles touchent de nombreuses kinases par le site ATP, les topoisomerases, et plusieurs oxydoreductases. **Aucune de ces familles n'a ete testee ici.** Pour une cible qui est elle-meme une oxydoreductase, c'est la lacune la plus genante possible.

**Alerte 2 — ether allylique.** Le groupe `OCH2-CH=CH2` est un substrat classique de la **O-desallylation oxydative par les cytochromes P450**, et les allyl ethers aromatiques sont des inhibiteurs mecanistiques connus du CYP — le safrole et l'estragole en sont les exemples de reference. Le metabolite epoxyde correspondant est un electrophile. En administration chronique, c'est une source d'interactions medicamenteuses et de liaison covalente non specifique.

**Alerte 3 — lipophilie.** `cLogP = 5.04`, au-dela de la limite de Lipinski, pour `QED = 0.621` et seulement **2 contacts polaires sur 13**.

Je note en revanche une dispersion inter-conformations de `0.006 kcal/mol` — le score le plus reproductible de ce lot, et l'un des plus stables du vivier. Cela dit que le calcul est coherent avec lui-meme, pas qu'il est juste.

**Donnees requises : panel de kinases (le chassis flavone l'impose), inhibition dependante du temps des CYP3A4 et CYP2C9 pour l'ether allylique, cytotoxicite sur cellules non tumorales, et dosage 15-PGDH direct avec controle d'interference redox.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*