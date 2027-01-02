<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_bromocriptine_quick_release | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Creatine Monohydrate + Bromocriptine (Quick-Release)

**Classification:** `NEUTRAL` (Severity `1/4` — mild/benign; no direct interaction documented)
**Pair Type:** OTC dietary supplement × Rx centrally acting dopamine D2 agonist (type 2 diabetes mellitus)

### 1. Direct Clinical Evidence Search
- A targeted PubMed search combining `"creatine monohydrate"` and `bromocriptine` returned **0 studies**.
- Excluding neuroleptic malignant syndrome / *creatine kinase* false positives yielded **1 unrelated in vitro report** (1994 rat pituitary MMQ cell line 31P NMR experiment).
- The official U.S. FDA prescribing information for **Cycloset** (bromocriptine mesylate 0.8 mg tablets, DailyMed SPL updated January 14, 2026) contains **zero mentions of creatine**.

### 2. Pharmacokinetic Evaluation (CYP / Transporters / Clearance)
- **Bromocriptine (quick-release, Cycloset):** Orally absorbed (65–95%) with extensive first-pass metabolism (~93%) primarily via **CYP3A4** in the gut and liver, yielding ~7% systemic bioavailability. Elimination is mainly **biliary**, with only **2–6%** of an oral dose excreted in urine (elimination half-life ~6 hours). Labeling restricts use with strong/moderate CYP3A4 inhibitors.
- **Creatine monohydrate:** Absorbed actively via amino-acid/peptide-like intestinal pathways, trapped intracellularly in skeletal muscle through creatine transporters with nonlinear saturation kinetics, and cleared via spontaneous non-enzymatic conversion to creatinine followed by renal excretion (Persky & Brazeau 2003, PMID 12793840). Creatine is **not** a CYP3A4 substrate, inhibitor, or inducer.
- **Conclusion:** Completely distinct metabolic and excretory pathways make a clinically meaningful pharmacokinetic interaction unlikely.

### 3. Pharmacodynamic & Indirect Clinical Evidence
- **Dopaminergic background safety:** In the multicenter NET-PD LS1 randomized trial (n = 1,741 patients with early Parkinson disease receiving dopaminergic therapy, JAMA 2015, PMID 25668262), creatine monohydrate 10 g/day vs placebo over a median follow-up of 4 years (stopped early for futility at interim analysis, n = 955) produced no detectable excess in adverse or serious adverse events across body systems (p < 0.01). While this population differs from adults with T2D on low-dose quick-release bromocriptine, it provides reassuring long-term human safety context alongside dopaminergic therapy.
- **Glycemic effects:** Quick-release bromocriptine resets central hypothalamic circadian signaling to reduce HbA1c by approximately 0.6–1.2% in phase II/III studies without typically causing insulin-driven hypoglycemia alone (Holt & Barnett 2010, PMID 20977575). In a small 12-week double-blind RCT in T2D patients undergoing exercise training (n = 25 analyzed, Gualano et al. 2011, PMID 20881878), creatine 5 g/day reduced HbA1c compared with placebo (7.4% to 6.4% vs 7.5% to 7.6%; p = 0.004; difference −1.1%, 95% CI −1.9% to −0.4%) via increased skeletal muscle GLUT-4 translocation, with comparable adverse effects (contextualized in Młynarska et al. 2025, PMID 40944248). Because no trial evaluated creatine *plus* bromocriptine-QR directly, this does **not** establish a clinical synergy verdict, though modest additive glucose lowering during exercise could warrant routine monitoring.
- **Tolerability & renal biomarker pitfall:** Nausea was the most common adverse event in the 52-week Cycloset Safety Trial (n = 3,095; SAEs 8.6% vs 9.6%, HR 1.02; CVD composite HR 0.60, 95% CI 0.35–0.96; Gaziano et al. 2010, PMID 20332352), alongside dizziness and potential orthostatic hypotension noted in labeling. High-dose creatine intake can cause mild GI upset that might overlap in sensitive individuals. Most importantly for clinical monitoring, systematic review/meta-analysis evidence (Naeini et al. 2025, 21 studies, 12 meta-analyzed; PMID 41199218) shows creatine causes a modest rise in serum creatinine without significantly altering true GFR. Because standard eGFR equations inherit creatinine's physiological limitations (Kashani & Rosner 2020, PMID 31708357) and the Cycloset label advises caution in renal impairment despite minor renal excretion, undisclosed creatine intake can mimic worsening kidney function in T2D follow-up panels.

### 4. Practical Physician / Pharmacist Discussion Framing
- Always review this OTC × Rx combination with a **physician or pharmacist** rather than making personal dosing changes.
- Disclose creatine use prior to routine renal blood tests so clinicians can accurately interpret mild serum creatinine elevations and consider alternative kidney-function biomarkers if needed.
- Monitor tolerability (nausea, GI discomfort, orthostatic dizziness) and routine glycemic metrics when initiating or changing either agent.

```json
{
  "id": "creatine_monohydrate_plus_bromocriptine_quick_release",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Bromocriptine (quick-release)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Créatine monohydrate + Bromocriptine (libération rapide)",
  "name_en": "Creatine Monohydrate + Bromocriptine (quick-release)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe attendue ; vigilance analytique sur la créatininémie et la tolérance digestive",
  "subtitle_en": "No direct pharmacokinetic interaction expected; keep serum creatinine lab confounding and GI tolerability in mind",
  "verdict_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement démontrée entre la créatine monohydrate et la bromocriptine à libération rapide (Cycloset). Aucun essai clinique dédié n'a toutefois évalué cette association précise. Leurs voies d'élimination sont indépendantes, ce qui rend peu probable une interaction métabolique significative. L'association reste globalement bénigne sur le plan mécanistique, mais deux points indirects méritent d'être abordés avec le médecin ou le pharmacien : une élévation modeste de la créatininémie susceptible de fausser l'estimation du débit de filtration glomérulaire (DFG) dans le suivi du diabète de type 2, et un éventuel cumul d'inconfort digestif lors des phases de charge en créatine.",
  "verdict_en": "No direct clinically documented pharmacokinetic or pharmacodynamic interaction exists between creatine monohydrate and quick-release bromocriptine (Cycloset), although no dedicated human trial has tested this exact pairing. Their metabolic and elimination pathways are largely orthogonal, making a meaningful drug-drug interaction unlikely. While mechanistically benign overall, two indirect clinical considerations warrant discussion with a physician or pharmacist: modest, non-pathological rises in serum creatinine from creatine supplementation can confound estimated glomerular filtration rate (eGFR) monitoring in type 2 diabetes, and high-dose creatine loading may overlap with bromocriptine-associated gastrointestinal upset such as nausea.",
  "mechanism_fr": "La bromocriptine à libération rapide (Cycloset) est absorbée à 65–95 % par voie orale, mais subit un fort premier passage (~93 %) dominé par le CYP3A4 intestinal et hépatique (~7 % de biodisponibilité). Son élimination est surtout biliaire (2 à 6 % urinaires ; demi-vie ~6 h). C'est un agoniste dopaminergique D2 central réajustant certains rythmes circadiens hypothalamiques dans le diabète de type 2. À l'inverse, la créatine monohydrate est absorbée activement dans l'intestin, captée par le muscle squelettique via des transporteurs spécifiques et dégradée spontanément en créatinine éliminée par le rein, sans métabolisme ni modulation du CYP3A4. Aucun conflit récepteur ou enzymatique n'est attendu ; associée à l'exercice, la créatine stimule la translocation musculaire de GLUT-4, avec un effet glycémique additif seulement théorique.",
  "mechanism_en": "Quick-release bromocriptine (Cycloset) is 65-95% orally absorbed yet undergoes extensive first-pass metabolism (~93%) primarily via intestinal and hepatic CYP3A4, leaving roughly 7% systemic bioavailability. Excretion is predominantly biliary, with only 2-6% eliminated in urine (half-life ~6 h). Centrally, it acts as a dopamine D2 receptor agonist resetting hypothalamic circadian rhythms to improve glycemic control in type 2 diabetes. By contrast, creatine monohydrate is actively absorbed in the gut, trapped in skeletal muscle via creatine transporters, and spontaneously degraded to creatinine for renal excretion, with no known CYP3A4 metabolism, inhibition, or induction. Pharmacodynamically, no receptor or transporter conflict is expected; when paired with exercise, creatine enhances skeletal muscle GLUT-4 translocation, raising only a theoretical possibility of modest additive glucose lowering.",
  "clinical_evidence_fr": "Sur PubMed, la requête créatine monohydrate + bromocriptine ne retrouve aucun essai humain (hors faux positifs liés à la créatine kinase, un seul article in vitro de 1994 hors sujet sur cellules hypophysaires murines), et le RCP DailyMed 2026 de Cycloset ne cite pas la créatine. Les données indirectes sont rassurantes : dans NET-PD LS1 (JAMA 2015, n = 1 741 patients parkinsoniens sous traitement dopaminergique), 10 g/j de créatine (médiane 4 ans) n'ont pas accru les événements indésirables graves (p < 0,01). Dans le diabète de type 2, un essai (n = 25, 12 sem.) associe créatine (5 g/j) et exercice à une baisse d'HbA1c (−1,1 % vs placebo, p = 0,004) sans surrisque d'effets indésirables. Les méta-analyses montrent une légère hausse de la créatininémie sans baisse réelle du DFG ; les nausées dominent le profil de la bromocriptine (Cycloset, n = 3 095).",
  "clinical_evidence_en": "PubMed searches for creatine monohydrate plus bromocriptine find zero human interaction trials (excluding creatine kinase false positives, only one unrelated 1994 rat pituitary cell study appears), and the 2026 DailyMed Cycloset label does not mention creatine. Indirect human data are reassuring: in NET-PD LS1 (JAMA 2015; n=1,741 patients with early Parkinson disease on dopaminergic therapy), creatine 10 g/day for a median of 4 years caused no detectable excess in adverse or serious adverse events vs placebo (p<0.01). In type 2 diabetes, a 12-week RCT (n=25) combining creatine 5 g/day with exercise reduced HbA1c (-1.1% vs placebo; p=0.004) with comparable adverse effects. Meta-analyses show modest serum creatinine rises without impairing true GFR; nausea leads bromocriptine-QR adverse events (Cycloset Safety Trial; n=3,095).",
  "guidance_fr": "Avant d'associer la créatine monohydrate à un traitement par bromocriptine à libération rapide (Cycloset), parlez-en systématiquement à votre médecin prescripteur ou à votre pharmacien afin d'évaluer votre profil global (fonction rénale, tolérance digestive et objectifs glycémiques). Cette fiche est strictement informative et ne constitue pas un conseil de posologie personnalisé. Signalez toute prise de créatine avant un bilan rénal de suivi : comme elle peut augmenter légèrement la créatininémie sans refléter de lésion rénale, votre médecin pourra recourir à un biomarqueur alternatif pour confirmer la fonction rénale. Le RCP de Cycloset appelle par ailleurs à la prudence en cas d'insuffisance rénale préexistante et décrit des nausées, vertiges ou hypotensions orthostatiques à surveiller avec l'équipe soignante. N'interrompez ni n'ajustez jamais un médicament sur ordonnance sans avis médical.",
  "guidance_en": "Always discuss combining creatine monohydrate with prescription quick-release bromocriptine (Cycloset) with your prescribing physician or pharmacist so your individual kidney health, gastrointestinal tolerance, and glycemic monitoring plan can be reviewed. This summary is informational only and never replaces individualized dosing or medical advice. Inform your clinician about any creatine use prior to routine diabetes kidney panels, because non-pathological serum creatinine elevations may make estimated GFR appear lower; your doctor can interpret the result or consider alternative renal biomarkers unaffected by creatinine generation. Note that Cycloset labeling advises caution in renal impairment and highlights nausea, dizziness, and orthostatic hypotension as effects to review with your care team. Never start, stop, or adjust a prescription drug without physician guidance.",
  "pmids": [
    "12793840",
    "20881878",
    "25668262",
    "20332352",
    "20977575",
    "41199218",
    "31708357",
    "40944248"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label — Cycloset (bromocriptine mesylate), Jan 2026",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e42ba916-16b9-4d1c-8d09-9d2fbb1b6c20"
    },
    {
      "label": "Persky & Brazeau (2003) — Creatine pharmacokinetics (Clin Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12793840/"
    },
    {
      "label": "Gualano et al. (2011) — Creatine RCT in T2D (Med Sci Sports Exerc)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20881878/"
    },
    {
      "label": "NET-PD LS1 (2015) — Creatine in treated PD (JAMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25668262/"
    },
    {
      "label": "Cycloset Safety Trial (2010) — Bromocriptine-QR in T2D (Diabetes Care)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20332352/"
    },
    {
      "label": "Naeini et al. (2025) — Creatine & kidney function meta-analysis (BMC Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
    }
  ]
}
```