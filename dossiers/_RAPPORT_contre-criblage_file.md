# Contre-criblage de bioactivite annotee — file de soumissions en attente

- **Date** : 29/11/2026 09:06 UTC+0100
- **Methode** : pour chaque candidat ChEMBL de la file, recherche d'une activite annotee `IC50`/`Ki`/`Kd`/`EC50` **inferieure a 100 nM** sur une cible autre que celle du criblage.
- **Nature** : lecture seule, aucune modification du pipeline.

## Resultat

| | Nombre | Part |
|---|---|---|
| Candidats contre-cribles | 308 | 100 % |
| **Avec hors-cible connu < 100 nM** | **118** | **38 %** |
| Annotes mais sans hors-cible puissant | 178 | 58 %* |
| Sans aucune mesure dans ChEMBL | 12 | 4 % |

## Candidats a ecarter (118)

| Molecule | Cible criblee | Score | Hors-cible connu | Affinite |
|---|---|---|---|---|
| `CHEMBL105081` | nlrp3 | -9.805 | Delta-type opioid receptor (Mus musculus) | **Ki = 0.0041 nM** |
| `CHEMBL110124` | nlrp3 | -9.359 | Opioid receptors; delta & kappa (Homo sapiens) | **Ki = 0.02 nM** |
| `CHEMBL108625` | nlrp3 | -10.062 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.1 nM** |
| `CHEMBL111476` | nlrp3 | -10.06 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.1 nM** |
| `CHEMBL107565` | nlrp3 | -9.986 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.1 nM** |
| `CHEMBL110288` | nlrp3 | -9.982 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.1 nM** |
| `CHEMBL101535` | nlrp3 | -9.475 | Opioid receptor (Rattus norvegicus) | **Ki = 0.1 nM** |
| `CHEMBL105204` | 15pgdh | -10.672 | Sodium-dependent serotonin transporter (Rattus norvegicus) | **Ki = 0.15 nM** |
| `CHEMBL104144` | 15pgdh | -10.856 | ? (?) | **Ki = 0.17 nM** |
| `CHEMBL107719` | nlrp3 | -10.92 | ? (?) | **IC50 = 0.2 nM** |
| `CHEMBL109170` | nlrp3 | -9.587 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.2 nM** |
| `CHEMBL110398` | nlrp3 | -9.579 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 0.2 nM** |
| `CHEMBL97524` | nlrp3 | -10.077 | Vesicular acetylcholine transporter (Homo sapiens) | **Ki = 0.3 nM** |
| `CHEMBL102092` | nlrp3 | -9.319 | Mu-type opioid receptor (Cavia porcellus) | **IC50 = 0.33 nM** |
| `CHEMBL120903` | 15pgdh | -10.534 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Kd = 0.631 nM** |
| `CHEMBL120903` | nlrp3 | -9.685 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Kd = 0.631 nM** |
| `CHEMBL115976` | 15pgdh | -10.095 | Integrin alpha-V/beta-3 (Homo sapiens) | **IC50 = 0.72 nM** |
| `CHEMBL102486` | 15pgdh | -9.779 | Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | **Ki = 0.8 nM** |
| `CHEMBL116876` | nlrp3 | -9.447 | 5-hydroxytryptamine receptor 1D (Homo sapiens) | **Ki = 0.8 nM** |
| `CHEMBL95857` | nlrp3 | -9.441 | Vesicular acetylcholine transporter (Homo sapiens) | **Ki = 0.99 nM** |
| `CHEMBL126050` | nlrp3 | -10.017 | Substance-K receptor (Rattus norvegicus) | **Ki = 1 nM** |
| `CHEMBL109232` | nlrp3 | -9.931 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 1 nM** |
| `CHEMBL121638` | nlrp3 | -9.63 | Adrenergic receptor alpha-2 (Rattus norvegicus) | **IC50 = 1 nM** |
| `CHEMBL108612` | nlrp3 | -9.497 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 1 nM** |
| `CHEMBL108305` | nlrp3 | -9.429 | 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (Homo sapiens) | **IC50 = 1 nM** |
| `CHEMBL105390` | 15pgdh | -10.803 | ? (?) | **Ki = 1.17 nM** |
| `CHEMBL124208` | nlrp3 | -9.493 | Substance-K receptor (Rattus norvegicus) | **Ki = 1.259 nM** |
| `CHEMBL121643` | 15pgdh | -9.933 | Adrenergic receptor alpha-2 (Rattus norvegicus) | **IC50 = 1.5 nM** |
| `CHEMBL109937` | 15pgdh | -9.991 | Substance-P receptor (Homo sapiens) | **Ki = 1.585 nM** |
| `CHEMBL125696` | nlrp3 | -9.951 | Substance-K receptor (Rattus norvegicus) | **Ki = 1.585 nM** |
| `CHEMBL111453` | 15pgdh | -10.648 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Ki = 1.738 nM** |
| `CHEMBL104716` | 15pgdh | -9.956 | D(4) dopamine receptor (Homo sapiens) | **Ki = 2 nM** |
| `CHEMBL102173` | nlrp3 | -9.762 | Endothelin-1 receptor (Homo sapiens) | **IC50 = 2.2 nM** |
| `CHEMBL111713` | nlrp3 | -10.241 | 5-hydroxytryptamine receptor 1A (Homo sapiens) | **Ki = 2.3 nM** |
| `CHEMBL124648` | nlrp3 | -9.319 | Substance-K receptor (Rattus norvegicus) | **Ki = 2.512 nM** |
| `CHEMBL104159` | nlrp3 | -9.963 | Mu-type opioid receptor (Mus musculus) | **Ki = 2.8 nM** |
| `CHEMBL111021` | nlrp3 | -9.943 | 5-hydroxytryptamine receptor 1A (Homo sapiens) | **Ki = 2.8 nM** |
| `CHEMBL3313982` | nlrp3 | -9.262 | Cytochrome P450 11B2, mitochondrial (Homo sapiens) | **IC50 = 2.8 nM** |
| `CHEMBL95020` | nlrp3 | -9.497 | Acetylcholinesterase (Homo sapiens) | **IC50 = 3.6 nM** |
| `CHEMBL124013` | nlrp3 | -9.703 | Substance-K receptor (Rattus norvegicus) | **Ki = 3.981 nM** |
| `CHEMBL122169` | nlrp3 | -9.616 | Substance-K receptor (Rattus norvegicus) | **Ki = 3.981 nM** |
| `CHEMBL106742` | 15pgdh | -10.363 | D(4) dopamine receptor (Homo sapiens) | **Ki = 4 nM** |
| `CHEMBL106742` | nlrp3 | -9.371 | D(4) dopamine receptor (Homo sapiens) | **Ki = 4 nM** |
| `CHEMBL104179` | nlrp3 | -9.288 | Delta-type opioid receptor (Mus musculus) | **Ki = 4.6 nM** |
| `CHEMBL103976` | nlrp3 | -9.471 | Phosphodiesterase 3 (Homo sapiens) | **IC50 = 4.9 nM** |
| `CHEMBL104058` | 15pgdh | -9.812 | D(4) dopamine receptor (Homo sapiens) | **Ki = 5 nM** |
| `CHEMBL105454` | nlrp3 | -9.429 | D(4) dopamine receptor (Homo sapiens) | **Ki = 5 nM** |
| `CHEMBL105011` | nlrp3 | -9.389 | D(4) dopamine receptor (Homo sapiens) | **Ki = 5 nM** |
| `CHEMBL126043` | nlrp3 | -10.016 | Substance-K receptor (Rattus norvegicus) | **Ki = 5.012 nM** |
| `CHEMBL124717` | 15pgdh | -10.434 | Leukotriene B4 receptor (Homo sapiens) | **IC50 = 5.3 nM** |
| `CHEMBL117260` | nlrp3 | -9.331 | Glutamate receptor ionotropic, NMDA 1 (Homo sapiens) | **IC50 = 5.3 nM** |
| `CHEMBL112841` | nlrp3 | -9.886 | 5-hydroxytryptamine receptor 1A (Homo sapiens) | **Ki = 5.5 nM** |
| `CHEMBL105601` | nlrp3 | -9.258 | D(4) dopamine receptor (Homo sapiens) | **Ki = 6 nM** |
| `CHEMBL122019` | nlrp3 | -10.09 | Substance-K receptor (Rattus norvegicus) | **Ki = 6.31 nM** |
| `CHEMBL112656` | nlrp3 | -9.817 | Delta-type opioid receptor (Homo sapiens) | **Ki = 6.48 nM** |
| `CHEMBL107398` | nlrp3 | -9.623 | Kappa-type opioid receptor (Cavia porcellus) | **Ki = 6.61 nM** |
| `CHEMBL111352` | 15pgdh | -10.505 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Ki = 6.761 nM** |
| `CHEMBL111352` | nlrp3 | -9.456 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Ki = 6.761 nM** |
| `CHEMBL106527` | nlrp3 | -9.395 | Retinoic acid receptor alpha (Homo sapiens) | **Kd = 7 nM** |
| `CHEMBL111627` | 15pgdh | -10.514 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Ki = 7.079 nM** |
| `CHEMBL109548` | 15pgdh | -10.46 | 5-hydroxytryptamine receptor 2A (Rattus norvegicus) | **Kd = 7.413 nM** |
| `CHEMBL114453` | 15pgdh | -10.617 | 5-hydroxytryptamine receptor 1A (Homo sapiens) | **Ki = 8.3 nM** |
| `CHEMBL114453` | nlrp3 | -9.725 | 5-hydroxytryptamine receptor 1A (Homo sapiens) | **Ki = 8.3 nM** |
| `CHEMBL3318614` | 15pgdh | -9.755 | Fatty-acid amide hydrolase 1 (Rattus norvegicus) | **Ki = 9.2 nM** |
| `CHEMBL3318661` | 15pgdh | -10.55 | Unchecked (?) | **Ki = 9.8 nM** |
| `CHEMBL105317` | 15pgdh | -9.901 | D(4) dopamine receptor (Homo sapiens) | **Ki = 9.9 nM** |
| `CHEMBL104579` | 15pgdh | -10.012 | D(4) dopamine receptor (Homo sapiens) | **Ki = 10 nM** |
| `CHEMBL118939` | 15pgdh | -9.953 | Peroxisome proliferator-activated receptor alpha (Homo sapiens) | **EC50 = 10 nM** |
| `CHEMBL121698` | 15pgdh | -9.922 | Adrenergic receptor alpha-2 (Rattus norvegicus) | **IC50 = 10 nM** |
| `CHEMBL121219` | nlrp3 | -9.39 | D(2) dopamine receptor (Rattus norvegicus) | **IC50 = 10 nM** |
| `CHEMBL121698` | nlrp3 | -9.245 | Adrenergic receptor alpha-2 (Rattus norvegicus) | **IC50 = 10 nM** |
| `CHEMBL123937` | 15pgdh | -10.963 | ? (?) | **Ki = 11 nM** |
| `CHEMBL104321` | nlrp3 | -9.526 | D(4) dopamine receptor (Homo sapiens) | **Ki = 11 nM** |
| `CHEMBL114644` | nlrp3 | -9.354 | Glutamate receptor ionotropic, NMDA 2B (Homo sapiens) | **Ki = 11 nM** |
| `CHEMBL101118` | nlrp3 | -9.383 | Nociceptin receptor (Homo sapiens) | **Ki = 11.7 nM** |
| `CHEMBL111347` | nlrp3 | -9.497 | Nociceptin receptor (Homo sapiens) | **Ki = 12 nM** |
| `CHEMBL125001` | nlrp3 | -9.63 | Substance-K receptor (Rattus norvegicus) | **Ki = 12.59 nM** |
| `CHEMBL103503` | nlrp3 | -9.302 | 5-hydroxytryptamine receptor 1F (Homo sapiens) | **Ki = 13 nM** |
| `CHEMBL99204` | nlrp3 | -9.434 | Aromatase (Homo sapiens) | **Ki = 13.1 nM** |
| `CHEMBL117461` | nlrp3 | -9.512 | Progesterone receptor (Homo sapiens) | **IC50 = 13.2 nM** |
| `CHEMBL119259` | 15pgdh | -10.271 | 3-oxo-5-alpha-steroid 4-dehydrogenase 1 (Homo sapiens) | **IC50 = 14.13 nM** |
| `CHEMBL111909` | 15pgdh | -9.804 | Sigma non-opioid intracellular receptor 1 (Homo sapiens) | **Ki = 16 nM** |
| `CHEMBL98463` | nlrp3 | -9.523 | Aromatase (Homo sapiens) | **Ki = 18.9 nM** |
| `CHEMBL94179` | 15pgdh | -10.345 | C-C chemokine receptor type 5 (Homo sapiens) | **IC50 = 19 nM** |
| `CHEMBL103063` | nlrp3 | -9.245 | Transient receptor potential cation channel subfamily V member 1 (Homo sapiens) | **IC50 = 19 nM** |
| `CHEMBL124624` | nlrp3 | -9.613 | Substance-K receptor (Rattus norvegicus) | **Ki = 19.95 nM** |
| `CHEMBL123219` | 15pgdh | -10.146 | Polyunsaturated fatty acid 5-lipoxygenase (Rattus norvegicus) | **IC50 = 20 nM** |
| `CHEMBL117573` | nlrp3 | -9.331 | Progesterone receptor (Homo sapiens) | **IC50 = 20.6 nM** |
| `CHEMBL101933` | nlrp3 | -9.566 | 5-hydroxytryptamine receptor 1A (Rattus norvegicus) | **IC50 = 21 nM** |
| `CHEMBL105812` | nlrp3 | -9.906 | Serotonin 3 (5-HT3) receptor (Rattus norvegicus) | **Ki = 23.1 nM** |
| `CHEMBL123488` | nlrp3 | -9.628 | Sigma non-opioid intracellular receptor 1 (Homo sapiens) | **Ki = 24 nM** |
| `CHEMBL121315` | 15pgdh | -10.012 | Adrenergic receptor alpha-2 (Rattus norvegicus) | **IC50 = 25 nM** |
| `CHEMBL105350` | 15pgdh | -10.37 | Orphan methyltransferase M.SssI (Spiroplasma monobiae) | **IC50 = 30 nM** |
| `CHEMBL123472` | nlrp3 | -9.248 | Adrenergic receptor alpha-1 (Rattus norvegicus) | **IC50 = 30 nM** |
| `CHEMBL118929` | 15pgdh | -9.921 | Polyunsaturated fatty acid 5-lipoxygenase (Homo sapiens) | **IC50 = 36 nM** |
| `CHEMBL118861` | nlrp3 | -9.55 | Progesterone receptor (Homo sapiens) | **IC50 = 36 nM** |
| `CHEMBL3318317` | nlrp3 | -10.009 | Monoglyceride lipase (Homo sapiens) | **IC50 = 39 nM** |
| `CHEMBL104155` | 15pgdh | -10.062 | D(4) dopamine receptor (Homo sapiens) | **Ki = 40 nM** |
| `CHEMBL98324` | nlrp3 | -9.895 | Delta-type opioid receptor (Homo sapiens) | **Ki = 41 nM** |
| `CHEMBL97701` | 15pgdh | -10.501 | Cysteinyl leukotriene receptor (Homo sapiens) | **Ki = 43 nM** |
| `CHEMBL95408` | nlrp3 | -9.367 | Delta-type opioid receptor (Rattus norvegicus) | **Ki = 43.65 nM** |
| `CHEMBL98168` | 15pgdh | -10.067 | Alpha-1A adrenergic receptor (Homo sapiens) | **Ki = 45 nM** |
| `CHEMBL98168` | nlrp3 | -9.57 | Alpha-1A adrenergic receptor (Homo sapiens) | **Ki = 45 nM** |
| `CHEMBL101869` | 15pgdh | -10.42 | Alpha-1B adrenergic receptor (Homo sapiens) | **Ki = 48 nM** |
| `CHEMBL120011` | 15pgdh | -10.44 | Unchecked (?) | **Kd = 50.12 nM** |
| `CHEMBL103688` | 15pgdh | -9.883 | Norepinephrine transporter (Rattus norvegicus) | **Ki = 56 nM** |
| `CHEMBL3318664` | 15pgdh | -10.156 | Unchecked (?) | **Ki = 60 nM** |
| `CHEMBL123283` | 15pgdh | -11.089 | ? (?) | **IC50 = 62 nM** |
| `CHEMBL115325` | nlrp3 | -9.453 | GABA-A receptor; anion channel (Rattus norvegicus) | **IC50 = 65 nM** |
| `CHEMBL3318550` | 15pgdh | -9.957 | Sodium-dependent proline transporter (Homo sapiens) | **IC50 = 73 nM** |
| `CHEMBL122116` | nlrp3 | -9.719 | D(4) dopamine receptor (Homo sapiens) | **Ki = 74 nM** |
| `CHEMBL118219` | 15pgdh | -10.883 | ? (?) | **IC50 = 76 nM** |
| `CHEMBL109514` | 15pgdh | -9.791 | Substance-P receptor (Homo sapiens) | **Ki = 79.43 nM** |
| `CHEMBL115280` | nlrp3 | -9.428 | Mu-type opioid receptor (Homo sapiens) | **IC50 = 83.5 nM** |
| `CHEMBL118914` | 15pgdh | -9.787 | Polyunsaturated fatty acid 5-lipoxygenase (Homo sapiens) | **IC50 = 86 nM** |
| `CHEMBL94456` | 15pgdh | -9.893 | Cavia porcellus (Cavia porcellus) | **IC50 = 90 nM** |
| `CHEMBL125299` | 15pgdh | -9.773 | Human immunodeficiency virus type 1 reverse transcriptase (Human immunodeficiency virus 1) | **IC50 = 92 nM** |
| `CHEMBL118416` | 15pgdh | -9.833 | 3-oxo-5-alpha-steroid 4-dehydrogenase 1 (Homo sapiens) | **IC50 = 96.8 nM** |

## Candidats annotes sans hors-cible puissant (178)

| Molecule | Cible criblee | Score | Mesures ChEMBL |
|---|---|---|---|
| `CHEMBL119639` | 15pgdh | -11.305 | 2 |
| `CHEMBL96246` | 15pgdh | -11.073 | 1 |
| `CHEMBL109864` | 15pgdh | -11.069 | 9 |
| `CHEMBL3317532` | 15pgdh | -11.043 | 11 |
| `CHEMBL115761` | 15pgdh | -11 | 3 |
| `CHEMBL109415` | 15pgdh | -10.66 | 1 |
| `CHEMBL120923` | 15pgdh | -10.595 | 5 |
| `CHEMBL106488` | 15pgdh | -10.537 | 2 |
| `CHEMBL3317530` | 15pgdh | -10.527 | 6 |
| `CHEMBL3318025` | 15pgdh | -10.504 | 22 |
| `CHEMBL112032` | 15pgdh | -10.478 | 1 |
| `CHEMBL96209` | 15pgdh | -10.458 | 2 |
| `CHEMBL112449` | 15pgdh | -10.441 | 2 |
| `CHEMBL97979` | 15pgdh | -10.429 | 7 |
| `CHEMBL96126` | 15pgdh | -10.425 | 2 |
| `CHEMBL3317534` | 15pgdh | -10.424 | 6 |
| `CHEMBL123764` | 15pgdh | -10.415 | 1 |
| `CHEMBL125406` | nlrp3 | -10.405 | 1 |
| `CHEMBL115768` | 15pgdh | -10.386 | 1 |
| `CHEMBL104816` | 15pgdh | -10.382 | 1 |
| `CHEMBL104150` | 15pgdh | -10.368 | 4 |
| `CHEMBL115779` | 15pgdh | -10.362 | 2 |
| `CHEMBL124677` | 15pgdh | -10.348 | 1 |
| `CHEMBL96440` | 15pgdh | -10.329 | 2 |
| `CHEMBL3318330` | 15pgdh | -10.322 | 8 |
| `CHEMBL98854` | 15pgdh | -10.301 | 3 |
| `CHEMBL125978` | 15pgdh | -10.242 | 1 |
| `CHEMBL95242` | 15pgdh | -10.238 | 2 |
| `CHEMBL114849` | 15pgdh | -10.233 | 60 |
| `CHEMBL97238` | nlrp3 | -10.216 | 1 |
| `CHEMBL3318565` | 15pgdh | -10.195 | 1 |
| `CHEMBL119476` | 15pgdh | -10.194 | 1 |
| `CHEMBL95563` | 15pgdh | -10.191 | 1 |
| `CHEMBL106713` | 15pgdh | -10.18 | 9 |
| `CHEMBL96045` | 15pgdh | -10.178 | 2 |
| `CHEMBL115993` | 15pgdh | -10.175 | 2 |
| `CHEMBL115692` | 15pgdh | -10.169 | 5 |
| `CHEMBL3318023` | 15pgdh | -10.157 | 13 |
| `CHEMBL105112` | 15pgdh | -10.155 | 4 |
| `CHEMBL3318024` | 15pgdh | -10.147 | 22 |
| `CHEMBL95923` | 15pgdh | -10.145 | 2 |
| `CHEMBL121634` | 15pgdh | -10.139 | 3 |
| `CHEMBL113125` | 15pgdh | -10.122 | 1 |
| `CHEMBL95876` | 15pgdh | -10.116 | 1 |
| `CHEMBL117779` | 15pgdh | -10.101 | 2 |
| `CHEMBL109916` | 15pgdh | -10.099 | 2 |
| `CHEMBL112537` | 15pgdh | -10.095 | 2 |
| `CHEMBL95875` | 15pgdh | -10.087 | 1 |
| `CHEMBL123174` | 15pgdh | -10.069 | 3 |
| `CHEMBL125343` | nlrp3 | -10.065 | 3 |
| `CHEMBL99479` | 15pgdh | -10.057 | 1 |
| `CHEMBL3318026` | 15pgdh | -10.056 | 15 |
| `CHEMBL98915` | 15pgdh | -10.041 | 1 |
| `CHEMBL103112` | 15pgdh | -10.034 | 2 |
| `CHEMBL114724` | 15pgdh | -10.033 | 2 |
| `CHEMBL114705` | 15pgdh | -10.031 | 2 |
| `CHEMBL102229` | 15pgdh | -10.03 | 3 |
| `CHEMBL114199` | 15pgdh | -10.002 | 2 |
| `CHEMBL3318660` | 15pgdh | -9.995 | 2 |
| `CHEMBL104440` | 15pgdh | -9.99 | 4 |
| `CHEMBL3318566` | 15pgdh | -9.987 | 1 |
| `CHEMBL118283` | 15pgdh | -9.98 | 5 |
| `CHEMBL113811` | nlrp3 | -9.976 | 6 |
| `CHEMBL124921` | 15pgdh | -9.964 | 1 |
| `CHEMBL118393` | 15pgdh | -9.963 | 3 |
| `CHEMBL122668` | 15pgdh | -9.96 | 2 |
| `CHEMBL3317617` | 15pgdh | -9.954 | 9 |
| `CHEMBL115077` | 15pgdh | -9.951 | 7 |
| `CHEMBL123537` | 15pgdh | -9.949 | 3 |
| `CHEMBL114895` | 15pgdh | -9.944 | 1 |
| `CHEMBL102990` | 15pgdh | -9.929 | 5 |
| `CHEMBL116731` | nlrp3 | -9.925 | 3 |
| `CHEMBL100380` | 15pgdh | -9.924 | 1 |
| `CHEMBL99467` | 15pgdh | -9.919 | 1 |
| `CHEMBL3317529` | 15pgdh | -9.915 | 17 |
| `CHEMBL106927` | 15pgdh | -9.913 | 3 |
| `CHEMBL115061` | nlrp3 | -9.907 | 3 |
| `CHEMBL100379` | 15pgdh | -9.906 | 14 |
| `CHEMBL3318413` | 15pgdh | -9.901 | 1 |
| `CHEMBL105213` | 15pgdh | -9.892 | 3 |
| `CHEMBL3318544` | 15pgdh | -9.891 | 1 |
| `CHEMBL99379` | 15pgdh | -9.89 | 5 |
| `CHEMBL105173` | 15pgdh | -9.89 | 2 |
| `CHEMBL95864` | 15pgdh | -9.875 | 1 |
| `CHEMBL125268` | 15pgdh | -9.863 | 2 |
| `CHEMBL95782` | 15pgdh | -9.858 | 2 |
| `CHEMBL114661` | 15pgdh | -9.854 | 67 |
| `CHEMBL119730` | 15pgdh | -9.851 | 2 |
| `CHEMBL117993` | 15pgdh | -9.849 | 73 |
| `CHEMBL117674` | 15pgdh | -9.838 | 9 |
| `CHEMBL3347469` | 15pgdh | -9.826 | 2 |
| `CHEMBL122125` | 15pgdh | -9.825 | 4 |
| `CHEMBL110499` | 15pgdh | -9.809 | 5 |
| `CHEMBL116633` | 15pgdh | -9.808 | 1 |
| `CHEMBL95040` | 15pgdh | -9.806 | 3 |
| `CHEMBL115022` | 15pgdh | -9.8 | 73 |
| `CHEMBL99437` | 15pgdh | -9.799 | 1 |
| `CHEMBL101108` | 15pgdh | -9.795 | 5 |
| `CHEMBL120132` | 15pgdh | -9.793 | 12 |
| `CHEMBL107412` | 15pgdh | -9.793 | 3 |
| `CHEMBL95326` | nlrp3 | -9.79 | 3 |
| `CHEMBL126064` | 15pgdh | -9.784 | 2 |
| `CHEMBL117309` | nlrp3 | -9.778 | 1 |
| `CHEMBL3318651` | 15pgdh | -9.777 | 2 |
| `CHEMBL120853` | 15pgdh | -9.776 | 2 |
| `CHEMBL94669` | nlrp3 | -9.774 | 1 |
| `CHEMBL121069` | 15pgdh | -9.771 | 4 |
| `CHEMBL108500` | 15pgdh | -9.77 | 2 |
| `CHEMBL107561` | 15pgdh | -9.77 | 1 |
| `CHEMBL118866` | 15pgdh | -9.768 | 7 |
| `CHEMBL111358` | 15pgdh | -9.768 | 4 |
| `CHEMBL122970` | 15pgdh | -9.755 | 1 |
| `CHEMBL3317853` | nlrp3 | -9.75 | 3 |
| `CHEMBL113771` | 15pgdh | -9.749 | 3 |
| `CHEMBL105504` | 15pgdh | -9.741 | 2 |
| `CHEMBL114984` | nlrp3 | -9.727 | 1 |
| `CHEMBL109835` | nlrp3 | -9.713 | 2 |
| `CHEMBL94506` | nlrp3 | -9.709 | 1 |
| `CHEMBL95791` | nlrp3 | -9.701 | 1 |
| `CHEMBL116188` | nlrp3 | -9.7 | 7 |
| `CHEMBL115444` | nlrp3 | -9.689 | 21 |
| `CHEMBL115112` | nlrp3 | -9.681 | 5 |
| `CHEMBL95562` | nlrp3 | -9.675 | 1 |
| `CHEMBL104227` | nlrp3 | -9.668 | 15 |
| `CHEMBL114299` | nlrp3 | -9.649 | 2 |
| `CHEMBL115076` | nlrp3 | -9.648 | 10 |
| `CHEMBL96711` | nlrp3 | -9.633 | 8 |
| `CHEMBL111105` | nlrp3 | -9.601 | 2 |
| `CHEMBL95277` | nlrp3 | -9.595 | 6 |
| `CHEMBL3318713` | nlrp3 | -9.591 | 5 |
| `CHEMBL114671` | nlrp3 | -9.585 | 1 |
| `CHEMBL117674` | nlrp3 | -9.579 | 9 |
| `CHEMBL123764` | nlrp3 | -9.553 | 1 |
| `CHEMBL118595` | nlrp3 | -9.546 | 29 |
| `CHEMBL108386` | nlrp3 | -9.546 | 2 |
| `CHEMBL116224` | nlrp3 | -9.54 | 3 |
| `CHEMBL105153` | nlrp3 | -9.518 | 2 |
| `CHEMBL126717` | nlrp3 | -9.512 | 3 |
| `CHEMBL97000` | nlrp3 | -9.496 | 1 |
| `CHEMBL115903` | nlrp3 | -9.492 | 1 |
| `CHEMBL114963` | nlrp3 | -9.489 | 2 |
| `CHEMBL97053` | nlrp3 | -9.485 | 1 |
| `CHEMBL95864` | nlrp3 | -9.481 | 1 |
| `CHEMBL97850` | nlrp3 | -9.48 | 1 |
| `CHEMBL101990` | nlrp3 | -9.473 | 10 |
| `CHEMBL115284` | nlrp3 | -9.47 | 5 |
| `CHEMBL107864` | nlrp3 | -9.466 | 2 |
| `CHEMBL97031` | nlrp3 | -9.463 | 1 |
| `CHEMBL119291` | nlrp3 | -9.463 | 2 |
| `CHEMBL114816` | nlrp3 | -9.447 | 2 |
| `CHEMBL97906` | nlrp3 | -9.438 | 1 |
| `CHEMBL118220` | nlrp3 | -9.432 | 2 |
| `CHEMBL1076205` | nlrp3 | -9.418 | 1 |
| `CHEMBL101642` | nlrp3 | -9.415 | 3 |
| `CHEMBL126371` | nlrp3 | -9.414 | 3 |
| `CHEMBL94475` | nlrp3 | -9.407 | 1 |
| `CHEMBL104763` | nlrp3 | -9.403 | 15 |
| `CHEMBL97595` | nlrp3 | -9.403 | 2 |
| `CHEMBL96705` | nlrp3 | -9.402 | 1 |
| `CHEMBL94476` | nlrp3 | -9.394 | 1 |
| `CHEMBL111007` | nlrp3 | -9.37 | 2 |
| `CHEMBL96722` | nlrp3 | -9.364 | 1 |
| `CHEMBL3317849` | nlrp3 | -9.355 | 3 |
| `CHEMBL123663` | nlrp3 | -9.354 | 1 |
| `CHEMBL94090` | nlrp3 | -9.354 | 8 |
| `CHEMBL96483` | nlrp3 | -9.354 | 1 |
| `CHEMBL118660` | nlrp3 | -9.338 | 2 |
| `CHEMBL115282` | nlrp3 | -9.336 | 4 |
| `CHEMBL3317850` | nlrp3 | -9.332 | 3 |
| `CHEMBL107317` | nlrp3 | -9.319 | 15 |
| `CHEMBL111725` | nlrp3 | -9.318 | 2 |
| `CHEMBL108156` | nlrp3 | -9.317 | 3 |
| `CHEMBL95958` | nlrp3 | -9.314 | 1 |
| `CHEMBL116553` | nlrp3 | -9.285 | 5 |
| `CHEMBL103877` | nlrp3 | -9.27 | 1 |
| `CHEMBL126158` | nlrp3 | -9.268 | 1 |
| `CHEMBL114536` | nlrp3 | -9.259 | 3 |
| `CHEMBL113750` | nlrp3 | -9.246 | 3 |

## Hors-cibles les plus frequents

- D(4) dopamine receptor : **12** candidat(s)
- Substance-K receptor : **10** candidat(s)
- 3-oxo-5-alpha-steroid 4-dehydrogenase 2 : **9** candidat(s)
- 5-hydroxytryptamine receptor 2A : **7** candidat(s)
- ? : **6** candidat(s)
- 5-hydroxytryptamine receptor 1A : **6** candidat(s)
- Adrenergic receptor alpha-2 : **5** candidat(s)
- Delta-type opioid receptor : **5** candidat(s)
- Unchecked : **3** candidat(s)
- Polyunsaturated fatty acid 5-lipoxygenase : **3** candidat(s)
- Mu-type opioid receptor : **3** candidat(s)
- Progesterone receptor : **3** candidat(s)
- 3-oxo-5-alpha-steroid 4-dehydrogenase 1 : **2** candidat(s)
- Vesicular acetylcholine transporter : **2** candidat(s)
- Alpha-1A adrenergic receptor : **2** candidat(s)

