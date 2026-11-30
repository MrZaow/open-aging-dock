# Audit IA — `CHEMBL102452` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL102452`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `N#Cc1ccc(-c2ccc(OCCCN3CCC(N)CC3)cc2)cc1`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-9.765 kcal/mol`** (conformations : `-9.997` / `-9.534` kcal/mol)
- Dispersion inter-conformations : `0.463 kcal/mol`
- Nouveaute : Tanimoto max `0.2687` · QED `0.8218`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A`
- MD GPU : **non validee** a ce jour

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 335.45` · `AlogP = 3.42` · `QED = 0.82` · `PSA = 62.28` · `HBA/HBD = 4/1` · `RotB = 6` · violations Ro5 : `0`

## 3. Bioactivites annotees — 4 mesures ChEMBL, 4 cible(s) quantifiee(s)

| Cible | Organisme | Mesure | Valeur |
|---|---|---|---|
| Histamine H3 receptor | Rattus norvegicus | `Ki` | **`128.82 nM`** |
| Histamine H3 receptor | Homo sapiens | `Ki` | **`199.53 nM`** |
| Histamine H1 receptor | Homo sapiens | `Ki` | **`3548.13 nM`** |
| Histamine H2 receptor | Homo sapiens | `Ki` | **`33884.4 nM`** |

> Aucune activite annotee sous `100 nM`. La plus puissante est Histamine H3 receptor a `128.82 nM`.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL102452` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

**Ligand selectif du recepteur H3 de l'histamine, juste au-dessus du seuil.**

| Cible | Organisme | Valeur |
|---|---|---|
| Histamine H3 | *Rattus norvegicus* | `Ki = 128.82 nM` |
| Histamine H3 | *Homo sapiens* | `Ki = 199.53 nM` |
| Histamine H1 | *Homo sapiens* | `Ki = 3548.13 nM` |
| Histamine H2 | *Homo sapiens* | `Ki = 33884.4 nM` |

`128.82 nM` est au-dessus du seuil de `100 nM` — de 29 % — donc `propre` pour le filtre. **Mais les quatre sous-types ont ete mesures**, ce qui est rare dans ce vivier, et le resultat est net : selectivite H3 d'un facteur 18 sur H1 et 170 sur H2. C'est une reconnaissance H3 veritable, pas une liaison diffuse.

**Pourquoi cette cible merite d'etre relevee dans un programme de vieillissement.** Le recepteur H3 est un autorecepteur presynaptique central qui regule la liberation d'histamine, de noradrenaline et d'acetylcholine. Ses antagonistes sont des eveillants (le pitolisant en est l'exemple clinique). **Un candidat modifiant la vigilance et le tonus cholinergique central produirait des effets sur les criteres comportementaux qu'un essai de longevite mesure — activite, cognition, rythme veille-sommeil — sans rapport avec la 15-PGDH.** C'est le meme type de confusion mecanistique que j'ai relevee pour les inhibiteurs de 5-LOX, de LTA4 hydrolase et le ligand NPY-Y5 de ce vivier.

**Elements favorables, et ils sont reels.** `QED = 0.822` ; **4 contacts polaires sur 16**, au-dessus de la mediane du vivier ; `cLogP = 3.42` ; `MW = 335.5` ; aucune alerte PAINS ; dispersion inter-conformations de `0.463 kcal/mol`. La molecule porte une **amine primaire sur la piperidine**, donc une fonction polaire engageable — ce qui explique les 4 contacts polaires et rend la pose plus credible que la moyenne de ce jeu.

**Reserve supplementaire** : l'amine primaire aliphatique et le 4-aminopiperidine en font un pharmacophore aminergique generique, et le vivier compte 50 molecules porteuses d'un tel fragment, actives de `0.36 nM` a `1100 nM` sur sigma, NR2B, l'AChE et les recepteurs dopaminergiques. Aucune de ces cibles n'a ete testee.

**Donnees requires : panel aminergique (sigma-1, sigma-2, D2, 5-HT2A), hERG, et dosage 15-PGDH direct.**

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*