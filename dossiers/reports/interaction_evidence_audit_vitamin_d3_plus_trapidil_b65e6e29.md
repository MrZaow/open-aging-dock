<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_trapidil | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Trapidil (OTC x Rx)

**Classification:** `NEUTRAL` | **Severity:** `1/4` (No documented human interaction; unstudied combination)

### 1. Direct Pair Literature Search
A targeted NCBI PubMed query for `(trapidil) AND (vitamin D OR cholecalciferol OR calcitriol)` returned **1 record** overall: **PMID 2168354** (Graham et al., *Int J Radiat Oncol Biol Phys*, 1990). Crucially, that study evaluated 13 drugs **separately** in a rat hemithorax radiation lung-injury model—vitamin D3 reduced vascular permeability-surface area product (PS), whereas trapidil showed no significant effect. It did **not** co-administer the two agents and provides no clinical interaction data. **Zero human clinical trials, pharmacokinetic interaction studies, or case reports** address combined vitamin D3 and trapidil use.

### 2. Pharmacokinetic Assessment (Metabolism, Clearance & Transporters)
- **Trapidil (triazolopyrimidine vasodilator/antiplatelet/PDGF antagonist):** A PubMed search combining trapidil with major enzymes and transporters (`CYP1A2`, `CYP2C9`, `CYP2C19`, `CYP2D6`, `CYP3A4`, `CYP2E1`, `UGT`, `P-glycoprotein`) yielded **0 records**. However, human pharmacokinetic studies establish predominantly **hepatic, auto-inducible clearance** to its major metabolite **desethyl-trapidil (M1)**:
  - **PMID 8904615** (Harder et al., *Br J Clin Pharmacol*, 1996): Steady-state AUC decreased relative to day 1 (day 5/day 1 ratio `0.64`, 90% CI `0.58–0.73`), indicating metabolic autoinduction. In Child B cirrhosis, AUC was ~`1.45–1.48x` higher than in controls and correlated inversely with the MEGX hepatic function test (`r = -0.516` single dose, `P = 0.048`; `r = -0.548` steady state, `P = 0.042`), while steady-state elimination half-life remained short (`2.4 ± 1.1 h`).
  - **PMID 8930776** (Berndt et al., *J Clin Pharmacol*, 1996): After IV bolus (`100 mg`), total plasma clearance fell significantly in hepatic cirrhosis (`96 mL/min` vs `258 mL/min` in healthy controls and `252 mL/min` in noncirrhotic liver disease).
  - **PMID 9049457** (Thürmann et al., *Clin Nephrol*, 1997): Across creatinine clearance groups (`133.7`, `63.6`, and `17.9 mL/min`; non-hemodialysis), AUC showed no relationship with renal function, while day 4 AUC dropped from `16.9–22.2` to `10.8–14.4 µg/mL·h`. Notably, **one patient co-medicated with tamoxifen** displayed markedly elevated trapidil and desethyl-trapidil concentrations, suggesting susceptibility to hepatic drug interactions.
- **Vitamin D3 (cholecalciferol):** Activated primarily via **CYP2R1** (25-hydroxylation) and **CYP27B1** (1α-hydroxylation) and catabolized by **CYP24A1** (**PMID 24529992**, Bikle, 2014). **CYP3A4** also contributes to vitamin D biotransformation and polymorphic variability (**PMID 35654576**, Kasarla et al., 2022). Mechanistically, vitamin D3 can induce intestinal CYP3A expression, though a mouse study (**PMID 34669728**, Annu et al., 2021) found lower duodenal CYP3A in vitamin D3–deficient animals **without** translating into systemic pharmacokinetic interactions with CYP3A substrates dexamethasone or dasatinib.
- **Absorption / Chelation:** Fat-soluble cholecalciferol has no known chelation or gastric absorption conflict with trapidil.
- **PK Synthesis:** No shared pathway blockade is demonstrated. A minor, unconfirmed theoretical CYP-mediated interaction cannot be completely excluded given trapidil's uncharacterized hepatic enzymes and vitamin D3's CYP3A4 interplay, particularly in cirrhosis or polypharmacy.

### 3. Pharmacodynamic Assessment
- **Antiplatelet / Bleeding:** Trapidil inhibits platelet spreading, aggregation, and arachidonic-acid–stimulated TXA2 synthesis by `40–50%` in vitro (**PMID 6419377**, Mazurov et al., 1983). Vitamin D3 has no established clinically significant antiplatelet or bleeding hazard.
- **Synergy / Electrolytes / Organ Risks:** No human evidence supports additive cardiovascular, antirestenotic, or skeletal synergy between these agents. Standard nutritional vitamin D3 does not pose a documented pharmacodynamic conflict with trapidil; excessive vitamin D3 causing hypercalcemia would independently affect vascular/renal physiology and warrants medical supervision.

### 4. Clinical Safety Framing (Rx Agent)
Because trapidil is a prescription cardiovascular medication whose exact human metabolizing enzymes remain unmapped in PubMed and whose clearance declines sharply in cirrhosis, **all decisions regarding starting, stopping, or continuing vitamin D3 alongside trapidil should be discussed with the prescribing physician or pharmacist**. No personal dosing advice is provided. Monitoring (e.g., serum `25(OH)D`, calcium, and liver function where clinically indicated) remains under clinician guidance.

```json
{
  "id": "vitamin_d3_plus_trapidil",
  "pair_a": "Vitamin D3",
  "pair_b": "Trapidil",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Trapidil",
  "name_en": "Vitamin D3 + Trapidil",
  "subtitle_fr": "Aucune interaction clinique documentée chez l'humain ; association non étudiée nécessitant un avis médical de routine.",
  "subtitle_en": "No documented human clinical interaction; unstudied OTC-Rx pairing warranting routine physician or pharmacist review.",
  "verdict_fr": "Neutre (sévérité 1/4) — Aucune interaction clinique documentée ni preuve de synergie entre la vitamine D3 (cholécalciférol) et le trapidil chez l'humain. L'absence d'étude dédiée impose toutefois une vérification de routine auprès du médecin ou du pharmacien.",
  "verdict_en": "Neutral (severity 1/4) — No documented human clinical interaction and no evidence of synergy between vitamin D3 (cholecalciferol) and trapidil. Because the pairing has not been formally studied, routine review with a prescribing physician or pharmacist is advised.",
  "mechanism_fr": "La vitamine D3 est activée par CYP2R1/CYP27B1 et catabolisée par CYP24A1, avec une contribution secondaire de CYP3A4 et une induction intestinale potentielle de CYP3A4 (modèles animaux sans impact systémique sur dexaméthasone/dasatinib). Le trapidil, vasodilatateur, antiagrégant plaquettaire (inhibition du TXA2 de 40 à 50 % in vitro) et antagoniste du PDGF, subit une élimination hépatique auto-inductible vers le déséthyl-trapidil (M1), mais ses isoenzymes CYP/UGT/P-gp exactes restent non caractérisées dans PubMed. Aucun chevauchement d'absorption ni conflit pharmacodynamique hémorragique n'est établi ; seule une interaction hépatique théorique mineure ne peut être totalement exclue.",
  "mechanism_en": "Vitamin D3 is activated by CYP2R1 and CYP27B1 and catabolized by CYP24A1, with secondary CYP3A4 involvement and potential intestinal CYP3A4 induction (though mouse data showed no systemic interaction with dexamethasone or dasatinib). Trapidil, a vasodilator, antiplatelet agent (40–50% in vitro TXA2 inhibition), and PDGF antagonist, undergoes auto-inducible hepatic clearance to desethyl-trapidil (M1), yet its exact human CYP/UGT/P-gp isoforms are uncharacterized in PubMed. No chelation, absorption conflict, or overlapping bleeding mechanism is established; only a minor theoretical hepatic interaction cannot be entirely excluded.",
  "clinical_evidence_fr": "Une seule publication PubMed mentionne les deux molécules (Graham 1990, PMID 2168354) : une étude chez le rat évaluant 13 agents séparément contre les lésions pulmonaires radiques, sans co-administration. Aucun essai clinique, étude pharmacocinétique ou cas clinique humain n'a évalué l'association. Les données pharmacocinétiques humaines du trapidil montrent une auto-induction (AUC jour 5/jour 1 = 0,64 ; t½ ~2,4 h), une clairance fortement réduite dans la cirrhose (96 vs 258 mL/min), une indépendance rénale et un cas isolé de concentrations nettement accrues sous tamoxifène.",
  "clinical_evidence_en": "Only one PubMed record mentions both agents (Graham 1990, PMID 2168354): a rat radiation lung-injury study testing 13 drugs separately, without co-administration. Zero human clinical trials, pharmacokinetic studies, or case reports evaluate the combination. Human trapidil PK studies show metabolic autoinduction (day 5/day 1 AUC ratio 0.64; steady-state t½ ~2.4 h), markedly reduced clearance in cirrhosis (96 vs 258 mL/min), minimal renal dependence, and one isolated case of sharply elevated trapidil and M1 levels during tamoxifen comedication.",
  "guidance_fr": "Le trapidil étant un médicament sur ordonnance au métabolisme hépatique non totalement élucidé, toute prise ou modification de vitamine D3 en parallèle doit être discutée avec le médecin prescripteur ou le pharmacien (sans auto-ajustement). Cette vérification est particulièrement utile en cas d'insuffisance hépatique/cirrhose, de polymédication ou de supplémentation en vitamine D3 à forte dose, pour laquelle un suivi biologique (25(OH)D, calcémie) relève du médecin.",
  "guidance_en": "Because trapidil is a prescription drug whose specific hepatic metabolizing enzymes remain unmapped, discuss starting, stopping, or continuing vitamin D3 with the prescribing physician or pharmacist rather than self-adjusting. This review is especially prudent in hepatic impairment or cirrhosis, polypharmacy, or high-dose vitamin D3 use, where any laboratory monitoring (such as 25(OH)D or serum calcium) should be directed by a clinician.",
  "pmids": [
    "2168354",
    "8904615",
    "8930776",
    "9049457",
    "6419377",
    "24529992",
    "35654576",
    "34669728"
  ],
  "refs": [
    {
      "label": "Graham et al. (1990) - Int J Radiat Oncol Biol Phys (sole PubMed hit; rat lung model)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2168354/"
    },
    {
      "label": "Harder et al. (1996) - Br J Clin Pharmacol (trapidil PK, autoinduction & cirrhosis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8904615/"
    },
    {
      "label": "Berndt et al. (1996) - J Clin Pharmacol (trapidil clearance in chronic liver disease)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8930776/"
    },
    {
      "label": "Thürmann et al. (1997) - Clin Nephrol (trapidil renal PK & tamoxifen outlier)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9049457/"
    },
    {
      "label": "Mazurov et al. (1983) - Thromb Res (trapidil antiplatelet & TXA2 mechanism)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6419377/"
    },
    {
      "label": "Kasarla et al. (2022) - Endocrinol Metab (vitamin D & CYP3A4 interaction review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35654576/"
    }
  ]
}
```