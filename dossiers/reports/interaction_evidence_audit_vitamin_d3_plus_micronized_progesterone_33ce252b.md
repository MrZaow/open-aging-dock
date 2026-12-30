<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_micronized_progesterone | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Micronized Progesterone (OTC×Rx)

**Verdict:** `NEUTRAL` | **Severity:** `1 / 4` (benign; no established clinically significant interaction)

### 1. Classification Rationale
No clinically significant pharmacokinetic (PK) or adverse pharmacodynamic (PD) interaction is documented between standard OTC vitamin D3 (cholecalciferol) and prescribed micronized progesterone. Receptor crosstalk and two small single-center acute neurotrauma trials describe preliminary synergy signals, but those inpatient regimens do not prove outpatient synergy—especially alongside negative phase 3 TBI data for progesterone alone. Classifying this pair as **NEUTRAL** avoids overstating hazard (`CAUTION`) or outpatient efficacy (`SYNERGY`).

### 2. Pharmacokinetics (CYP3A4 & Food Effect)
- **CYP3A4 metabolism:** FDA labeling for oral micronized progesterone (Prometrium) notes extensive first-pass metabolism and in vitro inhibition by ketoconazole (IC50 < 0.1 µM), suggesting CYP3A4 sensitivity of unknown clinical relevance. Active vitamin D metabolites are catabolized by CYP3A4 and can induce VDR-mediated CYP3A4 transcription experimentally (PMID 22985909).
- **Human hepatic CYP3A4 trials (null):**
  - **Mannheimer et al. (2015, PMID 25835492):** 44 adults randomized to 30,000 IU/week vitamin D3 vs placebo for 8 weeks (25(OH)D: 46±16 to 85±13 nM). The 4β-hydroxycholesterol:cholesterol ratio did not change vs placebo (−0.0010; 95% CI −0.0093 to 0.0072; p=0.80). Intestinal first-pass CYP3A4 was not excluded.
  - **Björkhem-Bergman et al. (2013, PMID 23386704):** 116 patients from a 12-month RCT of 4,000 IU/day vitamin D3 vs placebo (6-month 25(OH)D range 10–284 nM); no correlation with 4β-hydroxycholesterol.
- **Food effect:** FDA labeling notes that food increases oral micronized progesterone bioavailability versus fasting, with single daily bedtime dosing recommended to reduce drowsiness and dizziness. Vitamin D3 is typically taken with a fat-containing meal; keeping meal timing consistent—and discussing whether to separate D3 from bedtime progesterone—helps avoid variable exposure or sedation.

### 3. Pharmacodynamics & Clinical Trials
- **Immune relay (translational):** Kim (2015, PMID 25826095) reviews progesterone-induced VDR expression in T cells, proposing sequential immune regulation; clinical combination efficacy remains unproven.
- **Bone health (menopause):** In a 2-year double-blind RCT (n=132 early menopausal women; all given 1,000 mg calcium + 400 IU/day vitamin D), micronized progesterone 300 mg/day alone followed a decreasing spine BMD trend like placebo, whereas estradiol arms gained 2–4% (Liu & Muse 2005, PMID 15846228).
- **Acute neurotrauma (preliminary, non-generalizable):**
  - **Aminmansour et al. (2012, PMID 23326789):** Single-center severe TBI RCT (GCS ≤ 8; n=60, 3 arms × 20): 3-month GCS rose to 9.16±1.11 (placebo), 10.25±1.34 (progesterone), and 11.27±2.27 (combo; p=0.001); favorable GOS was 25%, 45%, and 60% (p=0.03).
  - **Aminmansour et al. (2016, PMID 26832888):** Acute traumatic SCI double-blind RCT (n=64, methylprednisolone background): IM progesterone 0.5 mg/kg BID + oral vitamin D3 5 µg/kg BID × 5 days improved 6-month ASIA motor/sensory scores vs placebo, especially within 4 hours. No progesterone-alone arm isolated synergy.
  - **Context (ProTECT III, PMID 25493974):** This large multicenter NEJM trial showed no clinical benefit of early progesterone alone in acute TBI, underscoring caution against generalizing small single-center trials.
- **Safety domains:** No shared bleeding, serotonergic, hyperkalemia, renal, or hepatic toxicity risks are established.

### 4. Clinical Safety Framing
Micronized progesterone is a prescription hormone; all decisions about combining it with OTC vitamin D3, dosing, or meal timing require **physician or pharmacist discussion only**, especially in pregnancy, hepatic impairment, or alongside CYP3A4 inhibitors/inducers.

```json
{
  "id": "vitamin_d3_plus_micronized_progesterone",
  "pair_a": "Vitamin D3",
  "pair_b": "Micronized Progesterone",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Progestérone micronisée",
  "name_en": "Vitamin D3 + Micronized Progesterone",
  "subtitle_fr": "Aucune interaction majeure établie ; synergies expérimentales en neurotraumatologie non transposables en ambulatoire",
  "subtitle_en": "No major clinical interaction established; experimental neurotrauma synergy signals unconfirmed for routine outpatient use",
  "verdict_fr": "Classification : NEUTRE (sévérité 1/4). À ce jour, aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative ni aucun risque toxique cumulatif n’est démontré entre la vitamine D3 (cholécalciférol) en vente libre à dose usuelle et la progestérone micronisée sur ordonnance. L’association est fréquemment prescrite en parallèle en endocrinologie et en ménopause sans ajustement spécifique mentionné dans la notice FDA. Quelques signaux expérimentaux de synergie immunitaire ou neuroprotectrice existent, mais restent insuffisants pour conclure à un bénéfice synergique clinique avéré en usage ambulatoire. Toute décision sur la posologie ou le moment de prise relève du médecin ou du pharmacien.",
  "verdict_en": "Classification: NEUTRAL (severity 1/4). No clinically significant pharmacokinetic or pharmacodynamic interaction and no additive toxicity have been established between standard over-the-counter vitamin D3 (cholecalciferol) and prescribed micronized progesterone. The two agents are commonly co-used in endocrine care and menopause management without specific dose-adjustment warnings in FDA prescribing information. Preliminary signals of immune crosstalk and acute neurotrauma synergy exist, yet they remain insufficient to classify routine outpatient co-administration as a proven clinical synergy. Any decision regarding dosing, formulation, or timing should be reviewed with a prescribing physician or pharmacist.",
  "mechanism_fr": "La progestérone micronisée subit un fort effet de premier passage hépatique impliquant notamment le CYP3A4, comme l’illustre l’inhibition in vitro par le kétoconazole (CI50 < 0,1 µM) citée par la notice FDA. La vitamine D active (calcitriol) est à la fois catabolisée par le CYP3A4 et capable, via le récepteur VDR, d’induire sa transcription in vitro. Toutefois, deux essais cliniques humains mesurant le biomarqueur hépatique 4β-hydroxycholestérol n’ont détecté aucune induction significative du CYP3A hépatique sous vitamine D3 (jusqu’à 4 000 UI/j ou 30 000 UI/semaine), sans exclure formellement un effet mineur sur le CYP3A4 intestinal. Sur le plan pharmacodynamique, la progestérone induit le VDR dans les lymphocytes T, suggérant un relais immunitaire, mais sans interférence sur la calcémie, la coagulation, la sérotonine ou le potassium.",
  "mechanism_en": "Oral micronized progesterone undergoes extensive first-pass metabolism involving CYP3A4, reflected by in vitro ketoconazole inhibition (IC50 < 0.1 µM) noted in FDA labeling. Active vitamin D (calcitriol) is both metabolized by CYP3A4 and capable of activating vitamin D receptor (VDR)-mediated CYP3A4 transcription experimentally. However, two human trials using the endogenous hepatic CYP3A biomarker 4β-hydroxycholesterol detected no significant hepatic CYP3A induction from vitamin D3 supplementation (4,000 IU/day or 30,000 IU/week), although minor effects on intestinal first-pass CYP3A4 remain unstudied. Pharmacodynamically, progesterone upregulates VDR expression in T cells, supporting a sequential immune relay, with no established antagonism or shared bleeding, serotonergic, potassium, renal, or hepatic toxicity pathways.",
  "clinical_evidence_fr": "Aucune étude ambulatoire n’évalue une interaction PK directe entre vitamine D3 et progestérone micronisée. Sur le CYP3A4 hépatique, deux essais randomisés ne montrent aucun effet sur le 4β-hydroxycholestérol : 30 000 UI/semaine (8 sem., n=44, p=0,80 ; PMID 25835492) et 4 000 UI/j (6 mois, n=116, aucune corrélation ; PMID 23386704). En santé osseuse ménopausique (n=132, 2 ans, Ca + 400 UI/j vit. D), la progestérone seule n’a pas freiné la perte de DMO rachidienne (PMID 15846228). En neurotraumatologie aiguë, deux petits essais monocentriques rapportent une meilleure récupération sous association : traumatisme crânien sévère (n=60 ; GOS favorable 60 % vs 45 % vs 25 %, p=0,03 ; PMID 23326789) et lésion médullaire (n=64, sans bras progestérone seule ; PMID 26832888). Or, le grand essai ProTECT III n’a pas confirmé de bénéfice de la progestérone seule dans le traumatisme crânien aigu (PMID 25493974).",
  "clinical_evidence_en": "No outpatient pharmacokinetic trial directly quantifies cholecalciferol plus oral micronized progesterone. On hepatic CYP3A4, two randomized datasets show null effects on 4β-hydroxycholesterol: 30,000 IU/week for 8 weeks (n=44, p=0.80; PMID 25835492) and 4,000 IU/day for 12 months with 6-month sampling (n=116, no correlation; PMID 23386704). In a 2-year postmenopausal bone trial (n=132, all given calcium plus 400 IU/day vitamin D), micronized progesterone alone did not prevent lumbar BMD loss (PMID 15846228). In acute inpatient neurotrauma, two small single-center RCTs reported improved recovery with combination therapy: severe TBI (n=60; favorable GOS 60% vs 45% vs 25%, p=0.03; PMID 23326789) and spinal cord injury (n=64, lacking a progesterone-alone arm; PMID 26832888). However, the large multicenter ProTECT III trial showed no benefit of early progesterone alone in acute TBI (PMID 25493974).",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien uniquement (aucun conseil posologique individuel). La progestérone micronisée étant un médicament sur ordonnance, toute introduction, modification ou association avec de la vitamine D3 doit être validée par le prescripteur ou le pharmacien, en particulier en cas de grossesse, d’insuffisance hépatique, d’hypercalcémie ou de traitement concomitant modulant le CYP3A4. Point pratique sur l’alimentation : selon la notice FDA de la progestérone micronisée orale, la prise avec des aliments augmente sa biodisponibilité par rapport à jeun (et elle est recommandée au coucher pour limiter somnolence et vertiges). Maintenir une routine de prise régulière par rapport aux repas et vérifier avec le professionnel de santé s’il convient de prendre la vitamine D3 lors d’un autre repas lipidique que la prise vespérale de progestérone.",
  "guidance_en": "Physician or pharmacist discussion only (no personal dosing advice). Because micronized progesterone is a prescription hormone, starting, adjusting, or combining it with OTC vitamin D3 should be reviewed with your prescribing physician or pharmacist—especially in pregnancy, liver disease, hypercalcemia, or alongside strong CYP3A4 inhibitors/inducers. One practical timing nuance is the food effect: FDA labeling notes that concomitant food intake increases oral micronized progesterone bioavailability relative to fasting, and bedtime dosing is recommended due to drowsiness and dizziness. Discuss maintaining consistent meal timing with your clinician—such as whether to take vitamin D3 with a separate fat-containing meal rather than changing how you take bedtime progesterone.",
  "pmids": [
    "23326789",
    "26832888",
    "25493974",
    "25835492",
    "23386704",
    "22985909",
    "25826095",
    "15846228"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Prometrium (micronized progesterone) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1cf237ff-c4f8-4faa-a7aa-77599c856889"
    },
    {
      "label": "Mannheimer et al. (2015), PLoS One — Vitamin D3 and hepatic CYP3A4 (4β-OHC)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25835492/"
    },
    {
      "label": "Björkhem-Bergman et al. (2013), Drug Metab Dispos — High-dose Vitamin D3 and CYP3A",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23386704/"
    },
    {
      "label": "Aminmansour et al. (2012), Adv Biomed Res — Progesterone plus Vitamin D in TBI RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23326789/"
    },
    {
      "label": "Aminmansour et al. (2016), J Spinal Cord Med — Progesterone plus Vitamin D in SCI RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26832888/"
    },
    {
      "label": "Liu & Muse (2005), Am J Obstet Gynecol — Micronized progesterone and BMD RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15846228/"
    }
  ]
}
```