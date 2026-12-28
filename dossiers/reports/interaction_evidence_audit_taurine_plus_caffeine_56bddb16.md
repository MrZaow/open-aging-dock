<!-- task_key=interaction_evidence_audit:taurine_plus_caffeine | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Taurine + Caffeine

### Classification & Rationale
- **Verdict / Type:** `SYNERGY` | **Severity:** `2 / 4` (conditional, dose-dependent monitoring)
- **Bottom Line:** Isolated **taurine + caffeine** shows modest additive ergogenic synergy over either agent alone in Bayesian network meta-analysis data, with no established adverse pharmacokinetic interaction. Cardiovascular safety cautions stem mainly from **caffeine dose, high-volume commercial energy drinks, alcohol co-ingestion, age, and cardiac/Rx comorbidities**, not from taurine amplifying caffeine toxicity.

### 1. Pharmacokinetics (PK)
- Caffeine is cleared predominantly by hepatic **CYP1A2**. Taurine (a sulfur-containing β-amino acid) conjugates bile salts and is excreted largely unchanged in urine. No retrieved human study establishes a CYP1A2, P-gp, UGT, or absorption/clearance interaction between the two.
- **Rx Caveat (Caffeine-driven):** Clinically relevant CYP1A2 inhibition (e.g., fluvoxamine, ciprofloxacin) and cardiovascular drug interactions (e.g., amiodarone, antiarrhythmics, stimulants) are driven by **caffeine**, not taurine, and require **physician or pharmacist discussion**.

### 2. Pharmacodynamics (PD)
- Caffeine antagonizes central adenosine receptors (higher arousal, lower RPE). Taurine modulates intracellular Ca²⁺ homeostasis, neurotransmission, and metabolic buffering (lactate-lowering trend).
- Schaffer et al. (2014, PMID `24615238`, citing EU SCF 2003) conclude taurine's physiological profile would generally buffer rather than amplify excess caffeine toxicity.

### 3. Human Clinical Evidence
- **Bayesian Network Meta-Analysis (Deng et al., 2025, PMID `41032459`, 12 studies):** CAF+TAU surpassed CAF or TAU alone for **anaerobic capacity** (`g = 0.46`, 95% CrI 0.19–0.71) and **reaction time** (`g = 0.75`, 95% CrI 0.29–1.18), with no credible HR difference. Caffeine drove RPE reduction (`g = -0.64`) with a slight lactate trend (`g = 0.24`), whereas taurine trended toward lower lactate (`g = -0.30`).
- **Meta-Analysis vs. Placebo (He et al., 2026, PMID `42943005`, 11 RCTs, n = 234):** CAF+TAU improved **time to exhaustion** (`SMD = 0.54`, 95% CI 0.03–1.05), **peak anaerobic power** (`SMD = 0.55`, 95% CI 0.21–0.89), and **RPE** (`SMD = -0.44`, 95% CI -0.83 to -0.04); HR was neutral (`WMD = -0.11`). Reaction time (`SMD = -1.49`) showed high heterogeneity (prediction interval crossing null), and small trials prevented isolating individual vs. combined effects against placebo.
- **Factorial RCT (Warnock et al., 2017, PMID `28338362`, n = 7):** CAF (5 mg/kg) + TAU (50 mg/kg) raised baseline HR/MAP/RPP like caffeine alone; taurine alone improved Wingate metrics with attenuated pressor/chronotropic effects.
- **Cardiovascular Safety — Isolated vs. Energy Drinks:**
  - *Basrai et al. (2019, PMID `30805607`, n = 38, 750/1,000 mL):* Commercial ED raised SBP (`+3.8 mmHg`) and QTc (`+7.5 ms`) at 1 h; isolated **caffeine** raised BP without QTc prolongation, while isolated **taurine** affected neither.
  - *Fletcher et al. (2017, PMID `28446495`, n = 18, 946 mL / 320 mg caffeine):* ED yielded higher 2 h QTc change (`+0.44` vs `-10.4 ms`, `p = 0.02`) and 6 h SBP (`+4.72` vs `+0.83 mmHg`, `p = 0.01`) than caffeine alone; *Shah et al. (2019, PMID `31137991`, n = 34)* reported higher peak QTcB (`+17.9`/`+19.6` vs `+11.9 ms` placebo).
  - *Gualberto et al. (2024, PMID `37695306`, 17 RCTs):* Acute EDs raised SBP (`+4.71 mmHg` at 60–80 min, GRADE: moderate), DBP (`+4.51 mmHg` at 120 min, GRADE: low), and cardiac output (`+0.43 L`, very low), with **non-significant pooled resting HR and QTc**.
  - *Mandilaras et al. (2022, PMID `35159306`, n = 26 minors, mean 14.5 y):* More supraventricular extrasystoles vs placebo at EFSA weight-based caffeine limits, no QTc change.
  - *Andux et al. (2026, PMID `43017307`):* Acute adult trials recorded no clinically significant arrhythmias; AFib case reports frequently involved alcohol co-ingestion.

### 4. EFSA Limits & Clinical Guidance
- **EFSA (2015, Pub 4102):** Healthy adults ≤ **200 mg** caffeine single dose, ≤ **400 mg/day** habitual (≤ **200 mg/day** pregnancy/lactation); typical energy-drink taurine (~4,000 mg/L) does not affect safety of single caffeine doses ≤ 200 mg.
- **EFSA (2009, Pub 935):** Taurine **NOAEL = 1,000 mg/kg bw/day**; cumulative diuretic interaction with caffeine unlikely.
- **Framing:** Limit sugary high-volume energy drinks, avoid alcohol/stimulant mixing, and exercise caution in minors. Any hypertension, arrhythmia, long-QT, anxiety, or prescription drug context requires **physician or pharmacist discussion**.

```json
{
  "id": "taurine_plus_caffeine",
  "pair_a": "Taurine",
  "pair_b": "Caffeine",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Taurine + Caféine",
  "name_en": "Taurine + Caffeine",
  "subtitle_fr": "Synergie ergogénique modérée (puissance anaérobie, réactivité) — prudence sur les boissons énergisantes à fort volume",
  "subtitle_en": "Moderate ergogenic synergy (anaerobic power, reaction time) — caution with high-volume energy drinks",
  "verdict_fr": "SYNERGIE conditionnelle (sévérité 2/4) : en supplémentation isolée et aux doses encadrées par l'EFSA, l'association taurine + caféine améliore davantage la capacité anaérobie et le temps de réaction que chaque composé seul, sans preuve d'interaction pharmacocinétique délétère. Toutefois, les effets cardiovasculaires aigus des boissons énergisantes à fort volume (pression artérielle, QTc ponctuel) et le contexte clinique ou médicamenteux imposent de plafonner la caféine et de rester prudent chez les publics vulnérables.",
  "verdict_en": "Conditional SYNERGY (severity 2/4): as isolated supplements within EFSA limits, taurine plus caffeine improves anaerobic capacity and reaction time more than either compound alone, with no established adverse pharmacokinetic interaction. However, acute cardiovascular effects reported with high-volume energy drinks (blood pressure increases, sporadic QTc differences) and underlying cardiac or medication contexts warrant capping caffeine intake and exercising caution in vulnerable populations.",
  "mechanism_fr": "Aucune interaction pharmacocinétique humaine (CYP1A2, P-gp, UGT ou absorption) n'est démontrée : la caféine est métabolisée par le CYP1A2 hépatique, tandis que la taurine (β-acide aminé soufré) intervient dans la conjugaison biliaire et est éliminée majoritairement inchangée dans les urines. Sur le plan pharmacodynamique, leurs actions sont complémentaires : la caféine antagonise les récepteurs à l'adénosine (éveil central, baisse de la perception d'effort), alors que la taurine module l'homéostasie calcique, la neurotransmission et le métabolisme (tendance à réduire la lactatémie). Selon l'EFSA (2009, 2015) et Schaffer et al. (2014), la taurine tendrait à atténuer plutôt qu'à amplifier les effets cardiovasculaires excessifs de la caféine.",
  "mechanism_en": "No clinically established human pharmacokinetic interaction (CYP1A2, P-gp, UGT, or oral absorption) is documented: caffeine is primarily cleared via hepatic CYP1A2, whereas taurine (a sulfur-containing β-amino acid) undergoes bile-salt conjugation and largely unchanged renal excretion. Pharmacodynamically, their actions are complementary: caffeine antagonizes adenosine receptors (central alertness, lower perceived exertion), while taurine modulates intracellular calcium homeostasis, neurotransmission, and metabolic handling (modest lactate-lowering trend). Both EFSA (2009, 2015) and Schaffer et al. (2014) indicate taurine is more likely to buffer than amplify excess caffeine's adverse cardiovascular effects.",
  "clinical_evidence_fr": "Une méta-analyse en réseau bayésienne (Deng 2025, 12 études, PMID 41032459) montre que CAF+TAU surpasse CAF ou TAU seuls sur la capacité anaérobie (g = 0,46 ; CrI 95 % 0,19–0,71) et le temps de réaction (g = 0,75 ; CrI 0,29–1,18), sans différence crédible de fréquence cardiaque. Une méta-analyse vs placebo (He 2026, 11 ECR, n = 234, PMID 42943005) retrouve un gain de puissance maximale (SMD = 0,55) et d'endurance (SMD = 0,54), malgré des effectifs limités et un temps de réaction hétérogène. Côté sécurité, la taurine seule n'élève ni la PA ni le QTc (Basrai 2019, n = 38), tandis que les boissons énergisantes élèvent la PAS (+4,71 mmHg, Gualberto 2024, 17 ECR ; QTc global NS), avec des signaux QTc à fort volume (Fletcher 2017) et plus d'extrasystoles supraventriculaires chez les mineurs (Mandilaras 2022).",
  "clinical_evidence_en": "A Bayesian network meta-analysis (Deng 2025, 12 studies, PMID 41032459) found CAF+TAU outperformed CAF or TAU alone for anaerobic capacity (g = 0.46; 95% CrI 0.19–0.71) and reaction time (g = 0.75; 95% CrI 0.29–1.18), with no credible heart-rate difference. A placebo-controlled meta-analysis (He 2026, 11 RCTs, n = 234, PMID 42943005) reported higher peak power (SMD = 0.55) and time to exhaustion (SMD = 0.54), noting small samples and heterogeneous reaction times. For safety, isolated taurine did not raise BP or QTc (Basrai 2019, n = 38), whereas energy drinks raised SBP (+4.71 mmHg, Gualberto 2024, 17 RCTs; pooled QTc NS), with transient QTc differences at 946 mL (Fletcher 2017) and increased supraventricular extrasystoles in minors (Mandilaras 2022).",
  "guidance_fr": "Pour un adulte en bonne santé, rester sous les repères EFSA (2015) pour la caféine toutes sources confondues : ≤ 200 mg par prise et ≤ 400 mg/jour (≤ 200 mg/jour pendant la grossesse et l'allaitement). La taurine aux teneurs usuelles des boissons (≈ 4 000 mg/L) n'altère pas la sécurité d'une dose unique ≤ 200 mg de caféine (NOAEL taurine : 1 000 mg/kg/j, EFSA 2009). Limiter les boissons énergisantes riches en sucre ou à fort volume, éviter le mélange avec l'alcool ou d'autres stimulants, et rester prudent chez les mineurs (risque d'extrasystoles). En cas d'hypertension, d'arythmie, de syndrome du QT long, d'anxiété ou de traitement prescrit (ex. inhibiteurs puissants du CYP1A2, amiodarone, antiarythmiques, anticoagulants ou stimulants), demander systématiquement l'avis d'un médecin ou d'un pharmacien.",
  "guidance_en": "For healthy adults, stay within EFSA (2015) caffeine thresholds from all dietary sources: ≤ 200 mg per single dose and ≤ 400 mg/day habitually (≤ 200 mg/day during pregnancy and lactation). Taurine at typical energy-drink levels (~4,000 mg/L) does not alter the safety of single caffeine doses ≤ 200 mg (taurine NOAEL: 1,000 mg/kg/day, EFSA 2009). Avoid high-volume sugary energy drinks, do not mix with alcohol or other stimulants, and exercise caution in minors (supraventricular extrasystoles signal). If you have hypertension, arrhythmias, long-QT syndrome, anxiety, or take prescription medications (e.g., potent CYP1A2 inhibitors, amiodarone, antiarrhythmics, anticoagulants, or stimulants), discuss use strictly with a physician or pharmacist before combining.",
  "pmids": [
    "41032459",
    "42943005",
    "28338362",
    "30805607",
    "28446495",
    "37695306",
    "24615238",
    "35159306"
  ],
  "refs": [
    {
      "label": "Deng et al. (2025) - CAF+TAU Bayesian network meta-analysis, J Int Soc Sports Nutr",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41032459/"
    },
    {
      "label": "He et al. (2026) - Caffeine-taurine exercise meta-analysis, Nutrients",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42943005/"
    },
    {
      "label": "Basrai et al. (2019) - Energy drink vs caffeine/taurine crossover RCT, J Nutr",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30805607/"
    },
    {
      "label": "Gualberto et al. (2024) - Energy drinks cardiovascular meta-analysis, Nutr Rev",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37695306/"
    },
    {
      "label": "EFSA (2015) - Scientific Opinion on the safety of caffeine",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/4102"
    },
    {
      "label": "EFSA (2009) - Taurine and D-glucurono-gamma-lactone in energy drinks",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/935"
    }
  ]
}
```