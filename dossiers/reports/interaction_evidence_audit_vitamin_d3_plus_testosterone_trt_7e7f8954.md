<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_testosterone_trt | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict: NEUTRAL (Severity 1/4)

Standard-intake **Vitamin D3 (cholecalciferol)** and **prescription testosterone replacement therapy (TRT)** show **no clinically established direct pharmacokinetic or pharmacodynamic drug-drug interaction**. Standard clinical interaction references do not flag cholecalciferol against testosterone formulations. Although emerging studies suggest adequate vitamin D status may provide supportive cardiometabolic and musculoskeletal context during TRT, no isolated factorial randomized controlled trial (RCT) has proven direct synergy between Vitamin D3 and TRT alone.

### Pharmacokinetic & Pharmacodynamic Assessment

- **VDR / CYP3A4 pathway (theoretical PK):** Active calcitriol (1,25(OH)2D) binds VDR and can transcriptionally upregulate CYP3A4 in vitro. In a small human pilot study (serum n=28, liver n=20; PMID 27022466), serum 25(OH)D correlated positively with the endogenous CYP3A activity marker 4β-hydroxycholesterol (p=0.002). While CYP3A4 mediates testosterone 6β-hydroxylation and vitamin D hydroxylation, no clinically meaningful alteration in serum TRT concentrations from standard nutritional Vitamin D3 intake has been documented.
- **Effect of TRT on vitamin D status:** Both a 3.6-month transdermal TRT study in congenital hypogonadotrophic hypogonadism (n=32; PMID 28230890) and a 6-month IM testosterone cohort in late-onset hypogonadism (PMID 40290009) observed a **neutral effect on serum 25(OH)D**. Notably, PMID 28230890 reported significant short-term increases in FGF-23 (p=0.005) and ADMA (p=0.03), meriting further study.
- **Additive hypercalcemia overlap (PD, dose/risk-dependent):** Cholecalciferol increases intestinal calcium absorption and carries hypercalciuria/hypercalcemia risk above the adult Tolerable Upper Intake Level (4,000 IU / 100 mcg per day; NIH ODS and EFSA 2012). Official testosterone product labeling notes osteolysis-associated hypercalcemia precautions primarily in cancer or immobilized patients. This overlap is clinically negligible at standard replacement intakes in healthy ambulatory patients but justifies physician oversight in high-risk contexts.

### Human Clinical Evidence Synthesis

| Study (PMID) | Design / Population | Key Finding | Certainty / Caveat |
| :--- | :--- | :--- | :--- |
| Krysiak et al., 2025 (40290009) | 6-mo non-randomized 3-group study; IM TRT 250 mg q3w in LOH | Insulin sensitivity, LDL-C, hsCRP, uric acid, homocysteine, fibrinogen, UACR, and Framingham Risk Score improved only when 25(OH)D was 30–60 ng/mL (supplemented or naive) vs minimal change at 20–30 ng/mL | Observational/comparative, not an RCT isolating Vitamin D3 add-on |
| Midttun et al., 2024 (38890228) | 20-wk 4-arm RCT; n=148 men ≥70 y with low/low-normal T & mobility limits | Combined arm (TU + resistance training + vitamin D, calcium, protein) improved 30-s chair stand (median 13 vs 10; p=0.003), QoL, tiredness, and leg fat without excess adverse events | Multi-modal bundle; cannot isolate Vitamin D3 from exercise/protein/calcium |
| Snyder et al., 2024 (38231621) | TRAVERSE fracture subtrial; n=5,204 hypogonadal men, median 3.19 y | Testosterone gel did not reduce clinical fractures vs placebo (3.50% vs 2.46%; HR 1.43, 95% CI 1.04–1.97) | Highlights why foundational bone health review matters without claiming TRT+D3 synergy |
| Jiao et al., 2025 (40776878) | Meta-analysis of 6 RCTs; n=945 infertile men | Vitamin D3 did not significantly raise testosterone (SMD 0.07; 95% CI −0.11 to 0.25) or SHBG (SMD 0.42), though sperm count and motility improved | Endogenous T context, not TRT |
| Lerchbaum et al., 2019 (30460609) | Double-blind RCT; 100 men (94 completed), TT <10.4 nmol/L, 25(OH)D <75 nmol/L | 20,000 IU/wk vitamin D3 for 12 wk had no significant effect on total testosterone vs placebo | Confirms vitamin D3 is not a testosterone booster |

### Clinical Safety Framing (Physician/Pharmacist Discussion Only)

Because TRT is a prescription therapy, any Vitamin D3 co-supplementation should be reviewed with the prescribing physician or pharmacist rather than self-dosed. Clinicians may consider verifying baseline 25(OH)D and serum calcium (especially in immobilized patients, nephrolithiasis history, or malignancy) alongside standard Endocrine Society TRT monitoring (serum testosterone, hematocrit, and prostate evaluation; PMID 29562364). Total daily adult vitamin D intakes should not routinely exceed the general NIH/EFSA public-health upper limit of 4,000 IU (100 mcg/day) outside medically supervised deficiency correction.

```json
{
  "id": "vitamin_d3_plus_testosterone_trt",
  "pair_a": "Vitamin D3",
  "pair_b": "Testosterone (TRT)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Testostérone (TRT)",
  "name_en": "Vitamin D3 + Testosterone (TRT)",
  "subtitle_fr": "Aucune interaction directe cliniquement prouvée ; statut vit. D utile à évaluer sous TRT, sans preuve d'effet synergique isolé.",
  "subtitle_en": "No proven direct drug interaction; vitamin D status matters contextually on TRT, without isolated RCT proof of synergy.",
  "verdict_fr": "Association généralement compatible (interaction classée NEUTRE, sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est décrite entre le cholécalciférol à apports standards et la testostérone exogène (TRT). La TRT ne modifie pas la 25(OH)D sérique et la vitamine D3 ne relance pas de façon significative la testostérone endogène. Des données préliminaires suggèrent qu'un statut vitaminique D suffisant accompagne de meilleurs paramètres cardiométaboliques et musculaires sous TRT, mais aucun essai randomisé isolé ne démontre une synergie directe. Une vigilance théorique sur la calcémie demeure en cas de doses excessives de vitamine D3 ou de terrains à risque, d'où un suivi médical conjoint.",
  "verdict_en": "Generally compatible combination (classified NEUTRAL, severity 1/4): no clinically significant direct pharmacokinetic or pharmacodynamic interaction is established between standard-intake cholecalciferol and exogenous testosterone (TRT). TRT does not meaningfully alter serum 25(OH)D, and vitamin D3 does not significantly raise endogenous testosterone. Preliminary data suggest adequate vitamin D status accompanies stronger cardiometabolic and musculoskeletal outcomes during TRT, yet no isolated factorial RCT proves direct synergy. A theoretical hypercalcemia overlap remains with excessive vitamin D3 intakes or predisposed patients, warranting physician-led monitoring.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la forme active 1,25(OH)2D active le récepteur VDR, capable de moduler l'expression du CYP3A4 in vitro ; une étude pilote humaine rapporte une corrélation entre la 25(OH)D sérique et l'activité CYP3A (ratio 4β-hydroxycholestérol, p=0,002 ; PMID 27022466). Le CYP3A4 participe à la 6β-hydroxylation de la testostérone et à l'hydroxylation de la vitamine D, mais aucun effet cliniquement pertinent sur les taux de TRT n'a été démontré aux apports nutritionnels usuels. À l'inverse, la TRT est neutre vis-à-vis de la 25(OH)D (PMID 28230890, 40290009), bien qu'une hausse de FGF-23 ait été notée à court terme dans l'hypogonadisme congénital. Sur le plan pharmacodynamique, un chevauchement théorique d'hypercalcémie existe seulement en cas d'excès de vitamine D3 (absorption intestinale accrue) ou de risque ostéolytique sous androgènes (immobilisation, cancer).",
  "mechanism_en": "Pharmacokinetically, active 1,25(OH)2D activates the vitamin D receptor (VDR), which can upregulate CYP3A4 expression in vitro; a small human pilot linked serum 25(OH)D with endogenous CYP3A activity (4β-hydroxycholesterol ratio, p=0.002; PMID 27022466). CYP3A4 mediates minor testosterone 6β-hydroxylation and vitamin D hydroxylation, yet no clinically relevant shift in on-treatment TRT levels has been shown at standard intakes. Conversely, TRT appears neutral on serum 25(OH)D (PMID 28230890, 40290009), though short-term FGF-23 elevation was noted in congenital hypogonadism. Pharmacodynamically, additive hypercalcemia risk is theoretical and largely confined to excessive vitamin D3 intake (increased gut calcium absorption) or androgen-related osteolysis risk in cancer or immobilized patients.",
  "clinical_evidence_fr": "Aucun essai randomisé factoriel n'a isolé l'effet propre de la vitamine D3 ajoutée à la TRT. Dans une étude comparative non randomisée de 6 mois (testostérone IM 250 mg/3 sem. ; PMID 40290009), la TRT n'a amélioré la sensibilité à l'insuline, le LDL, la hsCRP et le score de Framingham que chez les hommes avec 25(OH)D de 30–60 ng/mL (avec ou sans supplémentation), et peu à 20–30 ng/mL. Chez 148 hommes ≥70 ans (PMID 38890228), un programme multimodal associant TRT, renforcement musculaire, vitamine D, calcium et protéines a amélioré le lever de chaise sur 30 s (p=0,003), sans isoler la vitamine D3. Côté osseux, l'essai TRAVERSE (n=5 204 ; PMID 38231621) n'a pas montré de baisse des fractures sous gel de testostérone (HR 1,43 ; IC 95 % 1,04–1,97). Enfin, la vitamine D3 seule n'augmente pas significativement la testostérone endogène (méta-analyse n=945 : SMD 0,07 ; PMID 40776878 ; ECR n=100 : PMID 30460609).",
  "clinical_evidence_en": "No isolated factorial RCT has tested adding vitamin D3 alone to TRT. In a 6-month non-randomized comparative study (IM testosterone 250 mg q3w; PMID 40290009), TRT improved insulin sensitivity, LDL-C, hsCRP, and Framingham Risk Score in men with 25(OH)D 30–60 ng/mL (supplemented or naive), with minimal change at 20–30 ng/mL. In 148 older men ≥70 y (PMID 38890228), a multimodal RCT combining TRT, resistance training, vitamin D, calcium, and protein improved 30-s chair stand performance (p=0.003) without adverse-event excess, though vitamin D3's isolated role cannot be separated. For bone, TRAVERSE (n=5,204; PMID 38231621) showed no fracture reduction with testosterone gel (HR 1.43; 95% CI 1.04–1.97). Finally, vitamin D3 alone does not significantly raise endogenous testosterone (meta-analysis n=945: SMD 0.07, NS; PMID 40776878; RCT n=100: PMID 30460609).",
  "guidance_fr": "Discussion médicale indispensable : toute initiation ou modification de vitamine D3 en parallèle d'une TRT (traitement de prescription) doit être validée par le médecin prescripteur ou le pharmacien, jamais ajustée seul. Ne pas considérer la vitamine D3 comme un « booster » de testostérone ni comme un substitut au suivi hormonal. À titre de repère général de santé publique (et non de posologie personnelle), les autorités (NIH/EFSA) fixent la limite supérieure de sécurité totale adulte de vitamine D à 100 µg/j (4 000 UI/j) pour éviter hypercalciurie et hypercalcémie. En pratique, vérifier avec son médecin la pertinence d'un dosage de 25(OH)D et de calcémie (notamment en cas d'immobilisation, de lithiase rénale ou de pathologie néoplasique), en complément du bilan TRT standard (testostérone, hématocrite, risque prostatique ; PMID 29562364).",
  "guidance_en": "Physician/pharmacist discussion only: starting or changing vitamin D3 alongside prescription TRT should be reviewed with the prescribing clinician or pharmacist, never self-adjusted as personal dosing therapy. Do not expect vitamin D3 to boost endogenous testosterone or replace endocrine follow-up. As a general public-health benchmark (not individual dosing advice), NIH and EFSA set the adult Tolerable Upper Intake Level for total daily vitamin D at 4,000 IU (100 mcg/day) to prevent hypercalciuria and hypercalcemia. Discuss whether checking baseline serum 25(OH)D and calcium is appropriate—especially with immobilization, kidney stones, or cancer history—alongside standard TRT monitoring (serum testosterone, hematocrit, and prostate evaluation per Endocrine Society guidance; PMID 29562364).",
  "pmids": [
    "40290009",
    "38890228",
    "38231621",
    "28230890",
    "40776878",
    "30460609",
    "27022466",
    "29562364"
  ],
  "refs": [
    {
      "label": "Krysiak et al. (2025) - Nutrients (PMID 40290009)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40290009/"
    },
    {
      "label": "Midttun et al. (2024) - J Cachexia Sarcopenia Muscle (PMID 38890228)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38890228/"
    },
    {
      "label": "Snyder et al. (2024) - N Engl J Med, TRAVERSE (PMID 38231621)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38231621/"
    },
    {
      "label": "Jiao et al. (2025) - Arch Esp Urol (PMID 40776878)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40776878/"
    },
    {
      "label": "Bhasin et al. (2018) - Endocrine Society Guideline (PMID 29562364)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29562364/"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```