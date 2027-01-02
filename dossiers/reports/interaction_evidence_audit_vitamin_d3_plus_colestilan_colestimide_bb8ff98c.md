<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_colestilan_colestimide | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Executive Assessment

**Verdict:** `CAUTION` | **Severity:** `2 / 4` (Low-to-moderate, manageable luminal risk)
**Pair:** Vitamin D3 (cholecalciferol, OTC) + Colestilan / Colestimide (MCI-196, Rx anion-exchange resin; EU brand *BindRen*, withdrawn 26 March 2015 at the request of Mitsubishi Tanabe Pharma Europe Ltd; used in Japan as *Cholebine*).

No dedicated human pharmacokinetic or randomized interaction trial has directly measured oral cholecalciferol bioavailability with colestilan. The `CAUTION` classification balances **class-level bile-acid-sequestrant pharmacology** against **reassuring 1-year regulatory labeling** for colestilan.

## Pharmacokinetic & Pharmacodynamic Mechanisms

- **No systemic PK interaction:** In a ¹⁴C-colestilan study (12 healthy subjects, 9 g/day), whole-blood radioactivity remained below quantification and mean cumulative fecal excretion reached 99.66% by 216 h (PMID `20000888`). CYP450, UGT, and systemic transporter interactions are not expected.
- **Luminal bile-acid sequestration:** Pre-meal colestimide (1.5 g) lowered 30-min serum ursodeoxycholic acid by >50% in 4 of 5 healthy men and reduced postprandial total serum bile acids in all subjects (PMID `11770838`). Because vitamin D3 relies on bile-acid micelles for absorption, sequestration can impair uptake, as shown with cholestyramine in rats while calcium absorption remained unchanged (PMID `4318526`).
- **Enterohepatic cycling & resin adsorption:** Sequestrants may also reduce intestinal reabsorption of 25-hydroxyvitamin D undergoing enterohepatic circulation (PMID `66519`). Direct luminal binding is plausible given colestilan's near-complete in vitro adsorption of fat-soluble vitamin K, vitamin C, and folic acid at pH 6.8 (PMID `20040349`; vitamin D3 was not assayed).
- **Mineral metabolism (CKD-MBD):** Colestilan contains no calcium and maintained stable serum calcium over 1 year in CKD 5D versus sevelamer (PMID `24302608`). Vitamin D status nonetheless intersects physiologically with calcium, phosphate, and PTH management.

## Clinical Evidence Synthesis

| Tier | Source | Key Finding |
| :--- | :--- | :--- |
| Regulatory labeling | EMA *BindRen* SmPC, Sec. 4.4 (n = 1,410 CKD 5D, ≤1 yr, ≤15 g/day) | No clinically relevant drop in absorption of vitamins A, D, E, or K overall; caution and monitoring still advised in high-risk groups. |
| Colestilan *in vitro* | Takagi et al., 2010 (PMID `20040349`) | Assayed B6, B12, C, K, and folate (not D3); near-complete adsorption of vitamin K, C, and folate. |
| Colestilan human data | PMID `20000888`, `11770838`, `24302608` | Non-absorbed resin; lowers postprandial bile-acid uptake; stable serum calcium over 1 yr in CKD 5D. |
| Class data (older BAS) | PMID `8757561`, `8660081`, `66519`, `4318526` | Cholestyramine (8 g/day, 1 yr) lowered mean 25(OH)D in children; adherent adolescents on colestipol (10 g/day) had larger 25(OH)D declines; cholestyramine worsened 25(OH)D malabsorption with osteomalacia in PBC; disrupted vitamin D3 micelles in rats. |

## Evidence Gaps & Limitations

- No direct cholecalciferol AUC/Cmax interaction trial exists with colestilan at any dose.
- EMA SmPC interaction trials evaluated colestilan only up to 9 g/day; greater binding at doses up to 15 g/day cannot be excluded.
- Older sequestrant data (cholestyramine, colestipol) may overstate risk relative to colestilan's 1-year dialysis cohort outcomes.

## Physician / Pharmacist Discussion Framing

Colestilan (colestimide) is a prescription medicine; timing, monitoring, and supplementation decisions belong strictly with the **prescribing physician or pharmacist** (no personal dosing advice):
- **Spacing precaution:** EMA *BindRen* SmPC Section 4.5 recommends giving oral agents whose bioavailability matters **at least 1 hour before or 3 hours after** colestilan.
- **Monitoring:** In patients prone to fat-soluble vitamin deficiency (malabsorption syndromes, CKD on dialysis, pregnancy/breastfeeding, or coumarin anticoagulants), clinicians may periodically review 25(OH)D, calcium, phosphate, and PTH (plus vitamins A, E, and coagulation parameters for vitamin K).
- **Availability:** *BindRen* was withdrawn from the EU on 26 March 2015, though colestimide remains used under regional approvals such as Japan.

```json
{
  "id": "vitamin_d3_plus_colestilan_colestimide",
  "pair_a": "Vitamin D3",
  "pair_b": "Colestilan (Colestimide)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Colestilan (Colestimide)",
  "name_en": "Vitamin D3 + Colestilan (Colestimide)",
  "subtitle_fr": "Risque théorique et de classe de baisse d'absorption intestinale (résine chélatrice des acides biliaires) ; données cliniques rassurantes à 1 an.",
  "subtitle_en": "Theoretical and class-level risk of reduced intestinal absorption via bile-acid sequestration; 1-year clinical trial labeling was reassuring.",
  "verdict_fr": "Prudence modérée (gravité 2/4). Aucun essai humain direct n'a évalué l'impact du colestilan sur l'absorption orale du cholécalciférol, mais en tant que résine échangeuse d'anions non absorbée fixant les acides biliaires, un risque de moindre solubilisation micellaire et d'adsorption luminale existe par effet de classe. Dans son RCP européen (BindRen, autorisation retirée dans l'UE le 26 mars 2015), aucune réduction cliniquement pertinente de l'absorption des vitamines A, D, E ou K n'a été observée jusqu'à 1 an, mais une prudence et un suivi sont recommandés chez les patients vulnérables aux carences liposolubles.",
  "verdict_en": "Moderate caution (severity 2/4). No dedicated human drug-interaction trial has directly measured oral cholecalciferol bioavailability with colestilan, yet as a non-absorbed bile-acid-binding anion-exchange resin it carries a plausible class risk of reduced micellar solubilization and luminal binding. The EU BindRen SmPC (withdrawn from the EU on 26 March 2015) noted no clinically relevant reduction in absorption of vitamins A, D, E, or K in studies up to 1 year, while advising caution and monitoring in patients prone to fat-soluble vitamin deficiency.",
  "mechanism_fr": "Le colestilan (colestimide, MCI-196) n'est pas absorbé par voie digestive (99,66 % d'excrétion fécale chez l'humain, PMID 20000888), ce qui exclut toute interaction systémique via CYP450, UGT ou transporteurs hépatiques/rénaux. L'interaction potentielle est strictement intraluminale : la résine séquestre les acides biliaires postprandiaux (baisse démontrée de l'absorption biliaire/UDCA chez l'homme, PMID 11770838), ce qui peut perturber la formation des micelles nécessaires à l'absorption de la vitamine D3 liposoluble (mécanisme démontré avec la cholestyramine, PMID 4318526) et potentiellement interrompre le cycle entérohépatique de la 25(OH)D (PMID 66519). Une adsorption directe sur la résine est plausible par analogie avec l'adsorption in vitro quasi totale de la vitamine K par le colestilan (PMID 20040349).",
  "mechanism_en": "Colestilan (colestimide, MCI-196) is not systemically absorbed (99.66% fecal excretion in humans, PMID 20000888), excluding CYP450, UGT, or systemic transporter interactions. Any interaction is strictly luminal: the resin binds postprandial bile acids (confirmed by reduced initial UDCA and total bile-acid absorption in men, PMID 11770838), which can impair micellar solubilization required for fat-soluble vitamin D3 uptake (demonstrated with cholestyramine, PMID 4318526) and potentially disrupt enterohepatic cycling of 25-hydroxyvitamin D (PMID 66519). Direct resin binding is also plausible by analogy with colestilan's near-complete in vitro adsorption of fat-soluble vitamin K (PMID 20040349).",
  "clinical_evidence_fr": "Les données directes sur le couple vitamine D3 + colestilan sont limitées. L'étude in vitro de Takagi et al. (2010, PMID 20040349) a testé les vitamines B6, B12, C, K et folates (mais pas la vitamine D3), montrant une adsorption quasi complète de la vitamine K par le colestilan. Dans les essais de phase II/III chez 1 410 patients dialysés CKD 5D traités jusqu'à 1 an (doses jusqu'à 15 g/j), le RCP EMA de BindRen rapporte l'absence de baisse cliniquement pertinente des vitamines A, D, E et K, avec une calcémie stable (PMID 24302608). En revanche, pour les résines classiques de la même classe, des baisses de 25(OH)D ont été observées sous cholestyramine à 1 an chez l'enfant (PMID 8757561), sous colestipol chez l'adolescent observant (PMID 8660081), et une malabsorption de la 25(OH)D avec ostéomalacie a été rapportée dans la cirrhose biliaire primitive sous cholestyramine (PMID 66519).",
  "clinical_evidence_en": "Direct pair evidence for vitamin D3 plus colestilan is sparse. Takagi et al. (2010, PMID 20040349) assayed vitamins B6, B12, C, K, and folic acid (not vitamin D3 directly), finding near-complete in vitro adsorption of vitamin K by colestilan. Across Phase II/III trials in 1,410 CKD 5D dialysis patients treated up to 1 year (doses up to 15 g/day), the EMA BindRen SmPC states no clinically relevant reduction in vitamins A, D, E, or K occurred, and serum calcium remained stable (PMID 24302608). Conversely, class-level human studies with older sequestrants show reduced 25(OH)D after 1 year of cholestyramine in children (PMID 8757561), greater 25(OH)D declines among adherent adolescents on colestipol (PMID 8660081), and impaired 25(OH)D absorption linked to osteomalacia in primary biliary cirrhosis patients on long-term cholestyramine (PMID 66519).",
  "guidance_fr": "Discussion préalable indispensable avec le médecin prescripteur ou le pharmacien (médicament sur ordonnance ; aucun conseil posologique individuel). Conformément à la section 4.5 du RCP EMA de BindRen, lorsqu'un médicament oral risque de voir sa biodisponibilité réduite, un espacement d'au moins 1 heure avant ou 3 heures après le colestilan est recommandé comme principe de précaution (les études d'interaction n'ayant pas dépassé 9 g/j). Chez les patients à risque de carence liposoluble (malabsorption, insuffisance rénale chronique/dialyse, grossesse, allaitement ou anticoagulation coumarinique), le médecin peut décider de contrôler périodiquement la 25(OH)D, la calcémie, la phosphorémie et la PTH, ainsi que les vitamines A, E et le bilan de coagulation pour la vitamine K. Noter que BindRen n'est plus autorisé dans l'UE depuis le 26 mars 2015.",
  "guidance_en": "Discuss strictly with the prescribing physician or pharmacist before combining or adjusting either agent (prescription medication; no personal dosing advice). Per EMA BindRen SmPC Section 4.5, oral agents whose efficacy or safety depends on bioavailability should be separated by at least 1 hour before or 3 hours after colestilan as a precaution (interaction studies did not test doses above 9 g/day). In patients susceptible to fat-soluble vitamin deficiency—such as malabsorption syndromes, CKD on dialysis, pregnancy, breastfeeding, or coumarin anticoagulant therapy—a clinician may periodically monitor 25(OH)D, calcium, phosphate, and PTH alongside vitamins A, E, and coagulation parameters for vitamin K. Note that BindRen's EU marketing authorization was withdrawn on 26 March 2015.",
  "pmids": [
    "20040349",
    "20000888",
    "11770838",
    "24302608",
    "4318526",
    "8757561",
    "8660081",
    "66519"
  ],
  "refs": [
    {
      "label": "EMA BindRen (colestilan) EPAR — EU withdrawal notice (2015)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/bindren"
    },
    {
      "label": "EMA BindRen (colestilan) SmPC — Sections 4.4 & 4.5 (PDF)",
      "url": "https://www.ema.europa.eu/en/documents/product-information/bindren-epar-product-information_en.pdf"
    },
    {
      "label": "Takagi et al. (2010) — Colestilan in vitro vitamin adsorption (Clin Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20040349/"
    },
    {
      "label": "Takei et al. (2010) — Colestilan absorption & excretion (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20000888/"
    },
    {
      "label": "Tonstad et al. (1996) — Cholestyramine RCT & 25-OHD (J Pediatr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8757561/"
    },
    {
      "label": "Thompson et al. (1969) — Cholestyramine & vitamin D3 uptake (Gut)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/4318526/"
    }
  ]
}
```