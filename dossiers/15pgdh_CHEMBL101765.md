# Audit IA — `CHEMBL101765` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL101765`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `FC(F)(F)c1cccc(CCNc2ccc3ccccc3c2)c1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.986 kcal/mol`** (conformations : `-9.972` / `-10.0` kcal/mol)
- Dispersion inter-conformations : `0.028 kcal/mol`
- Nouveaute : Tanimoto max `0.2029` · QED `0.6688`
- Contacts de poche : `13` dont `2` polaire(s)
- Residus contactes : `GLN148_A, GLY184_A, LEU139_A, MET143_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A, THR246_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 315.34` · `AlogP = 5.51` · `QED = 0.67` · `PSA = 12.03` · `HBA/HBD = 1/1` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 11 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL101765` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Le contre-criblage annonce `propre`. Les onze mesures de cette molecule sont des concentrations minimales inhibitrices, et elles decrivent un antibacterien a large spectre.**

Aucune des onze entrees n'est un `IC50` en `nM` : toutes sont en `ug/mL`, donc invisibles pour le filtre. Les voici :

| Organisme | MIC |
|---|---|
| *Enterococcus faecalis* | **`1 ug/mL`** |
| *Staphylococcus epidermidis* | **`2 ug/mL`** |
| *Streptococcus pneumoniae* | **`2 ug/mL`** |
| *Staphylococcus aureus* | **`4 ug/mL`** |
| *Haemophilus influenzae* | **`4 ug/mL`** |
| *Escherichia coli* | `128 ug/mL` |
| *Klebsiella pneumoniae* | `128 ug/mL` |
| *Pseudomonas aeruginosa* | `128 ug/mL` |

**Le profil est caracteristique et il est mauvais.** Activite uniforme a `1-4 ug/mL` sur cinq especes Gram-positives sans parente, inactivite sur les Gram-negatives a paroi externe intacte, et un `cLogP` de **`5.51`** sur une amine secondaire lipophile. C'est la signature d'un **agent perturbateur de membrane**, pas d'un inhibiteur de cible : une activite uniforme sur des organismes dont les proteomes n'ont rien de commun ne s'explique pas par une cible partagee.

**Trois consequences.**

1. **La selectivite ne peut pas etre etablie par un panel d'affinites.** Un seuil par cible, si bas soit-il, ne detecte pas un mecanisme non specifique. C'est la deuxieme fois que je rencontre ce cas dans ce projet, apres l'AR-12 (actif a `200-600 nM` contre *Salmonella* et six virus a ARN sans parente).
2. **Un antibacterien Gram-positif a `1 ug/mL` administre en prevention chronique detruirait le microbiote intestinal**, dont la composition est un facteur etabli de la biologie du vieillissement. Pour un programme de longevite, c'est un effet adverse qui touche directement le critere d'efficacite.
3. **Le dosage enzymatique de la 15-PGDH serait lui-meme suspect** : un compose membranotrope a `cLogP 5.51` produit frequemment une inhibition apparente par agregation colloidale, qui mime une inhibition competitive.

Structure : N-(naphtalen-2-yl)-2-[3-(trifluoromethyl)phenyl]ethylamine — amine secondaire lipophile entre deux aromatiques etendus, sans aucune fonction polaire compensatrice. 13 contacts de poche dont 2 polaires.

**Donnee qui trancherait, si l'on voulait l'infirmer : dosage 15-PGDH en presence de detergent non ionique (Triton X-100 a 0.01 %), qui supprime l'inhibition par agregation.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*