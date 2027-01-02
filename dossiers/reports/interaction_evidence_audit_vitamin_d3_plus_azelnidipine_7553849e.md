<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_azelnidipine | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Summary
No direct human clinical trials, pharmacokinetic (PK) interaction studies, or case reports evaluating **Vitamin D3 (cholecalciferol)** coadministered with **azelnidipine** were identified in PubMed/Europe PMC. Based on indirect class- and mechanism-level evidence, this OTC×Rx pair is classified as **CAUTION (severity 2/4 — mild-to-moderate, largely theoretical)** rather than a demonstrated clinical hazard or proven synergy.

### Pharmacokinetic Assessment (CYP3A4 Axis)
- **Azelnidipine as substrate and inhibitor:** Azelnidipine is a dihydropyridine calcium channel blocker (CCB) approved for hypertension in countries including Japan, China, and India. Validated PBPK modeling confirms it is a **sensitive CYP3A substrate**: simulated azole antifungal coadministration raised azelnidipine AUC 2.11- to 6.47-fold, comparable to midazolam (2.26- to 9.22-fold; Watanabe & Kotsuma, 2024, PMID 38458122). Clinically, CYP3A4-mediated accumulation has been linked to rare toxicity: a 92-year-old woman taking azelnidipine plus simvastatin developed complete AV block with serum azelnidipine of 63.4 ng/mL (Ide et al., 2021, PMID 34847962). Azelnidipine is also a **potent competitive CYP3A4 inhibitor** in human liver microsomes (unbound Ki 0.0181 µM; observed simvastatin AUC ratio 1.9 in healthy volunteers; Sugiyama et al., 2007, PMID 17603221).
- **VDR-mediated CYP3A4 induction:** Active 1α,25-dihydroxyvitamin D3 activates the vitamin D receptor (VDR) to upregulate intestinal—and, in 2D/3D human hepatocyte models, hepatic—**CYP3A4** (Wang et al., 2013, PMID 22985909; Pavek et al., 2022, PMID 35184385). Human intestinal CYP3A4 expression and oral midazolam disposition track VDR polymorphisms and seasonal sunlight/vitamin D cycles (Thirumaran et al., 2012, PMID 22484315). In 16 atorvastatin-treated patients, cholecalciferol (800 IU/d for 6 weeks) reduced atorvastatin and active metabolite concentrations, consistent with increased CYP3A4 clearance (Schwartz, 2009, PMID 18754003).
- **Expected magnitude and reverse axis:** In healthy Swedes (n=65) and Koreans (n=67), plasma 25(OH)D3 showed no unadjusted link with in vivo CYP3A markers and only a modest positive association after adjusting for VDR rs4516035 (p = 0.004), indicating **marginal overall impact** at physiological levels (Nylén et al., 2014, PMID 24655660). Conversely, because CYP3A4 contributes secondarily to vitamin D metabolite inactivation alongside CYP24A1 (Wang et al., 2013, PMID 22985909), CYP3A4 inhibition by azelnidipine could theoretically slow minor vitamin D catabolism, though no clinical hypervitaminosis D signal is documented.

### Pharmacodynamic Assessment (BP & Calcium)
- **Antihypertensive effect:** In one single-center RCT of 126 patients with grades I–II essential hypertension on another dihydropyridine CCB (**nifedipine** 30 mg/d), add-on vitamin D (2,000 IU/d for 6 months) reduced 24-h BP by −6.2/−4.2 mmHg (−7.1/−5.7 mmHg when baseline 25(OH)D was <30 ng/mL, n=113), with comparable tolerability (Chen et al., 2014, PMID 24942709). A 2024 meta-analysis in hypertensive adults with hypovitaminosis D (14 RCTs reviewed, 11 pooled) also found lower SBP overall without a DBP effect (Serra et al., 2024, PMID 38164948). Conversely, a general-population meta-analysis of 27 RCTs (n=3,810) found **no significant BP reduction** (SBP WMD −0.00 mmHg; DBP +0.19 mmHg; Zhang et al., 2020, PMID 31922371). Synergy with azelnidipine therefore remains unproven.
- **Hypercalcemia risk:** Excessive vitamin D supplementation can cause hypercalcemia—especially in older adults, renal impairment, hyperparathyroidism, or with concomitant thiazide diuretics and calcium (Robien et al., 2013, PMID 23307906)—which physiologically opposes L-type calcium channel blockade.

### Clinical Framing & Evidence Gaps
Decisions regarding prescription **azelnidipine** and **vitamin D3** supplementation must occur strictly in consultation with a **physician or pharmacist**. Clinicians may consider blood pressure follow-up and, when indicated, serum calcium or 25(OH)D checks if high-dose vitamin D3 is started or stopped, particularly in CKD or polymedicated patients. Key gaps include zero direct cholecalciferol–azelnidipine PK/PD studies and uncertain extrapolation from nifedipine, midazolam, and atorvastatin data.

```json
{
  "id": "vitamin_d3_plus_azelnidipine",
  "pair_a": "Vitamin D3",
  "pair_b": "Azelnidipine",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Azelnidipine",
  "name_en": "Vitamin D3 + Azelnidipine",
  "subtitle_fr": "Aucune étude clinique directe ; vigilance théorique via le CYP3A4 et l'homéostasie calcique",
  "subtitle_en": "No direct clinical trials; theoretical caution via CYP3A4 interplay and calcium homeostasis",
  "verdict_fr": "Prudence légère à modérée (niveau 2/4, surtout théorique). Aucun essai humain direct n'a évalué l'association vitamine D3 + azelnidipine. Aux apports usuels, la vitamine D3 semble généralement compatible sous suivi médical, mais deux axes justifient un échange médecin/pharmacien : une modulation potentielle du CYP3A4 (pouvant modifier l'exposition à l'azelnidipine ou le catabolisme secondaire de la vitamine D) et le risque qu'une hypercalcémie induite par des doses excessives de vitamine D s'oppose au blocage des canaux calciques.",
  "verdict_en": "Mild-to-moderate caution (level 2/4, largely theoretical). No direct human clinical trial has tested vitamin D3 with azelnidipine. At standard intakes, vitamin D3 appears broadly compatible under medical follow-up, but two mechanistic axes warrant physician/pharmacist discussion: bidirectional CYP3A4 modulation (potentially altering azelnidipine exposure or secondary vitamin D catabolism) and the risk that hypercalcemia from excessive vitamin D could oppose calcium channel blockade.",
  "mechanism_fr": "L'azelnidipine (inhibiteur calcique dihydropyridinique de prescription, approuvé notamment au Japon, en Chine et en Inde) est un substrat sensible du CYP3A4 (PBPK comparable au midazolam : hausse d'ASC ×2,11 à ×6,47 avec des azolés) et un inhibiteur compétitif puissant du CYP3A4 in vitro (Ki libre 0,0181 µM ; ASC de la simvastatine ×1,9 chez l'humain). Inversement, le calcitriol (1α,25(OH)2D3) active le récepteur VDR et induit la transcription du CYP3A4 intestinal et hépatique, ce qui peut accélérer la clairance de substrats CYP3A4. Par ailleurs, le CYP3A4 contribue de façon secondaire à l'inactivation des métabolites de la vitamine D (à côté du CYP24A1). Enfin, sur le plan pharmacodynamique, une hypercalcémie par excès de vitamine D peut contrer l'effet vasodilatateur des inhibiteurs calciques.",
  "mechanism_en": "Azelnidipine (a prescription dihydropyridine calcium channel blocker approved in countries including Japan, China, and India) is a sensitive CYP3A4 substrate (PBPK azole AUC increase 2.11- to 6.47-fold, comparable to midazolam) and a potent competitive CYP3A4 inhibitor in vitro (unbound Ki 0.0181 µM; simvastatin AUC 1.9-fold in healthy volunteers). Conversely, active 1α,25(OH)2D3 activates the vitamin D receptor (VDR) to induce intestinal and hepatic CYP3A4 transcription, potentially increasing clearance of CYP3A4 substrates. CYP3A4 also provides a secondary inactivation pathway for vitamin D metabolites alongside CYP24A1. Pharmacodynamically, hypercalcemia from excess vitamin D can counteract vasodilatory calcium channel blockade.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'existe pour cette paire précise. Sur l'axe CYP3A4, un essai humain (n=16, 800 UI/j pendant 6 semaines) a observé une baisse des concentrations d'atorvastatine, substrat CYP3A4, sous vitamine D3 (Schwartz 2009), et des polymorphismes VDR ainsi que la saisonnalité solaire sont associés au CYP3A4 intestinal et à l'ASC du midazolam (Thirumaran 2012). Toutefois, une étude suédo-coréenne (n=65 et n=67) juge l'impact global de la 25(OH)D3 plasmatique sur l'activité CYP3A in vivo marginal (p=0,004 seulement après ajustement sur VDR rs4516035, Nylén 2014). Sur la tension artérielle, un ECR (n=126) associant vitamine D (2 000 UI/j) et nifédipine a abaissé la PA des 24 h de −6,2/−4,2 mmHg (Chen 2014), mais une méta-analyse de 27 ECR (n=3 810) ne trouve aucun effet antihypertenseur en population générale (PAS −0,00 mmHg, PAD +0,19 mmHg, Zhang 2020).",
  "clinical_evidence_en": "No direct clinical study has evaluated vitamin D3 plus azelnidipine. On the CYP3A4 axis, a human study (n=16; 800 IU/d for 6 weeks) found reduced concentrations of the CYP3A4 substrate atorvastatin during vitamin D supplementation (Schwartz 2009), while VDR polymorphisms and seasonal sun exposure correlated with intestinal CYP3A4 expression and oral midazolam AUC (Thirumaran 2012). However, a Swedish-Korean study (n=65 and n=67) concluded that plasma 25(OH)D3 exerts a marginal overall effect on in vivo CYP3A activity (significant only after adjusting for VDR rs4516035, p=0.004; Nylén 2014). For blood pressure, one RCT (n=126) adding vitamin D (2,000 IU/d) to nifedipine lowered 24-h BP by -6.2/-4.2 mmHg (Chen 2014), yet a 27-RCT meta-analysis (n=3,810) found no significant BP effect overall (SBP -0.00 mmHg; DBP +0.19 mmHg; Zhang 2020).",
  "guidance_fr": "Discussion indispensable avec votre médecin ou pharmacien avant d'associer une supplémentation en vitamine D3 à l'azelnidipine (médicament de prescription) : ne modifiez ni n'interrompez jamais votre antihypertenseur sans avis médical. Évitez l'automédication à fortes doses non supervisées. En cas d'introduction, d'arrêt ou de changement important de vitamine D3, un professionnel de santé pourra juger de l'intérêt d'un suivi tensionnel et d'un bilan calcique/25(OH)D, avec une vigilance accrue en cas d'insuffisance rénale, d'hyperparathyroïdie, de diurétique thiazidique associé, de polymédication CYP3A4 ou chez le sujet âgé.",
  "guidance_en": "Discuss with your physician or pharmacist before combining vitamin D3 supplementation with azelnidipine (a prescription drug); never start, adjust, or stop an antihypertensive without medical supervision. Avoid unsupervised high-dose vitamin D3 supplementation. When initiating, changing, or discontinuing significant vitamin D3 intake, your clinician can advise whether blood pressure monitoring or serum calcium/25(OH)D checks are appropriate, especially with chronic kidney disease, hyperparathyroidism, concurrent thiazide diuretics, CYP3A4 polypharmacy, or older age.",
  "pmids": [
    "38458122",
    "17603221",
    "18754003",
    "22484315",
    "24655660",
    "22985909",
    "24942709",
    "31922371"
  ],
  "refs": [
    {
      "label": "Watanabe & Kotsuma (2024) - Azelnidipine sensitive CYP3A substrate (PBPK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38458122/"
    },
    {
      "label": "Sugiyama et al. (2007) - Azelnidipine CYP3A4 inhibition (Ki 0.0181 uM)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17603221/"
    },
    {
      "label": "Schwartz (2009) - Vitamin D lowers atorvastatin (CYP3A4 substrate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Thirumaran et al. (2012) - VDR, seasonal vitamin D & intestinal CYP3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22484315/"
    },
    {
      "label": "Chen et al. (2014) - Vitamin D + nifedipine RCT in essential hypertension",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24942709/"
    },
    {
      "label": "Zhang et al. (2020) - Meta-analysis (27 RCTs): vitamin D & blood pressure",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31922371/"
    }
  ]
}
```