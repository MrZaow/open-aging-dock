<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_dexamethasone_short_course_glucocorticoid | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Dexamethasone (Short-Course Glucocorticoid)

**Classification:** `CAUTION` (Severity **2/4** — mild-to-moderate class caution; low acute risk during an isolated short course)

### 1. Executive Synthesis
Co-administration of OTC **vitamin D3 (cholecalciferol)** with a **short course of prescription dexamethasone** is **not contraindicated**, and no clinical synergy supports initiating vitamin D3 to potentiate short-term dexamethasone. An isolated brief course is unlikely to cause an acute pharmacokinetic clash or toxicity. Still, systemic glucocorticoids are a classic class interaction with calcium and vitamin D homeostasis; clinical relevance rises with **repeated bursts, high-dose vitamin D or active calcitriol, baseline deficiency, or therapy >3 months**.

### 2. Pharmacokinetic & Pharmacodynamic Mechanisms
- **Glucocorticoid → Vitamin D / Calcium:** Systemic glucocorticoids reduce intestinal calcium absorption and impair vitamin D metabolism. Dexamethasone upregulated **CYP24A1** (24-hydroxylase, inactivating 25(OH)D and 1,25(OH)2D) in mice as a murine PXR (NR1I2) agonist (PMID 15630458) and dose-dependently raised 24-hydroxylase mRNA and activity in UMR-106 osteoblastic and LLC-PK1 renal cells (PMID 12041912). Because human CYP24A1 PXR induction was shown directly with rifampicin and hyperforin rather than dexamethasone alone (PMID 15630458), species differences remain a caveat.
- **Vitamin D3 → Dexamethasone (CYP3A4):** Vitamin D3 induces duodenal **CYP3A4**, which metabolizes oral dexamethasone. In C57BL/6J and hCYP3A4 transgenic mice (PMID 34669728), VD3 deficiency lowered duodenal (not hepatic) Cyp3a11/hCYP3A4 and raised mean plasma dexamethasone only transiently at day 3.5 in males (31.7 vs 12.43 nM) on a discontinuous oral regimen, with negligible effect on later timepoints or single-dose clearance.
- **Active calcitriol caveat:** Oncology protocols pair high-dose **calcitriol** with dexamethasone partly to *ameliorate* calcitriol-induced hypercalcemia (PMID 16598750); this does not reflect standard OTC cholecalciferol use.

### 3. Human Clinical Evidence
- **Evidence gap:** No dedicated human PK randomized trial evaluates OTC vitamin D3 with short-course dexamethasone.
- **NHANES epidemiology (PMID 21956424):** Among 22,650 U.S. participants (NHANES 2001–2006), oral steroid use within the past 30 days (n = 181, 0.9%) was linked to double the prevalence of severe 25(OH)D deficiency (<10 ng/mL: 11% vs 5%, P = 0.009; multivariable-adjusted OR 2.21, 95% CI 1.01–4.85; NHANES III OR 1.88, 95% CI 1.01–3.48). Cross-sectional design cannot distinguish single short courses from chronic use.
- **Hospitalized COVID-19 cohorts (PMID 34273116):** Across two prospective cohorts (n = 192; 107 without vs 85 with dexamethasone), mortality did not differ by baseline 25(OH)D (≤30 vs >30 nmol/L). Without dexamethasone, deficiency tracked higher peak D-dimer (1,874 vs 1,233 µgFEU/L, p = 0.0309), CRP (177 vs 107.5, p = 0.0055), and ventilatory support (25.5% vs 6.67%, p = 0.007), suggesting dexamethasone may blunt inflammatory correlates of deficiency rather than trigger acute harm.
- **Phase II oncology trials (PMID 16598750, 20166215):** Intermittent oral calcitriol plus dexamethasone 4 mg showed minimal toxicity (2 urinary stones, reversible calcium elevation) and 19% PSA partial response (PMID 16598750), while weekly IV calcitriol (74 µg) plus dexamethasone yielded 0/18 RECIST or PSA responses (PMID 20166215)—no confirmed clinical synergy.
- **Bone-health guideline (PMID 37845798):** The 2022 ACR GIOP Guideline targets adults and children receiving **>3 months** of glucocorticoids at **≥2.5 mg/day** prednisone-equivalent, distinguishing chronic exposure from isolated short bursts.

### 4. Medical Safety Framing
Dexamethasone is a prescription glucocorticoid. Never start, stop, or alter dexamethasone or vitamin D3 independently based on this audit. Discuss all OTC vitamin D3, calcium, or active vitamin D analogs with the prescribing physician or pharmacist—especially for **repeated courses, duration >3 months, renal impairment, or high-dose vitamin D**.

```json
{
  "id": "vitamin_d3_plus_dexamethasone_short_course_glucocorticoid",
  "pair_a": "Vitamin D3",
  "pair_b": "Dexamethasone (short-course glucocorticoid)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Dexaméthasone (corticothérapie courte)",
  "name_en": "Vitamin D3 + Dexamethasone (Short-Course Glucocorticoid)",
  "subtitle_fr": "Prudence de classe : faible risque sur une cure courte isolée, vigilance métabolique et osseuse si cures répétées ou prolongées.",
  "subtitle_en": "Class-level caution: low acute risk during an isolated short course, relevant if courses repeat or extend beyond 3 months.",
  "verdict_fr": "Prudence modérée (classe des corticoïdes) — sévérité 2/4. Aucune contre-indication absolue ni synergie clinique établie avec la vitamine D3 en vente libre. Lors d'une cure courte isolée de dexaméthasone, une interaction pharmacocinétique ou clinique aiguë significative paraît peu probable, mais l'antagonisme phosphocalcique des glucocorticoïdes et l'absence d'essai pharmacocinétique dédié chez l'humain justifient d'en parler au médecin ou au pharmacien, surtout en cas de cures répétées, de doses élevées de vitamine D ou de traitement prolongé.",
  "verdict_en": "Low-to-moderate class caution — severity 2/4. There is no absolute contraindication and no proven clinical synergy with OTC vitamin D3. During an isolated short course of dexamethasone, an acute clinically meaningful pharmacokinetic clash appears unlikely. However, glucocorticoid antagonism of calcium and vitamin D metabolism, plus the lack of dedicated human PK trials with cholecalciferol, warrant a physician or pharmacist review—especially with repeated courses, high-dose vitamin D, or prolonged steroid therapy.",
  "mechanism_fr": "Interaction bidirectionnelle surtout mécanistique et de classe. D'un côté, les glucocorticoïdes réduisent l'absorption intestinale du calcium et peuvent perturber le métabolisme de la vitamine D ; dans des modèles murins et cellulaires, la dexaméthasone stimule l'expression et l'activité de CYP24A1 (24-hydroxylase qui inactive la 25(OH)D et la 1,25(OH)2D) via le récepteur PXR (NR1I2) ou des voies dépendantes des récepteurs. De l'autre, la vitamine D3 induit le CYP3A4 intestinal impliqué dans le métabolisme de la dexaméthasone orale ; son impact systémique reste transitoire et limité chez la souris. Aucune inhibition aiguë cliniquement majeure n'est démontrée.",
  "mechanism_en": "A bidirectional, largely class-based mechanistic interaction. Systemic glucocorticoids reduce intestinal calcium absorption and impair vitamin D metabolism; in murine and in vitro models, dexamethasone upregulates CYP24A1 (the 24-hydroxylase enzyme that inactivates 25(OH)D and 1,25(OH)2D) through PXR (NR1I2) and cell-dependent transcriptional pathways. Conversely, vitamin D3 induces intestinal CYP3A4, which metabolizes oral dexamethasone, though systemic exposure shifts were transient and small in mice. No major acute enzyme-inhibition or chelation clash is established.",
  "clinical_evidence_fr": "Les données directes chez l'humain pour la vitamine D3 en vente libre associée à une cure courte de dexaméthasone restent limitées. Chez la souris, le statut en vitamine D3 n'induit qu'une hausse transitoire de la dexaméthasone plasmatique à J3,5 chez le mâle déficient (31,7 vs 12,43 nM), sans effet durable (PMID 34669728). En population (NHANES 2001–2006, n=22 650), la prise de corticoïdes oraux dans les 30 jours double le risque de carence sévère <10 ng/mL (11 % vs 5 %, OR ajusté 2,21 ; IC95 % 1,01–4,85 ; PMID 21956424). En oncologie, la dexaméthasone associée au calcitriol actif limite l'hypercalcémie mais sans synergie antitumorale confirmée en phase II (PMID 16598750, 20166215). Les recommandations ACR 2022 visent surtout les cures >3 mois (PMID 37845798).",
  "clinical_evidence_en": "Direct human trial evidence for OTC vitamin D3 plus short-course dexamethasone is sparse. In mice, VD3 deficiency produced only a transient rise in oral dexamethasone levels at day 3.5 in males (31.7 vs 12.43 nM) with limited practical impact on clearance (PMID 34669728). Cross-sectional NHANES 2001–2006 data (n=22,650) linked oral steroid use within 30 days to higher odds of severe 25(OH)D deficiency (<10 ng/mL: 11% vs 5%, adjusted OR 2.21, 95% CI 1.01–4.85; PMID 21956424), though duration cannot be isolated. In prostate cancer trials, dexamethasone mitigated hypercalcemia from high-dose active calcitriol without confirmed phase II antitumor synergy (PMID 16598750, 20166215). ACR 2022 GIOP guidance specifically targets therapy >3 months (PMID 37845798).",
  "guidance_fr": "Ne modifiez pas votre traitement sur prescription sans avis médical. Signalez systématiquement toute supplémentation en vitamine D3 (ainsi que le calcium ou des analogues actifs comme le calcitriol) au médecin prescripteur ou au pharmacien lors d'une prescription de dexaméthasone. Pour une cure courte isolée, le professionnel évaluera s'il convient de poursuivre simplement votre routine ou de vérifier un statut déficitaire connu. Un suivi médical de la 25(OH)D, du calcium et du risque osseux est surtout discuté en cas de cures répétées, d'apports élevés en vitamine D, d'insuffisance rénale ou de prolongation au-delà de 3 mois.",
  "guidance_en": "Do not start, stop, or adjust prescription dexamethasone or vitamin D supplementation without consulting your prescribing physician or pharmacist. Disclose all OTC vitamin D3, calcium, or active vitamin D analogs (e.g., calcitriol) before beginning a glucocorticoid course. For an isolated short course, your clinician can advise whether keeping your usual regimen is appropriate or if baseline deficiency warrants review. Monitoring of serum 25(OH)D, calcium, and bone-protection needs is primarily a topic for physician discussion with repeated courses, high-dose vitamin D, renal impairment, or steroid exposure exceeding 3 months.",
  "pmids": [
    "34669728",
    "21956424",
    "15630458",
    "12041912",
    "37845798",
    "34273116",
    "16598750",
    "20166215"
  ],
  "refs": [
    {
      "label": "PLoS One 2021: VD3 status and dexamethasone PK/efficacy in mice (PMID 34669728)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34669728/"
    },
    {
      "label": "J Clin Endocrinol Metab 2011: NHANES oral steroids and 25(OH)D (PMID 21956424)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21956424/"
    },
    {
      "label": "J Clin Invest 2005: PXR-enhanced CYP24 expression (PMID 15630458)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15630458/"
    },
    {
      "label": "Arthritis Rheumatol 2023: 2022 ACR GIOP Guideline (PMID 37845798)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37845798/"
    },
    {
      "label": "J Med Virol 2021: Dexamethasone and vitamin D deficiency in COVID-19 (PMID 34273116)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34273116/"
    },
    {
      "label": "Cancer 2006: Phase II calcitriol + dexamethasone in prostate cancer (PMID 16598750)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16598750/"
    }
  ]
}
```