<!-- task_key=generics_evidence_audit:moclobemide_late_life_depression_with_cognitive_decline | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Moclobemide (Late-Life Depression With Cognitive Decline) — Evidence Audit

**Verdict: `TIER_3` | Category: `brain` | Rx-only (`rx: true`) — Doctor-Discussion Summary Only**

Audit of **moclobemide**, a reversible, selective MAO-A inhibitor (RIMA), for **late-life depression with cognitive decline**. Strictly a physician-discussion summary — **never** personal dosing or self-medication advice.

### 1. Verdict Rationale (`TIER_3`)
RCTs support moclobemide for **depressive symptoms** in older adults with cognitive decline or dementia without anticholinergic worsening. Yet **zero human RCTs** show slowed neurodegeneration, dementia prevention, healthspan extension, or mortality reduction. Pivotal trials lasted only **6–7 weeks**, cognitive gains (SCAG Factor 1) likely reflect affective relief, and meta-analysis shows attenuated antidepressant efficacy at age ≥65 y.

### 2. Landmark Human Evidence
- **Roth et al., 1996 (*Br J Psychiatry*, PMID `8837903`, n = 694):** 42-day RCT comparing observed regimen **400 mg/d** vs placebo in DSM-III dementia+depression (n = 511) or MDE+cognitive decline (n = 183). HAM-D (17/24-item) improved vs placebo (P = 0.001 each); SCAG Factor 1 improved (P = 0.005; P = 0.02) without decline. Tolerance excellent/good: 88% vs 92%; no dietary restrictions, tyramine reactions, or vital/ECG/lab shifts.
- **Nair et al., 1995 (*J Affect Disord*, PMID `7714303`, n = 109):** 7-week RCT (>60 y, MDD): **400 mg/d** moclobemide vs **75 mg/d** nortriptyline vs placebo. Remission: **23%**, **33%**, **11%**; fewer anticholinergic/orthostatic events vs nortriptyline.
- **Amrein et al., 1997 (*Can J Psychiatry*, PMID `9469236`):** Pooled ≥60 y overview: **50%–55%** response, ~90% good/very good tolerability, more AE-free patients vs TCAs/SSRIs (P < 0.01), fewer anticholinergics vs TCAs (P < 0.001), 3× less nausea vs SSRIs (P < 0.01).
- **Tedeschini et al., 2011 (*J Clin Psychiatry*, PMID `22244025`):** Meta-analysis (74 MDD RCTs, 15 late-life; search included moclobemide): efficacious at ≥55 y (P < 0.0001; Q22 = 67.302, P < 0.001), **non-significant at ≥65 y (P = 0.265)**.
- **Chiuccariello et al., 2015 (*Int J Neuropsychopharmacol*, PMID `26316187`):** 6-week `[11C]harmine` PET: brain MAO-A occupancy **74.23±8.32%** at 300–600 mg/d (n = 11) and **83.75±5.52%** at 900–1200 mg/d (n = 9) vs 86.82±6.89% with phenelzine 45–60 mg/d (n = 4).
- **Jung et al., 2026 (*Br J Clin Pharmacol*, PMID `41531184`):** 15-hospital OMOP-CDM cohort (2003–2023): SSRIs raised 180-d hyponatremia (<135 mmol/L; HR 1.18, 95% CI 1.01–1.38; ≥60 y: HR 1.29, 1.06–1.57). Pooled "other" agents including moclobemide (n = 11,322) showed HR 0.90 (0.77–1.06); moclobemide was not isolated.

### 3. Observed Trial Regimens (No Personal Dosing Advice)
Acute MDD/elderly RCTs typically used **300–600 mg/d in 2–3 divided oral doses** (400 mg/d in Roth 1996, Nair 1995); social phobia trials used 600–900 mg/d (`12595913`). At 450–600 mg b.i.d. (`9860107`), i.v. tyramine sensitivity rose 3–4× (meal tyramine >50 mg unsafe at 600 mg b.i.d.).

### 4. PK, Hepatic Clearance & Safety
Complete **hepatic metabolism**, high first-pass effect, short half-life (24-h switch window), ~100% repeat-dose bioavailability (`8582117`, `12595913`). Clearance drops in week 1 (~60% at high-dose 8-d dosing, `9860107`) then stabilizes. **Renal disease/age** have little impact; **liver disease markedly cuts clearance** (`8582117`). CYP2C19 substrate; inhibits CYP2C19/2D6/1A2; cimetidine slows clearance. Fatal massive monotherapy overdose reported (498 mg/L blood, ~33 g gastric; `15013171`).

### 5. Off-Label Status, Contraindications & Monitoring
- **Status:** **Not FDA-approved** (unavailable in US). Licensed in several EU countries, UK, Canada, Australia for **major depressive episodes** (and social phobia where labeled). **Off-label** for cognitive decline alone, dementia modification, or longevity.
- **Contraindications:** Hypersensitivity, acute confusional states, phaeochromocytoma; co-use with **SSRIs, SNRIs, TCAs/clomipramine, other MAOIs (selegiline), linezolid, triptans, pethidine, tramadol, dextropropoxyphene, dextromethorphan, or bupropion** (**serotonin syndrome**).
- **Lab Monitoring to Discuss:** **Hepatic panel (AST/ALT, bilirubin, albumin)**; **Na+/K+** (≥60 y); **eGFR**; baseline **ECG** and **orthostatic BP**; routine **HbA1c/lipids**; full Rx/OTC reconciliation; mood/cognitive scales.

```json
{
  "id": "moclobemide_late_life_depression_with_cognitive",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Moclobémide (dépression tardive avec déclin cognitif)",
  "name_en": "Moclobemide (Late-Life Depression With Cognitive Decline)",
  "subtitle_fr": "RIMA réversible — essais courts dans la dépression âgée ; aucune preuve de longévité",
  "subtitle_en": "Reversible MAO-A inhibitor — short late-life depression RCTs; no longevity proof",
  "verdict_fr": "TIER 3 : essais randomisés courts positifs sur l'humeur et la cognition fonctionnelle chez le sujet âgé déprimé (6–7 semaines), sans preuve de neuroprotection durable ni de longévité. Non approuvé FDA ; hors AMM pour le déclin cognitif isolé.",
  "verdict_en": "TIER 3: positive short-term RCTs for mood and functional cognition in depressed older adults (6–7 weeks), but no evidence of durable neuroprotection or longevity. Not FDA-approved; off-label for isolated cognitive decline.",
  "profile_fr": "Le moclobémide est un inhibiteur réversible et sélectif de la monoamine oxydase A (RIMA), sur ordonnance uniquement. Il augmente la disponibilité synaptique de la sérotonine, de la noradrénaline et de la dopamine sans les effets anticholinergiques marqués des tricycliques ni la restriction tyraminique stricte des IMAO irréversibles. Il n'est pas approuvé par la FDA américaine, mais commercialisé dans plusieurs pays d'Europe, au Royaume-Uni, au Canada et en Australie pour les épisodes dépressifs majeurs (et parfois la phobie sociale). Toute utilisation visant la prévention du déclin cognitif ou la longévité est strictement hors AMM.",
  "profile_en": "Moclobemide is a prescription-only reversible, selective inhibitor of monoamine oxidase A (RIMA). It increases synaptic serotonin, norepinephrine, and dopamine availability without the heavy anticholinergic burden of tricyclics or the strict dietary tyramine restrictions of irreversible MAOIs. It is not FDA-approved in the United States, but is licensed across several European countries, the UK, Canada, and Australia for major depressive episodes (and social phobia in selected formulations). Any use targeting cognitive-decline prevention, dementia modification, or longevity is strictly off-label and investigational.",
  "dose_form_fr": "Synthèse destinée au dialogue médical uniquement — aucun conseil de posologie personnelle. Voie orale (comprimés dans les pays autorisés). Schémas observés dans les essais cliniques : dans la dépression majeure et chez le sujet âgé, les études publiaient le plus souvent 300 à 600 mg/jour répartis en 2 à 3 prises, notamment 400 mg/jour dans Roth 1996 (42 jours) et Nair 1995 (7 semaines). Des essais en phobie sociale ont exploré 600 à 900 mg/jour, et la TEP a documenté une occupation MAO-A de 74 % (300–600 mg/j) à 84 % (900–1200 mg/j). Au-delà de 900 mg/j, la sensibilité à la tyramine augmente.",
  "dose_form_en": "Doctor-discussion summary only — never personal dosing advice. Oral formulation (tablets in licensed jurisdictions). Observed trial regimens: acute MDD and geriatric RCTs typically evaluated 300–600 mg/day divided across 2–3 doses, specifically 400 mg/day in Roth 1996 (42 days) and Nair 1995 (7 weeks). Social phobia studies explored 600–900 mg/day, while human PET imaging showed 74% brain MAO-A occupancy at 300–600 mg/day and 84% at 900–1200 mg/day. Tyramine pressor sensitivity becomes clinically relevant above 900 mg/day.",
  "safety_fr": "Contre-indications majeures : hypersensibilité, états confusionnels aigus, phéochromocytome et association aux ISRS, IRSN, tricycliques (dont clomipramine), autres IMAO (sélégiline), linézolide, triptans, péthidine, tramadol, dextropropoxyphène, dextrométhorphane ou bupropion (risque vital de syndrome sérotoninergique). Effets fréquents : insomnie, vertiges, nausées. Des surdosages massifs fatals isolés sont rapportés malgré une toxicité historique moindre que les tricycliques. Suivi médical à discuter : bilan hépatique (ASAT/ALAT, bilirubine), natrémie et kaliémie (surtout ≥60 ans), DFGe, ECG et tension orthostatique, HbA1c/lipides de routine gériatrique et revue complète des interactions.",
  "safety_en": "Major contraindications: hypersensitivity, acute confusional states, phaeochromocytoma, and co-administration with SSRIs, SNRIs, TCAs (including clomipramine), other MAOIs (selegiline), linezolid, triptans, pethidine (meperidine), tramadol, dextropropoxyphene, dextromethorphan, or bupropion (potentially fatal serotonin syndrome). Common effects: insomnia, dizziness, nausea. Rare fatal massive single-drug overdoses have been reported despite lower toxicity than TCAs. Monitoring to discuss with a physician: liver panel (AST/ALT, bilirubin), Na+ and K+ (especially ≥60 y), eGFR, ECG, orthostatic blood pressure, routine geriatric HbA1c/lipids, and full interaction review.",
  "human_evidence_fr": "Roth 1996 (PMID 8837903, n=694, 42 j) : moclobémide 400 mg/j vs placebo chez des seniors avec démence+dépression (n=511) ou dépression+déclin cognitif (n=183). Amélioration HAM-D (P=0,001 dans les deux groupes) et SCAG Facteur 1 (P=0,005 et P=0,02), tolérance bonne/excellente à 88 % vs 92 %, sans réaction tyraminique ni anomalie biologique. Nair 1995 (n=109, 7 sem.) : rémission 23 % vs 33 % (nortriptyline) et 11 % (placebo), moins d'effets anticholinergiques. Amrein 1997 : réponse 50–55 % chez les ≥60 ans. Limite majeure : méta-analyse Tedeschini 2011 négative chez les ≥65 ans (P=0,265) et zéro essai de prévention de la démence ou de mortalité.",
  "human_evidence_en": "Roth 1996 (PMID 8837903, n=694, 42 d): moclobemide 400 mg/d vs placebo in older adults with dementia+depression (n=511) or depression+cognitive decline (n=183). Improved HAM-D (P=0.001 both groups) and SCAG Factor 1 (P=0.005 and P=0.02); excellent/good tolerance in 88% vs 92%, with no tyramine reactions or lab shifts. Nair 1995 (n=109, 7 wk): remission 23% vs 33% (nortriptyline) and 11% (placebo), with fewer anticholinergic events. Amrein 1997: 50–55% response (≥60 y). Key limits: Tedeschini 2011 meta-analysis was non-significant at ≥65 y (P=0.265); zero dementia-prevention or mortality RCTs exist.",
  "pk_liver_fr": "Absorption orale rapide et biodisponibilité proche de 100 % après prises répétées, malgré un fort effet de premier passage hépatique. Métabolisme hépatique complet ; la clairance baisse durant la première semaine (jusqu'à ~60 % à fortes doses sur 8 j, PMID 9860107) puis se stabilise. Demi-vie courte facilitant un relais sous 24 h. Substrat du CYP2C19 et inhibiteur des CYP2C19, CYP2D6 et CYP1A2 ; la cimétidine freine son élimination. Âge avancé et insuffisance rénale ont peu d'effet, mais l'insuffisance hépatique réduit fortement la clairance et impose un ajustement médical. Cohorte OMOP 2026 (PMID 41531184) : aucun sur-risque d'hyponatrémie dans la classe groupée incluant le moclobémide (HR 0,90).",
  "pk_liver_en": "Rapid oral absorption with bioavailability nearing 100% on multiple dosing despite high hepatic first-pass extraction. Complete hepatic metabolism; clearance falls during week 1 (~60% on high-dose 8-day dosing, PMID 9860107) then stabilizes. Short half-life enables switching within 24 hours. CYP2C19 substrate and inhibitor of CYP2C19, CYP2D6, and CYP1A2; cimetidine inhibits clearance. Advanced age and renal impairment have minimal impact, whereas liver disease dramatically reduces clearance and requires physician adjustment. 2026 OMOP cohort (PMID 41531184): no excess hyponatremia signal in the pooled 'other' group containing moclobemide (HR 0.90).",
  "pmids": [
    "8837903",
    "7714303",
    "9469236",
    "22244025",
    "26316187",
    "8582117",
    "12595913",
    "41531184"
  ],
  "refs": [
    {
      "label": "Roth et al., Br J Psychiatry 1996 (PMID 8837903)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8837903/"
    },
    {
      "label": "Nair et al., J Affect Disord 1995 (PMID 7714303)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7714303/"
    },
    {
      "label": "Amrein et al., Can J Psychiatry 1997 (PMID 9469236)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9469236/"
    },
    {
      "label": "Tedeschini et al., J Clin Psychiatry 2011 (PMID 22244025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22244025/"
    },
    {
      "label": "Mayersohn, Clin Pharmacokinet 1995 (PMID 8582117)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8582117/"
    },
    {
      "label": "Jung et al., Br J Clin Pharmacol 2026 (PMID 41531184)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41531184/"
    }
  ]
}
```