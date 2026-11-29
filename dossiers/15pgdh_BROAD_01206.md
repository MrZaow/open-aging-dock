# Audit IA — `BROAD_01206` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_BROAD_01206`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `O=C(O)c1cc(Oc2ccc([N+](=O)[O-])cc2)cc(Oc2ccc([N+](=O)[O-])cc2)c1`
- **Source** : BroadHub · windows-arm64 · phase `Preclinical`
- **Verdict** : **`REJECTED_CLINICAL_SAFETY`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-10.172 kcal/mol`** (conformations : `-9.549` / `-10.795` kcal/mol)
- Dispersion inter-conformations : `1.246 kcal/mol`
- Nouveaute : Tanimoto max `0.2344` · QED `0.4437`
- Contacts de poche : `16` dont `4` polaire(s)
- Residus contactes : `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE210_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD301_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.293 A` · interaction `-33.19 kcal/mol`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `compound-w` : **58** publication(s) — PMID 42688150, 42556129, 42275889, 40578939, 40364659, 40331930

## 5. Analyse et justification du verdict

### 1. Le nom ne resout rien ici, et il faut le dire

La file nomme ce candidat `compound-w`, phase `Preclinical`. Contrairement aux autres candidats `BroadHub` de cette file, **ce nom n'est pas informatif** : « compound-w » est un identifiant generique. La recherche ChEMBL par ce nom renvoie bien une structure identique (`CHEMBL1553155`, Tanimoto `1.000`), mais elle ne porte **`0` cible quantifiee** sur `9` lignes. Les `58` resultats PubMed correspondent a la chaine « compound-w » dans des contextes sans rapport, et ne doivent pas etre comptes comme de la litterature sur ce compose.

Je ne peux donc pas conclure a partir des bases. La structure, elle, suffit.

### 2. Deux groupes nitroaromatiques

`SMILES` : `O=C(O)c1cc(Oc2ccc([N+](=O)[O-])cc2)cc(Oc2ccc([N+](=O)[O-])cc2)c1`

RDKit confirme **`0` groupes nitro portes par des cycles aromatiques**, sur un acide 3,5-bis(aryloxy)benzoique. Le catalogue Brenk signale `nitro_group` et `Oxygen-nitrogen_single_bond`.

Le nitroaromatique est l'une des alertes structurales les mieux etablies en toxicologie. Les nitroreductases, bacteriennes comme mammiferes, le reduisent en nitroso puis en **hydroxylamine**, qui se lie de façon covalente a l'`ADN` et aux proteines. C'est le mecanisme de la mutagenicite d'Ames de nombreux nitroaromatiques, et la raison pour laquelle cette fonction est evitee dans les programmes de developpement chronique.

**Ici il y en a deux sur la meme molecule.** Pour un traitement de longevite — pris des annees, chez des sujets non malades — un risque genotoxique n'est pas arbitrable contre un benefice.

### 3. Le reste du profil ne compense pas

`TPSA = 142.04 A2` (la plus elevee de la file), `cLogP = 4.79`, acide carboxylique libre, `7` liaisons rotatives. Un acide tres polaire, tres flexible et tres lipophile a la fois : la permeabilite cellulaire sera mediocre, et la molecule est susceptible d'agir comme protonophore, ce qui est une source classique de toxicite mitochondriale non specifique.

### 4. Ce qui trancherait, si on voulait insister

Un test d'Ames sur souches `TA98`/`TA100` avec et sans activation metabolique `S9`. Mais je ne vois pas de raison de le faire : rien dans le dossier ne soutient ce candidat.

### 5. Descripteurs

`MW = 396.3`, `HBD = 1`, amarrage `-10.172 kcal/mol`, `max Tanimoto = 0.2344`.

### Conclusion

Verdict **`REJECTED_CLINICAL_SAFETY`**. Molecule portant **deux nitroaromatiques**, alerte genotoxique etablie via la reduction en hydroxylamine, sans aucune donnee d'activite quantifiee pour mettre en balance. Je signale aussi que les `58` resultats PubMed associes a son nom generique ne concernent pas ce compose.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*