<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_leflunomide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Leflunomide (OTC × Rx)

**Classification:** `NEUTRAL` — **Severity:** `1 / 4` (no established direct clinically significant interaction).

### 1. Pharmacokinetic Assessment
- **Leflunomide disposition:** Oral leflunomide is almost completely converted into its active metabolite **A77 1726 (M1, teriflunomide)**, with a ~2-week elimination half-life, steady state near 20 weeks, high protein binding, biliary/fecal (~48%) and renal (~43%) elimination, and enterohepatic recirculation (PMID `12074690`). Human pharmacogenetic data confirm A77 1726 is a substrate of **BCRP/ABCG2** (`c.421C>A` carriers: Cmax +30%, AUC +83%, CL/F −41%; PMID `20972558`). Official prescribing information (Arava EPAR / FDA labeling) reports no direct interaction with vitamin D3.
- **Theoretical PXR/CYP axis:** Reporter-cell screening (`nhrtox-hepg2`) identified leflunomide as an in vitro **PXR activator** capable of upregulating CYP450 expression (PMID `25455453`), but no human clinical depletion of vitamin D has been documented.
- **Indirect washout nuance (cholestyramine):** During accelerated elimination procedures for toxicity or pregnancy planning, cholestyramine or activated charcoal interrupts enterohepatic recycling of M1 (PMID `12074690`). Although bile acid sequestrants carry general precautions regarding fat-soluble vitamin absorption, a 7- to 10-year double-blind RCT (CPPT substudy, n = 268, cholestyramine 24 g/day vs placebo; PMID `1583392`) found **no significant reduction** in calcifediol (62.6 ± 29.2 vs 63.4 ± 28.4 nmol/L) or calcitriol (99 ± 190 vs 91 ± 56 pmol/L). Asking the care team about spacing oral supplements during a short washout remains prudent practice.

### 2. Pharmacodynamic & Immunomodulatory Assessment
- **Distinct mechanisms:** A77 1726 inhibits **dihydroorotate dehydrogenase (DHODH)**, limiting de novo pyrimidine synthesis in proliferating lymphocytes. Active vitamin D (`1,25(OH)2D3`) signals via the **vitamin D receptor (VDR)** on antigen-presenting cells (e.g., dendritic cells) and T-cell polarization—distinct from DHODH (broad autoimmune dendritic-cell context: pre-fetched review PMID `26931618`).
- **Preclinical synergy vs. human proof:** Median-effect in vitro lymphocyte proliferation assays reported synergistic inhibition combining **active `1,25(OH)2D3`** (not OTC cholecalciferol) with tested immunosuppressants including leflunomide (PMID `10830234`). In vivo validation in that abstract covered cyclosporine and mycophenolate mofetil, not leflunomide, with no leflunomide-specific combination index stated.
- **Human clinical data:**
  - **Direct combination RCTs:** None identified.
  - **RA cohort observation:** A retrospective analysis of 101 rheumatoid arthritis patients treated ≥1 year with leflunomide or methotrexate and supplemented with 25-OH-D (2,000 IU/day) showed seasonal variation (p = 0.004) and, in summer only, higher 25-OH-D with leflunomide (50.63 ± 17.73 ng/mL) than methotrexate (34.73 ± 14.04 ng/mL; p = 0.03), inversely correlated with disease duration (PMID `38398286`). Overall, 28.7% were deficient (<20 ng/mL) and 18.8% suboptimal (20–30 ng/mL). Observational confounding precludes causal conclusions.
  - **RA meta-analysis:** Across 6 trials (n = 438) not restricted to leflunomide, vitamin D improved DAS28 (WMD −0.41; 95% CI −0.59 to −0.23; p < 0.001), ESR (WMD −3.40; p = 0.04), and tender joint count (WMD −1.44; p = 0.03), without significant pooled differences in other endpoints (PMID `33195358`).
  - **CIS / MS hypothesis:** A 2026 review noted vitamin D3 reduced disease activity in clinically isolated syndrome (D-Lay MS trial) and hypothesized potential additive effects with teriflunomide given distinct mechanisms, pending dedicated combination trials (PMID `42014024`).

### 3. Safety & Clinical Guidance Framing
- No overlapping hepatotoxic, hematologic, renal, or neurotoxic signal is established between standard vitamin D3 supplementation and leflunomide.
- Classification is **`NEUTRAL` (severity 1/4)**—not `SYNERGY` (no dedicated human combination RCT proving added efficacy) and not `CAUTION` (no direct clinical PK/PD hazard documented).
- **Medical safety framing:** Any vitamin D3 supplementation—particularly high-dose regimens carrying independent hypercalcemia or nephrolithiasis risk—must be discussed with the prescribing physician or pharmacist. Routine leflunomide safety monitoring (liver enzymes, blood counts, blood pressure, teratogenicity precautions) remains essential.

```json
{
  "id": "vitamin_d3_plus_leflunomide",
  "pair_a": "Vitamin D3",
  "pair_b": "Leflunomide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Léflunomide",
  "name_en": "Vitamin D3 + Leflunomide",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe établie ; synergie clinique non démontrée.",
  "subtitle_en": "No established direct PK or PD interaction; clinical synergy remains unproven in dedicated human trials.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction médicamenteuse directe n’est identifiée entre la vitamine D3 (cholécalciférol) et le léflunomide dans les monographies officielles ou les études cliniques humaines. Leur co-administration est courante en rhumatologie, notamment pour la santé osseuse. Un potentiel effet immunomodulateur additif reste purement exploratoire, faute d’essai randomisé dédié. Toute prise ou adaptation doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no direct pharmacokinetic or pharmacodynamic drug interaction is identified between vitamin D3 (cholecalciferol) and leflunomide in official prescribing information or human clinical studies. Co-administration is routine in rheumatology, mainly to support bone health. Any additive immunomodulatory effect remains exploratory due to the lack of dedicated randomized combination trials. Always review supplement use with a prescribing physician or pharmacist.",
  "mechanism_fr": "Le léflunomide est une prodrogue convertie presque entièrement en métabolite actif A77 1726 (M1, tériflunomide), inhibiteur de la dihydroorotate déshydrogénase (DHODH) à longue demi-vie (~2 semaines), substrat/inhibiteur de BCRP (ABCG2) et recyclé par voie entérohépatique. In vitro, le léflunomide peut activer le récepteur PXR (inducteur potentiel de cytochromes), mais aucune déplétion clinique de vitamine D n’a été observée chez l’humain. La vitamine D3 (via son métabolite actif 1,25(OH)2D3 et le récepteur VDR) module les cellules présentatrices d’antigènes et les lymphocytes T par une voie distincte de la DHODH, sans chevauchement toxique connu aux apports standards. Seule une procédure d’élimination accélérée (washout par cholestyramine) impose une attention théorique sur l’absorption des vitamines liposolubles.",
  "mechanism_en": "Leflunomide is a prodrug nearly completely converted to its active metabolite A77 1726 (M1, teriflunomide), a dihydroorotate dehydrogenase (DHODH) inhibitor with a ~2-week half-life, BCRP (ABCG2) substrate/inhibitor activity, and enterohepatic recirculation. Although in vitro reporter assays identified leflunomide as a PXR activator capable of upregulating CYP450 enzymes, no clinically meaningful vitamin D depletion has been shown in humans. Active vitamin D (1,25(OH)2D3 via VDR) modulates antigen-presenting cells and T-cell responses through a pathway distinct from DHODH, with no known overlapping toxicity at standard supplemental intakes. Indirectly, cholestyramine washout procedures interrupt enterohepatic recycling and warrant general awareness regarding fat-soluble vitamin absorption spacing.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé humain n’a comparé directement léflunomide + vitamine D3 à léflunomide seul. Dans une cohorte rétrospective de 101 patients avec polyarthrite rhumatoïde (PR) supplémentés (25-OH-D, 2 000 UI/j, ≥1 an), les taux estivaux étaient plus élevés sous léflunomide (50,63 ± 17,73 ng/mL) que sous méthotrexate (34,73 ± 14,04 ng/mL ; p = 0,03), sans causalité prouvée (28,7 % déficients <20 ng/mL). Une méta-analyse (6 essais, n = 438) rapporte un effet modeste de la vitamine D sur le DAS28 (WMD −0,41), la VS et les articulations douloureuses dans la PR, non spécifique au léflunomide. La synergie in vitro (1,25(OH)2D3 + léflunomide) et l’hypothèse d’effets additifs avec le tériflunomide dans le syndrome cliniquement isolé restent exploratoires. Sur 7 à 10 ans (RCT, n = 268), la cholestyramine (24 g/j) n’a pas abaissé le calcifédiol ni le calcitriol.",
  "clinical_evidence_en": "No human randomized controlled trial has directly compared leflunomide plus vitamin D3 versus leflunomide alone. In a retrospective cohort of 101 rheumatoid arthritis patients supplemented with 25-OH-D (2,000 IU/day for ≥1 year), summer serum 25-OH-D levels were higher with leflunomide (50.63 ± 17.73 ng/mL) than methotrexate (34.73 ± 14.04 ng/mL; p = 0.03), though observational confounding precludes causal claims, and 28.7% remained deficient (<20 ng/mL). A meta-analysis of 6 trials (n = 438) reported modest improvements in DAS28 (WMD -0.41), ESR, and tender joint count with vitamin D in RA overall, not leflunomide-specific. Reported in vitro lymphocyte synergy used active 1,25(OH)2D3 rather than OTC cholecalciferol, and additive effects with teriflunomide in CIS remain hypothetical. In a 7- to 10-year RCT (n = 268), cholestyramine (24 g/day) did not lower circulating calcifediol or calcitriol.",
  "guidance_fr": "Discuter de toute supplémentation en vitamine D3 avec le médecin prescripteur (rhumatologue, neurologue ou généraliste) ou le pharmacien avant initiation ou modification, en particulier dans le cadre d’un suivi sous léflunomide. Éviter les fortes doses non encadrées exposant au risque d’hypercalcémie ou de lithiase urinaire, indépendamment du léflunomide. En cas de procédure d’élimination accélérée (washout) par cholestyramine ou charbon activé, demander à l’équipe soignante s’il convient d’espacer ou de suspendre temporairement les compléments liposolubles. Le suivi de sécurité propre au léflunomide (bilan hépatique, numération sanguine, tension artérielle, prévention tératogène) demeure indispensable.",
  "guidance_en": "Discuss initiating or adjusting vitamin D3 supplementation with the prescribing physician (rheumatologist, neurologist, or primary care clinician) or pharmacist, without changing prescription therapy on your own. Avoid unsupervised high-dose vitamin D regimens, which carry independent risks of hypercalcemia and nephrolithiasis unrelated to leflunomide. If an accelerated elimination (washout) procedure using cholestyramine or activated charcoal is prescribed, ask the care team whether to space apart or temporarily pause oral fat-soluble supplements. Routine leflunomide safety monitoring (liver enzymes, blood counts, blood pressure, and teratogenicity precautions) remains essential regardless of supplementation.",
  "pmids": [
    "38398286",
    "42014024",
    "10830234",
    "33195358",
    "12074690",
    "20972558",
    "25455453",
    "1583392"
  ],
  "refs": [
    {
      "label": "EMA — Arava (leflunomide) EPAR / Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/arava"
    },
    {
      "label": "PubMed 38398286 — 25-OH-D in RA patients on LEF vs MTX (2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38398286/"
    },
    {
      "label": "PubMed 33195358 — Vitamin D in RA systematic review & meta-analysis (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33195358/"
    },
    {
      "label": "PubMed 10830234 — 1,25(OH)2D3 + immunosuppressants in vitro (2000)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10830234/"
    },
    {
      "label": "PubMed 12074690 — Clinical pharmacokinetics of leflunomide (2002)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12074690/"
    },
    {
      "label": "PubMed 1583392 — Long-term cholestyramine RCT & vitamin D status (1992)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/1583392/"
    }
  ]
}
```