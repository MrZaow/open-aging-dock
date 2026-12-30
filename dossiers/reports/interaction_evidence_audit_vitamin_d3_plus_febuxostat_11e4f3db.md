<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_febuxostat | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Febuxostat (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1/4` (no established direct clinical interaction).

### 1. Direct Evidence & Regulatory Status
Official product labeling for febuxostat—EMA *Adenuric* EPAR product information and FDA *Uloric* DailyMed labeling—lists **no pharmacokinetic or pharmacodynamic interaction** and no contraindication with cholecalciferol (vitamin D3). Labeled drug interactions center on xanthine oxidase substrates (**azathioprine**, **mercaptopurine**, **theophylline**), not vitamin D metabolites.

No human clinical trial has directly evaluated vitamin D3 co-administered with febuxostat. The sole direct PubMed hit (`PMID 33010420`, *Eur J Pharm Sci* 2021) is a Wistar rat study using a toxic intramuscular dose of vitamin D3 (300,000 IU/kg) plus oral nicotine (25 mg/kg) to induce vascular calcification. Oral febuxostat (10 or 15 mg/kg/day, 4 weeks) attenuated aortic calcium deposition, blood pressure rises, oxidative stress, and inflammatory/osteogenic markers (IL-1β, Runx2, TNF-α, iNOS, MMP-9) while improving renal markers. Because vitamin D3 acted as a toxicity model rather than therapy, this study does **not** demonstrate human synergy or clinical interaction.

### 2. Pharmacokinetic & Transporter Profile
- **Febuxostat (`PMID 27753003`, *Clin Pharmacokinet* 2017; EMA/FDA labels):** ~85% oral bioavailability, terminal half-life **9.4 ± 4.9 h** (≥40 mg/day), `CL/F` 10.5 ± 3.4 L/h, and minimal accumulation once daily. Cleared by dual parallel pathways: **oxidation (~35%)** via CYP1A1/1A2, CYP2C8, CYP2C9, and **acyl glucuronidation (up to ~40%)** via UGT1A1, UGT1A3, UGT1A9, UGT2B7 (renally excreted). Febuxostat strongly inhibits intestinal **BCRP (ABCG2)** (`PMID 32453913`, *Clin Transl Sci* 2020): in 10 healthy volunteers, febuxostat 120 mg/day raised rosuvastatin (10 mg) `Cmax` **2.1-fold** (90% CI 1.8–2.6) and `AUC` **1.9-fold** (90% CI 1.5–2.5), with BCRP `IC50` 0.35 µM (allopurinol: no inhibition up to 200 µM).
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid activated via hepatic 25-hydroxylation (CYP2R1/CYP27A1) and renal 1α-hydroxylation (CYP27B1), catabolized by CYP24A1. It is neither a xanthine oxidase substrate nor a known BCRP/ABCG2 substrate, and does not meaningfully alter febuxostat's parallel UGT/CYP clearance.

### 3. Indirect Pharmacodynamic & Translational Context
- **Uric acid → 1α-hydroxylase (`PMID 24269076`, *Metabolism* 2014):** Hyperuricemia suppressed renal 1α-hydroxylase and calcitriol (1,25(OH)2D) via NF-κB in rats, restored by febuxostat. In NHANES 2003–2006 (n = 9,773), each 1 mg/dL increase in serum uric acid raised odds of elevated PTH (>65 pg/mL; adjusted OR **1.21**, 95% CI 1.14–1.28, P < 0.0001; OR 1.15 for eGFR ≥60, 1.16 for eGFR <60 mL/min/1.73 m²).
- **Meta-analysis (`PMID 33049785`, *Horm Metab Res* 2020):** Across 32 studies, vitamin D deficiency associated with hyperuricemia (pooled OR **1.496**, 95% CI 1.141–1.963), and serum uric acid showed a positive beta on 25(OH)D (0.512, 95% CI 0.199–0.825; 3 studies), while pooled mean differences in 25(OH)D (0.138 ng/mL) and uric acid across 25(OH)D categories were non-significant.
- **Small human RCT (`PMID 33898272`, *J Clin Transl Endocrinol* 2021):** In 71 prediabetic adults (35–80 years) randomized to vitamin D3, vitamin D2, or control, 12-week supplementation lowered serum urate when baseline urate exceeded 6 mg/dL, correlated with baseline urate and rises in 1,25(OH)2D (not total 25(OH)D).

None of these indirect findings establish additive efficacy or adverse interaction for **vitamin D3 + febuxostat** specifically.

### 4. Clinical Guidance (Physician/Pharmacist Discussion Only)
Febuxostat is a prescription drug carrying labeled cardiovascular mortality warnings versus allopurinol and contraindications with azathioprine/mercaptopurine. No dosing separation from vitamin D3 is required by official labels. Discuss any vitamin D3 supplementation—and whether to monitor **25(OH)D, calcium, phosphate, eGFR, and uric acid**, especially in chronic kidney disease, nephrolithiasis, or cardiovascular disease—with a physician or pharmacist. Avoid unsupervised high-dose vitamin D3 (hypercalcemia risk) and disclose concomitant BCRP substrates such as rosuvastatin.

```json
{
  "id": "vitamin_d3_plus_febuxostat",
  "pair_a": "Vitamin D3",
  "pair_b": "Febuxostat",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Fébuxostat",
  "name_en": "Vitamin D3 + Febuxostat",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique clinique établie ; surveillance liée au terrain rénal et calcique.",
  "subtitle_en": "No established clinical pharmacokinetic or pharmacodynamic interaction; routine monitoring follows renal and calcium context.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Ni les résumés réglementaires officiels du fébuxostat (EMA Adenuric, FDA/DailyMed Uloric) ni la littérature clinique humaine ne documentent d'interaction pharmacocinétique ou pharmacodynamique directe avec le cholécalciférol (vitamine D3). Aucune synergie thérapeutique prouvée n'est établie chez l'humain. Les précautions éventuelles relèvent du terrain sous-jacent (goutte, maladie rénale chronique, risque de calcifications ou d'hypercalcémie en cas de supplémentation excessive), à discuter avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4). Neither official febuxostat prescribing information (EMA Adenuric, FDA/DailyMed Uloric) nor human clinical literature documents a direct pharmacokinetic or pharmacodynamic interaction with cholecalciferol (vitamin D3). No proven clinical synergy has been established in humans. Any practical precautions stem from the underlying clinical context (gout, chronic kidney disease, or hypercalcemia/calcification risk with excessive supplementation), and should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le fébuxostat est un inhibiteur sélectif non purique de la xanthine oxydase, biodisponible à ~85 % (demi-vie terminale 9,4 ± 4,9 h) et éliminé par deux voies parallèles : oxydation (~35 %, CYP1A1/1A2, CYP2C8, CYP2C9) et acyl-glucuronoconjugaison (jusqu'à ~40 %, UGT1A1/1A3/1A9/2B7). Il inhibe fortement le transporteur d'efflux intestinal BCRP (ABCG2), augmentant l'exposition de substrats comme la rosuvastatine (Cmax ×2,1 ; ASC ×1,9). La vitamine D3 n'est ni un substrat de la xanthine oxydase ni un substrat connu de BCRP ; elle subit une 25-hydroxylation hépatique (CYP2R1/CYP27A1), une 1α-hydroxylation rénale (CYP27B1) et un catabolisme via CYP24A1. Indirectement, l'hyperuricémie inhibe la 1α-hydroxylase via NF-κB chez l'animal ; la baisse de l'acide urique peut donc moduler secondairement l'axe calcitriol/PTH sans conflit enzymatique direct.",
  "mechanism_en": "Febuxostat is a non-purine selective xanthine oxidase inhibitor with ~85% oral bioavailability (terminal half-life 9.4 ± 4.9 h) cleared via dual parallel pathways: oxidation (~35%, CYP1A1/1A2, CYP2C8, CYP2C9) and acyl glucuronidation (up to ~40%, UGT1A1/1A3/1A9/2B7). It potently inhibits the intestinal efflux transporter BCRP (ABCG2), raising exposure to substrates such as rosuvastatin (Cmax 2.1-fold; AUC 1.9-fold). Vitamin D3 is neither a xanthine oxidase substrate nor a known BCRP substrate; it undergoes hepatic 25-hydroxylation (CYP2R1/CYP27A1), renal 1α-hydroxylation (CYP27B1), and CYP24A1 catabolism. Indirectly, uric acid suppresses renal 1α-hydroxylase via NF-κB in preclinical models, so urate lowering may modestly influence the calcitriol/PTH axis without direct metabolic competition.",
  "clinical_evidence_fr": "Aucun essai humain n'a testé directement l'association vitamine D3 + fébuxostat. Le seul article PubMed direct (PMID 33010420) est une étude chez le rat utilisant une dose toxique de vitamine D3 (300 000 UI/kg IM) plus nicotine pour induire une calcification vasculaire, atténuée par le fébuxostat (10–15 mg/kg/j, 4 semaines) — ce n'est pas une synergie clinique. Ailleurs, le fébuxostat restaure la 1α-hydroxylase et le 1,25(OH)2D chez le rat hyperuricémique, et l'uricémie est liée à une PTH élevée dans NHANES (OR ajusté 1,21/mg/dL, n = 9 773 ; PMID 24269076). Une méta-analyse de 32 études (PMID 33049785) relie déficit en vitamine D et hyperuricémie (OR 1,496 ; IC 95 % 1,141–1,963), sans différence moyenne significative. Un ECR (n = 71, PMID 33898272) note une baisse d'uricémie sous vitamine D chez des prédiabétiques avec acide urique > 6 mg/dL.",
  "clinical_evidence_en": "No human clinical trial has directly tested vitamin D3 co-administered with febuxostat. The sole direct PubMed hit (PMID 33010420) is a rat study using a toxic vitamin D3 dose (300,000 IU/kg IM) plus nicotine to induce vascular calcification, which febuxostat (10–15 mg/kg/day, 4 weeks) attenuated—this reflects an injury model, not therapeutic synergy. Preclinical and observational data (PMID 24269076) show febuxostat restored renal 1α-hydroxylase and 1,25(OH)2D in hyperuricemic rats, and link uric acid to elevated PTH in NHANES (adjusted OR 1.21 per mg/dL, n = 9,773). A 32-study meta-analysis (PMID 33049785) found an OR of 1.496 (95% CI 1.141–1.963) between vitamin D deficiency and hyperuricemia, though pooled mean differences were non-significant. One small RCT (n = 71, PMID 33898272) reported lower serum urate with vitamin D in prediabetic adults with baseline urate > 6 mg/dL.",
  "guidance_fr": "Comme le fébuxostat est un médicament de prescription, toute supplémentation en vitamine D3 doit être discutée avec votre médecin ou votre pharmacien — sans ajustement personnel de dose. Aucun espacement spécifique des prises n'est requis par les notices officielles (contrairement à l'association contre-indiquée du fébuxostat avec l'azathioprine ou la mercaptopurine). Chez les patients suivis pour goutte, maladie rénale chronique, lithiase ou antécédents cardiovasculaires, le clinicien pourra juger pertinent de surveiller la 25(OH)D, la calcémie, la phosphorémie et la fonction rénale (DFGe), ainsi que l'acide urique. Évitez les fortes doses non encadrées de vitamine D3 qui exposent à une hypercalcémie, et signalez tout autre traitement (en particulier statines substrats de BCRP comme la rosuvastatine).",
  "guidance_en": "Because febuxostat is a prescription medication, any vitamin D3 supplementation should be discussed with your physician or pharmacist—never self-adjust dosing. Official labels require no specific dosing separation between these two agents (unlike febuxostat's contraindicated interactions with azathioprine or mercaptopurine). In patients with gout, chronic kidney disease, nephrolithiasis, or cardiovascular comorbidities, a clinician may reasonably monitor serum 25(OH)D, calcium, phosphate, renal function (eGFR), and uric acid. Avoid unsupervised high-dose vitamin D3 regimens that carry hypercalcemia risks, and disclose all concomitant medications—especially BCRP substrates such as rosuvastatin—to your prescriber or pharmacist.",
  "pmids": [
    "33010420",
    "24269076",
    "33049785",
    "33898272",
    "32453913",
    "27753003"
  ],
  "refs": [
    {
      "label": "EMA Adenuric (febuxostat) EPAR Product Information",
      "url": "https://www.ema.europa.eu/en/documents/product-information/adenuric-epar-product-information_en.pdf"
    },
    {
      "label": "DailyMed ULORIC (febuxostat) FDA Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=42289650-dc27-44cd-9f7b-944747ebbb48"
    },
    {
      "label": "PubMed PMID 33010420 (Amer et al., Eur J Pharm Sci 2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33010420/"
    },
    {
      "label": "PubMed PMID 24269076 (Chen et al., Metabolism 2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24269076/"
    },
    {
      "label": "PubMed PMID 33049785 (Isnuwardana et al., Horm Metab Res 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33049785/"
    },
    {
      "label": "PubMed PMID 32453913 (Lehtisalo et al., Clin Transl Sci 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32453913/"
    }
  ]
}
```