<!-- task_key=generics_evidence_audit:rasagiline | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Rasagiline — Translational Longevity & Off-Label Audit

**Disclaimer:** Prescription-only (rx: true) physician-discussion summary ONLY. Not personal dosing, prescribing, or self-medication advice.

## 1. Verdict: TIER_3 (brain)

Rasagiline is an off-patent, selective, irreversible MAO-B inhibitor approved for idiopathic Parkinson disease (PD; early monotherapy or levodopa adjunct). Symptomatic PD efficacy is robust, but durable disease modification and longevity benefits are **unproven**:
- **Healthy aging / mortality RCTs:** None exist in PubMed.
- **PD disease modification:** Mixed in ADAGIO (1 mg/d positive; 2 mg/d failed) and **negative** in the 3-yr open-label follow-up.
- **Non-PD / cognition:** Negative primaries in PD-MCI, MSA-P, and ALS; small Phase 2 FDG-PET signal in mild-moderate Alzheimer disease (AD) without ADAS-cog gain.
- **Safety:** Well tolerated when screened, yet subject to strict MAOI/opioid/serotonergic, CYP1A2, and hepatic constraints plus melanoma vigilance.

## 2. PubMed-Verified Clinical Evidence

| Study | Design (n) | Observed Regimen | Key Outcome | PMID |
| :--- | :--- | :--- | :--- | :--- |
| TEMPO (2002) | Early PD, 26 wk (404) | 1 or 2 mg/d | UPDRS: -4.20 (1 mg), -3.56 (2 mg), P<0.001 | 12470183 |
| TEMPO Ext (2009) | Open-label, 3.6 yr (306) | Rasagiline + care | UPDRS diff 2.5 (P=0.021; open-label bias) | 19086083 |
| PRESTO (2005) | PD off-time, 26 wk (472) | 0.5 or 1 mg/d | Off-time vs pbo: -0.94 h (1 mg), -0.49 h | 15710852 |
| LARGO (2005) | PD off-time, 18 wk (687) | 1 mg/d vs entacap. | Off-time: -1.18 vs -1.2 vs -0.4 h pbo (p=0.0001) | 15766996 |
| ADAGIO (2009) | Delayed-start, 72 wk (1176) | 1 or 2 mg/d | 1 mg met 3 endpoints (P=0.02); **2 mg failed** (P=0.60) | 19776408 |
| ADAGIO F/U (2016) | 3-yr ext. (683) | 1 mg/d + PD care | **No lasting benefit**; falls 35.7%, cog. decline 33.1% | 27431201 |
| Chang Meta (2022) | Early PD RCTs | 1 vs 2 mg/d | 1 mg UPDRS I (-0.33), II (-0.87), III (-2.41) | 35546511 |
| PD-MCI (2016) | PD+MCI, 24 wk (170) | 1 mg/d | **Neg.** SCOPA-COG (0.8, P=0.22; MoCA P=0.84) | 27030249 |
| AD Ph2 (2021) | Mild-mod AD, 24 wk (50) | 1 mg/d | FDG-PET (P<0.023-0.041), QoL (P<0.04); no ADAS-cog | 33614888 |
| MSA-P (2015) | MSA-P, 48 wk (174) | 1 mg/d | **Neg.** UMSARS (-0.60; 95% CI -3.68-2.47; p=0.70) | 25498732 |
| ALS (2019) | ALS, 12 mo (80+177 hist.) | 2 mg/d | **Neg.** ALSFRS-R slope; no target engagement | 30192007 |

## 3. PK, Hepatic Clearance & Interactions

Per FDA Azilect label and NCBI LiverTox (NBK547919, PMID 31643254):
- **PK/PD:** Linear oral PK (1-10 mg); t1/2 ~3 h, while irreversible MAO-B inhibition persists until enzyme resynthesis.
- **Clearance:** Primarily hepatic **CYP1A2**. Strong CYP1A2 inhibitors (e.g., ciprofloxacin) markedly raise exposure (label cap: 0.5 mg/d).
- **Hepatic impairment:** Mild (Child-Pugh 5-6): caution, max 0.5 mg/d. Moderate-severe (Child-Pugh 7-15): avoid/contraindicated; stop if progressing from mild.
- **LiverTox:** Low rate of transient enzyme elevations; no clinically apparent acute liver injury.

## 4. Safety, Contraindications & Lab Monitoring

- **Contraindications:** Other MAOIs (14-day washout), meperidine, tramadol, methadone, propoxyphene, dextromethorphan, St. John's wort, cyclobenzaprine. Avoid SSRIs, SNRIs, TCAs, triazolopyridines (serotonin syndrome).
- **Tyramine:** Routine strict restriction unnecessary at selective MAO-B doses (0.5-1 mg/d); avoid excessive loads (>150 mg).
- **CV/falls:** Monitor seated/standing BP (hypertension exacerbation, orthostatic hypotension/falls).
- **Melanoma:** Medicare cohort (PMID 35224798; 23,708 vs 96,552 APD initiators): adjusted HR 1.37 (95% CI 1.14-1.65) with dose/duration pattern, alongside higher pre-entry dermatologist visits/biopsies and nonmelanoma skin cancer (crude IRR 1.44; 95% CI 1.35-1.54), supporting probable surveillance bias; periodic skin checks advised.
- **Labs:** Baseline/periodic LFTs (AST/ALT/bilirubin for Child-Pugh staging) and BP/orthostatics. Label mandates no drug-specific HbA1c, lipid, eGFR, or K+ monitoring beyond routine preventive care.

## 5. Off-Label Status

Off-label for longevity, cognition, AD, MSA, or ALS. Absent healthy-aging RCTs, failed long-term disease-modification replication, and strict DDI hazards keep rasagiline at **TIER_3 (Exploratory / Doctor-Discussion Only)**.

```json
{
  "id": "rasagiline",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Rasagiline",
  "name_en": "Rasagiline",
  "subtitle_fr": "Inhibiteur sélectif et irréversible de la MAO-B — hors AMM longévité, synthèse de discussion médicale uniquement",
  "subtitle_en": "Selective irreversible MAO-B inhibitor — off-label for longevity, doctor-discussion summary only",
  "verdict_fr": "TIER 3 — Exploratoire / Preuve longévité absente (aucun ECR chez le sujet sain)",
  "verdict_en": "TIER 3 — Exploratory / No Healthy-Longevity RCT Evidence",
  "profile_fr": "La rasagiline est un inhibiteur sélectif et irréversible de la monoamine oxydase B (MAO-B), générique sur ordonnance indiqué exclusivement dans la maladie de Parkinson idiopathique (monothérapie précoce ou adjuvant à la lévodopa). Son utilisation éventuelle à visée de neuroprotection générale ou de longévité est strictement hors AMM. L’intérêt translationnel repose sur la réduction du catabolisme dopaminergique et des hypothèses précliniques de neuroprotection mitochondriale, mais aucune étude randomisée n’a démontré un allongement de la durée de vie en bonne santé ni une réduction de mortalité chez l’adulte sans maladie neurodégénérative. Toute évaluation relève exclusivement d’une discussion avec un médecin (aucune recommandation d’automédication).",
  "profile_en": "Rasagiline is an off-patent, prescription-only selective and irreversible monoamine oxidase-B (MAO-B) inhibitor approved exclusively for idiopathic Parkinson disease (early monotherapy or adjunct to levodopa). Any consideration for broader neuroprotection or longevity is strictly off-label. Translational interest centers on preserving striatal dopamine metabolism and preclinical mitochondrial/anti-apoptotic hypotheses, yet no randomized controlled trial has demonstrated lifespan extension, healthspan gains, or mortality reduction in adults without neurodegenerative disease. This summary is strictly for physician discussion and provides no personal dosing or self-medication advice.",
  "dose_form_fr": "Formulations orales génériques (mésylate de rasagiline) sur ordonnance uniquement (comprimés de 0,5 mg et 1 mg). Schémas observés exclusivement dans les essais cliniques publiés — à ne jamais interpréter comme une posologie personnelle : dans la maladie de Parkinson précoce, 1 mg ou 2 mg/jour une fois par jour (TEMPO, ADAGIO) ; en adjuvant à la lévodopa, 1 mg/jour (LARGO) ; dans la démence d’Alzheimer légère à modérée (phase 2) et le déficit cognitif léger parkinsonien (PD-MCI), 1 mg/jour pendant 24 semaines ; dans l’atrophie multisystématisée (MSA-P), 1 mg/jour pendant 48 semaines. Toute décision thérapeutique relève uniquement du médecin prescripteur.",
  "dose_form_en": "Prescription-only oral generic tablets (rasagiline mesylate; 0.5 mg and 1 mg strengths). Strictly observed published clinical trial regimens (NOT personal dosing recommendations): 1 mg or 2 mg once daily in early Parkinson disease (TEMPO, ADAGIO); 1 mg once daily adjunct to levodopa in motor fluctuations (LARGO); 1 mg once daily for 24 weeks in mild-to-moderate Alzheimer disease (Phase 2 POC) and Parkinson mild cognitive impairment (PD-MCI); and 1 mg once daily for 48 weeks in parkinsonian multiple system atrophy (MSA-P). All prescribing decisions belong solely to a licensed physician.",
  "safety_fr": "Contre-indications majeures (risque de syndrome sérotoninergique ou de crise hypertensive) : autres inhibiteurs de la MAO (délai de sevrage de 14 jours), mépéridine, tramadol, méthadone, dextrométhorphane, millepertuis, cyclobenzaprine ; association généralement déconseillée aux ISRS, IRSN et tricycliques. Aux doses sélectives MAO-B (0,5–1 mg/j), aucune restriction alimentaire stricte en tyramine n’est requise, mais éviter les excès (>150 mg). Surveillance clinique : pression artérielle (hypertension exacerbée ou hypotension orthostatique/chutes), examen dermatologique régulier (cohorte Medicare, PMID 35224798 : HR ajusté mélanome 1,37, IC95 % 1,14–1,65, avec biais de surveillance probable), et fonction hépatique. Aucun suivi spécifique glycémique (HbA1c), lipidique, eGFR ou kaliémie n’est imposé par la notice, hors bilan gériatrique habituel.",
  "safety_en": "Major contraindications (serotonin syndrome or hypertensive crisis risk): other MAO inhibitors (14-day washout), meperidine, tramadol, methadone, propoxyphene, dextromethorphan, St. John’s wort, and cyclobenzaprine; concomitant SSRIs, SNRIs, and TCAs should generally be avoided. At selective MAO-B regimens (0.5–1 mg/day), routine dietary tyramine restriction is unnecessary, though excessive intake (>150 mg) should be avoided. Monitoring: blood pressure (exacerbated hypertension and orthostatic hypotension/falls), periodic skin checks (Medicare cohort, PMID 35224798: melanoma adjusted HR 1.37, 95% CI 1.14–1.65, likely partly surveillance bias), and liver function. Standard HbA1c, lipid, eGFR, or K+ panels are not mandated by the label beyond routine preventive care.",
  "human_evidence_fr": "Efficacité symptomatique robuste dans la maladie de Parkinson : TEMPO (PMID 12470183, n=404, 26 sem.) améliore l’UPDRS total de -4,20 (1 mg) et -3,56 (2 mg) vs placebo (P<0,001) ; LARGO (PMID 15766996, n=687, 18 sem.) réduit le temps off (-1,18 h vs -0,4 h placebo, p=0,0001). En revanche, la modification de la maladie reste non démontrée : dans ADAGIO (PMID 19776408, n=1176, 72 sem.), 1 mg/j atteint les 3 critères hiérarchiques mais 2 mg/j échoue (P=0,60), et le suivi ouvert à 3 ans (PMID 27431201, n=683) ne retrouve aucun bénéfice persistant. Échecs cognitifs ou neuroprotecteurs : PD-MCI négatif (PMID 27030249, n=170, SCOPA-COG P=0,22), MSA-P négatif (PMID 25498732, n=174, UMSARS p=0,70). Dans l’Alzheimer léger à modéré (PMID 33614888, n=50, 24 sem.), gain FDG-PET fronto-striatal sans effet ADAS-cog. Aucun ECR de longévité saine.",
  "human_evidence_en": "Strong symptomatic efficacy in Parkinson disease: TEMPO (PMID 12470183, n=404, 26 wk) improved total UPDRS by -4.20 (1 mg) and -3.56 (2 mg) vs placebo (P<0.001); LARGO (PMID 15766996, n=687, 18 wk) reduced daily off-time (-1.18 h vs -0.4 h placebo, p=0.0001). Disease modification remains unproven: in ADAGIO (PMID 19776408, n=1176, 72 wk), 1 mg/day met all 3 hierarchical endpoints but 2 mg/day failed (P=0.60), and the 3-year follow-up (PMID 27431201, n=683) showed no enduring early-start advantage. Neuroprotection trials outside PD symptoms were negative: PD-MCI (PMID 27030249, n=170, SCOPA-COG P=0.22) and MSA-P (PMID 25498732, n=174, UMSARS p=0.70). Phase 2 Alzheimer POC (PMID 33614888, n=50, 24 wk) improved regional FDG-PET and QoL but not ADAS-cog. Zero healthy-aging or mortality RCTs exist.",
  "pk_liver_fr": "Pharmacocinétique linéaire entre 1 mg et 10 mg par voie orale ; demi-vie terminale moyenne d’environ 3 heures, mais inhibition pharmacodynamique de la MAO-B prolongée car liaison irréversible (nécessitant la resynthèse enzymatique). Métabolisme quasi intégralement hépatique, principalement via le CYP1A2 avant excrétion. Les inhibiteurs puissants du CYP1A2 (ex. ciprofloxacine) majorent fortement l’exposition (plafond réglementaire de 0,5 mg/j dans la notice FDA). Insuffisance hépatique légère (Child-Pugh 5–6) : prudence et plafond à 0,5 mg/j ; modérée à sévère (Child-Pugh 7–15) : contre-indiquée/à éviter, arrêt si progression. Selon NCBI LiverTox (NBK547919), faibles élévations transitoires des transaminases et aucun cas documenté d’atteinte hépatique aiguë cliniquement apparente.",
  "pk_liver_en": "Linear oral pharmacokinetics across 1 mg to 10 mg; mean terminal half-life is approximately 3 hours, while functional MAO-B inhibition persists much longer due to irreversible binding requiring de novo enzyme resynthesis. Eliminated almost exclusively via hepatic metabolism, primarily CYP1A2. Potent CYP1A2 inhibitors (e.g., ciprofloxacin) markedly raise plasma exposure (FDA label caps dose at 0.5 mg/day). Hepatic impairment: mild (Child-Pugh 5–6) requires caution and a 0.5 mg/day maximum; moderate to severe (Child-Pugh 7–15) must be avoided/is contraindicated, discontinuing if mild progresses to moderate. Per NCBI LiverTox (NBK547919), rasagiline is linked to a low rate of transient serum enzyme elevations without clinically apparent acute liver injury.",
  "pmids": [
    "12470183",
    "15766996",
    "19776408",
    "27431201",
    "27030249",
    "33614888",
    "25498732",
    "35224798"
  ],
  "refs": [
    {
      "label": "ADAGIO (Olanow et al., NEJM 2009) — PubMed 19776408",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19776408/"
    },
    {
      "label": "ADAGIO Follow-Up (Rascol et al., Mov Disord 2016) — PubMed 27431201",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27431201/"
    },
    {
      "label": "TEMPO Early PD RCT (2002) — PubMed 12470183",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12470183/"
    },
    {
      "label": "AD Phase 2 POC (Matthews et al., 2021) — PubMed 33614888",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33614888/"
    },
    {
      "label": "Melanoma Cohort (Johannes et al., 2022) — PubMed 35224798",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35224798/"
    },
    {
      "label": "NCBI LiverTox: Rasagiline (NBK547919)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547919/"
    }
  ]
}
```