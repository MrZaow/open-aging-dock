<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tacrolimus | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Tacrolimus (OTC × Rx)

**Classification:** `CAUTION` · **Severity:** `2 / 4` (mild-to-moderate clinical oversight warranted; not a contraindication)

### 1. Direct Human Pharmacokinetic Evidence
- **Acute co-administration / oral absorption (PMID 42963953, *Br J Clin Pharmacol*, 2026):** In a two-period pharmacokinetic study of **25 stable kidney transplant recipients** maintained on oral tacrolimus, mycophenolate mofetil (MMF), and prednisolone, two 12-hour PK profiles (with vs. without concomitant calcium/vitamin D supplementation, sampled via VAMS capillary blood) showed **no clinically relevant acute PK drug-drug interaction** for tacrolimus. Ratios met EMA bioequivalence guidelines: **AUC₀₋₁₂ = 1.00** (90% CI 0.92–1.09) and **Cmax = 0.96** (90% CI 0.87–1.07). Routine 2–3 hour time-spacing of calcium/vitamin D from tacrolimus therefore appears unnecessary based on this study.
- **Seasonal / chronic exposure variability (PMID 21349923, *Drug Metab Dispos*, 2011):** Analysis of the Karolinska therapeutic drug monitoring (TDM) database identified cyclical seasonal variability in dose-adjusted **tacrolimus** (and sirolimus) concentrations—significantly lower in July–September than in January–March—inversely mirroring UV-driven vitamin D fluctuations, while non-CYP3A4 control mycophenolic acid showed no seasonal shift. The authors explicitly caution that **a causal relationship remains to be established**.

### 2. Shared CYP3A4 / VDR & Mineral Mechanisms
- **VDR-mediated CYP3A4 transcription (PMID 11991950, *J Biol Chem*, 2002; reviews PMID 28418012, *Pharmacogenomics J*, 2017; PMID 30058048, *Pediatr Nephrol*, 2019):** Active **1,25(OH)₂D₃** (calcitriol) binds the vitamin D receptor (VDR) and transactivates ER6, DR3, and DR4 xenobiotic-responsive elements in primary human hepatocytes, upregulating **CYP3A4** (and to a lesser extent CYP2B6 and CYP2C9) in competition with PXR and CAR. Because CYP3A4/CYP3A5 metabolizes both tacrolimus and vitamin D metabolites, these pathways interact bidirectionally in mechanistic and pharmacogenomic reviews.
- **Reverse direction in transplant recipients (PMID 26433738, *Endocrine*, 2016):** In a prospective longitudinal study of **41 liver transplant recipients** evaluated pre-transplant, at 2 weeks, and at 3 months, tacrolimus did **not** raise serum 1,25(OH)₂D₃ clinically (median 55 vs. 46 pg/mL, P = 0.36; 19% remained <25 pg/mL at 3 months). Instead, lower eGFR and **lower dose-adjusted tacrolimus concentration** (suggesting higher CYP3A4 activity) independently predicted lower 1,25(OH)₂D₃ levels.
- **Renal calcium/VDR homeostasis (PMID 21691056, *Am J Nephrol*, 2011 — preclinical):** In animal experiments, tacrolimus induced a **2- to 3-fold increase in urinary calcium** and a **1.6- to 1.8-fold increase in urinary magnesium** excretion while elevating serum 1,25(OH)₂D without changing PTH, and reduced renal mRNA abundance of TRPV5 (50% ± 3% of control), calbindin-D28k (43% ± 3%), and VDR (58% ± 2%, all P < 0.05), consistent with localized tubular vitamin D resistance contributing to calcium wasting.

### 3. Clinical Context: OTC Cholecalciferol vs. Rx Active Analogs
- **Bone protection RCT (PMID 11889427, *Transplantation*, 2002):** In a prospective double-blind RCT of **53 cardiac transplant recipients** on tacrolimus-based immunosuppression, prescription **calcitriol (0.25 µg)** alongside calcium and hormone replacement increased lumbar-spine BMD (+7.1% ± 8.1% at 12 mo; +14.0% ± 10.1% at 24 mo, P < 0.01) and preserved femoral-neck BMD (-2.1% / -0.9%, NS) vs. significant femoral-neck loss with placebo (-7.3% / -8.0%, P < 0.05). However, calcitriol is a potent Rx active hormone—not interchangeable with OTC cholecalciferol—and requires careful calcemia monitoring.
- **Topical dermatology:** In dermatology, topical tacrolimus and vitamin D analogs are used in overlapping indications; systemic exposure from intact skin is typically low, yet prescriber oversight remains appropriate.

### 4. Medical Safety & Discussion Framing
- Tacrolimus is a **narrow-therapeutic-index immunosuppressant**; sub-therapeutic troughs risk graft rejection or disease flare, whereas excessive exposure increases nephrotoxicity, neurotoxicity, and electrolyte/metabolic adverse effects.
- **No self-adjustment:** Initiating, stopping, or substantially changing OTC vitamin D3 (especially with calcium) while taking tacrolimus requires discussion with the **prescribing physician, transplant team, or clinical pharmacist**.
- **Monitoring topics for the clinician:** Whether tacrolimus whole-blood trough (C₀) checks are indicated after major supplementation shifts, plus periodic serum calcium, phosphate, eGFR/creatinine, and bone-mineral parameters to prevent excess-intake hypercalcemia.

```json
{
  "id": "vitamin_d3_plus_tacrolimus",
  "pair_a": "Vitamin D3",
  "pair_b": "Tacrolimus",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Tacrolimus",
  "name_en": "Vitamin D3 + Tacrolimus",
  "subtitle_fr": "Aucune interaction aiguë d’absorption démontrée, mais axe CYP3A4/VDR partagé et vigilance calcémique-rénale à discuter avec l’équipe médicale.",
  "subtitle_en": "No acute absorption interaction shown, but shared CYP3A4/VDR pathways and renal-calcium balance warrant clinician oversight.",
  "verdict_fr": "Prudence modérée (niveau 2/4). Aucune interaction pharmacocinétique aiguë cliniquement significative n’a été observée lors de la prise simultanée d’un supplément calcium/vitamine D avec le tacrolimus chez des greffés rénaux (ratio ASC0-12 de 1,00). Toutefois, le tacrolimus est un immunosuppresseur à marge thérapeutique étroite métabolisé par CYP3A4/CYP3A5. Comme le métabolite actif 1,25(OH)2D3 active le récepteur VDR qui régule CYP3A4 et que des variations saisonnières inverses des taux de tacrolimus ont été décrites, tout changement de statut vitaminique D ou toute prise de dérivés actifs doit être encadré par le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4). No clinically relevant acute pharmacokinetic drug-drug interaction was observed when a calcium/vitamin D supplement was co-administered with oral tacrolimus in kidney transplant recipients (AUC0-12 ratio 1.00). However, tacrolimus is a narrow-therapeutic-index immunosuppressant cleared mainly by CYP3A4/CYP3A5. Because active 1,25(OH)2D3 regulates CYP3A4 transcription via the vitamin D receptor (VDR) and seasonal inverse shifts in tacrolimus levels have been reported, unsupervised supplementation changes or active vitamin D analogs warrant physician or pharmacist oversight.",
  "mechanism_fr": "Trois axes relient vitamine D3 (cholécalciférol) et tacrolimus : (1) Axe CYP3A4/VDR : le tacrolimus est un substrat majeur de CYP3A4/CYP3A5 et de la P-gp. Dans des hépatocytes humains primaires, le 1,25(OH)2D3 active VDR et transactive les éléments ER6/DR3/DR4 du promoteur CYP3A4 (ainsi que CYP2B6/CYP2C9), en compétition avec PXR/CAR (PMID 11991950). CYP3A4 catabolise aussi la vitamine D. (2) Absorption : la prise simultanée avec calcium/vitamine D ne compromet pas la biodisponibilité du tacrolimus (PMID 42963953). (3) Homéostasie rénale : chez l’animal, le tacrolimus multiplie la calciurie par 2–3 et la magnésurie par 1,6–1,8 et réduit l’ARNm rénal de TRPV5, calbindine-D28k et VDR (PMID 21691056), suggérant une résistance tubulaire locale.",
  "mechanism_en": "Three pathways link vitamin D3 (cholecalciferol) and tacrolimus: (1) CYP3A4/VDR crosslink: tacrolimus is a major CYP3A4/CYP3A5 and P-gp substrate. In primary human hepatocytes, active 1,25(OH)2D3 binds VDR and transactivates ER6/DR3/DR4 elements on the CYP3A4 promoter (and CYP2B6/CYP2C9), competing with PXR/CAR (PMID 11991950). CYP3A4 also catabolizes vitamin D. (2) Oral absorption: acute co-administration with calcium/vitamin D does not impair tacrolimus bioavailability (PMID 42963953). (3) Renal mineral handling: in animals, tacrolimus increases urinary calcium 2- to 3-fold and magnesium 1.6- to 1.8-fold while lowering renal TRPV5, calbindin-D28k, and VDR mRNA (PMID 21691056), suggesting localized tubular vitamin D resistance.",
  "clinical_evidence_fr": "Dans une étude PK en deux périodes chez 25 greffés rénaux stables sous tacrolimus, mycophénolate et prednisolone, la prise simultanée d’un supplément calcium/vitamine D n’a pas modifié l’exposition au tacrolimus : ASC0-12 ratio 1,00 (IC90 % : 0,92–1,09) et Cmax 0,96 (0,87–1,07), conformes aux bornes de bioéquivalence EMA (PMID 42963953). Une analyse TDM rétrospective (Karolinska) a noté des taux de tacrolimus plus bas en juillet–septembre qu’en janvier–mars, corrélés aux pics saisonniers de vitamine D, sans causalité prouvée (PMID 21349923). Chez 41 greffés hépatiques suivis 3 mois, le tacrolimus n’a pas élevé le 1,25(OH)2D3 ; un faible DFGe et une faible concentration ajustée à la dose prédisaient un taux bas (PMID 26433738). Un ECR en double aveugle (n=53, greffe cardiaque sous tacrolimus) a montré une protection osseuse avec le calcitriol (0,25 µg) vs placebo (PMID 11889427).",
  "clinical_evidence_en": "In a two-period PK study of 25 stable kidney transplant recipients on tacrolimus, mycophenolate, and prednisolone, concomitant calcium/vitamin D supplementation did not alter tacrolimus exposure: AUC0-12 ratio 1.00 (90% CI 0.92–1.09) and Cmax ratio 0.96 (0.87–1.07), meeting EMA bioequivalence criteria (PMID 42963953). A retrospective Karolinska TDM analysis found lower tacrolimus levels in July–September than January–March correlating with UV-driven vitamin D peaks, without proven causality (PMID 21349923). In 41 liver transplant recipients followed 3 months, tacrolimus did not raise 1,25(OH)2D3; lower eGFR and lower dose-adjusted tacrolimus concentrations predicted lower 1,25(OH)2D3 (PMID 26433738). In a double-blind RCT (n=53 cardiac transplants on tacrolimus), prescription calcitriol (0.25 µg) preserved bone mineral density vs. placebo (PMID 11889427).",
  "guidance_fr": "Discussion médicale et pharmaceutique indispensable avant d’initier, d’arrêter ou de modifier tout complément de vitamine D3 sous tacrolimus (usage sur ordonnance à marge thérapeutique étroite). Ne jamais ajuster soi-même le tacrolimus ni la vitamine D. Les données actuelles n’imposent pas d’espacement horaire systématique avec un supplément calcium/vitamine D validé par l’équipe de greffe (PMID 42963953). En revanche, distinguer strictement la vitamine D3 en vente libre des dérivés actifs sur ordonnance (calcitriol, alfacalcidol), et demander au médecin ou au néphrologue quel suivi convient : concentrations résiduelles de tacrolimus après modification importante, calcémie, fonction rénale et bilan phosphocalcique/osseux, en particulier pour prévenir toute hypercalcémie associée à des apports excessifs.",
  "guidance_en": "Always discuss starting, stopping, or changing any vitamin D3 supplement with the prescribing physician, transplant team, or pharmacist when taking prescription tacrolimus. Never self-adjust tacrolimus or vitamin D therapy. Current PK data suggest that routine time-spacing from a clinician-approved calcium/vitamin D supplement is unnecessary (PMID 42963953). Distinguish over-the-counter cholecalciferol from prescription active vitamin D analogs (e.g., calcitriol, alfacalcidol). Ask the clinician which monitoring is appropriate—particularly whole-blood tacrolimus trough levels after major regimen shifts, serum calcium, renal function, and bone-mineral markers—to guard against subtle exposure drift or excess-intake hypercalcemia in vulnerable kidneys.",
  "pmids": [
    "42963953",
    "21349923",
    "30058048",
    "28418012",
    "26433738",
    "11991950",
    "11889427",
    "21691056"
  ],
  "refs": [
    {
      "label": "PubMed 42963953 — Br J Clin Pharmacol (2026): Calcium/Vit D + Tacrolimus PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42963953/"
    },
    {
      "label": "PubMed 21349923 — Drug Metab Dispos (2011): Seasonal Tacrolimus & Vit D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21349923/"
    },
    {
      "label": "PubMed 30058048 — Pediatr Nephrol (2019): CYP3A, Tacrolimus & Vitamin D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30058048/"
    },
    {
      "label": "PubMed 28418012 — Pharmacogenomics J (2017): CYP3A4 Crosslink Vit D & CNIs",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28418012/"
    },
    {
      "label": "PubMed 26433738 — Endocrine (2016): 1,25(OH)2D3 in Liver Transplant",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26433738/"
    },
    {
      "label": "PubMed 11889427 — Transplantation (2002): Calcitriol RCT Under Tacrolimus",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11889427/"
    }
  ]
}
```