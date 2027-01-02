<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_sivelestat_ono_5046 | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Pharmacology Assessment: Vitamin D3 + Sivelestat (ONO-5046)

**Classification:** `NEUTRAL` (Severity 1/4 — no documented human interaction; unstudied pair). This audit evaluates the OTC secosteroid prohormone **vitamin D3 (cholecalciferol)** alongside the prescription-only, hospital intravenous selective neutrophil elastase (NE) inhibitor **sivelestat sodium (ONO-5046; PubChem CID 107706)**.

### 1. Direct Evidence Gap
Targeted NCBI PubMed and Europe PMC searches returned **zero** human randomized controlled trials (RCTs), cohort studies, case reports, or formal pharmacokinetic (PK) drug-drug interaction (DDI) studies evaluating co-administration of vitamin D3 and sivelestat. Consequently, no clinical synergy is established, and the absence of reported toxicity should not be mistaken for dedicated co-administration safety proof.

### 2. Pharmacokinetics & Metabolic Pathways
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid prohormone requiring intestinal absorption, hepatic 25-hydroxylation (primarily CYP2R1) to calcifediol [25(OH)D], and renal/extra-renal 1alpha-hydroxylation (CYP27B1) to active calcitriol [1,25(OH)2D] (PMID 32911795), alongside downstream CYP-mediated catabolism.
- **Sivelestat (ONO-5046):** Synthetic small-molecule acyl-sulfonamide ester (formula C20H22N2O7S; MW 434.5 g/mol; PubChem CID 107706) delivered by continuous intravenous infusion for acute lung injury (ALI) or ARDS in select East Asian countries. In a population PK study of 15 adults with severe pneumonia receiving 300–500 mg/24 h over 5–14 days (PMID 39923809), sivelestat fit a one-compartment model with apparent volume of distribution **20.88 L** and apparent clearance **1.79 L/h**; **total bilirubin (TBIL)** significantly influenced clearance, prompting consideration of dose reduction when TBIL is elevated.
- **DDI plausibility:** No human CYP-, UGT-, or P-gp-mediated DDI linking cholecalciferol to sivelestat clearance is documented in indexed literature. Nevertheless, formal in vitro and human DDI studies for this pair have not been published.

### 3. Pharmacodynamics & Neutrophil Elastase Axis
No additive or synergistic human clinical benefit is demonstrated. In a small exploratory in vitro pilot study in human neutrophils, active **1,25(OH)2D3** induced neutrophil extracellular trap (NET)-like structures and upregulated NE and PAD4 mRNA transcription (PMID 30414422). While conceptually adjacent to sivelestat's selective NE inhibition, this in vitro observation does not establish pharmacodynamic antagonism in ICU patients receiving IV sivelestat.

### 4. Separate Clinical Trial Context (No Co-Administration)
- **Sivelestat monotherapy:** In the multicenter STRIVE RCT (n = 492, IV 0.16 mg/kg/h; PMID 15286546), early termination followed a negative long-term mortality trend: 28-day deaths (64 per arm) and ventilator-free days (11.4 vs 11.9 days; p = 0.536) were unchanged, while 180-day all-cause mortality was higher in the sivelestat arm (p = 0.006); on-study adverse events did not differ from placebo. Conversely, a 2026 PRISMA meta-analysis of 10 RCTs (n = 1,170; PMID 41953496) reported reduced 28–30-day mortality, shorter mechanical ventilation, and improved PaO2/FiO2 (more pronounced in sepsis-related ALI/ARDS) without excess adverse events.
- **Vitamin D3 monotherapy in critical illness:** VITdAL-ICU (n = 492 randomized, 475 analyzed; 540,000 IU once plus 90,000 IU monthly; PMID 25268295) found no overall hospital length-of-stay benefit (20.1 vs 19.3 days; p = 0.98) or mortality reduction, with a hypothesis-generating hospital mortality reduction only in severe deficiency (<=12 ng/mL: 28.6% vs 46.1%; HR 0.56, 95% CI 0.35–0.90). VIOLET (n = 1,078 primary analysis; single enteral 540,000 IU; PMID 31826336) found no 90-day mortality advantage (23.5% vs 20.6%; p = 0.26). A 2026 meta-analysis (PMID 42440428) noted subgroup signals only for baseline 25(OH)D <20 ng/mL (RR 0.87; p = 0.05), doses <=300,000 IU (RR 0.56), or IM/IV routes (RR 0.59).

### 5. Clinical Safety Framing
Because sivelestat is strictly a hospital-administered Rx infusion with mixed outcome evidence and TBIL-sensitive clearance, and routine high-dose vitamin D3 lacks consistent survival benefit in critical illness, any decision on vitamin D3 supplementation belongs exclusively to the **attending physician and clinical pharmacist** (evaluating 25(OH)D, serum calcium, renal function, and hepatic/bilirubin status as appropriate). This assessment is educational only and is not personal dosing advice.

```json
{
  "id": "vitamin_d3_plus_sivelestat_ono_5046",
  "pair_a": "Vitamin D3",
  "pair_b": "Sivelestat (ONO-5046)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sivelestat (ONO-5046)",
  "name_en": "Vitamin D3 + Sivelestat (ONO-5046)",
  "subtitle_fr": "Aucune interaction clinique documentée ; paire non étudiée entre cholécalciférol et inhibiteur IV de l'élastase neutrophile",
  "subtitle_en": "No documented clinical interaction; unstudied pair between cholecalciferol and IV neutrophil elastase inhibitor",
  "verdict_fr": "Neutre — aucune interaction pharmacocinétique ou pharmacodynamique humaine documentée entre la vitamine D3 (cholécalciférol) et le sivelestat IV (ONO-5046), mais aucun essai dédié de co-administration n'existe. Aucune synergie clinique n'est établie et les essais ICU restent mitigés pour les deux agents. Le sivelestat étant réservé à l'usage hospitalier sur prescription, toute supplémentation concomitante relève exclusivement de l'équipe médicale et pharmaceutique.",
  "verdict_en": "Neutral — no human pharmacokinetic or pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and IV sivelestat (ONO-5046), although no dedicated co-administration trials exist. No clinical synergy is established, and critical-care trial data remain mixed or null for each agent separately. Because sivelestat is a hospital-only prescription infusion, any concomitant vitamin D3 use should be reviewed solely by the treating physician and pharmacist.",
  "mechanism_fr": "La vitamine D3 est activée par hydroxylation hépatique (CYP2R1) puis rénale/tissulaire (CYP27B1) en 1,25(OH)2D active (PMID 32911795), avant un catabolisme CYP-dépendant. Le sivelestat est un ester acyl-sulfonamide administré en perfusion IV continue ; dans une étude PK de population (n = 15, pneumonie sévère, PMID 39923809), son volume apparent est de 20,88 L et sa clairance de 1,79 L/h, influencée par la bilirubine totale (TBIL). Aucune compétition CYP/UGT/P-gp n'est documentée entre les deux agents. Un pilote in vitro a observé que la 1,25(OH)2D3 induit des structures de type NET et augmente l'ARNm de l'élastase neutrophile et de PAD4 (PMID 30414422), effet théorique sans preuve d'antagonisme clinique.",
  "mechanism_en": "Vitamin D3 undergoes hepatic 25-hydroxylation (CYP2R1) and renal/extra-renal 1alpha-hydroxylation (CYP27B1) to form active 1,25(OH)2D (PMID 32911795), alongside CYP-mediated catabolism. Sivelestat is an acyl-sulfonamide ester infused continuously IV; in a severe-pneumonia population PK study (n = 15, PMID 39923809), apparent Vd was 20.88 L and clearance 1.79 L/h, with total bilirubin (TBIL) identified as a clearance covariate. No human CYP, UGT, or P-gp interaction between these agents is documented. An exploratory in vitro pilot showed 1,25(OH)2D3 induced NET-like structures and upregulated neutrophil elastase and PAD4 mRNA (PMID 30414422), a theoretical signal without demonstrated clinical antagonism.",
  "clinical_evidence_fr": "Aucun essai clinique, étude de cohorte, cas clinique ou étude d'interaction PK n'a évalué l'association directe vitamine D3 + sivelestat. Séparément, pour le sivelestat : l'essai STRIVE (n = 492, PMID 15286546) n'a pas amélioré la mortalité à J28 ni les jours sans ventilation (11,4 vs 11,9 j ; p = 0,536) avec une mortalité à J180 accrue (p = 0,006), tandis qu'une méta-analyse de 10 ECR (n = 1 170, PMID 41953496) suggère une baisse de mortalité J28–30 sans excès d'effets indésirables. Pour la vitamine D3 en réanimation : VITdAL-ICU (n = 475 analysés, PMID 25268295) et VIOLET (n = 1 078, PMID 31826336) sont négatifs sur le critère principal ; une méta-analyse 2026 (PMID 42440428) note des signaux limités à certains sous-groupes (< 20 ng/mL, <= 300 000 UI, voie IM/IV).",
  "clinical_evidence_en": "No human RCT, cohort study, case report, or PK DDI study has directly evaluated vitamin D3 plus sivelestat. Separately, for sivelestat: the STRIVE RCT (n = 492, PMID 15286546) showed no benefit in 28-day mortality or ventilator-free days (11.4 vs 11.9 days; p = 0.536) and higher 180-day mortality (p = 0.006), whereas a 2026 meta-analysis of 10 RCTs (n = 1,170; PMID 41953496) reported lower 28–30-day mortality without excess adverse events. For ICU vitamin D3: VITdAL-ICU (n = 475 analyzed, PMID 25268295) and VIOLET (n = 1,078, PMID 31826336) were null on primary endpoints, while a 2026 meta-analysis (PMID 42440428) noted subgroup signals only (<20 ng/mL baseline, <=300,000 IU, IM/IV routes).",
  "guidance_fr": "Discussion strictement réservée au médecin réanimateur et au pharmacien hospitalier : ne pas initier ni ajuster de vitamine D3 en contexte d'administration IV de sivelestat sans validation de l'équipe soignante. Aucun ajustement de dose n'est fondé sur une interaction directe connue, mais le bilan hépatique et la bilirubine totale doivent guider le suivi du sivelestat (PMID 39923809). En cas de supplémentation en vitamine D3 discutée pour une carence documentée, l'équipe vérifie classiquement la 25(OH)D, la calcémie et la fonction rénale. Ce contenu est informatif uniquement et ne constitue pas un conseil posologique personnel.",
  "guidance_en": "Strictly for discussion with the attending ICU physician and hospital pharmacist: do not start or modify vitamin D3 during IV sivelestat therapy without care-team review. No dose adjustment is supported for a direct DDI, though hepatic function and total bilirubin inform sivelestat monitoring (PMID 39923809). If vitamin D3 is considered for documented deficiency, clinicians typically evaluate baseline 25(OH)D, serum calcium, and renal status rather than giving unmonitored high doses. This entry provides educational clinical pharmacology context only and is not personal dosing advice.",
  "pmids": [
    "39923809",
    "15286546",
    "41953496",
    "32911795",
    "25268295",
    "31826336",
    "42440428",
    "30414422"
  ],
  "refs": [
    {
      "label": "PubMed 39923809: Sivelestat population PK in severe pneumonia (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39923809/"
    },
    {
      "label": "PubMed 15286546: STRIVE trial — sivelestat in acute lung injury (2004)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15286546/"
    },
    {
      "label": "PubMed 41953496: Sivelestat in ALI/ARDS RCT meta-analysis (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41953496/"
    },
    {
      "label": "PubMed 31826336: VIOLET trial — high-dose vitamin D3 in critical illness (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31826336/"
    },
    {
      "label": "PubMed 25268295: VITdAL-ICU trial — vitamin D3 in ICU deficiency (2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25268295/"
    },
    {
      "label": "PubChem CID 107706: Sivelestat (ONO-5046) chemical profile",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/107706"
    }
  ]
}
```