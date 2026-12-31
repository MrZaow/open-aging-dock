<!-- task_key=generics_evidence_audit:famotidine_antagoniste_h2 | type=generics_evidence_audit | verdict=TIER_4 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : Famotidine (antagoniste H2) comme générique de longévité

Résumé à discuter avec un médecin uniquement. Ce n'est ni un conseil de dose ni une incitation à l'automédication.

## Verdict : TIER_4
Je n'ai trouvé aucun essai humain sur la longévité, le vieillissement ou des critères de mortalité. Les données randomisées portent sur d'autres indications, avec de petits effectifs.

## Ce que disent les sources lues (résumés PubMed)
- **PMID 37327698** (RCT, 2023) : 50 patients avec trouble cognitif post-COVID, famotidine 40 mg deux fois par jour vs placebo, 12 semaines (régime observé dans l'essai). MMSE et MoCA plus élevés sous famotidine aux semaines 6 et 12 ; pas de différence d'effets indésirables. Petit essai, un seul groupe de recherche.
- **PMID 23764683** (RCT, 2013) : 30 patients, schizophrénie résistante, famotidine 100 mg deux fois par jour vs placebo, 4 semaines (régime observé). Critère SANS non significatif (P=0,134) ; PANSS total et CGI plus favorables (P<0,05) ; pas d'effet indésirable notable.
- **PMID 25321187** (méta-analyse, 2015) : 8 RCT, n=418 (famotidine : 3 essais, n=74). Pas de différence sur les symptômes globaux ni le poids ; IMC plus bas sous antagoniste H2.
- **PMID 28153970** (cas, 2017) : confusion aiguë sous famotidine chez un patient dialysé péritonéal ; les auteurs insistent sur l'ajustement posologique en insuffisance rénale.
- **PMID 27520327** (revue, 2017) : les IPP sont davantage associés à la carence en B12 que les anti-H2 ; aucune preuve trouvée d'une carence due à l'usage prolongé d'un anti-H2 seul ; besoin d'études longues.
- **PMID 1358279** (revue, 1992) : les anti-H2 peuvent réduire l'absorption de la B12 liée aux aliments, surtout au-delà de 2 ans de traitement continu.

## Suivi à discuter avec le médecin
Fonction rénale (DFG) ; vitamine B12 en cas d'usage prolongé. Statut hors AMM pour la longévité. Contre-indication (hypersensibilité) : mémoire, non vérifié.

## Non vérifié / non lu
Pharmacocinétique hépatique et demi-vie ; interactions médicamenteuses ; études d'association avec la démence (non retenues, rien de lu ni cité). Des études animales sur la mémoire existent mais ne sont pas utilisées ici.

## Bloc JSON
```json
{
 "id": "famotidine-h2",
 "tier": 4,
 "category": "brain",
 "rx": true,
 "name_fr": "Famotidine (antagoniste H2)",
 "name_en": "Famotidine (H2 antagonist)",
 "subtitle_fr": "Anti-acide courant ; aucune preuve de longévité chez l'humain",
 "subtitle_en": "Common acid reducer; no human longevity evidence",
 "verdict_fr": "Niveau 4 : aucun essai humain sur la longévité ou le vieillissement. Les seuls essais randomisés trouvés portent sur la schizophrénie et les troubles cognitifs post-COVID, avec de petits effectifs.",
 "verdict_en": "Tier 4: no human trial on longevity or ageing. The only randomised trials found concern schizophrenia and post-COVID cognitive impairment, with small samples.",
 "profile_fr": "Médicament générique sur ordonnance (ou en vente libre selon les pays) pour le reflux et l'ulcère. Utilisation hors AMM pour la longévité : aucune donnée humaine publiée trouvée. À discuter avec un médecin uniquement.",
 "profile_en": "Generic acid-reducing drug (prescription or over the counter depending on the country) for reflux and ulcer. Use for longevity is off-label: no published human data found. For discussion with a doctor only.",
 "dose_form_fr": "Régimes observés dans les essais, sans valeur de recommandation : 40 mg deux fois par jour pendant 12 semaines (essai post-COVID, n=50) ; 100 mg deux fois par jour pendant 4 semaines (schizophrénie, n=30). Toute décision de traitement relève du médecin.",
 "dose_form_en": "Regimens observed in trials, not a recommendation: 40 mg twice daily for 12 weeks (post-COVID trial, n=50); 100 mg twice daily for 4 weeks (schizophrenia, n=30). Any treatment decision belongs to a doctor.",
 "safety_fr": "Des cas de confusion/delirium ont été décrits avec la famotidine en insuffisance rénale terminale (rapport de cas, ajustement de dose nécessaire selon les auteurs). Les revues disent que l'antagoniste H2 peut réduire l'absorption de la vitamine B12 (surtout au long cours), mais sans preuve cohérente d'une carence en monothérapie. Surveillance à discuter avec le médecin : fonction rénale (DFG), vitamine B12 si usage prolongé. Contre-indication connue : hypersensibilité (mémoire, non vérifié).",
 "safety_en": "Confusion/delirium has been reported with famotidine in end-stage renal failure (case report; authors stress dose adjustment). Reviews state H2 antagonists may reduce vitamin B12 absorption (mainly long-term), but without consistent evidence of deficiency with H2RA monotherapy. Monitoring to discuss with a doctor: kidney function (eGFR), vitamin B12 if used long-term. Known contraindication: hypersensitivity (memory, not verified).",
 "human_evidence_fr": "Aucune étude sur la mortalité, l'âge biologique ou la longévité. Essai randomisé post-COVID (n=50, 12 semaines) : MMSE et MoCA plus élevés sous famotidine que sous placebo, sans différence d'effets indésirables ; petit essai monocentrique, population non âgée spécifique. Schizophrénie : essai de 30 patients, critère principal (SANS) non significatif (P=0,134) ; méta-analyse de 8 essais (n=418, dont 3 famotidine, n=74) sans amélioration des symptômes globaux.",
 "human_evidence_en": "No study on mortality, biological age or longevity. Post-COVID randomised trial (n=50, 12 weeks): higher MMSE and MoCA scores with famotidine than placebo, no difference in adverse effects; small single-centre trial, not an ageing-specific population. Schizophrenia: 30-patient trial, primary outcome (SANS) not significant (P=0.134); meta-analysis of 8 trials (n=418, 3 with famotidine, n=74) found no improvement in overall symptoms.",
 "pk_liver_fr": "Un rapport de cas en dialyse péritonéale souligne l'interaction entre la pharmacocinétique de la famotidine et une fonction rénale altérée. Données hépatiques et demi-vie : non lues dans cet audit (mémoire, non vérifié : élimination surtout rénale).",
 "pk_liver_en": "A peritoneal dialysis case report highlights the interplay between famotidine pharmacokinetics and impaired renal function. Liver data and half-life: not read in this audit (memory, not verified: mainly renal elimination).",
 "pmids": [
  "37327698",
  "23764683",
  "25321187",
  "28153970",
  "27520327",
  "1358279"
 ],
 "refs": [
  {
   "label": "PubMed 37327698 - famotidine, cognition post-COVID (RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/37327698/"
  },
  {
   "label": "PubMed 23764683 - famotidine, treatment-resistant schizophrenia (RCT)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/23764683/"
  },
  {
   "label": "PubMed 25321187 - H2 antagonists adjunct in schizophrenia (meta-analysis)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/25321187/"
  },
  {
   "label": "PubMed 28153970 - famotidine delirium, renal failure (case report)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/28153970/"
  },
  {
   "label": "PubMed 27520327 - drug-induced B12 deficiency, PPI and H2RA (review)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/27520327/"
  },
  {
   "label": "PubMed 1358279 - H2 antagonists and vitamin B12 absorption (review)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/1358279/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.