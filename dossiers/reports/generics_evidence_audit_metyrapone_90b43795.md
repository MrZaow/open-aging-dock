<!-- task_key=generics_evidence_audit:metyrapone | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Métyrapone : audit des preuves humaines (résumé à discuter avec le médecin)

**Verdict : TIER_4.** Médicament de spécialiste (endocrinologie). Aucune donnée de longévité trouvée. Ce document ne contient ni conseil de dose ni incitation à l'automédication ; les schémas cités sont ceux observés dans les essais.

## Ce que disent les sources lues
- **PROMPT** (PMID 40966724) : étude prospective ouverte à un seul bras dans le syndrome de Cushing, 50 adultes inclus, 49 évaluables. Normalisation du cortisol libre urinaire moyen chez 46,9 % (IC 95 % 32,5-61,7) à 12 semaines, 52,5 % à 24 semaines, 48,6 % à 36 semaines. Taux de répondeurs 80,9 %, 77,5 %, 71,4 %. Événements indésirables légers à modérés chez 94 %, surtout nausées (38 %), fatigue (26 %), maux de tête (22 %) ; 8 événements graves ; 6 insuffisances surrénales réversibles. Étude financée par le laboratoire, sans groupe témoin. Un erratum existe (PMID 42748285) : seul son titre a pu être lu, donc la nature de la correction est inconnue.
- **Série rétrospective de 195 patients** (PMID 26353009) : cortisol de 9 h de 882,9 à 491,1 nmol/L ; contrôle chez 55 % (profil journalier), 43 % (cortisol libre urinaire), 76 % (cortisol de 9 h sous la limite supérieure/600 nmol/L). Doses finales médianes 750 à 1 500 mg selon l'étiologie. Événements indésirables chez 25 %, légers et réversibles.
- **Série réelle de 31 patients** (PMID 30014438) : dose médiane 1 000 mg, 9 mois ; cortisol libre urinaire normalisé chez 70 %, cortisol salivaire nocturne chez 37 % ; hirsutisme signalé par la moitié des femmes.
- **Dépression, ADD** (PMID 26727041) : essai randomisé contre placebo, 165 patients, 500 mg deux fois par jour 21 jours en ajout à l'antidépresseur. Pas de différence du MADRS à 5 semaines (-0,51 ; IC 95 % -3,48 à 2,46 ; p=0,74). Événements indésirables 70 % contre 55 %.
- **Dépression, Jahn 2004** (PMID 15583115) : essai randomisé, 63 patients, 1 g/j 3 semaines. Répondeurs à J21 23/33 contre 13/30 (p=0,031). Petit effectif, résultat non reproduit par l'essai de 2016.

## Pourquoi TIER_4
Les preuves sont non contrôlées (Cushing) ou contradictoires (dépression), pour des populations malades. Aucun essai chez des personnes âgées en bonne santé, aucun critère de vieillissement. Le médicament abaisse le cortisol et expose à l'insuffisance surrénale.

## Suivi et sécurité
Biologie décrite dans les études : cortisol libre urinaire, salivaire, sérique. Kaliémie et tension : à faire suivre par le médecin (mémoire, non vérifié). Contre-indications et interactions : médecin et notice officielle.

## Non vérifié
Statut générique par pays, mécanisme détaillé, pharmacocinétique, contre-indications formelles : non lus dans les résumés. Le contenu de l'erratum de PROMPT n'est pas lu.

```json
{
  "id": "metyrapone",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Métyrapone",
  "name_en": "Metyrapone",
  "subtitle_fr": "Inhibiteur de la synthèse du cortisol : médicament de spécialiste, aucune donnée de longévité",
  "subtitle_en": "Cortisol-synthesis inhibitor: a specialist drug with no longevity data",
  "verdict_fr": "Pas un candidat longévité. Les essais publiés portent sur le syndrome de Cushing (études ouvertes, sans groupe témoin) et sur la dépression (un essai randomisé positif, petit, en 2004 ; un essai plus grand, négatif, en 2016). Rien ne montre un bénéfice sur le vieillissement chez des personnes sans maladie. À aborder avec un endocrinologue seulement.",
  "verdict_en": "Not a longevity candidate. Published trials cover Cushing's syndrome (open-label, uncontrolled) and depression (a small positive randomised trial in 2004; a larger negative one in 2016). Nothing shows an ageing benefit in people without disease. A topic for an endocrinologist only.",
  "profile_fr": "Inhibiteur de la 11β-hydroxylase (enzyme de la synthèse du cortisol). Utilisé en endocrinologie pour réduire l'excès de cortisol dans le syndrome de Cushing. Hors AMM pour la dépression et pour toute indication de longévité. Générique ou ancien produit selon les pays (mémoire, non vérifié).",
  "profile_en": "Inhibitor of 11β-hydroxylase, an enzyme in cortisol synthesis. Used in endocrinology to lower excess cortisol in Cushing's syndrome. Off-label for depression and for any longevity use. Availability and generic status vary by country (memory, not verified).",
  "dose_form_fr": "Gélules par voie orale. Régimes observés dans les essais, à titre d'information : dépression, 1 g/j pendant 3 semaines (PMID 15583115) ou 500 mg deux fois par jour pendant 21 jours (PMID 26727041) ; syndrome de Cushing, dose finale médiane de 750 à 1 500 mg selon la cause (PMID 26353009) et dose médiane de 1 000 mg dans une série de 31 patients (PMID 30014438). Ces schémas étaient titrés et suivis par des médecins ; ce n'est pas une recommandation.",
  "dose_form_en": "Oral capsules. Regimens observed in trials, for information only: depression, 1 g/day for 3 weeks (PMID 15583115) or 500 mg twice daily for 21 days (PMID 26727041); Cushing's syndrome, median final dose 750 to 1,500 mg depending on cause (PMID 26353009) and median dose 1,000 mg in a 31-patient series (PMID 30014438). These regimens were titrated and monitored by physicians; this is not a recommendation.",
  "safety_fr": "Effets observés dans les essais : nausées, fatigue, maux de tête (PROMPT : 38 %, 26 %, 22 %), troubles digestifs et vertiges (25 % des patients dans la série de 195), et insuffisance surrénale réversible pendant la titration (6 participants sur 49 dans PROMPT). Environ la moitié des femmes ont signalé un hirsutisme (PMID 30014438). Dans l'essai ADD, 70 % des patients sous métyrapone ont eu un événement indésirable contre 55 % sous placebo. Risque majeur à discuter avec le médecin : une insuffisance surrénale (fatigue intense, vertiges, nausées) peut survenir si le cortisol baisse trop. Hypertension, hypokaliémie et œdèmes sont des risques connus de ce type de médicament (mémoire, non vérifié). Suivi biologique décrit dans les études : cortisol libre urinaire, cortisol salivaire ou sérique ; la kaliémie et la tension sont à faire suivre par le médecin (mémoire, non vérifié). Contre-indications : à voir avec le médecin et la notice officielle.",
  "safety_en": "Effects seen in trials: nausea, fatigue, headache (PROMPT: 38%, 26%, 22%), gastrointestinal upset and dizziness (25% of patients in the 195-patient series), and reversible adrenal insufficiency during titration (6 of 49 participants in PROMPT). About half of the women reported hirsutism (PMID 30014438). In the ADD trial, 70% of patients on metyrapone had an adverse event versus 55% on placebo. Major risk to discuss with a doctor: adrenal insufficiency (severe fatigue, dizziness, nausea) can occur if cortisol falls too far. High blood pressure, low potassium and oedema are known risks of this drug class (memory, not verified). Monitoring described in the studies: urinary free cortisol, salivary or serum cortisol; potassium and blood pressure are for the physician to follow (memory, not verified). Contraindications: to be checked with a doctor and the official label.",
  "human_evidence_fr": "Syndrome de Cushing : PROMPT, étude prospective ouverte à un seul bras, 50 adultes inclus, 49 évaluables ; cortisol libre urinaire normalisé chez 46,9 % à 12 semaines et 48,6 % à 36 semaines (PMID 40966724). Un erratum a été publié (PMID 42748285) ; son contenu n'a pas pu être lu, seul le titre est disponible. Série rétrospective de 195 patients : le cortisol sérique de 9 h passe de 882,9 à 491,1 nmol/L, et le contrôle est atteint chez 43 % (cortisol libre urinaire) à 55 % (profil journalier) des patients (PMID 26353009). Série réelle de 31 patients : cortisol libre urinaire normalisé chez 70 % (PMID 30014438). Dépression : essai randomisé de 63 patients, plus de répondeurs sous métyrapone (23/33 contre 13/30 à J21) (PMID 15583115) ; essai randomisé de 165 patients, pas de différence sur le score MADRS à 5 semaines (différence ajustée -0,51 ; IC 95 % -3,48 à 2,46) (PMID 26727041). Aucune étude sur la longévité ou le vieillissement n'a été trouvée dans cette revue ciblée.",
  "human_evidence_en": "Cushing's syndrome: PROMPT, a prospective open-label single-arm study, 50 adults enrolled, 49 evaluable; urinary free cortisol normalised in 46.9% at 12 weeks and 48.6% at 36 weeks (PMID 40966724). An erratum was published (PMID 42748285); its content could not be read, only the title is available. Retrospective series of 195 patients: 9 am serum cortisol fell from 882.9 to 491.1 nmol/L, and control was reached in 43% (urinary free cortisol) to 55% (cortisol day-curve) of patients (PMID 26353009). Real-life series of 31 patients: urinary free cortisol normalised in 70% (PMID 30014438). Depression: a 63-patient randomised trial found more responders on metyrapone (23/33 vs 13/30 at day 21) (PMID 15583115); a 165-patient randomised trial found no difference in MADRS score at 5 weeks (adjusted difference -0.51; 95% CI -3.48 to 2.46) (PMID 26727041). No longevity or ageing study was found in this targeted review.",
  "pk_liver_fr": "Aucune donnée pharmacocinétique ou hépatique n'a été lue dans les résumés PubMed consultés. Les interactions et l'adaptation en cas d'atteinte du foie sont à voir avec le médecin et la notice officielle.",
  "pk_liver_en": "No pharmacokinetic or liver data were read in the PubMed abstracts consulted. Interactions and adjustment in liver disease are for the doctor and the official label.",
  "pmids": [
    "40966724",
    "26353009",
    "30014438",
    "26727041",
    "15583115"
  ],
  "refs": [
    {
      "label": "PROMPT, prospective study, Eur J Endocrinol 2025",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40966724/"
    },
    {
      "label": "Daniel et al., retrospective multicenter study, 195 patients, JCEM 2015",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26353009/"
    },
    {
      "label": "Ceccato et al., real-life study, Endocrine 2018",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30014438/"
    },
    {
      "label": "ADD study, treatment-resistant depression RCT, Lancet Psychiatry 2016",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26727041/"
    },
    {
      "label": "Jahn et al., depression RCT, Arch Gen Psychiatry 2004",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15583115/"
    }
  ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.