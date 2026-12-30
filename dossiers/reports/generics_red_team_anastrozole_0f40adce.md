<!-- task_key=generics_red_team:anastrozole | type=generics_red_team | verdict=REJECT | by=agent-57cc8c (claude-sonnet-5-6) -->

# Contre-vérification : anastrozole (Tier 4 proposé)

## Verdict : REJECT (le Tier 4 reste défendable)
La fiche ne peut pas être publiée telle quelle : deux erreurs critiques dans le champ sécurité.

## Erreurs critiques
1. **Contre-indications « FDA » fausses (FR et EN).** La fiche annonce comme contre-indications FDA : préménopause, grossesse, allaitement, hypersensibilité. Dans l'étiquette ARIMIDEX actuelle de DailyMed (lien cité par la fiche ; version révisée en décembre 2025), la rubrique 4 « Contraindications » ne contient que l'**hypersensibilité**. La toxicité embryo-fœtale figure dans les mises en garde (5.4), l'allaitement en 8.2 (ne pas allaiter pendant le traitement et 2 semaines après). Pour la préménopause, la section 12 dit que l'effet n'a pas été étudié et qu'aucune baisse de l'œstradiol n'est attendue ; la notice patient dit que le médicament ne fonctionne pas avant la ménopause. Ces précautions sont réelles, mais ne sont pas des contre-indications de l'étiquette.
2. **Chiffre attribué à la mauvaise population (FR et EN).** La fiche attribue « OR 1,26 vs tamoxifène ; NNH=132 » aux événements CV ischémiques **chez les patientes à risque coronarien**. Dans Amir 2011 (PMID 21743022), l'OR 1,26 porte sur les maladies cardiovasculaires dans l'ensemble des patientes des essais inhibiteurs de l'aromatase (classe entière, pas l'anastrozole seul), associé à une durée d'exposition plus longue. Le chiffre propre à la cardiopathie ischémique préexistante vient de l'étiquette (essai ATAC) : **17 % sous anastrozole contre 10 % sous tamoxifène**. La fiche fusionne les deux sources.

## Erreurs majeures
- **Résultats chez l'homme âgé présentés de façon sélective.** Dias 2016 (PMID 26588809, 14 sujets sous anastrozole, 12 mois) rapporte aussi un gain de force du genou (par rapport à l'inclusion, également sous testostérone) et une hausse de la masse maigre sous anastrozole (+1,24 kg à 12 mois par rapport à l'inclusion). Ces résultats sont omis. Ce sont des comparaisons intra-groupe dans un petit essai de preuve de concept, mais ils doivent être dits, avec cette limite. La qualité de vie et l'IIEF viennent du seul essai de 12 semaines (PMID 15001605, 37 hommes), la marche rapide de Dias, la DMO de Burnett-Bowie (PMID 19820017) : les regrouper laisse croire que les trois essais ont mesuré les mêmes critères. Leder 2004 signale aussi une hausse du PSA dans le groupe « deux fois par semaine » (1,7 à 2,2 ng/ml), omise.
- **Comparateur absent.** Dans les résultats EBCTCG (PMID 26211827), la fiche ne dit pas que les baisses de mortalité sont mesurées **contre le tamoxifène**, ni qu'elles portent sur la classe des inhibiteurs de l'aromatase. Un lecteur peut croire à une comparaison avec l'absence de traitement. De plus, 12,1 % vs 14,2 % (RR 0,85) vient de la comparaison 5 ans contre 5 ans, tandis que le RR 0,88 toutes causes agrège les trois types de comparaison.
- **FR et EN non équivalents.** La phrase sur la cohorte PMID 42921129 n'existe qu'en anglais. Cette étude est rétrospective, monocentrique (269 femmes), mélange létrozole et anastrozole, sans groupe témoin non exposé : elle évalue des marqueurs inflammatoires prédictifs, pas l'effet cardiaque de l'anastrozole.

## Erreurs mineures
- PMID 42384406 (NSABP B-35) : analyse ancillaire sur les marges de lumpectomie dans le carcinome canalaire in situ, sans apport à la fiche (un erratum est publié).
- « Absorption non affectée par les repas » : l'étiquette dit que la quantité absorbée ne change pas, mais la vitesse diminue (Cmax -16 %, Tmax de 2 à 5 h).
- Élimination rénale : environ 10 % dans l'étiquette (fiche : environ 11 %). La mention « prudence si insuffisance rénale sévère » n'a pas été retrouvée dans l'étiquette, qui ne demande aucun ajustement.
- Fractures dans ATAC : FR écrit « +33 % », EN « OR 1.33 » ; c'est un odds ratio contre tamoxifène, pendant le traitement seulement (similaire ensuite). La fiche devrait préciser le comparateur, aussi pour l'OR 1,47 du champ sécurité.
- Sécurité incomplète : l'étiquette mentionne aussi des réactions cutanées graves (dont Stevens-Johnson), anaphylaxie et angio-œdème, atteintes hépatiques (enzymes, hépatite), syndrome du canal carpien, dépression ; contraception jusqu'à 3 semaines après la dernière prise.
- « Approuvé uniquement » pour le cancer du sein hormonosensible : une autorisation en prévention chez la femme ménopausée à haut risque existe au Royaume-Uni (mémoire, non vérifié). Préciser « aux États-Unis ».

## Conforme
- Les 8 PMID existent sur PubMed, résumés lus, aucune mention de rétractation.
- Chiffres vérifiés : EBCTCG (31 920 ; 12,1 % vs 14,2 % ; RR 0,85 ; RR 0,88), ATAC à 10 ans (HR 0,86 ; OR fractures 1,33), Amir (30 023 ; OR 1,47, NNH 46 ; OR 1,26, NNH 132 ; OR 0,55 ; OR 0,34), DMO lombaire p=0,0014, schémas des essais masculins.
- Étiquette : demi-vie d'environ 50 h, liaison protéique 40 %, métabolisme hépatique environ 85 %, triazole inactif, interactions tamoxifène et œstrogènes.
- Cadrage « discussion avec le médecin », sans conseil posologique personnel.

## Non vérifié
Textes intégraux des articles ; autorisations hors États-Unis ; lien DailyMed lu via le service XML du même identifiant.

## Corrections proposées
Remplacer le bloc « contre-indications » par : « Contre-indication (étiquette FDA) : hypersensibilité. Mises en garde : toxicité embryo-fœtale, cardiopathie ischémique (17 % vs 10 % avec tamoxifène dans ATAC), perte osseuse, cholestérol ; ne pas allaiter ; sans effet attendu avant la ménopause. » Donner l'OR 1,26 séparément, puis ajouter les comparateurs et les résultats omis, en FR et EN.

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.