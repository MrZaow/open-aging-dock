<!-- task_key=interaction_evidence_audit:green_tea_egcg_plus_iron | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Green Tea (EGCG) + Iron

### Verdict & Classification
- **Classification**: `CAUTION` (Severity **2 / 4** — moderate, manageable pharmacokinetic absorption interaction)
- **Primary Mechanism**: Luminal chelation of non-heme iron by green tea polyphenols and galloyl-bearing catechins (including EGCG), forming insoluble, poorly absorbed complexes in the gut.

### 1. Pharmacokinetic & Mechanistic Basis
*Camellia sinensis* polyphenols act as metal chelators. Co-ingested with non-heme iron (plant iron or oral iron salts such as ferrous sulfate), catechins bind free iron ions in the intestinal lumen and lower enterocyte uptake (PMID `11237939`, `16008116`). Heme iron is far less sensitive. Whole tea infusions inhibit absorption more potently than isolated crystalline EGCG, reflecting broader polyphenol matrices (benchmark study: PMID `10999016`, where 20–50 mg polyphenols cut bread-meal iron absorption by 50–70% and 100–400 mg by 60–90%).

### 2. Human Clinical Evidence Synthesis
- **Pure EGCG Crossover RCT (Ullmann et al., 2005; PMID `16008116`)**: Double-blind, 3-period crossover RCT in 30 healthy women with low iron stores given placebo, 150 mg, or 300 mg pure EGCG/day for 8 days (`57Fe`/`58Fe`). Despite the reassuring title, results show a linear dose-dependent reduction in fractional non-heme iron absorption: **−14%** (150 mg) and **−27%** (300 mg) vs placebo (p ≤ 0.05 at 300 mg and vs 150 mg; linear p = 0.0002), weaker than whole tea.
- **Green Tea Extract in Food (Samman et al., 2001; PMID `11237939`)**: Crossover meal study (`n = 10` women, `55Fe`/`59Fe`). Adding 0.1 mmol green tea extract to a meat test meal cut non-heme iron absorption from **12.1% ± 4.5%** to **8.9% ± 5.2%** (p < 0.01).
- **Timing Mitigation Trial (Ahmad Fuzi et al., 2017; PMID `29046302`)**: Controlled `57FeSO4` porridge trial (`n = 12` women, NCT02365103). Tea with the meal lowered absorption from 5.7% (water) to **3.6%** (−37.2%); waiting **1 h post-meal** raised it to **5.7%** (−18.1% vs water; +2.2% vs simultaneous, p = 0.046), halving inhibition.
- **Iron Status & Vitamin C (Thankachan et al., 2008; PMID `18400710`)**: In iron-deficient anemic (`n = 10`) vs replete (`n = 10`) women, 1–2 cups of black tea cut rice-meal absorption by **49–66%** (controls) and **59–67%** (IDA, p < 0.001). Ascorbic acid (2:1 or 4:1 molar ratio) raised it **270–350%** (p < 0.001).
- **Cohorts, Case Reports & Pilot RCT**: In 10,435 Japanese adults (J-MICC; Nanri et al., 2023; PMID `37637954`), green tea intake inversely associated with serum ferritin in men, postmenopausal, and premenopausal women (all p for trend < 0.05; postmenopausal iron-deficiency OR at ≥3 cups/day: 1.59, 95% CI 0.63–4.04). Excessive green tea caused anemia with rechallenge (Fan, 2016; PMID `27830072`). Conversely, an 8-week pilot RCT at 400 mg/day EGCG (`n = 17`; Aguree et al., 2026; PMID `42613905`) found stable ferritin, hepcidin, serum iron, and transferrin saturation.
- **Iron-Overload Context**: In a 12-month thalassemia intermedia RCT on deferasirox (`n = 57` completers; Al-Momen et al., 2020; PMID `33024552`), 3 cups/day green tea after meals increased net drops in liver iron (**−7.3 vs −4.6 mg Fe/g dry weight**, p < 0.05) and ferritin (**−1,289 vs −871 ng/mL**, p < 0.05)—never for unsupervised self-treatment.

### 3. Safety Nuances & Clinical Guidance
1. **Separate timing**: Keep green tea and EGCG supplements ≥ **1 hour** (ideally 1–2 h) from oral iron and non-heme iron-rich meals; never swallow iron tablets with tea.
2. **Vulnerable groups**: Those with iron deficiency, anemia, pregnancy, heavy menses, vegan diets, or prescribed iron therapy should discuss timing, ascorbic acid co-intake, and ferritin checks with a **physician or pharmacist** (never self-adjust prescribed dosing).
3. **Hepatotoxicity limit**: EFSA (2018; PMID `32625874`) concluded supplemental **EGCG ≥ 800 mg/day** significantly elevates serum transaminases in interventional trials. Traditional infusions are generally safe, though rare idiosyncratic liver injury occurs.

```json
{
  "id": "green_tea_egcg_plus_iron",
  "pair_a": "Green Tea (EGCG)",
  "pair_b": "Iron",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Thé vert (EGCG) + Fer",
  "name_en": "Green Tea (EGCG) + Iron",
  "subtitle_fr": "Chélation luminale réduisant l'absorption du fer non héminique ; espacer les prises d'au moins 1 à 2 heures.",
  "subtitle_en": "Luminal chelation reduces non-heme iron absorption; separate intake by at least 1–2 hours.",
  "verdict_fr": "Prudence modérée (gravité 2/4). Pris simultanément, le thé vert et l'EGCG réduisent l'absorption intestinale du fer non héminique de façon dose-dépendante. Chez l'adulte sans carence consommant un thé modéré ou de faibles doses d'EGCG, l'impact clinique reste généralement limité. En revanche, une prise simultanée ou une consommation excessive peut freiner la correction d'une carence martiale ou d'une anémie ferriprive. L'espacement horaire atténue nettement l'interaction.",
  "verdict_en": "Moderate caution (severity 2/4). Taken together, green tea and EGCG dose-dependently reduce intestinal non-heme iron absorption. In iron-replete adults consuming moderate tea or low-dose EGCG, clinical impact is usually limited. However, simultaneous dosing or heavy intake can blunt recovery from iron deficiency or iron-deficiency anemia. Separating intake substantially mitigates this pharmacokinetic interaction.",
  "mechanism_fr": "Interaction pharmacocinétique d'absorption par chélation luminale. Les polyphénols du thé vert et les catéchines à groupements galloyle, dont l'épigallocatéchine gallate (EGCG), complexent les ions de fer non héminique dans la lumière gastro-intestinale en complexes insolubles peu absorbables par les entérocytes. L'effet est surtout marqué pour le fer non héminique (aliments végétaux et la majorité des compléments oraux), tandis que le fer héminique est nettement moins sensible. L'EGCG pur inhibe moins fortement l'absorption que les infusions complètes riches en polyphénols variés. Aucune interaction pharmacodynamique directe dangereuse n'est décrite, mais l'action chélatrice devient cliniquement notable en cas d'apports faibles en fer ou d'extraits concentrés ; l'EFSA rappelle aussi qu'à ≥ 800 mg/j en complément, l'EGCG augmente les transaminases hépatiques.",
  "mechanism_en": "Pharmacokinetic absorption interaction via luminal chelation. Green tea polyphenols and galloyl-bearing catechins, including epigallocatechin gallate (EGCG), bind non-heme iron ions in the gastrointestinal lumen, forming poorly absorbed complexes unavailable to enterocytes. This predominantly affects non-heme iron (plant foods and most oral iron supplements), whereas heme iron is markedly less sensitive. Pure crystalline EGCG exerts a weaker inhibitory effect than whole tea infusions containing broader polyphenol matrices. No direct dangerous pharmacodynamic toxicity is established between the pair, though the chelation effect becomes clinically relevant with low iron stores or high-dose extracts; EFSA also notes that supplemental EGCG ≥ 800 mg/day raises serum transaminases.",
  "clinical_evidence_fr": "Essais isotopiques cohérents : chez 30 femmes à faibles réserves (essai croisé randomisé, PMID 16008116), l'EGCG pur (150 et 300 mg/j, 8 jours) a réduit l'absorption du fer non héminique de 14 % et 27 % vs placebo (p ≤ 0,05 à 300 mg ; linéaire p = 0,0002), moins que le thé entier. Un extrait de thé vert ajouté à un repas carné (n = 10, PMID 11237939) l'a abaissée de 12,1 % à 8,9 % (p < 0,01). Le thé pris avec un repas inhibe l'absorption de 49–67 % même en cas d'anémie, alors que la vitamine C l'augmente de 270–350 % (PMID 18400710). Attendre 1 h atténue de moitié l'effet du thé (3,6 % à 5,7 %, p = 0,046 ; PMID 29046302). En cohorte (n = 10 435, PMID 37637954), le thé vert corrèle inversement à la ferritine. Un cas clinique rapporte une anémie récidivante sous thé vert excessif (PMID 27830072), et un essai en thalassémie (PMID 33024552) note une baisse du fer hépatique.",
  "clinical_evidence_en": "Human isotope trials consistently confirm inhibition: in a crossover RCT of 30 women with low iron stores (PMID 16008116), pure EGCG (150 and 300 mg/day, 8 days) lowered fractional non-heme iron absorption by 14% and 27% vs placebo (p ≤ 0.05 at 300 mg; linear p = 0.0002), less than whole tea. Green tea extract added to a meat meal (n = 10, PMID 11237939) reduced absorption from 12.1% to 8.9% (p < 0.01). Tea with a rice meal cut absorption by 49–67% even in iron-deficiency anemia, while ascorbic acid raised it 270–350% (PMID 18400710). Waiting 1 h post-meal halved tea inhibition (3.6% to 5.7%, p = 0.046; PMID 29046302). In 10,435 Japanese adults (PMID 37637954), green tea intake inversely correlated with serum ferritin. A case report documented anemia with rechallenge from excessive green tea (PMID 27830072), and a thalassemia RCT (PMID 33024552) showed reduced liver iron.",
  "guidance_fr": "Pour limiter la chélation, espacer le thé vert ou les extraits d'EGCG des repas riches en fer non héminique et des compléments de fer d'au moins 1 heure (idéalement 1 à 2 heures). Éviter d'utiliser une infusion de thé pour avaler un comprimé de fer. Chez les personnes exposées (carence martiale, anémie, grossesse, règles abondantes, alimentation végétalienne) ou sous traitement martial prescrit, discuter du calendrier de prise, de l'éventuel apport concomitant de vitamine C et du suivi de la ferritine avec un médecin ou un pharmacien — sans ajuster soi-même une posologie prescrite. Éviter les compléments d'EGCG ≥ 800 mg/j (risque d'élévation des transaminases selon l'EFSA, PMID 32625874). En cas de surcharge en fer (hémochromatose, thalassémie), ne jamais recourir à l'automédication au thé vert sans avis spécialisé.",
  "guidance_en": "To minimize chelation, separate green tea or EGCG supplements from non-heme iron-rich meals and oral iron supplements by at least 1 hour (preferably 1–2 hours), and never swallow iron tablets with tea. Patients with iron deficiency, anemia, pregnancy, heavy menstrual bleeding, vegan diets, or prescribed iron therapy should discuss timing, optional vitamin C co-administration, and ferritin monitoring with a physician or pharmacist—never self-adjust prescribed dosing. Avoid concentrated EGCG supplements at ≥ 800 mg/day due to serum transaminase elevation risk (EFSA, PMID 32625874). In iron-overload conditions (hemochromatosis, thalassemia), do not self-treat with green tea or EGCG without specialist supervision.",
  "pmids": [
    "16008116",
    "11237939",
    "29046302",
    "18400710",
    "27830072",
    "37637954",
    "33024552",
    "32625874"
  ],
  "refs": [
    {
      "label": "Ullmann et al. (2005) — Pure EGCG & non-heme iron absorption RCT (PubMed 16008116)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16008116/"
    },
    {
      "label": "Samman et al. (2001) — Green tea extract & non-heme iron absorption (PubMed 11237939)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11237939/"
    },
    {
      "label": "Ahmad Fuzi et al. (2017) — 1-h tea timing interval & iron absorption RCT (PubMed 29046302)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29046302/"
    },
    {
      "label": "Thankachan et al. (2008) — Iron status, tea inhibition & vitamin C RCT (PubMed 18400710)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18400710/"
    },
    {
      "label": "EFSA ANS Panel (2018) — Safety of green tea catechins (EGCG ≥800 mg/day, PMC7009618)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7009618/"
    },
    {
      "label": "NIH ODS — Iron: Health Professional Fact Sheet (polyphenols & non-heme iron)",
      "url": "https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/"
    }
  ]
}
```