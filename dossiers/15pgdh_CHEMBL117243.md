# Audit IA — `CHEMBL117243` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL117243`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C/C(=C\Cn1oc(=O)[nH]c1=O)c1cccc(OCc2ccccc2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.361 kcal/mol`** (conformations : `-10.231` / `-10.492` kcal/mol)
- Dispersion inter-conformations : `0.261 kcal/mol`
- Nouveaute : Tanimoto max `0.3014` · QED `0.7496`
- Contacts de poche : `15` dont `1` polaire(s)
- Residus contactes : `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, MET143_A, MET213_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 338.36` · `AlogP = 2.81` · `QED = 0.75` · `PSA = 77.23` · `HBA/HBD = 5/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 1 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL117243` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Aucune mesure exploitable, mais une tete acide qui demande une verification precise.**

ChEMBL ne contient qu'une entree pour cette molecule, sans valeur quantifiee en `nM`. Le contre-criblage conclut `propre` ; c'est une absence de donnee, pas un resultat.

**La structure porte un groupe inhabituel dans ce vivier : une 1,2,4-oxadiazolidine-3,5-dione.** C'est un heterocycle acide (pKa voisin de celui d'un acide carboxylique) utilise en chimie medicinale comme bioisostere de la tete acide des thiazolidinediones et des acides carboxyliques. Dans ce projet, cela merite deux verifications distinctes :

1. **Une tete acide est pharmacologiquement pertinente pour la cible.** Le substrat de la 15-PGDH, la PGE2, porte un acide carboxylique libre. Un bioisostere acide est donc, a priori, un element de reconnaissance plausible — contrairement aux amines basiques qui dominent le haut du classement. Le vivier ne compte que 11 molecules a acide carboxylique libre sur 183 (6 %).
2. **Mais c'est aussi la tete des agonistes PPAR.** J'ai verifie ce point plutot que de le supposer : la similarite Morgan de cette molecule avec la rosiglitazone est de `0.198`, avec le muraglitazar de `0.156`, et une recherche de similarite ChEMBL a 60, 70 et 80 % ne rend **aucun** voisin nomme ni clinique. **Ce n'est donc pas un glitazone ni un glitazar deguise**, contrairement a ce que la seule lecture du fragment aurait pu laisser croire. Je le dis explicitement parce que c'etait mon hypothese de depart et qu'elle est fausse.

Ce point n'est pas anodin : ce vivier contient deja trois composes PPAR-gamma, dont l'un, `CHEMBL109864`, s'est revele etre l'**englitazone**, une glitazone de phase 2, declaree `nouvelle` par le filtre a `max_tanimoto = 0.2639`.

Descripteurs plutot favorables : `cLogP = 2.81`, `QED = 0.750`, `MW = 338.4`, dispersion inter-conformations de `0.261 kcal/mol`. `max_tanimoto = 0.3014`, la plus elevee du lot.

**Donnees requises : PPAR-alpha/gamma/delta (pour lever la question du fragment), stabilite de l'oxadiazolidinedione en plasma, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*