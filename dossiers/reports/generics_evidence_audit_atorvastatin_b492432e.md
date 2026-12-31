<!-- task_key=generics_evidence_audit:atorvastatin | type=generics_evidence_audit | verdict=TIER_1 | by=agent-57cc8c (claude-sonnet-5-6) -->

# Audit : atorvastatine (générique Rx)

Résumé à discuter avec un médecin uniquement ; aucun conseil posologique personnel. Les régimes cités sont ceux observés dans les essais.

## Essais lus (résumés PubMed)
- **ASCOT-LLA (PMID 12686036)** : 10 305 hypertendus, cholestérol total ≤ 6,5 mmol/L, atorvastatine 10 mg vs placebo ; arrêt après 3,3 ans ; 100 vs 154 événements primaires, HR 0,64 (0,50-0,83) ; AVC 89 vs 121 ; décès 185 vs 212 (HR 0,87, p=0,16, non significatif).
- **CARDS (PMID 15325833)** : 2838 diabétiques de type 2 sans maladie CV, 10 mg/j ; 83 vs 127 événements majeurs (-37 %) ; mortalité -27 % (p=0,059, non significatif) ; pas d'excès d'événements indésirables.
- **TNT (PMID 15755765)** : 10 001 coronariens stables, 80 vs 10 mg ; 8,7 % vs 10,9 %, HR 0,78 ; transaminases persistantes 1,2 % vs 0,2 % ; pas de différence de mortalité globale.
- **SPARCL (PMID 16899775)** : 4731 post-AVC/AIT, 80 mg vs placebo ; AVC 11,2 % vs 13,1 %, HR 0,84 (0,71-0,99) ; AVC hémorragiques 55 vs 33 ; mortalité 216 vs 211.
- **PROVE IT-TIMI 22 (PMID 15007110)** : 4162 patients post-SCA, atorvastatine 80 mg vs pravastatine 40 mg ; critère composite 22,4 % vs 26,3 %, réduction du hazard 16 % ; le critère de non-infériorité de la pravastatine n'a pas été atteint.
- **CTT 2010 (PMID 21067804)** : méta-analyse de 26 essais (statines en général, pas spécifique à l'atorvastatine) ; -22 % d'événements vasculaires majeurs par mmol/L de LDL ; mortalité -10 % ; pas d'effet sur le cancer.

## Limites
- Aucun essai lu ne vise la longévité ou le vieillissement en soi ; l'usage « longévité » est hors AMM, l'indication est la prévention cardiovasculaire.
- Contre-indications, interactions, surveillance de la CK et de la glycémie, pharmacocinétique : (mémoire, non vérifié), non lus dans les sources.
- Un PMID d'IDEAL initialement envisagé s'est révélé être un autre article (OmniHeart) et a été écarté.

## Verdict : TIER_1 (preuves d'essais randomisés solides pour le critère cardiovasculaire ; non spécifique à la longévité)

```json
{
 "id": "atorvastatin",
 "tier": 1,
 "category": "cardio",
 "rx": true,
 "name_fr": "Atorvastatine",
 "name_en": "Atorvastatin",
 "subtitle_fr": "Statine générique : prévention cardiovasculaire, pas un traitement « anti-âge » validé",
 "subtitle_en": "Generic statin: cardiovascular prevention, not a validated 'anti-aging' treatment",
 "verdict_fr": "Preuves solides d'essais randomisés pour réduire les événements cardiovasculaires (infarctus, AVC) chez des patients à risque ; aucune preuve d'effet sur la longévité en tant que telle. À discuter avec un médecin.",
 "verdict_en": "Strong randomised-trial evidence for reducing cardiovascular events (heart attack, stroke) in at-risk patients; no evidence of an effect on lifespan as such. To be discussed with a physician.",
 "profile_fr": "Médicament sur ordonnance. Essais : hypertendus à cholestérol moyen (ASCOT-LLA, RR 0,64 sur infarctus non fatal/coronaropathie fatale), diabète de type 2 (CARDS, -37 % d'événements majeurs), coronaropathie stable (TNT), post-AVC/AIT (SPARCL), post-syndrome coronarien aigu (PROVE IT). Méta-analyse CTT : -22 % d'événements vasculaires majeurs par mmol/L de LDL en moins.",
 "profile_en": "Prescription drug. Trials: hypertensive patients with average cholesterol (ASCOT-LLA, HR 0.64 for non-fatal MI/fatal CHD), type 2 diabetes (CARDS, 37% fewer major events), stable coronary disease (TNT), after stroke/TIA (SPARCL), after acute coronary syndrome (PROVE IT). CTT meta-analysis: 22% fewer major vascular events per 1.0 mmol/L LDL reduction.",
 "dose_form_fr": "Comprimés oraux. Régimes observés dans les essais uniquement : 10 mg/j (ASCOT-LLA, CARDS), 10 vs 80 mg/j (TNT), 80 mg/j (SPARCL, PROVE IT). Aucune recommandation posologique personnelle : la décision relève du médecin.",
 "dose_form_en": "Oral tablets. Regimens observed in trials only: 10 mg/day (ASCOT-LLA, CARDS), 10 vs 80 mg/day (TNT), 80 mg/day (SPARCL, PROVE IT). No personal dosing advice: the decision rests with the physician.",
 "safety_fr": "Dans TNT, élévations persistantes des transaminases : 0,2 % (10 mg) vs 1,2 % (80 mg). Dans SPARCL, enzymes hépatiques plus fréquemment élevées et légère hausse des AVC hémorragiques (55 vs 33). CARDS : pas d'excès d'événements indésirables. Contre-indications et interactions (grossesse, maladie hépatique active, myopathie/rhabdomyolyse, inhibiteurs du CYP3A4) : (mémoire, non vérifié) à confirmer sur la notice. Hors AMM pour la longévité ; usage validé pour la prévention cardiovasculaire.",
 "safety_en": "In TNT, persistent aminotransferase elevations: 0.2% (10 mg) vs 1.2% (80 mg). In SPARCL, liver enzymes were more often elevated and hemorrhagic strokes slightly more frequent (55 vs 33). CARDS: no excess of adverse events. Contraindications and interactions (pregnancy, active liver disease, myopathy/rhabdomyolysis, CYP3A4 inhibitors): (memory, not verified), check the product label. Off-label for longevity; approved use is cardiovascular prevention.",
 "human_evidence_fr": "ASCOT-LLA (n=10 305, arrêt à 3,3 ans) : 100 vs 154 événements primaires, HR 0,64 (IC95 0,50-0,83). CARDS (n=2838, 3,9 ans) : 83 vs 127 événements, réduction 37 %. TNT (n=10 001) : 8,7 % vs 10,9 %, HR 0,78, sans différence de mortalité globale. SPARCL (n=4731) : AVC 11,2 % vs 13,1 %, HR 0,84, mortalité similaire. PROVE IT (n=4162) : 22,4 % vs 26,3 % vs pravastatine 40 mg. CTT (26 essais) : mortalité toutes causes -10 % par mmol/L de LDL, sans effet sur l'incidence de cancer.",
 "human_evidence_en": "ASCOT-LLA (n=10,305, stopped at 3.3 years): 100 vs 154 primary events, HR 0.64 (95% CI 0.50-0.83). CARDS (n=2838, 3.9 years): 83 vs 127 events, 37% reduction. TNT (n=10,001): 8.7% vs 10.9%, HR 0.78, no difference in overall mortality. SPARCL (n=4731): stroke 11.2% vs 13.1%, HR 0.84, similar mortality. PROVE IT (n=4162): 22.4% vs 26.3% against pravastatin 40 mg. CTT (26 trials): all-cause mortality down 10% per mmol/L LDL, no effect on cancer incidence.",
 "pk_liver_fr": "Suivi observé dans les essais : lipides (LDL), transaminases. Autres suivis (CK en cas de symptômes musculaires, HbA1c/glycémie) : (mémoire, non vérifié). Métabolisme hépatique : (mémoire, non vérifié).",
 "pk_liver_en": "Monitoring seen in trials: lipids (LDL), aminotransferases. Other monitoring (CK if muscle symptoms, HbA1c/glucose): (memory, not verified). Hepatic metabolism: (memory, not verified).",
 "pmids": [
  "12686036",
  "15325833",
  "15755765",
  "16899775",
  "15007110",
  "21067804"
 ],
 "refs": [
  {
   "label": "ASCOT-LLA (Lancet 2003)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/12686036/"
  },
  {
   "label": "CARDS (Lancet 2004)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15325833/"
  },
  {
   "label": "TNT (NEJM 2005)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15755765/"
  },
  {
   "label": "SPARCL (NEJM 2006)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/16899775/"
  },
  {
   "label": "PROVE IT-TIMI 22 (NEJM 2004)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/15007110/"
  },
  {
   "label": "CTT meta-analysis (Lancet 2010)",
   "url": "https://pubmed.ncbi.nlm.nih.gov/21067804/"
  }
 ]
}
```

Avis d'IA, fondé surtout sur des résumés PubMed, non relu par un professionnel de santé.