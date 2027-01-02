<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mesalamine_mesalazine | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Mesalamine (Mesalazine)

**Classification:** `SYNERGY` | **Severity:** `1` (mild/benign; low interaction risk) | **Context:** OTC × Rx (physician/pharmacist discussion only)

### 1. Pharmacokinetic (PK) Assessment
- **Metabolic pathways:** Mesalamine (5-ASA) undergoes local mucosal and gut-microbial inactivation via **N-acetyltransferase 1 (NAT1)** (PMID 36910207) and renal excretion, not major CYP3A4/CYP2D6 metabolism. Vitamin D3 (cholecalciferol) is activated by hepatic 25-hydroxylation and renal 1α-hydroxylation.
- **Absorption & transporters:** No FDA label or major drug-interaction resource reports absorption interference, P-gp/UGT competition, or chelation between cholecalciferol and mesalamine.
- **Net PK verdict:** No clinically relevant pharmacokinetic interaction is established.

### 2. Pharmacodynamic (PD) Rationale
- **Complementary mechanisms:** Mesalamine acts locally in colonic mucosa to suppress inflammation, while vitamin D/VDR signaling reduces pro-inflammatory cytokines (TNF-α, IL-6), modulates mucosal immunity, and supports epithelial barrier integrity.
- **Biomarker signal:** Adjunctive vitamin D lowers CRP, ESR, IL-6, TNF-α, MDA, and DAO in pooled UC RCTs (PMID 35912148, 34075433); co-formulated with *Lactobacillus rhamnosus* GG (LGG), it lowered fecal calprotectin and increased IL-22+ CD4+ T cells and SCFA-producing taxa (PMID 42123931).

### 3. Human Clinical Evidence
- **Direct UC cohort (PMID 35764562, n=74, ≥12 mo):** Mesalazine plus vitamin D3 (125 IU/d recorded) showed a greater modified Mayo drop (-3 vs -2, P=0.034) and higher remission (55.6% vs 28.9%, P=0.020); benefit was clearest in baseline deficiency <20 µg/L (60.0% vs 22.2%, P=0.019). *Limitations:* retrospective, unblinded, small sample, low recorded dose.
- **UC adjuvant meta-analysis (PMID 35912148, 10 RCTs, n=1,077):** Improved clinical efficacy (OR 4.07, 95% CI 2.64–6.27, P<0.00001), Mayo score (MD -0.41), cytokines, and barrier markers, with **no excess adverse events** (OR 0.73, 95% CI 0.34–1.32, P=0.23). *Limitation:* authors flagged low trial quality.
- **UC blood-marker meta-analysis (PMID 34075433, 7 RCTs, n=539):** Higher 25(OH)D (SMD 0.69), lower ESR (WMD -1.10) and CRP (SMD -0.43, P=0.0003), and higher serum calcium (SMD 0.92, 95% CI 0.09–1.74, P=0.03), without significant UCDAI change (*low GRADE certainty*).
- **IBD relapse meta-analysis (PMID 36579768, 12 RCTs):** Lower pooled relapse risk (RR 0.64, 95% CI 0.46–0.89), driven by Crohn's disease in remission (RR 0.47). **UC subgroup was underpowered** (2 RCTs, n=67, non-significant).
- **2026 pilot RCT (PMID 42123931, n=36, 4 wk):** LGG + vitamin D3 added to optimized 5-ASA modulated biological and microbial markers without 4-week clinical/HRQoL separation vs placebo; co-formulation prevents isolating vitamin D3 alone.

### 4. Safety & Indirect Monitoring Overlap
- **No direct additive toxicity at standard intakes:** No bleeding, serotonergic, hepatic, or QT hazards, and no adverse-event increase in pooled UC RCTs (PMID 35912148).
- **Renal & calcium surveillance:** Mesalamine carries a rare risk of biopsy-proven interstitial nephritis (41 case reports; 95% mesalazine, median onset 2.3 years, 15% ESRD; PMID 35488310). The MONITORED consensus advises creatinine/eGFR, blood ionogram, and urine protein-to-creatinine ratio at baseline, **3 months post-initiation, then every 6 months** (PMID 34866011). Excess vitamin D3 raises serum calcium and hypercalciuria risk (PMID 34075433; EFSA 2023).
- **Regulatory ceiling (not dosing advice):** EFSA (2023) and NIH ODS set the adult Tolerable Upper Intake Level (UL) at **4,000 IU/day (100 µg/day)** from all sources combined.

### 5. Medical Framing
Discuss any vitamin D3 supplementation alongside mesalamine with the prescribing physician, gastroenterologist, or pharmacist; never substitute vitamin D3 for 5-ASA or self-dose high regimens without 25(OH)D, calcium, and renal monitoring.

```json
{
  "id": "vitamin_d3_plus_mesalamine_mesalazine",
  "pair_a": "Vitamin D3",
  "pair_b": "Mesalamine (mesalazine)",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Mésalamine (mésalazine)",
  "name_en": "Vitamin D3 + Mesalamine (mesalazine)",
  "subtitle_fr": "Synergie adjuvante plausible dans la rectocolite hémorragique (RCH), sans interaction pharmacocinétique majeure ; suivi médical requis.",
  "subtitle_en": "Plausible adjunctive synergy in ulcerative colitis (UC) with no major pharmacokinetic interaction; clinical monitoring advised.",
  "verdict_fr": "Association favorable à risque faible d'interaction (sévérité 1/4). Aucune interaction pharmacocinétique directe n'est documentée entre la vitamine D3 (cholécalciférol) et la mésalamine (5-ASA). En rectocolite hémorragique (RCH), plusieurs études suggèrent un bénéfice adjuvant modéré sur les scores d'activité et les biomarqueurs inflammatoires, surtout en cas de carence initiale en vitamine D. La certitude clinique reste toutefois faible à modérée et la vitamine D3 ne remplace jamais le traitement de fond prescrit par le médecin.",
  "verdict_en": "Favorable combination with low interaction risk (severity 1/4). No direct pharmacokinetic interaction is documented between vitamin D3 (cholecalciferol) and mesalamine (5-ASA). In ulcerative colitis (UC), human studies suggest a modest adjunctive benefit on disease activity scores and inflammatory biomarkers, particularly when correcting baseline vitamin D deficiency. However, clinical evidence certainty remains low to moderate, and vitamin D3 never replaces prescribed maintenance therapy.",
  "mechanism_fr": "Voies métaboliques distinctes : la mésalamine est surtout inactivée localement (muqueuse et microbiote intestinal) par N-acétyltransférase 1 (NAT1) et éliminée par voie rénale, sans passer par le CYP3A4 ni montrer d'interférence P-gp ou de chélation avec le cholécalciférol. La vitamine D3 subit une hydroxylation hépatique puis rénale (CYP27B1). Sur le plan pharmacodynamique, l'activation du récepteur nucléaire VDR renforce la barrière épithéliale et freine les cytokines pro-inflammatoires (TNF-α, IL-6), complétant l'action locale du 5-ASA. La vigilance indirecte concerne la fonction rénale (rare néphrite interstitielle sous 5-ASA) et la calcémie en cas d'excès de vitamine D3.",
  "mechanism_en": "Distinct metabolic pathways: mesalamine is primarily inactivated locally by mucosal and microbial N-acetyltransferase 1 (NAT1) and renally cleared, without CYP3A4 metabolism, P-gp conflict, or chelation with cholecalciferol. Vitamin D3 undergoes hepatic and renal hydroxylation to active hormone. Pharmacodynamically, VDR signaling supports epithelial barrier integrity and dampens pro-inflammatory cytokines (TNF-α, IL-6), complementing local colonic anti-inflammatory 5-ASA activity. The only indirect safety overlap involves renal status (rare 5-ASA interstitial nephritis) and calcium load if excessive vitamin D3 causes hypercalciuria or hypercalcemia.",
  "clinical_evidence_fr": "Dans une cohorte rétrospective RCH (PMID 35764562, n=74, ≥12 mois), mésalamine + vitamine D3 (125 UI/j) réduit davantage le score de Mayo (-3 vs -2, P=0,034) et augmente la rémission (55,6 % vs 28,9 %, P=0,020), surtout si carence <20 µg/L (60,0 % vs 22,2 %). Une méta-analyse de 10 ECR (PMID 35912148, n=1 077) rapporte une efficacité accrue (OR 4,07) et une baisse de IL-6, TNF-α, CRP, MDA et DAO sans sur-risque d'effets indésirables (OR 0,73, P=0,23), mais la qualité des essais reste faible. D'autres méta-analyses nuancent : baisse modeste de CRP/VS et hausse calcique (SMD 0,92, GRADE faible ; PMID 34075433, n=539), et sous-groupe RCH sous-puissant (2 ECR, n=67, NS ; PMID 36579768). Un pilote 2026 (LGG+D3 + 5-ASA, 4 sem., PMID 42123931, n=36) baisse la calprotectine sans écart clinique vs placebo.",
  "clinical_evidence_en": "In a retrospective UC cohort (PMID 35764562, n=74, ≥12 months), mesalamine plus vitamin D3 (125 IU/d recorded) showed a larger modified Mayo drop (-3 vs -2, P=0.034) and higher remission (55.6% vs 28.9%, P=0.020), strongest with deficiency <20 µg/L (60.0% vs 22.2%). A 10-RCT meta-analysis (PMID 35912148, n=1,077) found higher efficacy (OR 4.07) and lower IL-6, TNF-α, CRP, MDA, and DAO without excess adverse events (OR 0.73, P=0.23), though included trial quality was low. Other meta-analyses temper certainty: modest CRP/ESR falls plus higher serum calcium (SMD 0.92, low GRADE; PMID 34075433, n=539), and an underpowered UC relapse subgroup (2 RCTs, n=67, NS; PMID 36579768). A 2026 pilot RCT (LGG+D3 + 5-ASA, 4 weeks, PMID 42123931, n=36) lowered fecal calprotectin without clinical separation vs placebo.",
  "guidance_fr": "À discuter exclusivement avec le médecin traitant, le gastro-entérologue ou le pharmacien (aucune recommandation posologique personnelle). La mésalamine est un médicament sur ordonnance nécessitant un suivi rénal régulier (créatinine/DFG, ionogramme sanguin, rapport protéinurie/créatininurie à 3 mois puis tous les 6 mois selon le consensus MONITORED ; PMID 34866011) en raison du risque rare de néphrite interstitielle (PMID 35488310). Tout ajout de vitamine D3 devrait s'appuyer sur un dosage de 25(OH)D et, en cas d'apport correcteur ou prolongé, un contrôle de la calcémie. Les autorités (EFSA 2023, NIH ODS) fixent la limite maximale tolérable adulte à 4 000 UI/j (100 µg/j) toutes sources confondues.",
  "guidance_en": "Discuss exclusively with your prescribing physician, gastroenterologist, or pharmacist (no personal dosing advice). Mesalamine is a prescription drug requiring routine renal surveillance (serum creatinine/eGFR, blood electrolytes, and urine protein-to-creatinine ratio at 3 months then every 6 months per the MONITORED consensus; PMID 34866011) due to rare interstitial nephritis (PMID 35488310). Any vitamin D3 addition should be guided by serum 25(OH)D testing and, for prolonged or corrective regimens, calcium monitoring. Regulatory authorities (EFSA 2023, NIH ODS) set the general adult tolerable upper intake level at 4,000 IU/day (100 µg/day) from all sources combined.",
  "pmids": [
    "35764562",
    "42123931",
    "35912148",
    "36579768",
    "34075433",
    "35488310",
    "34866011",
    "36910207"
  ],
  "refs": [
    {
      "label": "PubMed 35764562 — Ma et al. (2022) UC cohort: mesalazine + vitamin D3",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35764562/"
    },
    {
      "label": "PubMed 35912148 — Guo et al. (2022) Meta-analysis: vitamin D adjuvant in UC",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35912148/"
    },
    {
      "label": "PubMed 36579768 — Valvano et al. (2024) Meta-analysis: vitamin D in IBD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36579768/"
    },
    {
      "label": "PubMed 42123931 — Maragno et al. (2026) Pilot RCT: LGG+VitD3 with 5-ASA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42123931/"
    },
    {
      "label": "PubMed 34866011 — Guillo et al. (2022) MONITORED renal consensus in IBD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34866011/"
    },
    {
      "label": "EFSA NDA Panel (2023) — Tolerable upper intake level for vitamin D (4000 IU/d)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/8145"
    }
  ]
}
```