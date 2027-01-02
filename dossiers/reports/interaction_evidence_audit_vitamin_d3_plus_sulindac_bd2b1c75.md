<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sulindac | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Verdict — NEUTRAL (Severity 1/4)

No clinically significant pharmacokinetic (PK) or pharmacodynamic (PD) drug–drug interaction is established in humans between **vitamin D3 (cholecalciferol, OTC)** and **sulindac (Rx NSAID)** at usual intakes. Neither major drug-interaction resources (Drugs.com, NIH ODS) nor the foundational sulindac pharmacokinetic review (PMID: 9195115) identify vitamin D as a clinically relevant interacting partner. Because sulindac is a prescription NSAID with renal, gastrointestinal (GI), cardiovascular, and hepatic liabilities—and excessive vitamin D3 causes hypercalcemia and dehydration—concurrent use (especially in CKD, older adults, or high-dose supplementation) warrants **physician or pharmacist discussion** rather than self-directed dosing.

## 1. Direct Evidence Audit

- **Human clinical trials:** No active or completed randomized controlled trial was found evaluating combined vitamin D3 and sulindac as active experimental co-interventions.
- **Preclinical *in vitro* study (PMID: 34472641):** The sole direct pair publication evaluated sulindac plus vitamin D3 in **MCF-7 human breast cancer cells** (24–72 h), showing synergistic growth inhibition, increased apoptosis (higher BAX, lower BCL-2 mRNA), reduced intracellular β-catenin, and modulation of the AMPK/Akt/β-catenin axis without altering P65/p-P65 ratios. **Translation caveat:** This single *in vitro* cell-line study cannot justify a human `SYNERGY` verdict, cancer prevention claim, or dosing decision.

## 2. Pharmacokinetic (PK) Assessment

- **Sulindac (PMID: 9195115, 16214918, 16118328):** Oral prodrug rapidly absorbed, extensively albumin-bound, reversibly reduced to active **sulindac sulfide** (anti-inflammatory/analgesic), and irreversibly oxidized to **sulindac sulfone**. Active sulfide is inactivated by hepatic microsomal **FMO3** (E158K/E308G polymorphisms alter polyp regression in FAP patients given sulindac 150 mg BID; PMID: 16214918). Parent sulindac, sulfone, and their glucuronides are excreted in urine; **CYP2C9 accounts for ≤20% of overall sulindac clearance** (no meaningful genotype impact; PMID: 16118328). Sulindac and metabolites accumulate during chronic BID dosing, with elevated levels in cirrhosis and older adults, and increased free fractions plus metabolite accumulation in end-stage renal disease (PMID: 9195115).
- **Vitamin D3 (PMID: 24529992, 31867158):** Metabolized to 25(OH)D mainly by **CYP2R1**, activated to 1,25(OH)2D3 by **CYP27B1**, and catabolized by **CYP24A1** (and partly **CYP3A4**). Active 1,25(OH)2D3 activates nuclear **VDR/RXRα** to induce human **CYP3A4/CYP3A5** transcription in an organ- and species-specific manner (PMID: 31867158).
- **Overlap conclusion:** Principal clearance pathways do not materially overlap (FMO3/glucuronidation/minor CYP2C9 vs. CYP2R1/CYP27B1/CYP24A1/CYP3A4). Theoretical albumin-binding displacement or VDR-mediated CYP3A4 regulation has no demonstrated clinical impact on sulindac exposure.

## 3. Pharmacodynamic (PD) & Indirect Safety Context

- **No direct PD conflict:** Usual vitamin D3 intakes do not antagonize COX inhibition or directly amplify NSAID GI/bleeding effects in documented human studies.
- **Indirect renal/electrolyte risk:** NSAIDs are linked to acute kidney injury (AKI), progressive eGFR loss in CKD, electrolyte derangements, and hypervolemia (PMID: 32479922). Rare vitamin D toxicity (typically 25(OH)D >150 ng/mL / 375 nmol/L) causes hypercalcemia, vomiting, polyuria, and dehydration (PMID: 30294301), which could indirectly worsen NSAID renal vulnerability or occur sooner in vitamin D hypersensitivity (e.g., granulomatous disease).
- **Shared co-medication watchpoints:** **Thiazide diuretics** (e.g., hydrochlorothiazide) interact independently with both sulindac (PMID: 9195115) and vitamin D (hypercalcemia risk per NIH ODS); **cholestyramine** affects both sulindac PK (PMID: 9195115) and fat-soluble vitamin D absorption (NIH ODS).
- **Rx label warnings (DailyMed):** Sulindac carries FDA boxed warnings for serious cardiovascular thrombotic events and serious GI bleeding, ulceration, or perforation, especially in older adults.

## 4. Clinical Framing (Rx Agent)

Patients prescribed sulindac should **discuss all OTC supplements—including vitamin D3—with their prescribing physician or pharmacist**. Do not modify sulindac therapy, start high-dose vitamin D3, or pursue off-label anticancer combinations based on *in vitro* findings. Monitoring renal function, liver status, serum calcium/25(OH)D when indicated, and co-medications belongs solely to the treating clinician.

*Educational pharmacology audit only; not personal medical or dosing advice.*

```json
{
  "id": "vitamin_d3_plus_sulindac",
  "pair_a": "Vitamin D3",
  "pair_b": "Sulindac",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sulindac",
  "name_en": "Vitamin D3 + Sulindac",
  "subtitle_fr": "Aucune interaction clinique directe établie ; la synergie anticancéreuse reste strictement in vitro.",
  "subtitle_en": "No direct human clinical interaction established; reported anticancer synergy remains strictly in vitro.",
  "verdict_fr": "Neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement significative n'est établie chez l'humain entre la vitamine D3 (cholécalciférol, OTC) et le sulindac (AINS sur ordonnance) aux apports usuels. L'unique étude directe porte sur des cellules MCF-7 in vitro (PMID 34472641), sans essai clinique humain, ce qui ne justifie pas un verdict de synergie. Une discussion avec le médecin ou le pharmacien reste indispensable avant toute supplémentation, notamment à forte dose ou en cas de fragilité rénale, du fait du profil Rx du sulindac.",
  "verdict_en": "Neutral (severity 1/4): no clinically significant pharmacokinetic or pharmacodynamic interaction is established in humans between OTC vitamin D3 (cholecalciferol) and prescription sulindac (NSAID) at usual intakes. The only direct study evaluates MCF-7 breast cancer cells in vitro (PMID 34472641), with no human clinical trials, so a synergy verdict is unwarranted. Because sulindac is a prescription NSAID, any concurrent supplementation—especially high-dose vitamin D3 or in patients with renal vulnerability—should be discussed with a physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques principales se recoupent peu. Le sulindac (prodrogue) est réduit de façon réversible en sulfure actif (inactivé par la FMO3 hépatique, PMID 16214918), oxydé en sulfone puis glucuroconjugué ; le CYP2C9 représente ≤20 % de sa clairance globale (PMID 16118328) et les espèces actives s'accumulent en cas de cirrhose ou d'insuffisance rénale terminale (PMID 9195115). La vitamine D3 est hydroxylée par CYP2R1/CYP27B1, catabolisée par CYP24A1 (PMID 24529992) et active la transcription de CYP3A4/CYP3A5 via le VDR (PMID 31867158), sans impact démontré sur le sulindac. In vitro (MCF-7), l'association module l'axe AMPK/Akt/β-caténine (PMID 34472641). Seul un surdosage en vitamine D (hypercalcémie, déshydratation) pourrait indirectement aggraver le risque rénal des AINS.",
  "mechanism_en": "Primary metabolic pathways show minimal overlap. Sulindac (a prodrug) is reversibly reduced to active sulindac sulfide (inactivated by hepatic FMO3, PMID 16214918), irreversibly oxidized to sulindac sulfone, and glucuronidated; CYP2C9 accounts for ≤20% of overall clearance (PMID 16118328), with metabolite accumulation in cirrhosis and end-stage renal disease (PMID 9195115). Vitamin D3 is hydroxylated by CYP2R1/CYP27B1, catabolized by CYP24A1 (PMID 24529992), and induces CYP3A4/CYP3A5 transcription via VDR (PMID 31867158), with no demonstrated clinical effect on sulindac exposure. In vitro (MCF-7), the pair modulates the AMPK/Akt/β-catenin axis (PMID 34472641). Only excessive vitamin D toxicity (hypercalcemia, dehydration) could indirectly compound NSAID-related renal strain.",
  "clinical_evidence_fr": "Aucun essai clinique randomisé ni série humaine n'évalue spécifiquement l'association vitamine D3 + sulindac comme co-intervention. La littérature pharmacologique de référence ne recense pas la vitamine D parmi les interactions majeures du sulindac (PMID 9195115), ni parmi les alertes Drugs.com ou NIH ODS. La seule publication directe (PMID 34472641) montre une inhibition synergique in vitro sur cellules de cancer du sein MCF-7 (apoptose, hausse BAX, baisse BCL-2 et β-caténine), non transposable en clinique. Les preuves de sécurité reposent sur les risques propres aux AINS en maladie rénale chronique (IRA, déclin du DFG ; PMID 32479922) et sur la toxicité rare de la vitamine D (25(OH)D >150 ng/mL / 375 nmol/L, hypercalcémie ; PMID 30294301).",
  "clinical_evidence_en": "No randomized controlled trial or dedicated human study evaluates vitamin D3 plus sulindac as a co-intervention. Foundational sulindac pharmacokinetic review data (PMID 9195115), Drugs.com, and NIH ODS do not list vitamin D among sulindac's clinical drug interactions. The sole direct study (PMID 34472641) reports synergistic antiproliferative and pro-apoptotic effects (increased BAX, reduced BCL-2 and β-catenin) strictly in MCF-7 breast cancer cells in vitro, which cannot establish human clinical benefit. Indirect safety context comes from NSAID renal risk reviews (AKI, eGFR decline in CKD; PMID 32479922) and vitamin D toxicity reviews showing hypercalcemia typically above 25(OH)D 150 ng/mL (375 nmol/L; PMID 30294301).",
  "guidance_fr": "Le sulindac étant un médicament sur ordonnance (AINS à risques cardiovasculaire, digestif et rénal documentés), toute prise concomitante ou ajustement de vitamine D3 doit être discuté avec le médecin prescripteur ou le pharmacien — jamais en automédication ni pour un objectif anticancéreux fondé sur des données in vitro. Signaler au professionnel tout antécédent de maladie rénale chronique, de cirrhose, d'hypercalcémie, de maladie granulomateuse ou de déshydratation, ainsi que les traitements partagés à surveiller (diurétiques thiazidiques ou cholestyramine, qui interagissent séparément avec les deux substances). Ce contenu est purement informatif et ne constitue pas un avis posologique personnalisé.",
  "guidance_en": "Because sulindac is a prescription NSAID carrying established cardiovascular, gastrointestinal, and renal risks, discuss any concurrent vitamin D3 use or dose change strictly with the prescribing physician or pharmacist—never self-adjust prescription therapy or pursue off-label anticancer combinations based on in vitro data. Flag chronic kidney disease, cirrhosis, prior hypercalcemia, granulomatous disorders, dehydration, and shared third-party medications (such as thiazide diuretics or cholestyramine, which interact independently with both agents). Educational framing only; this summary does not provide personal dosing advice.",
  "pmids": [
    "34472641",
    "9195115",
    "16214918",
    "16118328",
    "24529992",
    "31867158",
    "32479922",
    "30294301"
  ],
  "refs": [
    {
      "label": "PubMed 34472641: Sulindac + vitamin D3 in MCF-7 cells in vitro (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34472641/"
    },
    {
      "label": "PubMed 9195115: Clinical pharmacokinetics of sulindac (Davies & Watson, 1997)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9195115/"
    },
    {
      "label": "PubMed 32479922: NSAIDs in CKD: Are They Safe? (Baker & Perazella, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32479922/"
    },
    {
      "label": "PubMed 30294301: Vitamin D Toxicity — Clinical Perspective (2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30294301/"
    },
    {
      "label": "DailyMed (NLM): Sulindac prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.label?labeltype=all&query=sulindac"
    },
    {
      "label": "NIH ODS: Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```