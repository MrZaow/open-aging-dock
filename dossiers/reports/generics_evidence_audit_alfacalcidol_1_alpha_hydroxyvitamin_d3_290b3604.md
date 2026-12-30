<!-- task_key=generics_evidence_audit:alfacalcidol_1_alpha_hydroxyvitamin_d3 | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Alfacalcidol (1-Alpha-Hydroxyvitamin D3) — Translational Clinical Evidence Audit

**Verdict: TIER_3** (Targeted geriatric/renal niche; unsupported for general healthy longevity) · **Rx-only (`rx: true`) · Doctor-discussion summary ONLY — no personal dosing or self-medication advice.**

## 1. Regulatory & Off-Label Status
Alfacalcidol is a synthetic, off-patent 1-alpha-hydroxylated vitamin D3 analog (calcitriol prodrug). It is **not FDA-approved** or marketed as a prescription drug in the United States, but is approved in Europe (e.g., *Un-Alfa* in France, ANSM) and Japan for conditions with impaired vitamin D activation or calcium-phosphate imbalance (renal osteodystrophy, hypoparathyroidism, vitamin D-dependent rickets, and osteoporosis in selected countries). Use for general longevity, healthspan extension, or primary sarcopenia prevention in healthy normocalcemic adults is **off-label**.

## 2. Mechanism & Hepatic Bioactivation
Already hydroxylated at the 1-alpha carbon, alfacalcidol **bypasses renal CYP27B1 (1-alpha-hydroxylase)**, which declines with aging and CKD. After oral absorption, hepatic **25-hydroxylation** (mitochondrial CYP27A and microsomal P450 25-hydroxylases) converts it to active calcitriol (1,25-dihydroxyvitamin D3), acting on intestinal, bone, parathyroid, and skeletal muscle vitamin D receptors (PMID 11172626). Severe liver dysfunction may impair bioactivation.

## 3. Landmark Human Clinical Evidence
- **CV Events & Mortality (Null Landmark RCT — J-DAVID, PMID 30535217):** Open-label, blinded-endpoint multicenter trial in 976 hemodialysis patients without secondary hyperparathyroidism (964 ITT, median age 65, iPTH ≤180 pg/mL; median follow-up 4.0 years). Oral alfacalcidol 0.5 mcg/day did **not** reduce composite CV events vs usual care (21.1% vs 17.9%; HR 1.25, 95% CI 0.94–1.67, p=0.13) or all-cause mortality (18.2% vs 16.8%; HR 1.12, 95% CI 0.83–1.52, p=0.46). Serious adverse events were comparable between arms.
- **Falls & Neuromuscular Function:**
  - *Dukas 2004 (PMID 14728632):* Double-blind RCT in 378 community-dwelling older adults (1 mcg/day vs placebo, 36 weeks). Overall ITT reduction in fallers was **not significant** (OR 0.69, 95% CI 0.41–1.16), despite iPTH falling 37.9% (p<0.0001). Benefit appeared only in a post hoc subgroup with calcium intake >512 mg/day (OR 0.45, 95% CI 0.21–0.97, p=0.042).
  - *Dukas 2005 (PMID 15221207):* Post hoc reanalysis showed fewer fallers (14/72 vs 25/70; OR 0.26, 95% CI 0.08–0.80, p=0.019) and falls (OR 0.29, p=0.028) only with **CrCl <65 mL/min**, with **no benefit** at CrCl ≥65 mL/min (OR 0.92, p=0.875).
  - *Setiati 2018 (PMID 29143428):* 90-day RCT in 95 older Indonesian women (handgrip ≤22 kg; 0.5 mcg/day + 500 mg Ca vs placebo + Ca). Per-protocol gains occurred in handgrip (15.50 vs 13.75, p=0.003) and Timed-Up and Go (9.01 vs 10.07, p=0.028).
- **Osteoporosis vs Standard of Care (NEJM, PMID 16914703):** 18-month double-blind RCT (n=201 starting ≥7.5 mg/day prednisone equivalents). Alendronate 10 mg/day beat alfacalcidol 1 mcg/day on lumbar BMD (+2.1% vs −1.9%; diff 4.0%, 95% CI 2.4–5.5%).
- **Meta-Analyses:** O'Donnell 2008 (23 RCTs, n=2,139; PMID 18979152) reported lower nonvertebral fractures (OR 0.51, 95% CI 0.30–0.88), falls (OR 0.66, 95% CI 0.44–0.98), and alfacalcidol-subgroup vertebral fractures (OR 0.50, 95% CI 0.25–0.98), offset by **hypercalcemia (OR 3.63, 95% CI 1.51–8.73)**. Avenell 2014 (Cochrane, 53 trials incl. 22 active-analog trials; PMID 24729336) noted higher hypercalcemia with vitamin D/analogues (RR 2.28, 95% CI 1.57–3.31; calcitriol RR 4.41) and renal disease with vitamin D plus calcium (RR 1.16, 95% CI 1.02–1.33).

## 4. Observed Trial Regimens (Informational Only)
Published trials tested 0.5–1 mcg/day orally (sometimes paired with 500 mg/day calcium). These describe study designs only — **never** personal dosing advice.

## 5. Safety, Contraindications & Lab Monitoring
- **Contraindications:** Hypercalcemia, uncontrolled hyperphosphatemia, hypervitaminosis D, hypersensitivity. Caution with supplemental calcium or thiazide diuretics.
- **Labs:** Albumin-corrected calcium, phosphate, Ca×P (<55 mg²/dL² or 4.4 mmol²/L²), eGFR/creatinine, iPTH, alkaline phosphatase, and periodic 24-hour urinary calcium. Lipids, HbA1c, and K+ are not primary safety targets (monitor K+ within renal panels if CKD or hypercalcemia occurs).
- **Toxicity Handling (Label-Based):** Stop immediately for hypercalcemia; serum calcium usually normalizes within ~1 week before clinician reassessment.

## 6. Clinical Bottom Line
In healthy older adults with intact renal function, native vitamin D3 is safer and preferred. **TIER_3** reflects a narrow, physician-supervised niche (impaired renal 1-alpha-hydroxylation, specialist-managed fall/bone risk), not general longevity extension.

```json
{
  "id": "alfacalcidol_1_alpha_hydroxyvitamin_d3",
  "tier": 3,
  "category": "muscle",
  "rx": true,
  "name_fr": "Alfacalcidol (1-alpha-hydroxyvitamine D3)",
  "name_en": "Alfacalcidol (1-Alpha-Hydroxyvitamin D3)",
  "subtitle_fr": "Analogue actif Rx de la vitamine D (prodrogue du calcitriol) · Hors AMM longévité · Synthèse pour discussion médicale",
  "subtitle_en": "Rx active vitamin D analog (calcitriol prodrug) · Off-label for longevity · Doctor-discussion summary only",
  "verdict_fr": "Preuves ciblées (chutes/force chez le sujet âgé ou insuffisant rénal léger), mais aucun bénéfice cardiovasculaire ni de mortalité (J-DAVID) et risque d’hypercalcémie significatif. Sans intérêt démontré pour la longévité générale.",
  "verdict_en": "Targeted signals for falls and strength in older or low-CrCl adults, but null CV/mortality outcomes (J-DAVID) and meaningful hypercalcemia risk. Unsupported for general healthy longevity.",
  "profile_fr": "L'alfacalcidol (1-alpha-hydroxyvitamine D3) est un analogue synthétique sur ordonnance (ex. Un-Alfa en France ; non approuvé par la FDA aux États-Unis). Déjà hydroxylé en position 1-alpha, il court-circuite l'enzyme rénale CYP27B1 et est activé dans le foie en calcitriol (hormone D active). Son intérêt gérontologique repose sur les récepteurs musculaires et osseux de la vitamine D (prévention des chutes, ostéosarcopénie) lorsque l'activation rénale décline. Chez l'adulte sain, la vitamine D3 native suffit habituellement et évite une exposition hormonale directe à marge thérapeutique étroite. Ce résumé est informatif uniquement et ne constitue pas une prescription.",
  "profile_en": "Alfacalcidol (1-alpha-hydroxyvitamin D3) is a prescription synthetic vitamin D analog (e.g., Un-Alfa in France; not FDA-approved in the United States). Already 1-alpha-hydroxylated, it bypasses renal CYP27B1 and is converted in the liver to active calcitriol. Its aging interest centers on skeletal muscle and bone vitamin D receptors—addressing falls and osteosarcopenia when renal activation declines. In healthy normocalcemic adults with intact kidney function, native cholecalciferol is standard and avoids direct active-hormone exposure with a narrow therapeutic window. This summary is strictly for physician discussion, not personal medical advice.",
  "dose_form_fr": "Formulations Rx orales (capsules/gouttes) en Europe/Japon ; non commercialisé aux États-Unis. Aucune posologie personnelle n'est recommandée ici. Schémas observés dans les essais cliniques publiés uniquement : 1 µg/jour chez des sujets âgés autonomes (Dukas 2004/2005, 36 semaines) ou dans l'ostéoporose cortico-induite (de Nijs 2006, 18 mois) ; 0,5 µg/jour en hémodialyse sans hyperparathyroïdie secondaire (J-DAVID 2018, médiane 4,0 ans) ou avec 500 mg/j de calcium pendant 90 jours pour la force de préhension (Setiati 2018). Tout usage hors AMM longévité relève exclusivement d'une décision médicale encadrée.",
  "dose_form_en": "Available as Rx oral capsules/drops in Europe and Japan; not marketed in the US. No personal dosing is provided here. Regimens observed strictly in published clinical trials: 1 mcg/day in community-dwelling older adults (Dukas 2004/2005, 36 weeks) and glucocorticoid-induced osteoporosis (de Nijs 2006, 18 months); 0.5 mcg/day in maintenance hemodialysis without secondary hyperparathyroidism (J-DAVID 2018, median 4.0 years) or alongside 500 mg/day calcium for 90 days evaluating handgrip and mobility (Setiati 2018). Off-label longevity use requires individualized physician oversight.",
  "safety_fr": "Marge thérapeutique étroite : hypercalcémie significative dans les méta-analyses (OR 3,63 ; IC95% 1,51–8,73, PMID 18979152 ; RR 2,28 pour vitamine D/analogues, PMID 24729336), hypercalciurie, néphrocalcinose et calcifications vasculaires en cas de surdosage. Contre-indications : hypercalcémie, hyperphosphatémie non contrôlée, hypervitaminose D, hypersensibilité. Prudence avec thiazidiques ou calcium. Surveillance biologique indispensable : calcémie corrigée, phosphorémie, produit Ca×P (<4,4 mmol²/L²), créatinine/DFGe, PTH intacte, phosphatases alcalines et calciurie ; les lipides, l'HbA1c et le K+ ne sont pas les cibles primaires (suivre K+/ionogramme si insuffisance rénale).",
  "safety_en": "Narrow therapeutic index: significant hypercalcemia risk in meta-analyses (OR 3.63, 95% CI 1.51–8.73, PMID 18979152; RR 2.28 across vitamin D/analogues, PMID 24729336), plus hypercalciuria, nephrocalcinosis, and soft-tissue/vascular calcification if overtreated. Contraindications: hypercalcemia, uncontrolled hyperphosphatemia, vitamin D toxicity, hypersensitivity. Caution with calcium supplements or thiazides. Mandatory labs: albumin-corrected calcium, phosphate, Ca×P product (<55 mg²/dL² or 4.4 mmol²/L²), eGFR/creatinine, intact PTH, alkaline phosphatase, and urinary calcium. Lipids, HbA1c, and K+ are not primary drug targets (monitor K+ alongside renal panel if CKD or hypercalcemia occurs).",
  "human_evidence_fr": "Mortalité/CV : dans J-DAVID (n=964 hémodialysés sans hyperparathyroïdie secondaire, PMID 30535217), l'alfacalcidol n'a réduit ni les événements CV (HR 1,25 ; IC95% 0,94–1,67 ; p=0,13) ni la mortalité totale (HR 1,12 ; p=0,46). Chutes/muscle : Dukas 2004 (n=378, PMID 14728632) est globalement neutre (OR 0,69 ; IC95% 0,41–1,16), positif seulement en sous-groupe post-hoc si calcium >512 mg/j (OR 0,45) ou clairance créatinine <65 mL/min (OR 0,26 ; PMID 15221207). Force : gain modeste de poigne et TUG à 90 j (n=95, PMID 29143428). Os : inférieur à l'alendronate sous corticoïdes (DMO −1,9% vs +2,1%, PMID 16914703). Méta-analyse : baisse des fractures non vertébrales (OR 0,51) et chutes (OR 0,66), mais hypercalcémie accrue (PMID 18979152 ; Cochrane PMID 24729336).",
  "human_evidence_en": "Mortality/CV: J-DAVID (n=964 hemodialysis patients without SHPT, PMID 30535217) showed no reduction in CV events (HR 1.25, 95% CI 0.94–1.67, p=0.13) or all-cause death (HR 1.12, p=0.46). Falls/muscle: Dukas 2004 (n=378, PMID 14728632) was overall neutral (OR 0.69, 95% CI 0.41–1.16), reaching significance only in post hoc subgroups with calcium >512 mg/d (OR 0.45) or CrCl <65 mL/min (OR 0.26, PMID 15221207). Strength: 90-day handgrip and TUG improved in older women (n=95, PMID 29143428). Bone: inferior to alendronate in GIOP (spine BMD −1.9% vs +2.1%, PMID 16914703). Pooled meta-analysis noted fewer nonvertebral fractures (OR 0.51) and falls (OR 0.66) alongside higher hypercalcemia (PMID 18979152; Cochrane PMID 24729336).",
  "pk_liver_fr": "Prodrogue liposoluble déjà hydroxylée en 1-alpha : elle évite l'étape limitante rénale médiée par la 1-alpha-hydroxylase CYP27B1. Après absorption orale, la bioactivation dépend exclusivement d'une 25-hydroxylation hépatique (notamment par l'enzyme mitochondriale CYP27A et des enzymes microsomales) générant le calcitriol actif (1,25-dihydroxyvitamine D3), qui se lie aux récepteurs VDR intestinaux, osseux, parathyroïdiens et musculaires (PMID 11172626). Cette conversion expose à une variabilité en cas d'insuffisance hépatique sévère ou d'interactions enzymatiques. En cas d'hypercalcémie, l'arrêt entraîne habituellement une normalisation en environ 1 semaine.",
  "pk_liver_en": "Lipophilic prodrug pre-hydroxylated at the 1-alpha carbon, bypassing renal CYP27B1 (1-alpha-hydroxylase), which frequently declines with aging and CKD. Following oral absorption, activation relies on hepatic 25-hydroxylation (mitochondrial CYP27A and microsomal hepatic P450 enzymes) to yield active calcitriol (1,25-dihydroxyvitamin D3), which acts on intestinal, bone, parathyroid, and muscle VDRs (PMID 11172626). Conversion can be blunted in severe liver dysfunction, and drug-induced hepatic P450 changes may alter activation. Upon discontinuation for hypercalcemia, serum calcium typically normalizes within roughly one week.",
  "pmids": [
    "30535217",
    "14728632",
    "15221207",
    "16914703",
    "18979152",
    "24729336",
    "29143428",
    "11172626"
  ],
  "refs": [
    {
      "label": "J-DAVID Trial (JAMA, 2018) — CV & mortality RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30535217/"
    },
    {
      "label": "Dukas et al. (J Am Geriatr Soc, 2004) — Falls RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14728632/"
    },
    {
      "label": "Dukas et al. (Osteoporos Int, 2005) — CrCl <65 post hoc",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15221207/"
    },
    {
      "label": "de Nijs et al. (N Engl J Med, 2006) — GIOP vs alendronate",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16914703/"
    },
    {
      "label": "O'Donnell et al. (J Bone Miner Metab, 2008) — Meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18979152/"
    },
    {
      "label": "Avenell et al. (Cochrane Rev, 2014) — Fractures & safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24729336/"
    }
  ]
}
```