<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mexiletine_muscle_cramps_in_als | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: NEUTRAL (Severity 1/4)

No human clinical studies, case reports, or regulatory label warnings document a direct pharmacokinetic or pharmacodynamic interaction between **vitamin D3 (cholecalciferol)** and **mexiletine** (a Class Ib antiarrhythmic prescribed off-label for painful muscle cramps in amyotrophic lateral sclerosis, ALS). Conversely, human evidence does **not** support pharmacodynamic **synergy** for muscle cramp relief, so the combination is best classified as **NEUTRAL** rather than synergistic or cautionary.

### Pharmacokinetic Separation

- **Mexiletine disposition (`PMID:10589372`, `PMID:6626420`):** Oral bioavailability is approximately 90%, plasma protein binding is weak (~70%), and elimination half-life averages ~10 hours. Clearance is predominantly hepatic via **CYP2D6** (hydroxylation pathways) and **CYP1A2** (N-oxidation), and mexiletine itself inhibits CYP1A2 (e.g., affecting caffeine and theophylline). Renal elimination is strongly **urinary-pH-dependent**: in a controlled-pH study (n=5), alkalinization (pH 8.0 vs 5.0) markedly reduced renal clearance, shifting mean half-life from 6.7 hours (3.8–9.2 h) to 9.7 hours (7.6–12.7 h).
- **Vitamin D3 disposition and VDR signaling (`PMID:31867158`):** Cholecalciferol undergoes activation via hepatic CYP2R1/CYP27A1 and renal CYP27B1, and catabolism partly via CYP24A1 and CYP3A4. Active 1,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR), which can transcriptionally induce **CYP3A4/CYP3A5** — distinct from mexiletine's primary CYP2D6 and CYP1A2 clearance pathways. Vitamin D3 does not meaningfully shift urinary pH or chelate oral mexiletine.
- **Co-supplement caveat:** Antacids (sometimes used for mexiletine-related GI upset) can slow mexiletine's absorption *rate* (`PMID:10589372`), and large doses of alkalinizing antacids or urinary-pH modifiers could alter renal clearance.

### Pharmacodynamic & Clinical Evidence

- **Mexiletine for ALS muscle cramps:** Two randomized controlled trials and a systematic review confirm symptomatic benefit without altering disease progression. In a 12-week Phase II trial (n=60; `PMID:26911633`), mexiletine reduced cramp frequency to 31% of placebo at 300 mg/day (p=0.047) and 16% at 900 mg/day (p=0.002), and intensity to 45% (p=0.08) and 25% (p=0.005), respectively; however, 32% discontinued 900 mg/day vs 5% on placebo (p=0.026). In a crossover RCT (150 mg twice daily; `PMID:29510461`), cramp frequency dropped in 18 of 20 participants (mean −1.8 cramps/day; 5.3 placebo vs 3.5 mexiletine) and severity fell by 15/100 units (p=0.01). A systematic review of 3 RCTs (n=141; `PMID:32867586`) confirmed cramp relief with no effect on ALS functional decline or survival; most frequent adverse effects were nausea (7.8%) and tremor (3.6%).
- **Vitamin D3 for cramps:** No RCT tests vitamin D3 combined with mexiletine in ALS. In a post hoc analysis of a double-blind RCT in 230 postmenopausal women with vitamin D insufficiency (`PMID:29357208`), repletion had **no effect** on muscle cramp frequency or severity.
- **Electrolyte and toxicity guardrail (`PMID:37560437`):** EFSA (2023) established a vitamin D tolerable upper intake level (UL) of **100 µg/day (4,000 IU/day)** for adults, anchored on persistent hypercalciuria as an early marker preceding hypercalcemia (LOAEL 250 µg/day; UF 2.5). While physiological vitamin D3 does not interact with mexiletine, unmonitored megadosing causing hypercalcemia or impaired renal function is undesirable alongside any Class Ib antiarrhythmic.

### Physician / Pharmacist Discussion Points

Because mexiletine is a narrow-therapeutic-window prescription sodium-channel blocker, patients with ALS considering or continuing vitamin D3 should **discuss supplementation strictly with their neurologist, prescribing physician, or pharmacist** (no self-directed dose adjustments). Key points to review include: (1) serum 25(OH)D status to justify supplementation rather than empiric high doses (keeping chronic total intake within the 100 µg/4,000 IU adult UL unless medically supervised); (2) periodic electrolyte (calcium, potassium, magnesium), renal, and ECG monitoring appropriate to mexiletine therapy; (3) complete review of concurrent agents affecting **CYP1A2/CYP2D6** or **urinary pH** (including high-dose antacids or vitamin C); and (4) reporting new dizziness, tremor, palpitations, nausea, or symptoms of excess calcium.

```json
{
  "id": "vitamin_d3_plus_mexiletine_muscle_cramps_in_als",
  "pair_a": "Vitamin D3",
  "pair_b": "Mexiletine (Muscle Cramps in ALS)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mexilétine (crampes SLA)",
  "name_en": "Vitamin D3 + Mexiletine (ALS Muscle Cramps)",
  "subtitle_fr": "Aucune interaction directe connue ; voies métaboliques distinctes et pas de synergie prouvée sur les crampes.",
  "subtitle_en": "No known direct interaction; distinct metabolic pathways and no proven synergy for muscle cramps.",
  "verdict_fr": "Association jugée NEUTRE (sévérité 1/4) : aucune étude clinique ni mention réglementaire (FDA/DailyMed) ne documente d'interaction pharmacocinétique ou pharmacodynamique directe entre la vitamine D3 (cholécalciférol) et la mexilétine prescrite hors AMM pour les crampes liées à la SLA. En revanche, aucune synergie clinique n'est démontrée pour renforcer l'effet anti-crampes de la mexilétine. Les apports usuels en vitamine D3 sont généralement compatibles sous suivi médical, mais toute supplémentation doit être validée avec le neurologue, le médecin ou le pharmacien.",
  "verdict_en": "Rated NEUTRAL (severity 1/4): no human clinical study, case report, or regulatory label (FDA/DailyMed) documents a direct pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and mexiletine used off-label for ALS-related muscle cramps. Conversely, no clinical synergy has been shown for additional cramp relief. Standard vitamin D3 supplementation is generally compatible under medical supervision, but any use alongside mexiletine should be reviewed with the neurologist, physician, or pharmacist.",
  "mechanism_fr": "Les voies d'élimination sont séparées : la mexilétine (antiarythmique de classe Ib, biodisponibilité ~90 %, demi-vie ~10 h) est principalement métabolisée par le CYP2D6 (hydroxylation) et le CYP1A2 (N-oxydation) et inhibe elle-même le CYP1A2. À l'inverse, le cholécalciférol est activé par CYP2R1/CYP27A1 et CYP27B1, et le calcitriol active le récepteur nucléaire VDR qui régule surtout CYP3A4/CYP3A5, sans effet clinique établi sur CYP2D6 ou CYP1A2. De plus, l'élimination rénale de la mexilétine dépend fortement du pH urinaire, paramètre que la vitamine D3 à dose physiologique ne modifie pas. Seule une hypercalcémie induite par des doses excessives pourrait théoriquement perturber l'excitabilité cardiaque ou la fonction rénale.",
  "mechanism_en": "Metabolic pathways are largely distinct: mexiletine (a Class Ib antiarrhythmic, ~90% oral bioavailability, ~10 h half-life) is cleared mainly via CYP2D6 (hydroxylation) and CYP1A2 (N-oxidation) and acts itself as a CYP1A2 inhibitor. By contrast, cholecalciferol is activated via CYP2R1/CYP27A1 and CYP27B1, and active 1,25-dihydroxyvitamin D3 engages the vitamin D receptor (VDR), which primarily regulates CYP3A4/CYP3A5 rather than CYP2D6 or CYP1A2. Mexiletine's renal excretion is strongly pH-dependent, and standard vitamin D3 intakes do not alter urinary pH or chelate oral mexiletine. Only unmonitored megadoses causing hypercalcemia would pose a theoretical indirect cardiac or renal risk.",
  "clinical_evidence_fr": "Aucune étude clinique directe n'évalue l'association vitamine D3 + mexilétine dans la SLA. Concernant la mexilétine, un essai de phase II (n=60, 12 semaines) a réduit la fréquence des crampes à 31 % du placebo sous 300 mg/j et à 16 % sous 900 mg/j (mais 32 % d'arrêts à 900 mg/j vs 5 % placebo). Un essai croisé (150 mg × 2/j) a diminué les crampes chez 18/20 patients (−1,8 crampe/j en moyenne ; sévérité −15/100). Une revue systématique (3 ECR, n=141) confirme ce soulagement sans impact sur la survie ou la progression (nausées 7,8 %, tremblements 3,6 %). Pour la vitamine D, une analyse post hoc d'ECR (n=230 femmes ménopausées) n'a montré aucun effet sur les crampes musculaires. La limite supérieure de sécurité EFSA (2023) est fixée à 100 µg/j (4 000 UI/j) chez l'adulte (hypercalciurie).",
  "clinical_evidence_en": "No direct human trial evaluates combined vitamin D3 and mexiletine in ALS. For mexiletine alone, a 12-week Phase II RCT (n=60) reduced cramp frequency to 31% of placebo at 300 mg/day and 16% at 900 mg/day, though 32% discontinued 900 mg/day vs 5% on placebo. A crossover RCT (150 mg twice daily) reduced cramps in 18/20 patients (mean −1.8 cramps/day; severity −15/100). A systematic review of 3 RCTs (n=141) confirmed symptomatic relief without altering ALS progression or survival (nausea 7.8%, tremor 3.6%). For vitamin D, a post hoc RCT analysis (n=230 postmenopausal women) found no benefit on muscle cramps. EFSA (2023) sets the adult tolerable upper intake level at 100 µg/day (4,000 IU/day), based on persistent hypercalciuria.",
  "guidance_fr": "Discussion médecin/pharmacien uniquement : ne pas démarrer, interrompre ni ajuster la mexilétine ou une forte supplémentation en vitamine D3 sans l'avis du neurologue, du médecin prescripteur ou du pharmacien. Vérifier le statut sérique en 25(OH)D avant de supplémenter et respecter la limite supérieure EFSA de 100 µg/j (4 000 UI/j) sauf encadrement médical. En raison du profil antiarythmique de la mexilétine, aborder la surveillance biologique (calcémie, kaliémie, magnésémie, fonction rénale) et électrocardiographique. Passer en revue les co-médications affectant CYP1A2/CYP2D6 ou le pH urinaire (antiacides alcalinisants à forte dose pouvant aussi ralentir l'absorption, acide ascorbique massif) et signaler vertiges, tremblements, nausées ou palpitations.",
  "guidance_en": "Physician/pharmacist discussion only: do not start, stop, or adjust mexiletine or high-dose vitamin D3 without consulting the neurologist, prescribing physician, or pharmacist. Check serum 25(OH)D before supplementing and avoid exceeding the adult EFSA tolerable upper intake level of 100 µg/day (4,000 IU/day) unless medically supervised. Because mexiletine is a prescription Class Ib antiarrhythmic, discuss periodic electrolyte (calcium, potassium, magnesium), renal, and ECG monitoring. Review concurrent drugs or supplements affecting CYP1A2/CYP2D6 or urinary pH (including heavy antacid use, which may slow absorption rate, or acidifying agents) and promptly report dizziness, tremor, nausea, or palpitations.",
  "pmids": [
    "29510461",
    "26911633",
    "32867586",
    "10589372",
    "6626420",
    "31867158",
    "29357208",
    "37560437"
  ],
  "refs": [
    {
      "label": "PubMed — Oskarsson et al. (2018), Mexiletine for ALS muscle cramps RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29510461/"
    },
    {
      "label": "PubMed — Weiss et al. (2016), Phase II mexiletine trial in ALS",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26911633/"
    },
    {
      "label": "PubMed — Labbé & Turgeon (1999), Clinical pharmacokinetics of mexiletine",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10589372/"
    },
    {
      "label": "PubMed — Mitchell et al. (1983), Mexiletine disposition and urine pH",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6626420/"
    },
    {
      "label": "PubMed — EFSA NDA Panel (2023), Vitamin D tolerable upper intake level",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "NIH Office of Dietary Supplements — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```