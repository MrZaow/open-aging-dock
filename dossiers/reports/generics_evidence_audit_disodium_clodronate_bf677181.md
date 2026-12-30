<!-- task_key=generics_evidence_audit:disodium_clodronate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Translational Audit: Disodium Clodronate (`TIER_3`)

> **Doctor-discussion summary only.** Disodium clodronate is prescription-only (`rx: true`). Nothing here constitutes personal dosing or self-medication advice.

### 1. Identity & Regulatory Status
Disodium clodronate (dichloromethylene bisphosphonate) is a first-generation non-nitrogen (alkyl) bisphosphonate converted intracellularly by osteoclasts and macrophages into non-hydrolyzable ATP analogs that trigger apoptosis. It is **not FDA-approved** in the US, but licensed in Europe, the UK, Canada, and Australia for malignancy-associated hypercalcemia, osteolytic bone metastases, multiple myeloma, and (in select EU markets) osteoporosis. Use for **longevity, anti-aging, or osteoarthritis** is **off-label/investigational**. Preclinical rabbit atherosclerosis (PMID 8195683) and liposomal macrophage-depletion protocols do **not** translate to oral free clodronate in humans.

### 2. Landmark Human RCTs & Meta-Analyses
- **Elderly Fracture Prevention (McCloskey et al., 2007; PMID 17042717):** 3-y DB-RCT in 5,579 community-dwelling women >=75 y (ITT), oral 800 mg/d vs placebo (no systematic Ca/VitD). Any clinical fracture: 9.5% vs 12.1% (**HR 0.80**, 95% CI 0.68-0.94; -20%). Non-hip osteoporotic fractures: 5.2% vs 7.4% (**HR 0.71**, 0.57-0.87; -29%). Hip fracture: 2.0% vs 2.1% (**HR 1.02**, 0.71-1.47, NS).
- **Adjuvant Breast Cancer — NSABP B-34 (Paterson et al., 2012; PMID 22704583):** n=3,311, oral 1,600 mg/d vs placebo x 3 y (median 90.7 mo). Overall DFS was **neutral** (HR 0.91, 0.78-1.07, p=0.27), as was OS (HR 0.84, 0.67-1.05, p=0.13). Age >=50 y subgroup had lower bone (HR 0.62, p=0.027) and non-bone (HR 0.63, p=0.014) metastasis-free intervals. Powles et al. (2006; PMID 16542503, n=1,069) noted fewer 5-y bone metastases (HR 0.692, p=0.043).
- **EBCTCG IPD Meta-Analysis (2015; PMID 26211824):** 18,766 women (no significant heterogeneity vs aminobisphosphonates). In 11,767 postmenopausal women: **bone recurrence RR 0.72** (2p=0.0002), **breast cancer mortality RR 0.82** (2p=0.002), no non-breast cancer mortality difference, and no premenopausal benefit.
- **Mortality Meta-Analysis (Cummings et al., 2019; PMID 31424486):** 38 osteoporosis RCTs (n=101,642). All drugs: **RR 0.98** (0.91-1.05). Bisphosphonates (21 RCTs, n=42,867): **RR 0.95** (0.86-1.04) — no standalone mortality benefit beyond fracture prevention.
- **Osteoarthritis (Small / Pilot RCTs):** Hand EOA (ER.O.D.E., Saviola et al., 2017; PMID 28536825, n=40) lowered pain, NSAID use (p<0.0001), Dreiser score (p=0.0119), and serum COMP (p<0.0029). Knee OA DB-RCT (Rossini et al., 2015; PMID 25080876, n=80): IA 2 mg/wk x 4 produced "small and transient" VAS gains (-114.6 vs -87.2, p<0.05). IM knee OA (Frediani et al., 2020; PMID 32078147, n=74): 12-mo maintenance better sustained pain/WORMS edema gains than 3 mo.

### 3. Observed Trial Regimens (Informational Only)
**Oral 800 mg/d** (3-y fracture RCT; PMID 17042717); **oral 1,600 mg/d** (2-3 y oncology; PMID 22704583, 16542503); **IM 100 mg weekly or 200 mg twice monthly** with 1% lidocaine (bioequivalent; PMID 23357844); **IM 200 mg/d loading + maintenance** (OA; PMID 28536825, 32078147); **IA 2 mg weekly x 4** (knee OA; PMID 25080876). Oral trial dosing required fasting intake with water away from calcium/food.

### 4. PK, Renal Handling & Liver Profile
- **Oral bioavailability:** Geometric mean **1.9%** (800 mg) and **2.1%** (1,600 mg) fasting (PMID 12231416), sharply lowered by food/divalent cations.
- **Elimination:** After 200 mg IV/IM, plasma t1/2 is **6.31 +/- 2.7 h** (PMID 14659445); bone-bound drug persists long-term. Minimal CYP450/hepatic metabolism; mostly unchanged renal excretion. NSABP B-34 still logged more grade >=3 liver dysfunction (23/1,612 vs 12/1,623; PMID 22704583).

### 5. Safety, Contraindications & Lab Monitoring
- **SmPC contraindications:** CrCl <10 mL/min (except acute malignant hypercalcemia), hypersensitivity, acute GI inflammation, concurrent bisphosphonates, pregnancy/lactation.
- **Risks & interactions:** GI distress (grade 3-4 diarrhea 28 vs 10 in NSABP B-34), hypocalcemia, rare ONJ after prolonged exposure (27 cases, 10 monotherapy; PMID 20437036), injection-site granuloma (PMID 10449941). Baseline NSAIDs appeared to blunt antifracture efficacy post hoc (HR 0.95 vs 0.71; PMID 35441396).
- **Monitoring:** Baseline/periodic eGFR/creatinine, calcium, phosphate, 25(OH)D, liver enzymes, hydration, and dental review.

### 6. Verdict — `TIER_3`
Targeted RCTs support non-hip fracture reduction in women >=75 y and postmenopausal adjuvant breast cancer bone protection — **not** general longevity. Lack of FDA approval, ~2% oral bioavailability, neutral class mortality RCTs, and GI/renal/ONJ liabilities warrant `TIER_3`.

```json
{
  "id": "disodium_clodronate",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Clodronate disodique",
  "name_en": "Disodium clodronate",
  "subtitle_fr": "Bisphosphonate non azoté de 1re génération · Os et inflammation articulaire (ordonnance, non approuvé FDA)",
  "subtitle_en": "First-generation non-nitrogen bisphosphonate · Bone & joint inflammation (Rx only, not FDA-approved)",
  "verdict_fr": "Tier 3 — Preuve ciblée os/oncologie · Hors longévité",
  "verdict_en": "Tier 3 — Targeted bone/oncology evidence · Not for longevity",
  "profile_fr": "Le clodronate disodique est un bisphosphonate non azoté (alkylbisphosphonate) de première génération, métabolisé localement par les ostéoclastes et macrophages en analogues non hydrolysables de l'ATP induisant l'apoptose. Sur ordonnance hors États-Unis (non approuvé par la FDA), il est indiqué en Europe, au Royaume-Uni ou au Canada dans l'hypercalcémie maligne, les métastases osseuses ostéolytiques et le myélome multiple, voire l'ostéoporose selon les pays. En longévité, l'intérêt découle de son effet antirésorptif, anti-œdème médullaire osseux et immunomodulateur articulaire, mais les données sur la déplétion macrophagique (clodronate liposomal) restent strictement précliniques. Résumé destiné au dialogue médical uniquement.",
  "profile_en": "Disodium clodronate is a first-generation non-nitrogen (alkyl) bisphosphonate converted intracellularly by osteoclasts and macrophages into non-hydrolyzable ATP analogs that trigger apoptosis. Prescription-only outside the US (not FDA-approved), it is marketed in Europe, the UK, and Canada for malignancy-related hypercalcemia, osteolytic bone metastases, and multiple myeloma, plus osteoporosis in select countries. Longevity interest stems from antiresorptive, bone marrow edema, and joint anti-inflammatory signaling, though macrophage-depletion studies use liposomal clodronate strictly in animal models. Doctor-discussion summary only — not a longevity prescription.",
  "dose_form_fr": "Aucune posologie personnelle ni recommandation d'automédication : médicament strictement sur ordonnance, à discuter avec un médecin. Schémas observés dans les essais publiés : voie orale en gélules/comprimés à jeun avec de l'eau (loin des repas, produits laitiers et calcium), à 800 mg/j sur 3 ans dans la prévention fracturaire (PMID 17042717) et 1 600 mg/j sur 2 à 3 ans en adjuvant du cancer du sein (PMID 22704583, 16542503). Des formulations injectables ont été étudiées dans l'arthrose érosive de la main ou du genou : IM 200 mg/j en phase d'attaque puis relais périodique (PMID 28536825, 32078147), IM 100 mg/semaine ou 200 mg deux fois par mois avec lidocaïne 1 % (PMID 23357844), ou intra-articulaire 2 mg/semaine × 4 (PMID 25080876).",
  "dose_form_en": "No personal dosing or self-medication advice: prescription-only drug for physician discussion. Regimens observed in published trials include oral capsules/tablets taken fasting with plain water away from food and calcium: 800 mg/day for 3 years in elderly fracture prevention (PMID 17042717) and 1,600 mg/day for 2–3 years in adjuvant breast cancer (PMID 22704583, 16542503). Injectable schedules tested in erosive hand or knee osteoarthritis include IM 200 mg/day loading followed by periodic maintenance (PMID 28536825, 32078147), IM 100 mg weekly or 200 mg twice monthly with 1% lidocaine (PMID 23357844), and intra-articular 2 mg weekly for 4 weeks (PMID 25080876).",
  "safety_fr": "Contre-indications RCP usuelles : insuffisance rénale sévère (ClCr < 10 mL/min, sauf urgence d'hypercalcémie maligne aiguë), hypersensibilité aux bisphosphonates, inflammation digestive aiguë, association à un autre bisphosphonate, grossesse et allaitement. Risques notables : troubles digestifs (diarrhée grade 3–4 : 28 vs 10 dans NSABP B-34, PMID 22704583), dysfonction hépatique grade ≥ 3 (23/1 612 vs 12/1 623 dans NSABP B-34), hypocalcémie, ostéonécrose de la mâchoire rare après longue exposition (27 cas colligés dont 10 en monothérapie, PMID 20437036), réactions au point d'injection IM (PMID 10449941). Les AINS pourraient atténuer le bénéfice antifracturaire (PMID 35441396). Suivi biologique médical : eGFR/créatinine, hydratation, calcémie, phosphorémie, 25(OH)D, bilan hépatique et examen dentaire préalable.",
  "safety_en": "Typical SmPC contraindications: severe renal impairment (CrCl <10 mL/min, except brief acute malignant hypercalcemia), bisphosphonate hypersensitivity, acute GI inflammation, concurrent bisphosphonates, pregnancy, and lactation. Notable risks: GI toxicity (grade 3–4 diarrhea: 28 vs 10 in NSABP B-34, PMID 22704583), grade ≥3 liver dysfunction signal (23/1,612 vs 12/1,623 in NSABP B-34), hypocalcemia, rare jaw osteonecrosis after prolonged high exposure (27 reported cases, 10 monotherapy, PMID 20437036), and IM injection-site reactions (PMID 10449941). Concomitant NSAIDs may blunt antifracture efficacy (PMID 35441396). Clinician-guided monitoring: eGFR/creatinine, hydration, serum calcium, phosphate, 25(OH)D, liver enzymes, and pre-treatment dental review.",
  "human_evidence_fr": "Aucun ECR de longévité ou de mortalité chez l'adulte sain. La méta-analyse JAMA Intern Med 2019 (38 ECR, n = 101 642 ; PMID 31424486) ne montre aucune baisse significative de la mortalité globale avec les bisphosphonates (RR 0,95 ; IC 95 % 0,86–1,04). Chez 5 579 femmes ≥ 75 ans non sélectionnées (PMID 17042717), 800 mg/j sur 3 ans réduit toute fracture clinique (−20 %, HR 0,80) et les fractures non-hanche (−29 %, HR 0,71), sans effet sur la hanche (HR 1,02). En cancer du sein précoce, NSABP B-34 (n = 3 311 ; PMID 22704583) est neutre sur la DFS globale (HR 0,91, p = 0,27) et la survie (HR 0,84, p = 0,13), tandis que l'EBCTCG 2015 (n = 18 766 ; PMID 26211824) confirme un gain en récidive osseuse et mortalité spécifique uniquement chez les femmes ménopausées. Dans l'arthrose (main EOA, n = 40, PMID 28536825 ; genou IA, n = 80, PMID 25080876), les bénéfices symptomatiques restent limités ou transitoires.",
  "human_evidence_en": "No longevity or mortality RCTs exist in healthy aging adults. A 2019 JAMA Intern Med meta-analysis (38 RCTs, n=101,642; PMID 31424486) found no significant overall mortality reduction with bisphosphonates (RR 0.95; 95% CI 0.86–1.04). In 5,579 unselected women ≥75 y (PMID 17042717), 800 mg/day for 3 years lowered any clinical fracture (−20%, HR 0.80) and non-hip osteoporotic fractures (−29%, HR 0.71), but not hip fractures (HR 1.02). In early breast cancer, NSABP B-34 (n=3,311; PMID 22704583) was neutral for overall DFS (HR 0.91, p=0.27) and OS (HR 0.84, p=0.13), whereas EBCTCG 2015 (n=18,766; PMID 26211824) showed reduced bone recurrence and breast cancer mortality specifically in postmenopausal women. In osteoarthritis (hand EOA, n=40, PMID 28536825; knee IA, n=80, PMID 25080876), symptomatic gains were small or pilot-scale.",
  "pk_liver_fr": "Molécule très polaire à biodisponibilité orale absolue très faible et variable : moyenne géométrique de 1,9 % à 800 mg et 2,1 % à 1 600 mg en prise à jeun (n = 31 ; PMID 12231416). L'alimentation, le calcium et les cations divalents forment des complexes insolubles réduisant encore l'absorption. Après 200 mg IV ou IM chez le volontaire sain, la demi-vie d'élimination plasmatique atteint 6,31 ± 2,7 h (ASC0-48h 44,2 ± 18,0 et 47,5 ± 12,4 h·µg/mL ; PMID 14659445), tandis que la fraction fixée sur l'hydroxyapatite persiste longtemps dans la matrice osseuse. Aucun métabolisme hépatique CYP450 notable ; élimination essentiellement rénale sous forme inchangée, imposant un ajustement si la ClCr baisse (selon RCP). Toutefois, un léger signal d'élévation hépatique grade ≥ 3 a été rapporté dans NSABP B-34 (23 vs 12 cas ; PMID 22704583), justifiant une surveillance biologique.",
  "pk_liver_en": "Highly polar drug with very low, variable oral bioavailability: geometric mean 1.9% at 800 mg and 2.1% at 1,600 mg fasting (n=31; PMID 12231416). Food, calcium, and divalent cations form insoluble chelates that further impair absorption. After 200 mg IV or IM in healthy volunteers, plasma elimination half-life was 6.31 ± 2.7 h (AUC0–48h 44.2 ± 18.0 and 47.5 ± 12.4 h·µg/mL; PMID 14659445), while the fraction adsorbed to hydroxyapatite persists prolongedly in bone. Clodronate undergoes minimal hepatic/CYP450 metabolism and is cleared mainly unchanged by the kidneys, requiring SmPC dose reductions in moderate-to-severe renal impairment. Still, a modest grade ≥3 liver dysfunction imbalance appeared in NSABP B-34 (23 vs 12 events; PMID 22704583), supporting periodic LFT checks during prolonged therapy.",
  "pmids": [
    "17042717",
    "22704583",
    "26211824",
    "31424486",
    "28536825",
    "25080876",
    "12231416",
    "20437036"
  ],
  "refs": [
    {
      "label": "McCloskey et al., J Bone Miner Res 2007 (Fracture RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17042717/"
    },
    {
      "label": "Paterson et al., NSABP B-34, Lancet Oncol 2012",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22704583/"
    },
    {
      "label": "EBCTCG, Lancet 2015 (IPD Meta-Analysis, n=18,766)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26211824/"
    },
    {
      "label": "Cummings et al., JAMA Intern Med 2019 (Mortality)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31424486/"
    },
    {
      "label": "Saviola et al., ER.O.D.E. Hand EOA, Clin Rheumatol 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28536825/"
    },
    {
      "label": "Villikka et al., Oral Bioavailability, Bone 2002",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12231416/"
    }
  ]
}
```