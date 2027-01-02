<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pregabalin_generalized_anxiety_disorder | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Pregabalin (GAD)

**Classification:** `NEUTRAL` (Severity `1/4`) — No established pharmacokinetic (PK) or adverse pharmacodynamic (PD) interaction.

### 1. Pharmacokinetic Assessment (CYP, Transporters, Absorption, Renal)
- **Metabolism & Enzymes:** Pregabalin undergoes negligible hepatic metabolism, has no active metabolites, shows zero plasma protein binding, and neither inhibits nor induces major CYP450 enzymes (`PMID 20818832`, `PMID 28075650`). Consequently, it does not alter hepatic 25-hydroxylation of vitamin D3, nor does vitamin D3 alter pregabalin systemic exposure.
- **Contrast with Enzyme-Inducing AEDs:** Unlike hepatic enzyme-inducing antiseizure drugs (carbamazepine, phenobarbital, phenytoin, oxcarbazepine, primidone, topiramate) that accelerate vitamin D catabolism and adversely impact bone health, pregabalin is explicitly classified as a **non-enzyme-inducing** agent (`PMID 24821596`).
- **Absorption & Transport:** Pregabalin displays rapid, linear oral absorption (bioavailability >= 90%, unaffected by meals) and does not undergo chelation or lipophilic competition with cholecalciferol (`PMID 20818832`).
- **Renal Clearance Edge Case:** Pregabalin is excreted virtually unchanged by the kidneys in proportion to creatinine clearance (total and renal clearance proportional to CLcr; dose adjustment considered when CLcr < 60 mL/min; `PMID 12638396`). Only unsupervised chronic supraphysiologic vitamin D toxicity leading to hypercalcemia and reduced GFR could theoretically decrease pregabalin clearance.

### 2. Bone & Vitamin D Status Evidence
- A cross-sectional study comparing **40 adults on pregabalin monotherapy (>= 6 months)** for neuropathic pain or fibromyalgia with **40 age- and sex-matched healthy controls** found no significant differences in serum vitamin D, serum calcium, bone biochemical markers, or lumbar/femoral neck BMD (`PMID 34120834`). An exploratory subgroup observation noted lower lumbar T/Z-scores among users < 24 months versus > 24 months (more prominent in men), prompting calls for larger prospective studies.

### 3. Pharmacodynamic & Generalized Anxiety Disorder (GAD) Evidence
- **Search Gap:** Live PubMed screening found **no randomized controlled trial** directly evaluating vitamin D3 added specifically to pregabalin for adult GAD. (The sole pre-fetched automated direct-hit, `PMID 39388181`, evaluated pediatric migraine prevention and was excluded as off-topic.)
- **Indirect Adjunctive Vitamin D Data:**
  - `PMID 35156551` (2023 systematic review, 20 RCTs, n = 2,256): Concludes that evidence for anxiety symptoms is **limited to adjuvant vitamin D therapy**, often confounded when combined with other compounds; overall certainty remains limited and biomarker-dependent.
  - `PMID 31478182` (2019 two-group psychiatric clinic study, n = 30, vitamin D-deficient GAD): Adding 50,000 IU/week vitamin D for 3 months to unspecified standard of care (vs standard care alone) improved GAD-7 scores, increased serum serotonin, and lowered neopterin. Because the study was small, not restricted to pregabalin, and not described as randomized or blinded in the abstract, it cannot substantiate direct synergy with pregabalin.
  - `PMID 32945627` (2020 6-month RCT in patients with depression/anxiety and low serum 25(OH)D, ChiCTR2000030130): Reported significant HAMA-14 anxiety improvement (beta = -2.235, 95% CI -3.818 to -0.653, p = 0.006) without HAMD-17 depression change.
- **Why `NEUTRAL` rather than `SYNERGY`?** Standard clinical pharmacology requires direct human co-administration efficacy data before declaring pharmacological synergy. With zero pregabalin + vitamin D3 GAD trials and benefits largely confined to correcting baseline deficiency, `NEUTRAL` (severity 1/4) accurately reflects compatibility without overstating proven synergy.

### 4. Clinical Governance & Safety Framing (Doctor/Pharmacist Discussion Only)
- Because pregabalin is a prescription CNS agent, all decisions regarding supplementation or monitoring belong strictly in **physician or pharmacist discussion** (no individualized dosing advice).
- Key discussion points: confirm whether 25(OH)D deficiency is documented; review baseline renal function and concurrent medications affecting renal clearance or calcium balance (e.g., thiazide diuretics, calcium supplements, CNS depressants; `PMID 28075650`, `PMID 12638396`); avoid unsupervised high-dose vitamin D3; do not adjust or stop pregabalin based on OTC supplementation; monitor for dizziness, somnolence, or gait instability.

```json
{
  "id": "vitamin_d3_plus_pregabalin_generalized_anxiety_disorder",
  "pair_a": "Vitamin D3",
  "pair_b": "Pregabalin (generalized anxiety disorder)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Prégabaline (trouble anxieux généralisé)",
  "name_en": "Vitamin D3 + Pregabalin (generalized anxiety disorder)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique établie ; adjuvant D3 encore préliminaire en cas de carence",
  "subtitle_en": "No established pharmacokinetic or pharmacodynamic interaction; adjunctive D3 data remain preliminary in deficiency",
  "verdict_fr": "NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique ni pharmacodynamique défavorable cliniquement significative n'est documentée entre la vitamine D3 (cholécalciférol) et la prégabaline dans le trouble anxieux généralisé (TAG). Leur profil métabolique est distinct et compatible. Bien que de petites études suggèrent qu'une correction d'un déficit en vitamine D puisse accompagner la prise en charge anxieuse, il n'existe aucun essai clinique dédié démontrant une synergie directe vitamine D3 + prégabaline. L'association reste donc classée neutre et doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "NEUTRAL (severity 1/4): no clinically significant pharmacokinetic or adverse pharmacodynamic interaction is documented between vitamin D3 (cholecalciferol) and pregabalin in generalized anxiety disorder (GAD). Their disposition pathways are distinct and compatible. Although small studies suggest correcting vitamin D deficiency may support anxiety symptom management, no dedicated randomized trial demonstrates direct synergy between vitamin D3 and pregabalin. The pairing is therefore classified as neutral, to be reviewed with a physician or pharmacist.",
  "mechanism_fr": "La prégabaline se lie aux sous-unités α2δ des canaux calciques voltage-dépendants, sans liaison aux protéines plasmatiques, sans métabolisme hépatique notable et sans inhibition ni induction des cytochromes CYP450. Sa biodisponibilité orale (≥ 90 %) est linéaire et elle est éliminée sous forme quasi inchangée par voie rénale, proportionnellement à la clairance de la créatinine. À l'inverse, les antiépileptiques inducteurs enzymatiques (ex. carbamazépine, phénytoïne) accélèrent le catabolisme de la vitamine D ; la prégabaline est non inductrice. La vitamine D3 liposoluble n'entre pas en compétition d'absorption ni de transport. Seule une intoxication chronique à la vitamine D induisant hypercalcémie et baisse du débit de filtration glomérulaire pourrait théoriquement ralentir l'élimination rénale de la prégabaline.",
  "mechanism_en": "Pregabalin binds α2δ subunits of voltage-gated calcium channels, shows no plasma protein binding, negligible hepatic metabolism, and neither inhibits nor induces CYP450 enzymes. Oral bioavailability (>= 90%) is linear, and excretion is virtually unchanged via the kidneys in proportion to creatinine clearance. Unlike hepatic enzyme-inducing antiseizure drugs (e.g., carbamazepine, phenytoin) that accelerate vitamin D catabolism, pregabalin is a non-inducer. Fat-soluble vitamin D3 does not compete with pregabalin for absorption or plasma transport. Only chronic supraphysiologic vitamin D toxicity causing hypercalcemia and reduced glomerular filtration rate could theoretically impair renal pregabalin clearance.",
  "clinical_evidence_fr": "Aucun essai randomisé humain n'a testé directement l'association vitamine D3 + prégabaline dans le TAG. Sur le plan pharmacocinétique et osseux, la prégabaline est décrite comme dénuée d'interactions CYP450 (PMID 20818832, 28075650) et une étude transversale (40 patients sous monothérapie ≥ 6 mois vs 40 témoins) n'a montré aucune altération de la vitamine D sérique, du calcium ni de la densité minérale osseuse (PMID 34120834). Concernant l'anxiété, une revue systématique de 20 essais (2 256 sujets) qualifie les données anxieuses de limitées à la vitamine D adjuvante (PMID 35156551). Une petite étude en deux groupes dans le TAG carencé (n = 30 ; 50 000 UI/semaine × 3 mois + suivi standard vs suivi seul) a réduit le score GAD-7 (PMID 31478182), et un essai randomisé de 6 mois chez des sujets carencés a amélioré le score HAMA-14 (β = -2,235 ; p = 0,006 ; PMID 32945627).",
  "clinical_evidence_en": "No dedicated human randomized trial has directly tested vitamin D3 plus pregabalin in GAD. Pharmacokinetically, pregabalin lacks CYP450 interactions (PMID 20818832, 28075650), and a cross-sectional study (40 monotherapy patients >= 6 months vs 40 matched controls) found no adverse difference in serum vitamin D, calcium, or bone mineral density (PMID 34120834). For anxiety outcomes, a systematic review of 20 RCTs (2,256 participants) notes that anxiety data are limited to adjuvant vitamin D therapy and often confounded by co-ingredients (PMID 35156551). A small psychiatric-clinic study in vitamin D-deficient GAD (n = 30; 50,000 IU/week for 3 months plus standard care vs standard care alone) improved GAD-7 scores (PMID 31478182), and a 6-month RCT in low-25(OH)D patients lowered HAMA-14 scores (beta = -2.235; p = 0.006; PMID 32945627).",
  "guidance_fr": "Discussion avec le médecin ou le pharmacien uniquement (aucun conseil de posologie individuelle). Avant toute supplémentation en vitamine D3 pendant un traitement par prégabaline pour un TAG, il convient de vérifier avec le prescripteur s'il existe un déficit documenté en 25(OH)D, la fonction rénale de base (la prégabaline étant éliminée par les reins ; PMID 12638396) et les autres traitements ou compléments associés (ex. calcium, diurétiques thiazidiques ou produits sédatifs). Ne pas modifier ni interrompre la prégabaline sur la base d'une supplémentation. Éviter toute dose excessive non suivie de vitamine D3 afin de prévenir une hypercalcémie susceptible d'affecter le rein. Signaler rapidement vertiges, somnolence, troubles de la marche ou symptômes inhabituels.",
  "guidance_en": "Physician or pharmacist discussion only (no personal dosing advice). Before starting or changing vitamin D3 while taking prescribed pregabalin for GAD, review with your clinician whether a 25(OH)D deficiency is documented, check baseline kidney function (pregabalin is renally cleared; PMID 12638396), and screen all concurrent drugs or supplements (e.g., calcium, thiazide diuretics, or CNS depressants). Never adjust or discontinue pregabalin because of vitamin D supplementation. Avoid unsupervised high-dose vitamin D3 intake to prevent hypercalcemia and secondary renal strain. Report dizziness, sedation, balance changes, or any unexpected symptoms promptly to your healthcare team.",
  "pmids": [
    "28075650",
    "20818832",
    "12638396",
    "34120834",
    "24821596",
    "35156551",
    "31478182",
    "32945627"
  ],
  "refs": [
    {
      "label": "EMA — Lyrica (pregabalin) EPAR & Product Information",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/lyrica"
    },
    {
      "label": "PubMed 28075650 — Buoli M (2017): Pregabalin PK in GAD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28075650/"
    },
    {
      "label": "PubMed 20818832 — Bockbrader HN (2010): Pregabalin vs gabapentin PK/PD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20818832/"
    },
    {
      "label": "PubMed 34120834 — Akin B (2022): Pregabalin & bone/vitamin D status",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34120834/"
    },
    {
      "label": "PubMed 35156551 — Borges-Vieira JG (2023): Vitamin D SR in anxiety/depression",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35156551/"
    },
    {
      "label": "PubMed 31478182 — Eid A (2019): Vitamin D in deficient GAD patients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31478182/"
    }
  ]
}
```