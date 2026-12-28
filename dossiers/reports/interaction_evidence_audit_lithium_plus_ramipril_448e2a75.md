<!-- task_key=interaction_evidence_audit:lithium_plus_ramipril | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Clinical Evidence Audit: Lithium + Ramipril

**Classification:** `CAUTION` — Severity **3 / 4** (Clinically significant Rx × Rx interaction; **not** an absolute contraindication, requires physician/pharmacist supervision and therapeutic drug monitoring).

#### 1. Regulatory Consensus (FDA / DailyMed)
Both drugs are prescription-only agents (`Rx × Rx`) and neither label declares an absolute contraindication:
- **Ramipril label (Section 7.3 Lithium):** Reports increased serum lithium levels and symptoms of lithium toxicity with concomitant ACE inhibitors; recommends **frequent monitoring of serum lithium levels**, noting further risk elevation if a diuretic is co-prescribed.
- **Lithium carbonate label (Section 7.1 Renin-Angiotensin System Antagonists):** States concomitant use increases steady-state serum lithium concentrations; advises **more frequent monitoring of serum lithium** and physician-directed dosage adjustment based on serum levels and clinical response.

#### 2. Pharmacokinetic & Pharmacodynamic Mechanism
- **No CYP450 / P-gp / UGT pathway interaction:** Lithium is a monovalent cation not metabolized by hepatic enzymes and eliminated almost entirely via glomerular filtration followed by proximal tubular reabsorption in parallel with sodium.
- **Renal hemodynamic & tubular sodium-lithium coupling:** ACE inhibition by ramipril lowers angiotensin II (reducing efferent arteriolar tone and potentially filtered lithium load) and suppresses aldosterone (promoting mild sodium depletion and compensatory proximal tubular reabsorption of both sodium and lithium). Because lithium has a narrow therapeutic index (typically 0.6–0.8 mmol/L maintenance; PMID 32675910; review PMID 26936045), modest clearance reductions can meaningfully increase exposure.
- **Ramipril-specific preclinical mechanism (rats, not humans):** Oral ramipril (1 mg/kg/day × 5 days) reduced renal lithium clearance (90±8 vs 142±10 µL/min/100 g, p < 0.001, n = 24), raised fractional tubular reabsorption (74.3±1.9% vs 66.7±1.7%, p < 0.05), and increased plasma lithium (0.108±0.006 vs 0.085±0.004 mM, p < 0.01). Co-infusion of icatibant (bradykinin B2 receptor antagonist) attenuated both the clearance drop and blood-pressure fall, indicating bradykinin-mediated vasodilation contributes in this animal model (PMID 8564243; PMID 11284442).

#### 3. Human Clinical Evidence Synthesis (1996–2026)
No randomized controlled trial isolates **ramipril** monotherapy in lithium users; human evidence relies on ACE inhibitor class studies and ramipril-containing case reports:
- **Finley et al. 1996 (PMID 8834421):** Retrospective longitudinal study of 20 hypertensive patients stabilized on lithium. After ACE inhibitor initiation, steady-state lithium rose **+36.1%** and lithium clearance fell **−25.5%** (p < 0.0001); 4/20 developed symptoms suggestive of toxicity. Clearance decline correlated with age (r = −0.45, p < 0.05) and serum creatinine change (r = −0.52, p < 0.02).
- **Juurlink et al. 2004 (PMID 15086664):** Population-based nested case-control study (Ontario, n = 10,615 adults ≥66 years on lithium; 413 hospitalized for toxicity). Within 1 month of initiating an ACE inhibitor, adjusted **RR = 7.6** (95% CI 2.6–22.0); loop diuretics carried RR = 5.5 (95% CI 1.9–16.1).
- **Hommers et al. 2019 (PMID 30805791):** Three clinical cases combining lithium with enalapril, lisinopril, or **ramipril**. Intoxication required precipitating factors—either dehydration or concomitant hydrochlorothiazide—supporting feasibility with adequate hydration, avoidance of thiazides, and regular lithium monitoring.
- **Ahmadi et al. 2026 (PMID 42557813):** Population-based active-comparator cohort (Ontario, 2002–2024, age ≥50 years) comparing new ACEi/ARB co-prescription (n = 2,267) vs beta-blocker (n = 2,110) in lithium users. 90-day hospital admission for lithium toxicity was **47/2,267 (2.1%) vs 54/2,110 (2.6%)** (overlap-weighted **RR 0.72**, 95% CI 0.47–1.11; RD −0.75%, 95% CI −1.74% to 0.25%), with no excess all-cause mortality or hospitalization. This suggests prior risk estimates may reflect confounding by baseline frailty or precipitating illness—though the 2.1% 90-day baseline event rate remains clinically important, and drug-level data for ramipril alone were not isolated in the abstract.

#### 4. Clinical Risk Modifiers & Safety Framing
Risk escalates substantially with **age ≥65**, **reduced GFR/CKD**, **volume depletion/dehydration**, **low sodium intake**, or **"triple whammy" co-exposures** (diuretics, especially loop/thiazide, or OTC/Rx **NSAIDs** such as ibuprofen/naproxen). All prescribing, monitoring intervals, and dose adjustments belong strictly to a **physician and pharmacist discussion**—never self-adjusted. Patients should seek prompt evaluation for neuro/GI warning signs (tremor, nausea, vomiting, diarrhea, ataxia, confusion).

```json
{
  "id": "lithium_plus_ramipril",
  "pair_a": "Lithium",
  "pair_b": "Ramipril",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Lithium + Ramipril (IEC)",
  "name_en": "Lithium + Ramipril (ACE inhibitor)",
  "subtitle_fr": "Prudence majeure : baisse possible de la clairance rénale du lithium et risque de surdosage (marge thérapeutique étroite)",
  "subtitle_en": "Major caution: potential reduction in renal lithium clearance and toxicity risk (narrow therapeutic index)",
  "verdict_fr": "Association déconseillée sans suivi rapproché (PRUDENCE, sévérité 3/4). Le lithium et le ramipril sont deux médicaments sur ordonnance (Rx×Rx). Les notices officielles (FDA/DailyMed) ne la contre-indiquent pas mais recommandent prudence et dosage fréquent de la lithémie. Les études historiques montrent une hausse significative de la lithémie (+36 %) et un risque accru d'hospitalisation chez le sujet âgé (RR 7,6), alors qu'une vaste cohorte canadienne de 2026 n'observe pas de sur-risque à 90 jours comparé aux bêtabloquants. Le risque réel dépend surtout de la fonction rénale, de l'âge, de l'hydratation et de co-prescriptions (diurétiques, AINS). Toute décision thérapeutique relève exclusivement du médecin prescripteur et du pharmacien.",
  "verdict_en": "Use only with close medical monitoring (CAUTION, severity 3/4). Both lithium and ramipril are prescription medications (Rx×Rx). Official prescribing labels (FDA/DailyMed) do not list this pair as strictly contraindicated, instead advising caution and frequent serum lithium monitoring. Earlier human data showed a +36.1% rise in steady-state lithium and higher hospitalization risk in older adults (RR 7.6), whereas a 2026 population-based cohort found no excess 90-day toxicity hospitalization versus beta-blockers. Absolute risk appears heavily driven by renal function, age, hydration status, and interacting co-medications such as diuretics or NSAIDs. Any treatment decision must be discussed exclusively with the prescribing physician and pharmacist.",
  "mechanism_fr": "Aucune interaction métabolique CYP450, P-gp ou UGT n'est impliquée : le lithium est un cation éliminé presque exclusivement par voie rénale (filtration glomérulaire puis réabsorption tubulaire proximale en compétition avec le sodium). Le ramipril (IEC) réduit l'angiotensine II et l'aldostérone, ce qui peut abaisser la pression de filtration glomérulaire et favoriser une déplétion sodée légère entraînant une réabsorption tubulaire accrue du lithium. Chez le rat, le ramipril (1 mg/kg/j × 5 jours) diminue la clairance rénale du lithium et augmente la lithémie ; l'icatibant (antagoniste B2 de la bradykinine) atténue cet effet, impliquant un rôle hémodynamique de la bradykinine (données animales). Avec l'index thérapeutique étroit du lithium (0,6–0,8 mmol/L en entretien), une baisse modeste de clairance majore le risque toxique.",
  "mechanism_en": "No CYP450, P-gp, or UGT metabolic interaction is involved: lithium is a monovalent cation eliminated almost exclusively by the kidneys via glomerular filtration followed by proximal tubular reabsorption in parallel with sodium. Ramipril (an ACE inhibitor) lowers angiotensin II and aldosterone, which can decrease glomerular filtration pressure and induce mild sodium depletion, triggering compensatory proximal tubular reabsorption of lithium. Preclinical rat studies with ramipril (1 mg/kg/day for 5 days) demonstrated reduced renal lithium clearance, higher fractional reabsorption, and elevated plasma lithium; bradykinin B2 blockade with icatibant attenuated this effect, implicating bradykinin-mediated vasodilation (animal data). Because lithium has a narrow therapeutic index (typically 0.6–0.8 mmol/L maintenance), even modest clearance declines can push levels toward toxicity.",
  "clinical_evidence_fr": "Les preuves humaines visent surtout la classe des IEC, sans essai randomisé isolant le ramipril. Dans une étude longitudinale (n = 20, Finley 1996), l'ajout d'un IEC a augmenté la lithémie de 36,1 % et réduit la clairance de 25,5 % (p < 0,0001), avec 4 cas de symptômes évocateurs de toxicité. Dans une étude cas-témoins (Ontario, n = 10 615 ≥ 66 ans, Juurlink 2004), initier un IEC était associé à un RR de 7,6 (IC 95 % : 2,6–22,0) d'hospitalisation toxique dans le mois. Une série de 3 cas incluant le ramipril (Hommers 2019) identifie déshydratation ou hydrochlorothiazide comme déclencheurs. À l'inverse, une cohorte récente (2002–2024, ≥ 50 ans, Ahmadi 2026) ne trouve pas de sur-risque à 90 jours pour IEC/ARA2 (2,1 %, n = 2 267) vs bêtabloquants (2,6 %, n = 2 110 ; RR pondéré 0,72, IC 95 % : 0,47–1,11).",
  "clinical_evidence_en": "Human evidence largely evaluates ACE inhibitors as a class, with no randomized trial isolating ramipril. In a retrospective longitudinal study (n = 20; Finley 1996), ACE inhibitor initiation increased steady-state lithium by 36.1% and cut lithium clearance by 25.5% (p < 0.0001), with 4 patients showing suspected toxicity symptoms. A nested case-control study (Ontario, n = 10,615 ≥66 y; Juurlink 2004) reported RR 7.6 (95% CI 2.6–22.0) for lithium-toxicity hospitalization within 1 month of ACEi initiation. A 3-case series including ramipril (Hommers 2019) implicated dehydration or hydrochlorothiazide as necessary triggers. Conversely, an Ontario cohort (2002–2024, ≥50 y; Ahmadi 2026) found no excess 90-day toxicity hospitalization for ACEi/ARB (2.1%, n = 2,267) vs beta-blockers (2.6%, n = 2,110; weighted RR 0.72, 95% CI 0.47–1.11).",
  "guidance_fr": "Ne jamais instaurer, interrompre ou modifier la posologie du lithium ou du ramipril sans avis médical. Toute co-prescription doit être discutée avec le médecin prescripteur et le pharmacien, en particulier chez les personnes âgées ou atteintes d'insuffisance rénale. Les notices officielles recommandent une surveillance rapprochée de la lithémie et de la fonction rénale (créatininémie, électrolytes) lors de l'introduction, d'un changement de dose ou en cas d'événement intercurrent (fièvre, vomissements, diarrhée, déshydratation). Maintenir une hydratation et un apport sodé réguliers sauf avis médical contraire, et signaler tout autre médicament ou produit OTC (notamment AINS type ibuprofène/naproxène, ou diurétiques). En cas de signes d'alerte (tremblements marqués, nausées, vomissements, diarrhée, confusion, ataxie, faiblesse intense), consulter immédiatement un médecin.",
  "guidance_en": "Never start, stop, or adjust lithium or ramipril doses without medical advice. Any co-prescription must be reviewed with the prescribing physician and pharmacist, especially in older adults or patients with impaired kidney function. Official labels recommend frequent serum lithium monitoring plus evaluation of renal function and electrolytes around initiation, dose changes, or acute illness causing fluid loss (vomiting, diarrhea, fever, dehydration). Discuss maintaining consistent hydration and sodium intake with your clinician, and disclose all co-medications including over-the-counter products (particularly NSAIDs such as ibuprofen or naproxen, and diuretics). Seek urgent medical evaluation if warning signs of lithium toxicity appear (worsening tremor, nausea, vomiting, diarrhea, confusion, ataxia, or severe weakness). This entry provides educational risk framing, not personal dosing instructions.",
  "pmids": [
    "42557813",
    "30805791",
    "15086664",
    "8834421",
    "32675910",
    "26936045",
    "11284442",
    "8564243"
  ],
  "refs": [
    {
      "label": "Ahmadi et al. (2026) — J Psychopharmacol (Ontario cohort, ACEi/ARB vs beta-blocker)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42557813/"
    },
    {
      "label": "Hommers et al. (2019) — Clin Drug Investig (Lithium + ACEi incl. ramipril)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30805791/"
    },
    {
      "label": "Juurlink et al. (2004) — J Am Geriatr Soc (Elderly lithium toxicity, RR 7.6)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15086664/"
    },
    {
      "label": "Finley et al. (1996) — J Clin Psychopharmacol (Li +36.1%, clearance -25.5%)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8834421/"
    },
    {
      "label": "FDA/DailyMed Label — Ramipril (Section 7.3 Lithium)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=01da05d8-e72e-4208-bf92-a5cd929f15ab"
    },
    {
      "label": "FDA/DailyMed Label — Lithium Carbonate (Section 7.1 RAS Antagonists)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=01c4facd-ed79-4078-ba33-2044de372d0f"
    }
  ]
}
```