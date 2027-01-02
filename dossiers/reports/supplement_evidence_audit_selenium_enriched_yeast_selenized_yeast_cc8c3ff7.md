<!-- task_key=supplement_evidence_audit:selenium_enriched_yeast_selenized_yeast | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER 3 — Conditional, Narrow-Window Trace Element

Selenium-enriched yeast (*Saccharomyces cerevisiae*, standardized per EFSA to ≥63% organic L-selenomethionine) has high oral bioavailability, yet human aging outcomes follow a steep **U-shaped dose-response curve**. Benefit appears confined to low-baseline populations or multi-nutrient combinations; standalone supranutritional dosing (200–300 µg/day) lacks proven primary-endpoint benefit and carries measurable metabolic and mortality risks.

### 1. Human RCTs & Meta-Analyses

* **All-Cause Mortality (Denmark PRECISE, PMID 29454039):** 491 adults (60–74 y) took 100, 200, or 300 µg/d selenized yeast or placebo for 5 y plus 10 y follow-up (6,871 person-years; 158 deaths). **300 µg/d increased all-cause mortality** (HR 1.59, 95% CI 1.02–2.46); 100–200 µg/d showed non-significant dips during dosing that vanished after cessation.
* **CV Mortality Co-Intervention (KiSel-10, PMID 29641571):** 443 low-selenium elders (mean plasma Se 67 µg/L) given 200 µg/d Se yeast **plus 200 mg/d CoQ10** for 4 y had lower 12 y CV mortality (28.1% vs 38.7%; HR 0.59, 95% CI 0.42–0.81, P=0.001). Sub-studies showed preserved telomere length (PMID 36014852, n=118) and improved thyroid ratios/QoL (PMID 38714999, n=414). CoQ10 prevents attributing mortality gains to Se yeast alone.
* **Meta-Analysis (Jenkins 2020, PMID 33053149):** Across 43 RCTs (≥24 wk), **selenium alone was null** for CVD and all-cause mortality. Only antioxidant mixes containing Se lowered CVD (RR 0.77, 0.62–0.97) and all-cause mortality (RR 0.90, 0.82–0.98).
* **Cancer (NPC Trial, PMID 8971064):** 1,312 adults on 200 µg/d high-Se yeast showed **null primary skin-cancer endpoints** (BCC RR 1.10 [0.95–1.28]; SCC RR 1.14 [0.93–1.39]). Secondary cancer mortality drops (RR 0.50 [0.31–0.80]) were unconfirmed in later large trials (e.g., SELECT).
* **Type 2 Diabetes & Lipids:** NPC secondary analysis (Stranges 2007, PMID 17620655, n=1,202, 7.7 y) linked 200 µg/d to **higher T2D incidence** (HR 1.55, 1.03–2.33; top baseline tertile HR 2.70 [1.30–5.61]). Vinceti 2018 (PMID 29974401, 5 RCTs) found **T2D RR 1.11 (1.01–1.22)** (vs Kohler 2018, PMID 30563119, OR 1.18 [0.95–1.47]). Denmark PRECISE HbA1c at 2 y was null (PMID 30280459); UK PRECISE lipids (PMID 21576533) fell modestly at 100–200 µg/d but not 300 µg/d.
* **Pre-Fetched Records Note:** 8 of 11 pre-fetched records were animal/fish studies and excluded from human grading. A 2026 review flagged a U-shaped gestational diabetes link (PMID 43199692). Two companion reports from one Iranian DPN RCT (n=50, 200 µg/d Se yeast, 8 wk) reported −1.20% HbA1c (p<0.001; PMID 42631762), while between-group neuropathy symptoms (MNSI) and PAB differences were null (PMID 41504164). Short follow-up and small size warrant caution.

### 2. Oral Bioavailability & Hepatic First-Pass

Organic L-selenomethionine has >80–90% duodenal absorption. Via the portal vein, hepatic first-pass handling either (1) non-specifically incorporates it into liver/body proteins (albumin, muscle), forming a slow-release pool with longer retention than selenite/selenate, or (2) catabolizes it to selenide for regulated selenoprotein synthesis (GPx, SELENOP, deiodinases). SELENOP plateaus near ~125 µg/L plasma Se. Excess methylated metabolites clear renally; toxic loads saturate hepatic methylation and exhale dimethyl selenide (garlic breath).

### 3. Upper Limits, LiverTox & Drug Interactions

* **EFSA 2023 (PMID 36698500):** Adult UL lowered to **255 µg/d** total intake (incl. pregnancy/lactation) from alopecia/nail brittleness in SELECT (LOAEL 330 µg/d, UF 1.3).
* **NIH ODS:** Adult RDA **55 µg/d** (lactation 70 µg/d); UL **400 µg/d** (14+ y). A 200 µg/d pill plus diet readily exceeds EFSA's 255 µg/d ceiling.
* **LiverTox:** Idiosyncratic acute hepatitis is not a hallmark of nutritional Se in humans; chronic toxicity presents as **selenosis** (alopecia, brittle nails, garlic breath, GI/neurologic signs). Liver enzyme elevations occur mainly in massive inorganic overdoses or animal models.
* **Interactions:** **Warfarin** (bleeding risk; monitor INR); **levothyroxine** (T4-to-T3 conversion; monitor TSH); **cisplatin** (depletes Se; clear any chemo antioxidant use with oncology); **statins** (theoretical selenoprotein overlap); **niacin** (possible modest HDL blunting).

### 4. Practical Guidance

Avoid routine standalone 200–300 µg/d selenized yeast in Se-replete adults. Reserve low physiological doses (50–100 µg/d) for low dietary intake or confirmed low status, keeping **total intake <255 µg/d**.

```json
{
  "id": "selenium_enriched_yeast_selenized_yeast",
  "tier": 3,
  "category": "cells",
  "name_fr": "Levure enrichie en sélénium (sélénolevure)",
  "name_en": "Selenium-Enriched Yeast (Selenized Yeast)",
  "subtitle_fr": "Fenêtre étroite en U : utile uniquement en cas de statut bas, sans bénéfice isolé prouvé sur la mortalité",
  "subtitle_en": "Narrow U-shaped window: useful only for low status, with no proven standalone mortality benefit",
  "verdict_fr": "Niveau 3 — Preuve conditionnelle, marge thérapeutique étroite. Seule, la levure enrichie en sélénium échoue à réduire la mortalité globale ou cardiovasculaire en méta-analyse (43 ECR, Jenkins 2020) et sur le critère principal cancer cutané de l'essai NPC (Clark 1996). Les bénéfices de survie cardiovasculaire de KiSel-10 (HR 0,59 à 12 ans) proviennent d'une co-intervention avec 200 mg/j de CoQ10 chez des seniors suédois déficitaires (67 µg/L). À l'inverse, 200 µg/j augmentent le risque de diabète de type 2 (NPC HR 1,55 ; méta-analyse RR 1,11) et 300 µg/j augmentent la mortalité toutes causes à long terme (Denmark PRECISE, HR 1,59). Déconseillée en supplémentation longévité systématique chez l'adulte non carencé.",
  "verdict_en": "Tier 3 — Conditional evidence with a narrow therapeutic window. Standalone selenium-enriched yeast fails to reduce all-cause or cardiovascular mortality in meta-analysis (43 RCTs, Jenkins 2020) and missed the primary skin-cancer endpoint in the NPC trial (Clark 1996). The 12-year cardiovascular mortality reduction in KiSel-10 (HR 0.59) comes from co-supplementation with 200 mg/d CoQ10 in low-selenium Swedish elders (mean 67 µg/L). Conversely, 200 µg/d raises type 2 diabetes risk (NPC HR 1.55; meta-analysis RR 1.11) and 300 µg/d raises long-term all-cause mortality (Denmark PRECISE, HR 1.59). Not recommended as routine standalone longevity supplementation for replete adults.",
  "profile_fr": "La sélénolevure est obtenue par fermentation de Saccharomyces cerevisiae en présence de sélénium inorganique. Selon les spécifications EFSA, au moins 63 % du sélénium organique s'y trouve sous forme de L-sélénométhionine, complétée par des sélénocystéines et d'autres dérivés organiques. Ces composés alimentent 25 sélénoprotéines humaines clés (glutathion peroxydases GPx, sélénoprotéine P, thiorédoxine réductases, désiodases thyroïdiennes). En vieillissement cellulaire, la levure séléniée cible l'équilibre redox, le métabolisme thyroïdien et la protection endothéliale, mais son plateau physiologique de sélénoprotéine P survient vers ~125 µg/L de sélénium plasmatique. Au-delà, l'excès n'apporte aucun gain antioxydant net et expose à des effets pro-diabétogènes ou toxiques.",
  "profile_en": "Selenized yeast is produced by fermenting Saccharomyces cerevisiae with inorganic selenium. Under EFSA specifications, at least 63% of its organic selenium is L-selenomethionine, alongside selenocysteine and minor methylated selenocompounds. These supply 25 human selenoproteins including glutathione peroxidases (GPx), selenoprotein P, thioredoxin reductases, and iodothyronine deiodinases. In cellular aging, selenized yeast targets redox balance, thyroid hormone conversion, and endothelial resilience, yet selenoprotein P plateaus around ~125 µg/L plasma selenium. Intakes pushing beyond repletion provide no established extra antioxidant benefit and shift risk toward dysglycemia and toxicity.",
  "dose_form_fr": "Privilégier une levure Saccharomyces cerevisiae standardisée (≥63 % de L-sélénométhionine) avec mention claire de la dose en sélénium élémentaire. Chez l'adulte, l'apport recommandé NIH est de 55 µg/j (70 µg/j allaitement). En cas d'alimentation pauvre en sélénium (sols européens, statut bas documenté), des doses physiologiques de 50–100 µg/j suffisent généralement à corriger un déficit sans franchir la limite supérieure EFSA 2023 de 255 µg/j d'apport TOTAL (alimentation + compléments). Éviter la prise chronique de 200 µg/j hors protocole médical suivi, et proscrire 300 µg/j au long cours.",
  "dose_form_en": "Choose standardized Saccharomyces cerevisiae yeast (≥63% L-selenomethionine) clearly labeled in elemental selenium. The NIH adult RDA is 55 µg/d (70 µg/d lactation). Where dietary intake or measured status is low (e.g., some European populations), physiological doses of 50–100 µg/d typically restore repletion while keeping TOTAL intake (food plus supplements) below the 2023 EFSA UL of 255 µg/d. Avoid unsupervised chronic 200 µg/d regimens on top of selenium-adequate diets, and strictly avoid long-term 300 µg/d supplementation.",
  "safety_fr": "Marge étroite : l'EFSA (2023) a abaissé la limite supérieure (UL) adulte à 255 µg/j (LOAEL 330 µg/j issue de SELECT pour alopécie/ongles cassants, facteur 1,3) ; le NIH maintient 400 µg/j. Les risques dominants en excès chronique sont la sélénose (chute de cheveux, ongles striés, haleine aillée, troubles digestifs/neurologiques) et le diabète de type 2 (≥200 µg/j). Profil hépatique (LiverTox) : le sélénium nutritionnel ne provoque pas classiquement d'hépatite idiosyncrasique aiguë ; une atteinte hépatique reste rare, surtout rapportée lors de surdosages massifs (formes inorganiques) ou en modèles animaux. Interactions notables : warfarine (surveillance INR), lévothyroxine (suivi TSH), cisplatine/chimiothérapies (pas d'antioxydants sans aval oncologique), statines et niacine (interactions théoriques/modestes).",
  "safety_en": "Narrow safety margin: EFSA (2023) lowered the adult UL to 255 µg/d (LOAEL 330 µg/d from SELECT based on alopecia and brittle nails, UF 1.3), whereas NIH ODS retains 400 µg/d. Chronic excess causes selenosis (alopecia, brittle nails, garlic breath, GI and neurologic signs) and higher type 2 diabetes risk (≥200 µg/d). LiverTox perspective: idiosyncratic acute liver injury is not a hallmark of nutritional selenium in humans; transaminase elevations are mainly seen in massive inorganic overdoses or animal models. Key interactions: warfarin (monitor INR for bleeding risk), levothyroxine (monitor TSH due to T4-to-T3 conversion), cisplatin/chemotherapy (avoid unsupervised antioxidant use), plus minor/theoretical overlap with statins and niacin.",
  "human_evidence_fr": "Preuves humaines contrastées et dépendantes du statut initial. NPC (Clark 1996, n=1312, 200 µg/j) : critère principal nul sur les cancers cutanés, baisse secondaire de mortalité par cancer non confirmée ultérieurement ; réanalyse Stranges 2007 (n=1202) : hausse du DT2 (HR 1,55 ; IC95% 1,03–2,33 ; HR 2,70 dans le tertile basal élevé). Denmark PRECISE (Rayman 2018, n=491, 5 ans + 10 ans de suivi) : mortalité accrue à 300 µg/j (HR 1,59 ; 1,02–2,46) ; HbA1c nulle à 2 ans. KiSel-10 (Alehagen 2018, n=443) : mortalité CV réduite à 12 ans (28,1 % vs 38,7 %, HR 0,59), mais co-administré avec CoQ10. Méta-analyses : Jenkins 2020 (43 ECR) montre un effet nul du sélénium seul ; Vinceti 2018 (5 ECR) retrouve un RR DT2 de 1,11 (1,01–1,22). Un petit ECR récent sur 8 semaines (Bahari 2026, n=50, DT2+neuropathie) rapporte −1,20 % d'HbA1c, à confirmer sur durée longue.",
  "human_evidence_en": "Human evidence is mixed and baseline-dependent. NPC (Clark 1996, n=1,312, 200 µg/d): null primary non-melanoma skin cancer outcome; secondary cancer signals were not replicated in later large trials, while Stranges 2007 (n=1,202) found excess T2D (HR 1.55, 95% CI 1.03–2.33; tertile 3 HR 2.70). Denmark PRECISE (Rayman 2018, n=491, 5y dosing + 10y follow-up): 300 µg/d raised all-cause mortality (HR 1.59, 1.02–2.46); 2y HbA1c was null. KiSel-10 (Alehagen 2018, n=443): 12y CV mortality fell (28.1% vs 38.7%, HR 0.59), but confounded by CoQ10 co-intervention. Meta-analyses: Jenkins 2020 (43 RCTs) shows selenium alone is null on CVD/mortality; Vinceti 2018 (5 RCTs) shows T2D RR 1.11 (1.01–1.22). A small 8-week DPN RCT (Bahari 2026, n=50) reported −1.20% HbA1c, requiring larger, longer replication.",
  "pk_liver_fr": "Absorption intestinale élevée (>80–90 %, surtout au niveau du duodénum) pour les formes organiques de type L-sélénométhionine. Après passage dans la veine porte, le premier passage hépatique oriente la L-sélénométhionine selon deux voies : incorporation non spécifique dans les protéines corporelles et hépatiques (albumine, muscle, foie), créant une réserve à libération lente et à rétention supérieure aux sels inorganiques (sélénite/sélénate), ou catabolisme via transsulfuration libérant du séléniure pour la synthèse régulée des sélénoprotéines (GPx, SELENOP). L'homéostasie repose principalement sur l'excrétion urinaire de métabolites méthylés ; en cas de surcharge toxique, les voies de méthylation hépatique saturent et le diméthylséléniure volatil s'élimine par voie respiratoire (haleine aillée).",
  "pk_liver_en": "Oral absorption of organic selenium forms (primarily L-selenomethionine) is high (>80–90%), occurring predominantly in the duodenum. After portal transport, hepatic first-pass metabolism routes L-selenomethionine along two pathways: non-specific incorporation into general body and liver proteins (albumin, muscle, hepatic pool), creating a slow-release reserve with greater retention than inorganic selenite/selenate; or catabolism/transsulfuration to selenide for regulated synthesis of functional selenoproteins (GPx, SELENOP). Homeostasis is governed largely by urinary excretion of methylated metabolites; during excess exposure, hepatic methylation capacity saturates and volatile dimethyl selenide is exhaled (garlic breath odor).",
  "pmids": [
    "29454039",
    "29641571",
    "17620655",
    "8971064",
    "33053149",
    "29974401",
    "36698500",
    "42631762"
  ],
  "refs": [
    {
      "label": "EFSA NDA Panel (2023) — Selenium UL 255 µg/day",
      "url": "https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2023.7704"
    },
    {
      "label": "NIH ODS — Selenium Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/Selenium-HealthProfessional/"
    },
    {
      "label": "PubMed 29454039 — Denmark PRECISE Mortality RCT (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29454039/"
    },
    {
      "label": "PubMed 29641571 — KiSel-10 12-Year CV Mortality (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29641571/"
    },
    {
      "label": "PubMed 33053149 — Jenkins Meta-Analysis 43 RCTs (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33053149/"
    },
    {
      "label": "PubMed 17620655 — NPC Trial T2D Analysis (2007)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17620655/"
    }
  ]
}
```