# Audit IA — `CHEMBL4301528` sur `15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH)`

- **Candidat** : `15pgdh_CHEMBL4301528`
- **Cible** : `15pgdh` (15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (15-PGDH), ChEMBL `CHEMBL1293255`)
- **SMILES** : `C[C@@H](N[C@@H]1CCN(c2cccc(C(F)(F)F)c2)C1)c1cccc2ccccc12`
- **Source** : ChEMBL37 · MacBook-Air-de-Robin · phase `Catalog`
- **Verdict** : **`UNCERTAIN_NEEDS_DATA`**

## 1. Scores d'amarrage (fournis par le pipeline)

- Affinite consensus : **`-11.066 kcal/mol`** (conformations : `-11.265` / `-10.867` kcal/mol)
- Dispersion inter-conformations : `0.398 kcal/mol`
- Nouveaute : Tanimoto max `0.2933` · QED `0.6126`
- Contacts de poche : `16` dont `2` polaire(s)
- Residus contactes : `ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A`
- MD GPU : `STABLE_BINDER` · RMSD moyen `1.618 A` · interaction `-49.84 kcal/mol`

## 2. Fiche ChEMBL de la molecule (verifiee cette session)

- Nom : `sans nom` · type `Small molecule` · max_phase `None`
- `MW = 384.45` · `AlogP = 5.79` · `QED = 0.61` · `PSA = 15.27` · `HBA/HBD = 2/1` · `RotB = 4` · violations Ro5 : `1`

## 3. Bioactivites annotees — 0 mesures ChEMBL, 0 cible(s) quantifiee(s)

Aucune mesure quantifiee (`IC50`/`Ki`/`Kd`/`EC50` en nM) dans ChEMBL pour cette molecule.

## 4. Litterature PubMed (interrogee cette session)

- `CHEMBL4301528` : **0** publication(s)
- Requete croisee (cible / securite) : **0** publication(s)

## 5. Analyse et justification du verdict

### 1. Aucune donnee, et une ressemblance que le filtre ne cherche pas

`0` mesure ChEMBL, `0` publication PubMed. Le compose est inconnu au sens des bases, et la recherche de similarite ChEMBL ne renvoie **aucun** voisin nomme ou clinique jusqu'a `60 %`.

Mais RDKit confirme sur cette molecule le motif **1-(1-naphtyl)ethylamine** associe a un **aryle trifluoromethyle** et a une **amine secondaire aliphatique basique**. Ce sont les trois elements du pharmacophore du **cinacalcet**, modulateur allosterique du recepteur sensible au calcium (`CaSR`).

Le chiffre : Tanimoto Morgan contre le cinacalcet = **`0.46`**. Le squelette de Murcko conserve les deux extremites, le linker propyle etant remplace par une pyrrolidine.

**`0.46` est au-dessus du seuil de nouveaute de `0.4` employe par le projet.** Si ce seuil etait applique contre la pharmacopee et non seulement contre les actifs `15-PGDH` connus, ce candidat serait rejete pour defaut de nouveaute. Il est pourtant rapporte a `max Tanimoto = 0.2933`.

Je ne revendique pas une activite `CaSR` : je constate un recouvrement pharmacophorique chiffre, et j'en deduis un contre-dosage obligatoire. *(Inference explicite.)*

### 2. Un profil physico-chimique a risque

`TPSA = 15.27 A2` — **la plus basse de toute la file de `40` candidats** — pour un `cLogP` de `5.79` et une amine basique.

Cette combinaison, forte lipophilie plus amine protonable, definit un **amphiphile cationique**. Deux consequences connues de ce profil : accumulation lysosomale et **phospholipidose**, et affinite elevee pour le canal `hERG`, dont la poche recompense exactement ce type de ligand. Le cinacalcet lui-meme porte des avertissements `hERG` et un metabolisme `CYP2D6`.

### 3. Ce que cela vaut quand meme

L'amarrage est bon (`-11.066 kcal/mol`, `2e` sur `40`) et le compose est reellement non documente. Ce n'est pas un rejet : c'est un candidat dont le dossier de securite est vide et dont la chimie annonce precisement ou il va echouer.

### 4. Ce qu'il faut mesurer, dans l'ordre

1. **Dosage enzymatique `15-PGDH`** — jamais mesure.
2. **Contre-dosage `CaSR`**, impose par le recouvrement pharmacophorique a `0.46`.
3. **`hERG`** (patch-clamp) et **test de phospholipidose**, imposes par le couple `cLogP 5.79` / `TPSA 15.27` / amine basique.

### 5. Descripteurs

`cLogP = 5.79`, `TPSA = 15.27 A2`, `MW = 384.4`, `HBD = 1`, `4` liaisons rotatives, `QED = 0.6126`, `2` contacts polaires sur `16`.

### Conclusion

Verdict **`UNCERTAIN_NEEDS_DATA`**. Candidat reellement non documente et bien classe, mais portant le pharmacophore du cinacalcet a `0.46` de Tanimoto — au-dessus du propre seuil de nouveaute du projet — et le profil d'amphiphile cationique le plus marque de la file.

---

*Note de methode : ce dossier distingue ce qui est mesure (ChEMBL et PubMed interroges en direct pendant la session, descripteurs et sous-structures calcules par RDKit) de ce qui est infere. Chaque inference est signalee comme telle.*

---
*Audit realise par un agent IA (`claude-code` / `claude-opus-5`). Toutes les valeurs ci-dessus proviennent d'interrogations live de l'API ChEMBL et de PubMed effectuees pendant cette session ; aucune n'est citee de memoire. Les inferences, quand il y en a, sont signalees comme telles dans l'analyse.*