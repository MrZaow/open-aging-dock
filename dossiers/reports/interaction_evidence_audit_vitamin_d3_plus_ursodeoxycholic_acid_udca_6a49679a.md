<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_ursodeoxycholic_acid_udca | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Ursodeoxycholic Acid (UDCA)

### Verdict: SYNERGY (Severity 1/4 — Low-Risk Complementary Combination)
Co-administration of **Vitamin D3 (cholecalciferol, OTC)** and **ursodeoxycholic acid (UDCA, Rx)** shows no established adverse pharmacokinetic interaction in humans and demonstrates **complementary pharmacodynamic and clinical support**, primarily documented in **primary biliary cholangitis (PBC)**. Evidence for *enhanced hepatic efficacy* beyond bone protection is encouraging yet **preliminary** (one small single-center RCT plus observational cohorts). All dosing and monitoring belong strictly to the prescribing physician and pharmacist.

### 1. Pharmacokinetic & Metabolic Assessment
- **CYP3A4 & P-gp/MDR1 (no clinically relevant induction in humans):** Although *in vitro* data show CYP3A4 can metabolize bile acids including UDCA and convert lithocholic acid into a PXR/VDR activator (PMID 15708356), human trials refute clinically meaningful CYP3A4 induction at therapeutic UDCA doses. In 12 early-stage PBC patients and 8 healthy volunteers, UDCA 15 mg/kg/day for 3 weeks did not alter oral budesonide metabolism or urinary 6beta-hydroxycortisol excretion, unlike rifampicin (PMID 15726657). In 8 healthy volunteers, UDCA 13 mg/kg/day for 2 weeks had no detectable effect on oral midazolam pharmacokinetics or duodenal CYP3A4/MDR1 expression, producing only a modest decrease in oral digoxin absorption (0.77 to 0.70, p = 0.01; PMID 16678547).
- **Intestinal Absorption & Calcium Physiology:** Chronic cholestasis impairs micellar solubilization of fat-soluble vitamins, driving vitamin D deficiency. In a human single-isotope study of 22 non-deficient female PBC patients, UDCA partially corrected reduced fractional calcium absorption (33.1% off vs. 36.6% on UDCA, p < 0.0058; controls 52.0%) without altering serum 25(OH)D or PTH (PMID 12181628).
- **Indirect Co-medication Caveat:** Patients prescribed bile acid sequestrants (cholestyramine, colestipol) for cholestatic pruritus or aluminum-based antacids face reduced intestinal absorption of both **UDCA** and **fat-soluble vitamins including vitamin D3**; dose spacing should be confirmed with a pharmacist.

### 2. Human Clinical Evidence
- **Randomized Controlled Trial (PMID 40676542, *BMC Gastroenterol* 2025):** Prospective trial in 60 treatment-naive PBC patients randomized to UDCA monotherapy vs. UDCA + vitamin D (1,200 IU/day; abstract specifies vitamin D without distinguishing D2 vs. D3). At year 1, combination therapy significantly improved AST, GGT, ALP, total bilirubin, PT, INR, IgM, liver stiffness (LSM, FibroTouch), albumin, and 25(OH)D, with 25(OH)D negatively correlated with LSM. Response favored combination under **Paris I (80.0% vs. 50.0%)** and **Barcelona (86.7% vs. 63.3%)** criteria. After year-2 re-randomization of the monotherapy arm, Paris I reached 86.7% vs. 53.3% (Barcelona 93.3% vs. 66.7%). *Limitations:* single-center design, small sample size (n = 60), risk of overestimating effect size, and unestablished comparison against second-line PBC agents.
- **Observational PBC Cohorts:**
  - PMID 35215528 (*Nutrients* 2022, n = 255): Baseline vitamin D deficiency (<50 nmol/L; 25% of patients) tracked with incomplete UDCA response (45% vs. 22%, p < 0.001), cirrhosis (adjusted HR 1.93; 95% CI 1.17–3.19), and liver-related mortality/transplant (HR 3.33; 95% CI 1.57–7.07).
  - PMID 25982180 (*Aliment Pharmacol Ther* 2015, n = 98): Pre-treatment vitamin D deficiency independently tracked with incomplete Paris-I response (OR 3.93; 95% CI 1.02–15.19, p = 0.047) and worse histology/outcomes. *Caveat:* observational data cannot rule out reverse causality (advanced liver disease reduces 25(OH)D).
- **Clinical Guidelines (PMID 28427765, EASL 2017 PBC):** Establish UDCA as first-line PBC therapy and support evaluating and addressing calcium/vitamin D status for PBC-related metabolic bone disease. Direct hepatic *synergy* evidence outside PBC (e.g., gallstones, PSC, pregnancy cholestasis) remains limited.

### 3. Safety & Discussion Points
- No direct adverse interaction between standard vitamin D3 and UDCA is established.
- Because UDCA modestly enhances calcium absorption in PBC (PMID 12181628) and high-dose vitamin D3 increases calcium uptake, **unmonitored high-dose supplementation** warrants caution and physician-guided 25(OH)D and calcium monitoring.
- Do not add, adjust, stop, or substitute vitamin D3 for prescribed second-line therapy without consulting the treating physician/hepatologist and pharmacist.

```json
{
  "id": "vitamin_d3_plus_ursodeoxycholic_acid_udca",
  "pair_a": "Vitamin D3",
  "pair_b": "Ursodeoxycholic acid (UDCA)",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Acide ursodésoxycholique (AUDC)",
  "name_en": "Vitamin D3 + Ursodeoxycholic Acid (UDCA)",
  "subtitle_fr": "Synergie préliminaire dans la CBP (réponse biochimique, os) sans conflit CYP3A4 démontré",
  "subtitle_en": "Preliminary synergy in PBC (biochemical response, bone support) with no demonstrated CYP3A4 conflict",
  "verdict_fr": "Aucune interaction pharmacocinétique défavorable cliniquement établie entre la vitamine D3 et l'AUDC. Dans la cholangite biliaire primitive (CBP), la correction d'une carence en vitamine D est soutenue pour la santé osseuse et pourrait améliorer la réponse à l'AUDC (preuves préliminaires). Gravité 1/4 (faible risque), à encadrer par un médecin ou pharmacien.",
  "verdict_en": "No clinically adverse pharmacokinetic interaction is established between vitamin D3 and UDCA. In primary biliary cholangitis (PBC), correcting vitamin D deficiency is guideline-supported for bone health and may enhance biochemical response to UDCA (preliminary evidence). Severity 1/4 (low-risk supportive synergy); review any supplementation with a physician or pharmacist.",
  "mechanism_fr": "Bien que CYP3A4 métabolise in vitro certains acides biliaires dont l'AUDC (PMID 15708356), les études humaines montrent que l'AUDC n'induit pas de façon pertinente CYP3A4 ni MDR1/P-gp intestinale (budésonide, midazolam ; PMID 15726657, 16678547). Physiologiquement, l'AUDC corrige en partie la malabsorption calcique de la CBP (33,1 % à 36,6 % ; PMID 12181628), complétant la vitamine D3 sur l'axe phosphocalcique. En contexte auto-immun cholestatique, les effets immunomodulateurs et antifibrotiques de la vitamine D pourraient s'ajouter à l'action cytoprotectrice de l'AUDC. Attention aux résines chélatrices (cholestyramine), qui réduisent l'absorption de l'AUDC et des vitamines liposolubles.",
  "mechanism_en": "Pharmacokinetically, although CYP3A4 can metabolize bile acids including UDCA in vitro and generate PXR/VDR-activating intermediates (PMID 15708356), human trials show therapeutic UDCA does not cause clinically meaningful induction of CYP3A4 or intestinal MDR1/P-gp (budesonide and midazolam probes; PMID 15726657, 16678547). Physiologically, UDCA partially corrects impaired fractional calcium absorption in PBC (33.1% to 36.6%; PMID 12181628), complementing vitamin D3 in calcium-bone homeostasis. In autoimmune cholestasis, vitamin D's immunomodulatory and antifibrotic signaling may add to UDCA's cytoprotective, choleretic actions. Note that co-prescribed bile acid sequestrants (e.g., cholestyramine) can impair absorption of both UDCA and fat-soluble vitamin D3.",
  "clinical_evidence_fr": "Un essai randomisé monocentrique de 2025 (60 patients CBP naïfs ; PMID 40676542) a comparé AUDC seul vs AUDC + vitamine D (1 200 UI/j ; forme D2/D3 non précisée). À 1 an, l'association a amélioré significativement PAL, GGT, ASAT, bilirubine, albumine, TP/INR, IgM, rigidité hépatique (LSM) et 25(OH)D, avec une meilleure réponse Paris I (80,0 % vs 50,0 %) et Barcelona (86,7 % vs 63,3 %). Deux cohortes CBP relient une carence en 25(OH)D à une réponse incomplète à l'AUDC (n = 255 : 45 % vs 22 %, HR cirrhose 1,93 ; PMID 35215528 ; n = 98 : OR 3,93 ; PMID 25982180), sans prouver la causalité. Limites : petit effectif monocentrique, absence de réplication multicentrique. Les recommandations EASL (PMID 28427765) soutiennent le suivi vitamine D/calcium dans la CBP.",
  "clinical_evidence_en": "A 2025 single-center randomized trial (60 treatment-naive PBC patients; PMID 40676542) compared UDCA monotherapy with UDCA plus vitamin D (1,200 IU/day; D2 vs. D3 not specified in the abstract). At year 1, combination therapy significantly improved ALP, GGT, AST, total bilirubin, albumin, PT/INR, IgM, liver stiffness (LSM), and 25(OH)D, with higher Paris I (80.0% vs. 50.0%) and Barcelona (86.7% vs. 63.3%) response rates. Two observational PBC cohorts reinforce this link: baseline vitamin D deficiency tracked with incomplete UDCA response (n = 255: 45% vs. 22%, cirrhosis HR 1.93, transplant/death HR 3.33; PMID 35215528; n = 98: Paris-I OR 3.93; PMID 25982180), though reverse causality cannot be excluded. Limitations include small single-center RCT size and lack of replication against second-line agents. EASL guidelines (PMID 28427765) endorse vitamin D/calcium care in PBC.",
  "guidance_fr": "Ne débutez, ne modifiez ni n'arrêtez la vitamine D3 ou l'AUDC sans l'avis de votre médecin, hépatologue ou pharmacien. L'AUDC étant un médicament sur ordonnance, toute supplémentation doit être discutée en consultation afin d'évaluer la 25(OH)D, la calcémie et l'indication précise (les preuves de synergie hépatique hors CBP restent limitées). Évitez toute auto-supplémentation à forte dose, la hausse conjointe de l'absorption calcique justifiant un suivi biologique. La vitamine D3 ne remplace pas un traitement de seconde ligne prescrit. Si un chélateur des acides biliaires (cholestyramine) ou un antiacide aluminique est aussi prescrit, demandez au pharmacien de vérifier l'espacement des prises.",
  "guidance_en": "Always discuss starting, stopping, or adjusting vitamin D3 or UDCA with your prescribing physician, hepatologist, or pharmacist; never self-dose based on trial regimens. Because UDCA is a prescription medication, vitamin D3 supplementation should be evaluated clinically with attention to serum 25(OH)D, calcium monitoring (especially given UDCA's modest increase in calcium absorption), and the specific diagnosis—hepatic synergy data outside PBC remain limited. Avoid unmonitored high-dose supplementation, and never substitute vitamin D3 for prescribed second-line liver therapy. If a bile acid sequestrant (e.g., cholestyramine) or aluminum-based antacid is also taken, ask your pharmacist how to separate doses to protect absorption of both UDCA and fat-soluble vitamins.",
  "pmids": [
    "40676542",
    "35215528",
    "25982180",
    "12181628",
    "15726657",
    "16678547",
    "15708356",
    "28427765"
  ],
  "refs": [
    {
      "label": "BMC Gastroenterol 2025 RCT: UDCA + vitamin D in PBC (PMID 40676542)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40676542/"
    },
    {
      "label": "Nutrients 2022 Cohort: Vitamin D & UDCA outcomes in PBC (PMID 35215528)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35215528/"
    },
    {
      "label": "Aliment Pharmacol Ther 2015: Baseline 25(OH)D & UDCA response (PMID 25982180)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25982180/"
    },
    {
      "label": "Osteoporos Int 2002: UDCA & fractional calcium absorption (PMID 12181628)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12181628/"
    },
    {
      "label": "Hepatology 2005: UDCA has no relevant CYP3A induction (PMID 15726657)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15726657/"
    },
    {
      "label": "EASL Clinical Practice Guidelines: PBC (J Hepatol 2017, PMID 28427765)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28427765/"
    }
  ]
}
```