<!-- task_key=supplement_evidence_audit:curcumin_phytosome_meriva | type=supplement_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Curcumin Phytosome (Meriva) — TIER_2

## 1. Verdict & Aging Relevance
**Verdict:** `TIER_2` (Moderate, targeted human evidence; category: `inflammation`).
Meriva is a patented phytosome complex (~20% curcuminoids bound to phosphatidylcholine) built to fix unformulated curcumin's poor oral absorption. **No human longevity, mortality, or frailty RCTs exist** (excluding `TIER_1`). However, Meriva offers formulation-specific human PK data, OA trial/meta-analysis support, and a 72-week double-blind biopsy-proven NASH/CKD RCT (*Hepatology* 2025). Rare idiosyncratic hepatotoxicity, EFSA ADI exceedance, and trial heterogeneity prevent unconditional recommendation.

## 2. Oral Bioavailability & First-Pass Metabolism
In a randomized, double-blind, crossover human study (Cuomo et al., *J Nat Prod* 2011; PMID `21413691`), **total curcuminoid absorption was ~29-fold higher** with Meriva than unformulated curcuminoids. Complexation favored demethoxylated analogues, making **demethoxycurcumin**—not parent curcumin—the predominant plasma curcuminoid. Still, gut and liver first-pass conjugation remains extensive: **only phase-2 metabolites** were detectable in plasma, below concentrations needed to inhibit most in vitro anti-inflammatory targets. Unlike black-pepper **piperine** (an UGT/CYP3A4/P-gp blocker), phospholipids avoid an exogenous enzyme inhibitor, yet still raise systemic exposure markedly.

## 3. Human Clinical Evidence (RCTs & Meta-Analyses)
- **MASH / NASH & CKD (Meriva RCT):** Musso et al. (*Hepatology* 2025; PMID `38809154`) randomized 52 biopsy-proven NASH patients (71% ≥F2 fibrosis; 58% CKD A2-G2/A2-G3a; 51 completed) to Meriva **2 g/day** vs placebo for **72 weeks**. NASH resolution without worsening fibrosis: **62% vs 12%** (RR 5.33, 95% CI 1.76–12.13, p=0.003). ≥1-stage fibrosis improvement: **50% vs 8%** (RR 6.50, p=0.008). Significant (≥F2) fibrosis regression: **42% vs 0%** (p=0.02). CKD regression: **50% vs 0%** (p=0.004), adjusted eGFR +3.59 mL/min/1.73 m²/y (p=0.009), HbA1c -0.62%, LDL-C -39 mg/dL. Adverse events were rare, mild, and evenly distributed. Independent multicenter replication is warranted.
- **Osteoarthritis (OA):** An umbrella meta-analysis of 11 meta-analyses (Bideshki et al., *Phytother Res* 2024; PMID `38576215`) confirmed VAS and WOMAC improvements (all p ≤ 0.007). Across 15 curcuminoid-only RCTs (n=1,670; Feng et al., *BMC Complement Med Ther* 2022; PMID `36261810`), curcuminoids beat placebo on VAS (WMD -1.77, 95% CI -2.44 to -1.09) and total WOMAC (-7.06, -12.27 to -1.84), were non-inferior to NSAIDs, and matched placebo AEs (RR 1.03, p=0.899), though authors flagged **low quality and substantial heterogeneity**. For Meriva specifically, an 8-month OA study (n=100; Belcaro et al., *Altern Med Rev* 2010; PMID `21194249`) improved WOMAC, treadmill walking, and IL-1β/IL-6/sCD40L/sVCAM-1/ESR (non-placebo-blinded design).
- **CKD & Microbiota:** A 6-month pilot (24 CKD patients, 20 healthy controls; Pivari et al., *Nutrients* 2022; PMID `35011106`) reduced CCL-2, IFN-γ, IL-4, lipid peroxidation, and shifted microbiota favorably, with no adverse events.
- **Medicinal Chemistry Caveat:** Nelson et al. (*J Med Chem* 2017; PMID `28074653`) flagged unformulated curcumin as a PAINS/IMPS candidate due to instability and poor bioavailability. Predating 2022–2025 phospholipid RCTs, it remains a useful check against exaggerated panacea claims.

## 4. Upper Limits, LiverTox & Drug Interactions
- **EFSA / ANSES Limits:** EFSA (2010, DOI `10.2903/j.efsa.2010.1679`) set the E 100 ADI at **0–3 mg/kg bw/day** (180 mg/day for a 60 kg adult). **ANSES (2022)** capped standard supplement curcuminoids at **<153 mg/day** (60 kg adult) and warned that enhanced-bioavailability forms amplify systemic exposure beyond traditional ADI assumptions. Clinical Meriva doses (1–2 g/day = **~200–400 mg curcuminoids/day**) exceed these additive limits.
- **LiverTox / DILI:** LiverTox (`NBK548561`) documents rare acute liver injury from concentrated turmeric supplements. The US DILIN (Halegoua-DeMarzio et al., *Am J Med* 2023; PMID `36252717`) reported **10 cases** (9 hepatocellular, 1 mixed; 1–4 month latency; 5 hospitalized, **1 acute liver failure death**); 3/7 tested products contained piperine, and **7/10 carried HLA-B*35:01** (0.450 vs 0.056–0.069 controls).
- **Interactions & Guardrails:** CYP/P-gp modulation and mild antiplatelet activity warrant caution with **warfarin/VKAs (INR spikes), antiplatelets, immunosuppressants, and chemotherapeutics**. Avoid in active liver/biliary disease; consider monitoring liver enzymes during prolonged use.

```json
{
  "id": "curcumin_phytosome_meriva",
  "tier": 2,
  "category": "inflammation",
  "name_fr": "Curcumine phytosome (Meriva)",
  "name_en": "Curcumin Phytosome (Meriva)",
  "subtitle_fr": "Complexe curcuminoïdes-phosphatidylcholine (~29× plus absorbé) : preuves modérées dans l'arthrose et signal prometteur en MASH, vigilance hépatique.",
  "subtitle_en": "Curcuminoid-phosphatidylcholine complex (~29× higher absorption): moderate OA evidence and promising MASH RCT signal, hepatic caution required.",
  "verdict_fr": "Preuve humaine modérée et ciblée (Palier 2), sans essai de longévité. La matrice phytosome corrige la très faible absorption des extraits bruts (~29×), mais les études restent de taille modeste et hétérogènes. Intérêt plausible en soutien articulaire (arthrose) et, à confirmer, métabolico-hépatique (MASH), sous réserve d'une vigilance hépatique et médicamenteuse.",
  "verdict_en": "Moderate, targeted human evidence (Tier 2), with no longevity or mortality trials. The phytosome matrix overcomes raw curcumin's poor absorption (~29×), yet trials remain modest in size and heterogeneous. Plausible OTC option for joint/OA comfort and an emerging MASH/metabolic signal awaiting replication, conditional on liver and drug-interaction caution.",
  "profile_fr": "Meriva associe des curcuminoïdes (curcumine, déméthoxycurcumine, bisdéméthoxycurcumine ; ~20 % en poids) à de la phosphatidylcholine (~40 %) et de la cellulose microcristalline. Cette vectorisation lipidique limite la dégradation intestinale et améliore la traversée entérocytaire sans recourir à la pipérine (poivre noir). Cibles étudiées : NF-κB, cytokines inflammatoires (IL-1β, IL-6, CCL-2), stress oxydatif et microbiote. À noter : la curcumine libre reste un composé chimiquement instable classé PAINS/IMPS (Nelson 2017, PMID 28074653), imposant de juger uniquement les essais cliniques bien contrôlés sur la forme formulée.",
  "profile_en": "Meriva complexes curcuminoids (curcumin, demethoxycurcumin, bisdemethoxycurcumin; ~20% by weight) with phosphatidylcholine (~40%) and microcrystalline cellulose. This lipid delivery system stabilizes curcuminoids and enhances enterocyte uptake without black-pepper piperine. Proposed targets include NF-κB, inflammatory cytokines (IL-1β, IL-6, CCL-2), lipid peroxidation, and gut microbiota. Crucially, unformulated curcumin is an unstable PAINS/IMPS compound (Nelson 2017, PMID 28074653), so claims must rely strictly on well-controlled human trials of the finished formulation.",
  "dose_form_fr": "Doses cliniques étudiées pour Meriva : 1 g/j (~200 mg curcuminoïdes) en arthrose et 2 g/j (~400 mg curcuminoïdes) dans l'essai MASH de 72 semaines (PMID 38809154), généralement répartis avec les repas. Ces apports dépassent toutefois la DJA EFSA de l'additif E 100 (3 mg/kg/j, soit 180 mg/j pour 60 kg) et le plafond complément ANSES 2022 (<153 mg/j pour 60 kg, calculé pour des formes classiques). Privilégier la forme brevetée Meriva sans pipérine ajoutée et la dose minimale efficace en cures suivies.",
  "dose_form_en": "Clinical doses studied for Meriva are 1 g/day (~200 mg curcuminoids) in osteoarthritis and 2 g/day (~400 mg curcuminoids) in the 72-week NASH RCT (PMID 38809154), typically split with meals. Notably, these intakes exceed the EFSA E 100 ADI (3 mg/kg bw/day, or 180 mg/day for a 60 kg adult) and the 2022 ANSES supplement cap (<153 mg/day for 60 kg, set for standard forms). Use authenticated Meriva without added piperine, keeping doses conservative and periodically reassessed.",
  "safety_fr": "Tolérance bonne dans les essais Meriva (jusqu'à 72 semaines à 2 g/j, effets indésirables légers et équilibrés vs placebo ; PMID 38809154, 35011106). Toutefois, les compléments concentrés de curcuma portent un signal de classe d'hépatite aiguë idiosyncrasique (LiverTox NBK548561) : série américaine DILIN de 10 cas (9 hépatocellulaires, latence 1–4 mois, 5 hospitalisations, 1 décès par insuffisance hépatique aiguë ; 3/7 produits testés contenaient de la pipérine ; 7/10 porteurs HLA-B*35:01 ; PMID 36252717). L'ANSES (2022) alerte sur l'exposition accrue des formes biodisponibles. Interactions : anticoagulants/AVK (warfarine, hausse INR), antiagrégants, immunosuppresseurs et anticancéreux (modulation CYP/P-gp). Contre-indiqué en maladie hépatique active ou obstruction biliaire ; surveiller le bilan hépatique en usage prolongé.",
  "safety_en": "Tolerability in Meriva trials is favorable up to 72 weeks at 2 g/day, with mild, placebo-balanced adverse events (PMID 38809154, 35011106). However, concentrated turmeric supplements carry a class-level signal for idiosyncratic acute liver injury (LiverTox NBK548561): the US DILIN reported 10 cases (9 hepatocellular, 1–4 month latency, 5 hospitalized, 1 acute liver failure death; 3/7 tested products contained piperine; 7/10 carried HLA-B*35:01; PMID 36252717). ANSES (2022) warns that enhanced-bioavailability formulas amplify systemic exposure. Key interactions include anticoagulants (warfarin INR elevation), antiplatelets, immunosuppressants, and chemotherapeutics (CYP/P-gp modulation). Avoid in active liver/biliary disease and consider liver enzyme checks during prolonged use.",
  "human_evidence_fr": "Arthrose : méta-analyse parapluie de 11 méta-analyses (PMID 38576215) confirmant une baisse significative de VAS et WOMAC (p ≤ 0,007). Méta-analyse de 15 ECR curcuminoïdes seuls (n=1 670 ; PMID 36261810) : VAS -1,77, WOMAC -7,06 vs placebo, non-inférieur aux AINS, EI RR 1,03, mais qualité faible et hétérogénéité marquée. Pour Meriva : étude 8 mois (n=100 arthrose, PMID 21194249) améliorant WOMAC, marche et IL-1β/IL-6/sCD40L/sVCAM-1/VS ; pilote MRC 6 mois (n=24, PMID 35011106) abaissant CCL-2, IFN-γ, IL-4 et peroxydation lipidique. ECR phare double aveugle (PMID 38809154, Hepatology 2025, n=52 NASH prouvée, 72 sem, 2 g/j) : résolution NASH 62 % vs 12 % (RR 5,33, p=0,003), fibrose ≥1 stade 50 % vs 8 % (p=0,008), régression MRC 50 % vs 0 % (p=0,004), DFGe +3,59 mL/min/1,73 m²/an. Réplication attendue.",
  "human_evidence_en": "Osteoarthritis: an umbrella meta-analysis of 11 meta-analyses (PMID 38576215) supports significant VAS and WOMAC improvements (all p ≤ 0.007). A meta-analysis of 15 curcuminoid-only RCTs (n=1,670; PMID 36261810) found VAS WMD -1.77 and WOMAC total -7.06 vs placebo, non-inferior to NSAIDs, AEs RR 1.03, while cautioning low quality and substantial heterogeneity. Specifically for Meriva: an 8-month study (n=100 OA; PMID 21194249) improved WOMAC, treadmill walking, and IL-1β/IL-6/sCD40L/sVCAM-1/ESR; a 6-month CKD pilot (n=24; PMID 35011106) lowered CCL-2, IFN-γ, IL-4, and lipid peroxidation. Landmark double-blind RCT (PMID 38809154, Hepatology 2025; n=52 biopsy-proven NASH, 72 wk, 2 g/d): NASH resolution 62% vs 12% (RR 5.33, p=0.003), ≥1-stage fibrosis improvement 50% vs 8% (RR 6.50, p=0.008), CKD regression 50% vs 0% (p=0.004), eGFR +3.59 mL/min/1.73 m²/y. Independent multicenter replication is still needed.",
  "pk_liver_fr": "Étude croisée randomisée en double aveugle (Cuomo 2011, PMID 21413691) : absorption totale des curcuminoïdes ~29× supérieure avec Meriva vs extrait non formulé. La phosphatidylcholine favorise surtout la déméthoxycurcumine, qui devient le principal curcuminoïde plasmatique plutôt que la curcumine parente. Malgré ce gain, le premier passage intestinal et hépatique (glucuronidation/sulfatation rapides) reste massif : seuls des métabolites de phase 2 sont détectables dans le plasma humain, à des concentrations inférieures aux seuils inhibiteurs in vitro. Contrairement à la pipérine (inhibiteur UGT/CYP3A4/P-gp), la matrice phytosome n'ajoute pas d'inhibiteur enzymatique exogène, mais augmente tout de même la charge hépatique en curcuminoïdes par rapport à la DJA E 100.",
  "pk_liver_en": "Randomized double-blind crossover human PK study (Cuomo 2011, PMID 21413691): total curcuminoid absorption was ~29-fold higher with Meriva than unformulated curcuminoids. Phospholipid complexation disproportionately boosted demethoxylated analogues, making demethoxycurcumin—not parent curcumin—the primary plasma curcuminoid. Despite this gain, gut and hepatic first-pass phase-2 metabolism (rapid glucuronidation/sulfation) remains extensive: only phase-2 metabolites were detectable in plasma, at levels still below most in vitro anti-inflammatory IC50s. Unlike piperine (an UGT/CYP3A4/P-gp inhibitor), phospholipids avoid adding an exogenous enzyme blocker, yet still raise systemic curcuminoid exposure above the E 100 ADI.",
  "pmids": [
    "38809154",
    "21413691",
    "21194249",
    "35011106",
    "38576215",
    "36261810",
    "36252717",
    "28074653"
  ],
  "refs": [
    {
      "label": "PubMed — Musso et al., Hepatology 2025 (Meriva NASH RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38809154/"
    },
    {
      "label": "PubMed — Cuomo et al., J Nat Prod 2011 (Meriva PK)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21413691/"
    },
    {
      "label": "PubMed — Bideshki et al., Phytother Res 2024 (OA Umbrella)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38576215/"
    },
    {
      "label": "PubMed — Halegoua-DeMarzio et al., Am J Med 2023 (DILIN)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36252717/"
    },
    {
      "label": "NCBI LiverTox — Turmeric Monograph (NBK548561)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548561/"
    },
    {
      "label": "NCCIH (NIH) — Turmeric Fact Sheet",
      "url": "https://www.nccih.nih.gov/health/turmeric"
    }
  ]
}
```