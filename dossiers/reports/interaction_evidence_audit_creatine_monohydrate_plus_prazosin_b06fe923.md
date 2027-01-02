<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_prazosin | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Creatine Monohydrate + Prazosin (OTC × Rx)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (Mild / Benign — indirect monitoring nuance only)

### 1. Direct Clinical Evidence Gap
A targeted PubMed search found **no human clinical trials, case reports, or pharmacokinetic studies** evaluating oral creatine monohydrate supplementation alongside prazosin. Keyword hits containing both terms reflect endogenous *creatine kinase* markers (e.g., myocardial, muscle, or scorpion envenomation contexts) or preclinical adrenergic signaling models rather than an oral supplement–drug interaction.

### 2. Pharmacokinetic Assessment (No Meaningful Overlap)
- **Prazosin disposition (Jaillon 1980, PMID 6994981):** Extensively metabolized by the liver via first-pass metabolism (oral bioavailability 43.5–69.3%, mean 56.9%; Tmax 1–3 h; mean elimination half-life ~2.5 h; Vd 42.2 ± 8.9 L; total clearance 12.7 ± 1.3 L/h). Its two major O-demethylated metabolites are almost completely excreted in bile, and **only ~6% is excreted unchanged in urine**. Plasma protein binding is high (**92–97%**, albumin and α1-acid glycoprotein).
- **Creatine disposition:** Creatine monohydrate is a dietary zwitterion with negligible plasma protein binding and no recognized modulation of hepatic biotransformation enzymes; excess creatine and its spontaneous degradation product, creatinine, are eliminated renally.
- **Disease-state nuance (Rubin & Blaschke 1980, PMID 7356906):** In **chronic renal failure**, prazosin's free fraction increases significantly (0.077 ± 0.033 vs 0.051 ± 0.007 in healthy controls, P < 0.05), and elimination half-life prolongs (cirrhosis: 0.064 ± 0.017, P < 0.05; CHF: 0.064 ± 0.027, P > 0.05). Underlying renal impairment—not creatine itself—alters prazosin disposition.

### 3. Pharmacodynamic & Clinical Considerations
- **Blood pressure & first-dose orthostasis:** Prazosin lowers total peripheral resistance via selective postsynaptic α1-blockade and carries a well-known risk of **first-dose orthostatic hypotension and reflex tachycardia** (Elliott et al. 1981, PMID 6110503: lowest mean standing systolic BP 88 ± 7 mm Hg, heart rate 117 ± 13 bpm after 1 mg oral prazosin in 8 normotensive men; Green 2014, PMID 25036580). By contrast, human controlled trials show creatine monohydrate does **not** significantly alter resting blood pressure: Mihic et al. 2000 (PMID 10694109; randomized double-blind, 20 g/day × 5 days, n = 30) and Murphy et al. 2005 (PMID 16248471; placebo-controlled, 20 g/day × 7 days then 10 g/day × 21 days, n = 18) both reported body/fat-free mass gains with no significant blood pressure changes. Expert consensus reviews cover hydration, urine production, and blood pressure safety (Antonio et al. 2021, PMID 33557850; Part II 2025, PMID 39720835).
- **Serum creatinine confounding (key practical takeaway):** Meta-analyses show creatine modestly raises serum creatinine without impairing glomerular filtration:
  - **Tsiaras et al. 2026 (PMID 42035842; 19 RCTs + 1 double-blind crossover):** serum creatinine MD = +0.13 mg/dL (95% CI: 0.07–0.18), with no significant change in urea (MD = −0.60 mg/dL; 95% CI: −2.15 to 0.96, n = 12) or eGFR (MD = −5.20 mL/min/1.73 m²; 95% CI: −15.00 to 4.60, n = 8). Longer-term RCTs (>1 year) remain needed.
  - **Naeini et al. 2025 (PMID 41199218; 21 studies, 12 in creatinine meta-analysis):** modest, transient rise in serum creatinine likely from metabolic turnover, with no statistically significant GFR difference.
  - **Bender et al. 2008 (PMID 19083405; 2-year RCT, n = 60 older Parkinson patients, 4 g/day):** serum creatinine rose due to creatine degradation, whereas **cystatin C** and all other glomerular/tubular markers stayed normal.

### 4. Practical Safety Framing (Physician/Pharmacist Discussion Only)
For any patient prescribed prazosin (hypertension, BPH, or off-label PTSD nightmares), starting or continuing creatine monohydrate should be **discussed with the prescribing physician or pharmacist**. Disclosing supplementation prevents misinterpreting mild creatinine elevations as worsening renal function; if kidney assessment is clinically warranted, a creatinine-independent marker such as **cystatin C** may be considered by the clinician. Standard monitoring for dizziness or orthostatic hypotension (especially during prazosin initiation, dose adjustments, intense exertion, or dehydration) and extra caution in pre-existing CKD, liver disease, or heart failure apply.

```json
{
  "id": "creatine_monohydrate_plus_prazosin",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Prazosin",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Prazosine",
  "name_en": "Creatine Monohydrate + Prazosin",
  "subtitle_fr": "Aucune interaction directe documentée ; vigilance sur l'interprétation de la créatinine sérique et l'orthostatisme.",
  "subtitle_en": "No documented direct interaction; discuss serum creatinine lab interpretation and orthostasis monitoring.",
  "verdict_fr": "Neutre (sévérité 1/4). Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement établie n'existe entre la créatine monohydrate et la prazosine (alpha-1 bloquant). Chez l'adulte en bonne santé, aucune donnée humaine ne suggère de toxicité rénale ni de potentialisation tensionnelle directe par la créatine. La principale nuance pratique est diagnostique : la créatine peut élever légèrement la créatininémie par simple conversion métabolique, sans altérer le débit de filtration glomérulaire réel, ce qui doit être signalé au médecin ou au pharmacien lors du suivi biologique.",
  "verdict_en": "Neutral (severity 1/4). No clinically established direct pharmacokinetic or pharmacodynamic interaction is documented between creatine monohydrate and the alpha-1 blocker prazosin. Human trial data show no direct renal toxicity or blood pressure–lowering synergy attributable to creatine in healthy adults. The main practical nuance is diagnostic: creatine can modestly raise serum creatinine through non-enzymatic turnover without impairing true glomerular filtration, which should be disclosed to the prescribing physician or pharmacist to ensure accurate interpretation of routine renal lab panels.",
  "mechanism_fr": "Les voies d'élimination et cibles des deux molécules ne se chevauchent pas de façon connue. La prazosine est fortement liée aux protéines plasmatiques (92–97 %, albumine et alpha-1-glycoprotéine acide), subit un important métabolisme hépatique (déméthylation, excrétion biliaire majoritaire des métabolites) et n'est excrétée inchangée dans les urines qu'à environ 6 %. La créatine monohydrate présente une faible liaison protéique, n'est pas reconnue comme modulatrice des enzymes hépatiques et se dégrade spontanément en créatinine filtrée par le rein. Toutefois, en cas d'insuffisance rénale chronique préexistante, la fraction libre de la prazosine augmente significativement.",
  "mechanism_en": "The two agents lack meaningful overlap in known disposition pathways or primary targets. Prazosin is highly plasma-protein bound (92–97% to albumin and alpha-1-acid glycoprotein), undergoes extensive hepatic first-pass metabolism (predominantly O-demethylation with biliary excretion of metabolites), and is only ~6% excreted unchanged in urine. Creatine monohydrate has negligible protein binding, is not recognized to modulate hepatic drug-metabolizing enzymes, and degrades non-enzymatically to creatinine cleared by the kidneys. Notably, pre-existing chronic renal failure—rather than creatine itself—significantly increases prazosin's unbound plasma fraction.",
  "clinical_evidence_fr": "Aucun essai clinique ni cas publié n'évalue directement l'association créatine monohydrate + prazosine ; les résultats PubMed combinant ces termes concernent la créatine kinase ou des modèles précliniques. Dans deux essais contrôlés, la créatine n'a pas modifié significativement la pression artérielle de repos malgré un gain de masse maigre/corporelle (20 g/j × 5 j, n=30). Deux méta-analyses récentes (19 ECR + 1 essai croisé ; et 21 études) confirment une hausse modeste de la créatininémie (DM +0,13 mg/dL ; IC 95 % 0,07–0,18) sans altération significative de l'urée ni du DFGe. Dans un ECR de 2 ans (n=60 sujets âgés, 4 g/j), la cystatine C est restée normale.",
  "clinical_evidence_en": "No clinical trial or published case report directly evaluates oral creatine monohydrate with prazosin; PubMed records pairing both terms reflect creatine kinase markers or preclinical models. In two controlled trials, creatine increased fat-free/body mass without significantly altering resting blood pressure (20 g/d × 5 d, n=30; 28-day study, n=18). Two meta-analyses (19 RCTs plus 1 crossover, and 21 studies) confirm a modest rise in serum creatinine (MD +0.13 mg/dL; 95% CI 0.07–0.18) with no significant change in urea or eGFR. In a 2-year RCT in older adults (n=60, 4 g/d), cystatin C remained normal, though >1-year CKD trials are lacking.",
  "guidance_fr": "Information strictement destinée à la discussion avec un médecin ou un pharmacien (aucune recommandation posologique personnelle). Avant de débuter ou poursuivre la créatine sous prazosine, informez le prescripteur et le pharmacien. Signalez toute prise de créatine lors des bilans sanguins afin d'éviter une interprétation erronée d'une créatininémie discrètement élevée ; le clinicien pourra envisager un marqueur indépendant tel que la cystatine C. Maintenez une hydratation adaptée et surveillez tout vertige ou hypotension orthostatique (surtout à l'instauration ou lors d'un ajustement de la prazosine, ou en cas de maladie rénale, hépatique ou cardiaque).",
  "guidance_en": "For physician or pharmacist discussion only (not personal dosing advice). Disclose creatine monohydrate use to your prescribing clinician and pharmacist before starting or continuing it alongside prazosin. Always mention supplementation ahead of routine blood work so a mild metabolic rise in serum creatinine is not mistaken for worsening kidney function; your clinician may consider a creatinine-independent marker such as cystatin C. Maintain adequate hydration and report dizziness or lightheadedness—especially during prazosin initiation, dose adjustments, or intense exercise, and particularly if kidney, liver, or heart disease is present.",
  "pmids": [
    "42035842",
    "41199218",
    "39720835",
    "33557850",
    "19083405",
    "10694109",
    "6994981",
    "7356906"
  ],
  "refs": [
    {
      "label": "Tsiaras et al. (2026) — J Ren Nutr: Creatine & kidney function meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42035842/"
    },
    {
      "label": "Naeini et al. (2025) — BMC Nephrol: Creatine & renal function review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
    },
    {
      "label": "Antonio et al. (2025) — JISSN Part II: Creatine questions & misconceptions",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39720835/"
    },
    {
      "label": "Antonio et al. (2021) — JISSN Part I: Creatine safety & renal/hydration review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33557850/"
    },
    {
      "label": "Mihic et al. (2000) — Med Sci Sports Exerc: Creatine loading & blood pressure",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10694109/"
    },
    {
      "label": "Jaillon (1980) — Clin Pharmacokinet: Clinical pharmacokinetics of prazosin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6994981/"
    }
  ]
}
```