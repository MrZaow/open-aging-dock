<!-- task_key=supplement_evidence_audit:saw_palmetto | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Verdict: TIER_3 (Preliminary / Null for BPH)

**Saw Palmetto (*Serenoa repens*)** is marketed for prostate aging, urinary flow, and hair density. Human evidence splits sharply: **high-certainty trials show little to no benefit over placebo for BPH/LUTS**, whereas **hair-thinning signals rely on small, mostly industry-linked trials**. Zero human RCT evidence supports systemic longevity, cardiovascular, cognitive, or muscle aging benefits.

### 1. Human Clinical Evidence

- **BPH / LUTS (Flagship Claim — Largely Null)**
  - **Cochrane 2023 (PMID 37345871, Franco et al.)**: 27 RCTs (n = 4,656; 19 monotherapy, 8 combinations vs placebo). Low-risk-of-bias analyses show little to no difference vs placebo:
    - Short-term IPSS (3–6 mo): MD −0.90 (−1.74 to −0.07; 9 RCTs, n = 1,681; I² = 68%; *high certainty*; below ~3-pt clinical threshold).
    - Short-term QoL: MD −0.20 (−0.40 to 0.00; 5 RCTs, n = 1,001; *high certainty*).
    - Long-term IPSS (12–17 mo): MD +0.07 (−0.75 to 0.88; 3 RCTs, n = 898; *high certainty*).
    - Long-term QoL: MD −0.11 (−0.41 to 0.19; 3 RCTs, n = 882; *high certainty*).
    - Combinations incl. *S. repens*: short-term IPSS MD −2.41 (−4.54 to −0.29; 4 RCTs, n = 460; *low certainty*).
  - **STEP (PMID 16467543, Bent et al., *NEJM* 2006)**: 225 men >49 y, 160 mg BID × 1 y. AUASI MD 0.04 (−0.93 to 1.01); Qmax MD 0.43 mL/min (−0.52 to 1.38); null on prostate size, PVR, QoL, PSA.
  - **CAMUS (PMID 21954478, Barry et al., *JAMA* 2011)**: 369 men ≥45 y, 320→640→960 mg/d over 72 wk. AUASI −2.20 vs −2.99 placebo (MD +0.79 favoring placebo; 1-sided P = 0.91).
  - **Drugs Context 2026 SR (PMID 42157952)**: 16 mixed studies (>3,000 participants) note IPSS signals mainly with hexanic lipidosterolic or β-sitosterol-enriched extracts and alpha-blockers, but heterogeneity limits comparability. A 12-wk pilot (PMID 42280395, n = 30) favored *Salvia miltiorrhiza* over 320 mg/d saw palmetto on IPSS (p = 0.031).

- **Androgenetic Alopecia / Thinning Hair (Preliminary)**
  - **Evron 2020 (PMID 33313047)**: SR (5 RCTs, 2 cohorts; 100–320 mg oral/topical) showed hair quality/density signals and good tolerability, but lacked large monotherapy RCTs.
  - **Zhou 2025 (PMID 41561175, *Front Nutr*)**: Network meta-analysis found higher blind-physician regeneration scores vs placebo/comparators; calls for high-quality RCTs.
  - **Ablon 2026 (PMID 41652806, *J Cosmet Dermatol*)**: 180-d RDBPC trial of a proprietary extract (SEREVELLE; n = 40 vs 20). Terminal hairs +18.6 (SD 29.6) vs −10.1 (30.5) (p < 0.001); density +25.1 vs −12.2 (p < 0.001); vellus +6.6 vs −2.1 (p < 0.05); no treatment-related AEs. Needs independent replication.

### 2. Oral Bioavailability, Metabolism & Forms

Standardized extracts (hexane DER 7–11:1 or supercritical CO₂; 70–95% free fatty acids + phytosterols) are lipophilic; uptake relies on bile-salt micelles and dietary fat. Whole-extract absolute bioavailability is unestablished; preclinical fractions distribute to adipose and prostate tissue.
- **CYP450 (PMID 14663456, Markowitz 2003)**: 12 healthy adults (320 mg/d × 14 d) showed no significant effect on CYP2D6 (P = 0.704) or CYP3A4 (alprazolam AUC, P = 0.770).
- **Glucuronidation**: *In vitro* UGT inhibition is weak (IC₅₀ > 100 µg/mL, e.g. UGT1A1/1A6); systemic disruption at 320 mg/d is unlikely.

### 3. Safety, Limits, Hepatotoxicity, Interactions & Adulteration

- **Tolerability & Limits**: Adverse events match placebo (Cochrane 2023: RR 1.01, 0.77–1.31; n = 2,399), mostly mild GI upset. No **EFSA** or **NIH ODS** upper limit (UL); EU Article 13 claims remain "on hold," while EU HMPC recognizes 320 mg/d hexanic extract. CAMUS tested 960 mg/d × 72 wk without clear toxicity.
- **LiverTox**: Score **D** — possible rare idiosyncratic acute liver injury (<3 convincing cases; resolves in 1–3 mo post-withdrawal; no fatal/chronic cases).
- **Interactions**: Rare bleeding reports with **warfarin** / **antiplatelets** (aspirin, clopidogrel) and perioperatively; monitor INR or pause pre-surgery. No PSA suppression in STEP; prostate screening remains essential.
- **Adulteration**: Frequent OTC dilution with palm, canola, or coconut oils and spiked sterols (BAPP/USP/ConsumerLab). Prefer third-party GC-MS sterol/fatty-alcohol profiling, HPTLC, or USP verification.

### 4. Bottom Line

**TIER_3**: well tolerated with low hepatic/CYP risk, unsupported for BPH/LUTS monotherapy or systemic aging, and preliminary for thinning hair pending larger independent RCTs. Category `inflammation` reflects proposed COX/LOX and prostatic/follicular pathways.

```json
{
  "id": "saw_palmetto",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Palmier nain (Saw Palmetto)",
  "name_en": "Saw Palmetto (Serenoa repens)",
  "subtitle_fr": "Nul contre placebo sur l'HBP (Cochrane 2023) ; petits signaux préliminaires sur la chute des cheveux.",
  "subtitle_en": "Null vs placebo for BPH/LUTS (Cochrane 2023); small preliminary trials for thinning hair.",
  "verdict_fr": "Non recommandé comme complément anti-âge général ni en monothérapie de l'hyperplasie bénigne de la prostate (HBP). Les essais de référence (STEP, CAMUS) et la méta-analyse Cochrane 2023 (certitude élevée) montrent peu ou pas de bénéfice clinique face au placebo sur les symptômes urinaires. Le niveau Tier 3 reflète uniquement des signaux préliminaires dans la chute des cheveux (petits essais randomisés) et des pistes hétérogènes avec certains extraits hexaniques, sans preuve sur la longévité.",
  "verdict_en": "Not recommended as a general anti-aging supplement or as monotherapy for benign prostatic hyperplasia (BPH). Landmark RCTs (STEP, CAMUS) and the 2023 Cochrane review (high-certainty evidence) show little to no clinically meaningful benefit over placebo for lower urinary tract symptoms. Tier 3 reflects only preliminary signals from small trials in thinning hair/alopecia and heterogeneous findings with select hexanic extracts, with zero evidence for systemic longevity or healthspan endpoints.",
  "profile_fr": "Extrait lipido-stérolique des baies de Serenoa repens (palmier nain de Floride), riche en acides gras libres (laurique, oléique, myristique, palmitique) et en phytostérols (bêta-sitostérol). Les mécanismes avancés in vitro et chez l'animal incluent une inhibition modeste de la 5-alpha-réductase, des effets anti-androgéniques locaux et une modulation de voies inflammatoires (COX/LOX). Toutefois, aucune preuve clinique humaine ne soutient un effet anti-âge systémique (cardiovasculaire, cognitif ou musculaire).",
  "profile_en": "Lipidosterolic extract of Serenoa repens berries (American dwarf palm), composed mainly of free fatty acids (lauric, oleic, myristic, palmitic) and phytosterols (beta-sitosterol). Proposed preclinical mechanisms include mild 5-alpha-reductase inhibition, local anti-androgenic signaling, and anti-inflammatory modulation (COX/LOX pathways). However, no human clinical evidence supports systemic anti-aging, cardiovascular, cognitive, or musculoskeletal benefits.",
  "dose_form_fr": "La dose clinique de référence est de 320 mg/j (1 × 320 mg ou 2 × 160 mg), de préférence au cours d'un repas lipidique pour optimiser l'absorption micellaire. L'extrait hexanique standardisé (DER 7–11:1, 70–95 % d'acides gras et stérols) dispose de la monographie européenne HMPC (EMA), devant les extraits CO₂ supercritiques. Les poudres de baies brutes sont mal standardisées. Risque élevé d'adultération (huiles de palme, colza ou coco) : exiger un contrôle tiers avancé (GC-MS des stérols/alcools gras, HPTLC, USP).",
  "dose_form_en": "Standard clinical dosing is 320 mg/day (320 mg once daily or 160 mg twice daily), ideally taken with a fat-containing meal to aid micellar uptake. Hexane-extracted lipidosterolic extract (DER 7–11:1, typically 70–95% fatty acids and sterols) is the benchmark preparation in the EU HMPC monograph, alongside supercritical CO₂ extracts. Whole-berry powders are poorly standardized. OTC adulteration with cheap palm, canola, or coconut oils is common; look for USP/third-party GC-MS sterol profiling or HPTLC.",
  "safety_fr": "Tolérance globale comparable au placebo (Cochrane 2023 : RR 1,01 ; IC 95 % 0,77–1,31 ; n = 2 399), dominée par des troubles digestifs bénins. Aucune limite supérieure officielle (UL) fixée par l'EFSA ou le NIH ODS ; les allégations EFSA article 13 restent « en attente ». Des doses allant jusqu'à 960 mg/j sur 72 semaines n'ont pas révélé de toxicité nette (CAMUS). Prudence chez les patients sous anticoagulants/antiagrégants (warfarine, aspirine, clopidogrel) ou avant chirurgie en raison de rares cas de saignements.",
  "safety_en": "Overall adverse-event rate matches placebo (Cochrane 2023: RR 1.01, 95% CI 0.77–1.31; n = 2,399), mostly mild GI upset and fewer sexual side effects than prescription BPH drugs. Neither EFSA nor NIH ODS sets a Tolerable Upper Intake Level; EU Article 13 botanical claims remain on hold. Doses up to 960 mg/day for 72 weeks showed no clearly attributable toxicity (CAMUS). Exercise caution with anticoagulants/antiplatelets (warfarin, aspirin, clopidogrel) and perioperatively due to rare bleeding reports.",
  "human_evidence_fr": "Sur l'HBP/LUTS, la revue Cochrane 2023 (27 ECR, n = 4 656 ; sensibilité faible risque de biais) conclut à peu ou pas de différence vs placebo (IPSS à 3–6 mois : DM −0,90 [−1,74 ; −0,07], n = 1 681, certitude élevée ; à 12–17 mois : DM +0,07 [−0,75 ; 0,88], n = 898). Les essais STEP (2006, n = 225, 320 mg/j) et CAMUS (2011, n = 369, jusqu'à 960 mg/j) sont négatifs. Une revue de 2026 (Drugs Context, 16 études hétérogènes) note des signaux favorables avec des extraits hexaniques ou en association. En alopécie/cheveux clairsemés, de petits essais positifs existent (Evron 2020 ; Ablon 2026, n = 60, +18,6 cheveux terminaux vs −10,1 placebo à J180, p < 0,001 ; NMA 2025), mais restent limités et souvent financés par l'industrie.",
  "human_evidence_en": "For BPH/LUTS, Cochrane 2023 (27 RCTs, n = 4,656; low-RoB sensitivity) found little to no difference vs placebo: short-term IPSS (3–6 mo) MD −0.90 (95% CI −1.74 to −0.07; n = 1,681; high certainty) and long-term (12–17 mo) MD 0.07 (−0.75 to 0.88; n = 898). STEP (2006, n = 225, 320 mg/d) and CAMUS (2011, n = 369, up to 960 mg/d) were null. A 2026 review (Drugs Context, 16 heterogeneous studies) notes signals mainly with hexanic extracts or add-on therapy. In hair thinning/alopecia, small trials show positive changes (Evron 2020; Ablon 2026, n = 60, proprietary extract: +18.6 vs −10.1 terminal hairs at Day 180, p < 0.001; Zhou 2025 NMA), though modest, short, and often industry-linked.",
  "pk_liver_fr": "Absorption orale lipophile dépendante des sels biliaires et des lipides alimentaires ; la biodisponibilité systémique absolue de l'extrait total n'est pas établie, les acides gras marqués se distribuant vers les tissus adipeux et prostatiques (préclinique). Chez 12 volontaires sains (Markowitz 2003, 320 mg/j × 14 j), aucun effet significatif sur CYP2D6 (p = 0,704) ni CYP3A4 (p = 0,770). Inhibition faible des UGT (glucuronidation) in vitro (IC₅₀ > 100 µg/mL), peu probable au niveau systémique à 320 mg/j. LiverTox : score D (cause rare et possible d'atteinte hépatique aiguë idiosyncrasique, résolutive à l'arrêt).",
  "pk_liver_en": "Lipophilic oral uptake depends on bile-salt micelles and dietary fat; absolute systemic bioavailability for the whole extract is unestablished, while radiolabeled fractions distribute toward adipose and prostate tissues preclinically. In 12 healthy adults (Markowitz 2003, 320 mg/d × 14 d), no significant inhibition of CYP2D6 (p = 0.704) or CYP3A4 (p = 0.770) occurred. Weak in vitro UGT inhibition (IC₅₀ > 100 µg/mL) appears unlikely to affect systemic glucuronidation at 320 mg/d. LiverTox score D: possible rare cause of self-limiting idiosyncratic liver injury (resolving after withdrawal).",
  "pmids": [
    "37345871",
    "16467543",
    "21954478",
    "42157952",
    "41652806",
    "41561175",
    "33313047",
    "14663456"
  ],
  "refs": [
    {
      "label": "Cochrane 2023 — Serenoa repens for BPH/LUTS (PMID 37345871)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37345871/"
    },
    {
      "label": "STEP Trial — Bent et al., NEJM 2006 (PMID 16467543)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16467543/"
    },
    {
      "label": "CAMUS Trial — Barry et al., JAMA 2011 (PMID 21954478)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21954478/"
    },
    {
      "label": "NCCIH (NIH) — Saw Palmetto: Usefulness and Safety",
      "url": "https://www.nccih.nih.gov/health/saw-palmetto"
    },
    {
      "label": "Drugs Context 2026 — S. repens systematic review (PMID 42157952)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42157952/"
    },
    {
      "label": "Ablon 2026 — Thinning hair 180-day RCT (PMID 41652806)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41652806/"
    }
  ]
}
```