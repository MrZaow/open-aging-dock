<!-- task_key=interaction_evidence_audit:l_citrulline_plus_beetroot_nitrates | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Evidence Classification: SYNERGY (Severity 1/4 — Mild/Benign)

**Pair:** L-Citrulline + Beetroot Nitrates (OTC x OTC)  
**Overall certainty:** Low-to-moderate for chronic endurance/recovery synergy; low/null for acute single-dose vascular superiority.

### 1. Pharmacokinetic & Pharmacodynamic Mechanisms
- **No documented PK conflict:** L-citrulline is absorbed via intestinal amino-acid transporters and converted renally to L-arginine (bypassing hepatic arginase), while inorganic nitrate (`NO3-`) from beetroot is absorbed in the upper GI tract, concentrated in saliva, and reduced by commensal oral bacteria to nitrite (`NO2-`). No shared CYP450, P-gp, UGT, or chelation liability is documented.
- **Oral microbiome modifier:** Antibacterial mouthwash (especially chlorhexidine) blunts salivary nitrate-to-nitrite conversion and attenuates vascular/exercise blood-pressure responses to beetroot juice (PMID `26332900`).
- **Complementary PD convergence:** L-citrulline supports the oxygen-dependent **L-arginine -> eNOS -> NO** pathway, whereas beetroot nitrate feeds the oxygen-independent **nitrate -> nitrite -> NO** pathway, which remains active under hypoxia and low pH during intense exercise or ischemia. Both converge downstream on sGC/cGMP-mediated vasodilation and perfusion.

### 2. Direct Human Clinical Evidence
| Study / Design | Regimen & Population | Key Findings |
| :--- | :--- | :--- |
| **9-week parallel RCT** (PMID `35010917`, *Nutrients* 2021) | n = 32 trained male triathletes (PLA, CIT, BR, CIT+BR); 3 g/day CIT + 2.1 g/day BR (300 mg/day NO3-) | Group x time interaction favored CIT+BR for Cooper-test estimated VO2max (p = 0.002, eta2p = 0.418) vs single arms and PLA; strength interactions were non-significant (p > 0.05). |
| **9-week RCT recovery/safety** (PMID `35053073`, *Biology* 2022) | Same n = 32 triathletes and doses | Improved Cooper distance (p = 0.002), cortisol (p = 0.044), and T/C ratio (p = 0.005) vs PLA; no changes in EIMD, hepatic (AST, ALT, GGT), or renal (urea, creatinine) markers (p > 0.05). |
| **1-week crossover RCT** (PMID `38340156`, *Eur J Appl Physiol* 2024) | n = 20 elite male rowers; 6 g/day CIT + 3.5 g/day BR (500 mg/day NO3-) vs BR vs PLA | Better post-Wingate lactate clearance (p < 0.05) and performance-test peak power vs PLA (p = 0.036); no gains in Wingate power outputs, CMJ, VO2peak, or HRmax. |
| **Acute crossover RCT** (PMID `37561087`, *Food Funct* 2023) | n = 12 healthy adults; single dose of watermelon rind (WR) +/- beetroot (BR) before 20-min IR occlusion | Both WR and WR+BR restored FMD vs PLA (p < 0.05), but adding beetroot gave no extra macrovascular FMD gain over WR alone (p > 0.05). |
| **1-month double-blind RCT** (PMID `31141497`, *Aging* 2019) | n = 24 healthy older adults (60-70 y); 6 g CIT + 520 mg/day NO3- (*nitrate-rich salad*, not beetroot) | Lowered resting MAP (-3.3 mmHg, p = 0.047), reduced submaximal HR and VO2, and increased maximal cycling power (+5.2%, p < 0.05). |

*Contextual meta-analyses:* Across 118 endurance RCTs (PMID `34965876`, *J Int Soc Sports Nutr* 2021), nitrate-rich foods (beetroot) yielded a small significant effect (SMD = 0.15, p < 0.001), whereas L-citrulline-rich whole foods alone showed no benefit (SMD = -0.03, p = 0.24) — underscoring differences between whole-food averages and standardized chronic co-supplementation. In 15 RCTs (n = 415 middle-aged/older adults; PMID `40789388`, *Clin Nutr ESPEN* 2025), L-citrulline/watermelon lowered SBP (-4.02 mmHg, p = 0.002) and DBP (-2.54 mmHg, p = 0.004).

### 3. Safety, Caveats & Clinical Guidance
- **Tolerance & regulatory context:** Over 9 weeks in healthy athletes, combined CIT+BR caused no adverse shifts in AST, ALT, GGT, CK, LDH, urea, or creatinine (PMID `35053073`). Standardized trial nitrate intakes (300-500 mg/day NO3-) can exceed EFSA's conservative general ADI of 3.7 mg/kg bw/day (~259 mg/day for a 70 kg adult).
- **Vasodilatory Rx drug framing:** Because both agents elevate NO availability, mild additive blood-pressure lowering is plausible (e.g., -3.3 mmHg MAP in older adults; PMID `31141497`). Individuals taking **antihypertensives, organic nitrates, or PDE5 inhibitors**, or with symptomatic hypotension, chronic kidney disease, or pregnancy, should consult a **physician or pharmacist** before combining.
- **Evidence limits:** Small samples (n = 12-32), mostly male athletes, varied nitrate matrices (beetroot extract vs salad vs watermelon rind), and no clinical trial data beyond 9 weeks.

```json
{
  "id": "l_citrulline_plus_beetroot_nitrates",
  "pair_a": "L-Citrulline",
  "pair_b": "Beetroot Nitrates",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "L-Citrulline + Nitrates de betterave",
  "name_en": "L-Citrulline + Beetroot Nitrates",
  "subtitle_fr": "Synergie complémentaire de deux voies du monoxyde d'azote (eNOS et nitrate-nitrite-NO) avec bonne tolérance chez l'adulte sain.",
  "subtitle_en": "Complementary dual-pathway nitric oxide synergy (eNOS and nitrate-nitrite-NO) with a favorable tolerability profile in healthy adults.",
  "verdict_fr": "Synergie modeste et contextuelle (sévérité 1/4, profil bénin chez l'adulte sain). L'association cible deux voies complémentaires de production du monoxyde d'azote (NO) et montre des gains additifs sur la puissance aérobie et la récupération hormonale en prise chronique (9 semaines), mais des effets aigus ou à très court terme limités voire absents.",
  "verdict_en": "Modest, context-dependent synergy (severity 1/4, benign in healthy adults). Combining these precursors targets two complementary nitric oxide (NO) pathways and shows additive gains in aerobic power and hormonal recovery during chronic use (9 weeks), whereas acute or very short-term vascular and performance benefits remain limited or absent.",
  "mechanism_fr": "Aucune interaction pharmacocinétique défavorable (CYP450, P-gp, UGT ou chélation) n'est documentée entre la L-citrulline (acide aminé converti au niveau rénal en L-arginine, échappant à l'arginase hépatique) et le nitrate inorganique alimentaire (NO3-). En pharmacodynamie, ils convergent vers la voie sGC/GMPc via deux routes distinctes : (1) la voie enzymatique oxygéno-dépendante L-citrulline → L-arginine → eNOS → NO ; (2) la voie réductive nitrate → nitrite → NO, dépendante du microbiote buccal commensal (diminuée par les bains de bouche antiseptiques, PMID 26332900) et active en hypoxie/acidose d'effort.",
  "mechanism_en": "No adverse pharmacokinetic interaction (CYP450, P-gp, UGT, or chelation) is documented between L-citrulline (renally converted to L-arginine, bypassing hepatic arginase) and dietary inorganic nitrate (NO3-). Pharmacodynamically, both converge on sGC/cGMP signaling through distinct routes: (1) the oxygen-dependent L-citrulline → L-arginine → eNOS → NO pathway; and (2) the reductive nitrate → nitrite → NO pathway, which requires commensal oral nitrate-reducing bacteria (blunted by antibacterial mouthwash, PMID 26332900) and remains active under exercise-induced hypoxia and low pH.",
  "clinical_evidence_fr": "Chez 32 triathlètes (9 semaines, RCT double aveugle), 3 g/j de citrulline + 2,1 g/j d'extrait de betterave (300 mg/j NO3-) ont amélioré le VO2max estimé au test de Cooper (p=0,002) face aux molécules isolées et au placebo, ainsi que le cortisol (p=0,044) et le ratio testostérone/cortisol (p=0,005), sans altération musculaire, hépatique ni rénale (AST, ALT, GGT, CK, LDH, urée, créatinine ; PMID 35010917, 35053073). Chez 20 rameurs d'élite (1 semaine, 6 g + 500 mg NO3-), la clairance du lactate (p<0,05) et la puissance pic vs placebo (p=0,036) ont progressé sans gain sur le VO2peak (PMID 38340156). En aigu (n=12), ajouter la betterave à l'écorce de pastèque n'a pas amplifié la FMD (PMID 37561087). Une méta-analyse (118 essais) montre un effet modeste du nitrate de betterave (SMD=0,15) contre nul pour les aliments riches en citrulline (PMID 34965876).",
  "clinical_evidence_en": "In 32 trained male triathletes (9-week double-blind RCT), 3 g/d citrulline + 2.1 g/d beetroot extract (300 mg/d NO3-) improved Cooper-test estimated VO2max (p=0.002) over isolated arms and placebo, plus cortisol (p=0.044) and testosterone/cortisol ratio (p=0.005), with no adverse shifts in muscle-damage, liver, or kidney markers (PMID 35010917, 35053073). In 20 elite rowers (1-week crossover, 6 g + 500 mg NO3-), lactate clearance (p<0.05) and peak power vs placebo (p=0.036) improved without VO2peak gains (PMID 38340156). Acutely (n=12), adding beetroot to watermelon rind yielded no extra FMD benefit (PMID 37561087). A 118-trial meta-analysis found trivial endurance gains for beetroot nitrate (SMD=0.15) vs null for citrulline-rich foods (PMID 34965876).",
  "guidance_fr": "Association globalement bien tolérée chez l'adulte sain ; les protocoles chroniques étudiés (1 à 9 semaines) utilisent des apports standardisés en nitrate. Éviter les bains de bouche antiseptiques (surtout chlorhexidine) autour de la prise de nitrates afin de préserver la conversion buccale en nitrite (PMID 26332900). Effet vasodilatateur additif léger possible : baisse de la PAM de −3,3 mmHg observée chez des seniors avec citrulline + salade riche en nitrates (PMID 31141497) et baisse tensionnelle sous L-citrulline/pastèque en méta-analyse (PMID 40789388). Par prudence, discuter obligatoirement avec un médecin ou un pharmacien en cas d'antihypertenseurs, dérivés nitrés, inhibiteurs de PDE5, hypotension, grossesse ou insuffisance rénale.",
  "guidance_en": "Generally well tolerated in healthy adults; studied chronic protocols (1–9 weeks) use standardized nitrate sources. Avoid antibacterial mouthwash (especially chlorhexidine) around nitrate intake to preserve oral nitrate-to-nitrite conversion (PMID 26332900). Mild additive vasodilation is possible: a 1-month trial of citrulline plus nitrate-rich salad lowered mean arterial pressure by −3.3 mmHg in older adults (PMID 31141497), and a meta-analysis confirmed blood-pressure reductions with L-citrulline/watermelon (PMID 40789388). Consult a physician or pharmacist before combining if taking antihypertensives, organic nitrates, or PDE5 inhibitors, or if managing hypotension, pregnancy, or kidney disease.",
  "pmids": [
    "35010917",
    "35053073",
    "38340156",
    "37561087",
    "31141497",
    "34965876",
    "40789388",
    "26332900"
  ],
  "refs": [
    {
      "label": "Nutrients 2021 — CIT + beetroot extract RCT (n=32, 9 wk)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35010917/"
    },
    {
      "label": "Biology 2022 — CIT + beetroot recovery & safety RCT (n=32)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35053073/"
    },
    {
      "label": "Eur J Appl Physiol 2024 — Elite rowers crossover RCT (n=20)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38340156/"
    },
    {
      "label": "Food Funct 2023 — Acute watermelon rind + beetroot RCT (n=12)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37561087/"
    },
    {
      "label": "Aging 2019 — Nitrate + citrulline in older adults RCT (n=24)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31141497/"
    },
    {
      "label": "Int J Sports Med 2015 — Mouthwash blunts dietary nitrate (n=12)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26332900/"
    }
  ]
}
```