<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_simvastatin | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Simvastatin (OTC x Rx)

**Classification:** `CAUTION` | **Severity:** `1 / 4` (Minor / Low clinical risk)

### 1. Pharmacokinetic Profile (CYP3A4 Overlap)
- **Simvastatin** is a lactone prodrug extensively metabolized by **CYP3A4**. FDA labeling contraindicates strong CYP3A4 inhibitors (myopathy/rhabdomyolysis risk) and **does not list vitamin D3** as a contraindication or major interaction.
- **No direct simvastatin PK trial** has measured AUC/Cmax shifts with cholecalciferol. Class-analogue evidence comes from a 6-week before/after study in 16 patients on **atorvastatin** (*Schwartz 2009*, PMID `18754003`): vitamin D 800 IU/day lowered plasma atorvastatin and active metabolites (`P < 0.001`), yet paradoxically lowered total cholesterol (169 ± 35 vs 157 ± 37 mg/dL) and LDL-C (97 ± 28 vs 83 ± 30 mg/dL; `P < 0.005`).
- *Robien et al. (2013)* (PMID `23307906`, 109 human reports) flagged CYP3A4 drug–vitamin D interactions for stronger trials. The NIH Office of Dietary Supplements similarly notes that high-dose vitamin D supplements might reduce the potency of CYP3A4-metabolized statins including simvastatin.
- **Reverse direction:** In a 3-month open-label randomized study (*Liberopoulos 2013*, n = 50, PMID `23288870`), simvastatin 40 mg/day raised serum 25(OH)D by 79.1% (6.7 to 12.0 ng/mL, `P = 0.008`) vs +36.7% with simvastatin/ezetimibe 10/10 mg (`P = 0.04` between groups); clinical relevance remains uncertain.

### 2. Pharmacodynamic & Clinical Evidence
- **Statin-associated muscle symptoms (SAMS):**
  - *Hou et al. (2022)* (PMID `34296397`): across 9 cohorts (n = 2,906), statin-related myopathy correlated with lower 25(OH)D (WMD −4.17 ng/mL, 95% CI −7.70 to −0.63, `P = 0.021`). Four repletion studies (n = 446 deficient patients) reported 89% pooled tolerance.
  - **VITAL substudy** (*Hlatky et al. 2023*, *JAMA Cardiol*, NCT01169259, PMID `36416841`): among **2,083 new statin users** randomized to cholecalciferol 2,000 IU/day vs placebo over 4.8 years, SAMS occurred in **31% vs 31%** (adjusted OR 0.97, 95% CI 0.80–1.18, `P = 0.78`) and discontinuations in **13% vs 13%** (OR 1.04, 95% CI 0.80–1.35, `P = 0.78`), with no effect even at baseline 25(OH)D <20 ng/mL (33% vs 35%; interaction `P = 0.83`).
  - *Peyrel et al. (2024)* (*J Clin Lipidol*, n = 38 RCT, PMID `38177036`): after washout and statin reintroduction, vitamin D showed no benefit on CK, myoglobin, muscle strength/endurance/power, VAS pain, or SF-36 scores.
- **Exercise fitness (simvastatin-specific RCT):** *Singla et al. (2017)* (*J Diabetes*, n = 28 vitamin D-deficient T2DM completers, PMID `28233459`): over 12 weeks of aerobic training, peak VO₂ fell 8.4% with simvastatin 40 mg/day alone (`P < 0.05`) vs 0.6% with added vitamin D 60,000 IU/week (`P < 0.05` between groups); citrate synthase differences (−3.6% vs +12.1%) were non-significant.
- **Migraine prevention (off-label combination RCT):** *Buettner et al. (2015)* (*Ann Neurol*, n = 57, PMID `26418341`): simvastatin 20 mg BID + vitamin D3 1,000 IU BID vs placebo reduced migraine days by **−8.0 (IQR −15.0 to −2.0) vs +1.0** at weeks 1–12 (`P < 0.001`) and **−9.0 vs +3.0** at weeks 13–24 (`P < 0.001`); ≥50% responder rates were 25% (wk 12) and 29% (wk 24) vs 3% placebo (`P = 0.03`). No monotherapy arms were included, so synergy cannot be separated from single-agent effects.

### 3. Rationale for `CAUTION` (Severity 1)
- `SYNERGY` is **not** warranted: VITAL was definitively null for SAMS, the migraine trial lacked monotherapy controls, and the T2DM fitness RCT is small.
- `NEUTRAL` would understate the plausible CYP3A4 overlap flagged by NIH ODS and observed pharmacokinetically with atorvastatin.
- `CAUTION` (severity **1/4**) accurately reflects minor theoretical PK risk with routine clinical compatibility under medical oversight.

### 4. Clinical Safety Framing (Rx Agent)
Any decision to start high-dose vitamin D3, check baseline 25(OH)D, monitor LDL-C, modify simvastatin therapy, or explore off-label combinations must be made exclusively in discussion with the **prescribing physician or pharmacist**. Never adjust or discontinue simvastatin independently. Report unexplained muscle pain, weakness, tenderness, or dark urine promptly.

```json
{
  "id": "vitamin_d3_plus_simvastatin",
  "pair_a": "Vitamin D3",
  "pair_b": "Simvastatin",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Vitamine D3 + Simvastatine",
  "name_en": "Vitamin D3 + Simvastatin",
  "subtitle_fr": "Interaction mineure théorique via CYP3A4 ; compatibilité courante sous suivi médical sans preuve d'ECR de prévention des myalgies",
  "subtitle_en": "Minor theoretical CYP3A4 overlap; commonly co-administered with monitoring, without RCT evidence for myalgia prevention",
  "verdict_fr": "Prudence mineure (sévérité 1/4) : aucune contre-indication officielle ni interaction majeure n'est listée sur la notice de la simvastatine, et l'association est fréquemment utilisée en pratique clinique. Toutefois, un chevauchement métabolique via le CYP3A4 est plausible (extrapolé de l'atorvastatine et signalé par le NIH ODS pour les fortes doses de vitamine D). Contrairement à une idée répandue, les grands essais randomisés ne confirment pas que la vitamine D3 prévient les symptômes musculaires liés aux statines. Tout ajout, surtout à forte dose, mérite d'être discuté avec le médecin ou le pharmacien.",
  "verdict_en": "Minor caution (severity 1/4): no official contraindication or major interaction appears on simvastatin labeling, and the two are routinely co-administered. However, a pharmacokinetic overlap via CYP3A4 is biologically plausible (extrapolated from atorvastatin and noted by NIH ODS for high-dose vitamin D supplements). Contrary to common belief, large randomized trials do not show that vitamin D3 prevents statin-associated muscle symptoms. Any supplementation—especially at high doses—should be reviewed with a prescribing physician or pharmacist.",
  "mechanism_fr": "La simvastatine est un promédicament lactone fortement métabolisé par l'isoenzyme hépatique et intestinale CYP3A4. La vitamine D3 (cholécalciférol) et ses métabolites interagissent avec les voies impliquant CYP3A4 ; aucune étude pharmacocinétique dédiée n'a mesuré directement l'aire sous la courbe de la simvastatine sous vitamine D3, mais chez 16 patients sous atorvastatine (autre substrat de CYP3A4), 800 UI/j pendant 6 semaines ont réduit les concentrations plasmatiques du médicament et de ses métabolites actifs (p < 0,001), avec paradoxalement une baisse supplémentaire du LDL-cholestérol (p < 0,005). À l'inverse, malgré le précurseur commun 7-déhydrocholestérol, un essai ouvert de 3 mois a observé une hausse de la 25(OH)D de 79,1 % sous simvastatine 40 mg/j (n = 25), sans portée clinique établie.",
  "mechanism_en": "Simvastatin is a lactone prodrug extensively metabolized by intestinal and hepatic CYP3A4. Vitamin D3 (cholecalciferol) and its metabolites participate in CYP3A4-related pathways and regulation. No dedicated human pharmacokinetic trial has directly measured simvastatin exposure changes during vitamin D3 supplementation; however, in 16 patients on atorvastatin (a fellow CYP3A4 substrate), 800 IU/day of vitamin D for 6 weeks lowered plasma atorvastatin and active metabolite concentrations (P < 0.001) while paradoxically reducing LDL-C and total cholesterol further (P < 0.005). Conversely, despite sharing the 7-dehydrocholesterol precursor pathway, a small open-label randomized trial found simvastatin 40 mg/day for 3 months increased serum 25(OH)D by 79.1% (6.7 to 12.0 ng/mL, P = 0.008), though the clinical relevance remains uncertain.",
  "clinical_evidence_fr": "Les cohortes observationnelles (méta-analyse Hou 2022 : 9 études, n = 2 906) relient un taux bas de 25(OH)D aux myopathies sous statines (−4,17 ng/mL, p = 0,021), mais les essais randomisés réfutent un effet préventif systématique : dans la sous-étude VITAL (n = 2 083 nouveaux utilisateurs de statines, 4,8 ans), la vitamine D3 (2 000 UI/j) n'a réduit ni les symptômes musculaires (31 % vs 31 %, OR 0,97, p = 0,78) ni les arrêts (13 % vs 13 %), même avec une 25(OH)D < 20 ng/mL. L'essai Peyrel 2024 (n = 38) confirme l'absence d'effet sur la force, la créatine kinase ou la douleur. Deux petits essais spécifiques à la simvastatine montrent des pistes exploratoires : moindre baisse du VO₂ pic chez des diabétiques carencés (n = 28, Singla 2017) et réduction des jours de migraine vs placebo (n = 57, Buettner 2015), sans bras monothérapie prouvant une synergie.",
  "clinical_evidence_en": "Observational cohorts (Hou 2022 meta-analysis: 9 cohorts, n = 2,906) link lower 25(OH)D to statin-related myopathy (WMD −4.17 ng/mL, P = 0.021), and 4 repletion studies (n = 446 deficient patients) reported 89% pooled statin tolerance. Yet randomized controlled trials refute routine prevention: in the VITAL substudy (Hlatky 2023; n = 2,083 new statin users, 4.8-year follow-up), cholecalciferol 2,000 IU/day did not reduce muscle symptoms (31% vs 31%; adjusted OR 0.97, P = 0.78) or discontinuations (13% vs 13%), even with baseline 25(OH)D <20 ng/mL. Peyrel 2024 (n = 38 RCT) likewise found no benefit on strength, creatine kinase, or pain scores. Two small simvastatin-specific RCTs reported attenuated peak VO₂ decline in vitamin D-deficient T2DM adults (n = 28, Singla 2017) and fewer migraine days vs placebo (n = 57, Buettner 2015), lacking monotherapy arms to isolate synergy.",
  "guidance_fr": "Discussion médicale indispensable : la simvastatine étant un médicament sur ordonnance, ne modifiez ni n'interrompez jamais votre traitement et ne débutez pas de forte dose de vitamine D3 sans l'avis de votre médecin prescripteur ou de votre pharmacien. Évoquez avec eux l'intérêt d'un dosage de la 25(OH)D avant toute supplémentation, notamment si une carence est suspectée. En cas d'introduction ou de changement significatif de supplémentation en vitamine D3, demandez à votre médecin s'il convient de contrôler votre bilan lipidique (LDL-cholestérol) pour vérifier le maintien de l'efficacité. Signalez rapidement toute douleur, faiblesse musculaire inhabituelle ou urine foncée. Évitez d'utiliser la vitamine D3 en automédication dans le seul but de prévenir les douleurs musculaires sous statine ou d'associer ces agents hors indication (ex. migraine) sans encadrement médical.",
  "guidance_en": "Physician/pharmacist discussion required: because simvastatin is a prescription medication, never start, stop, or adjust it—and do not initiate high-dose vitamin D3—without consulting your prescribing physician or pharmacist. Ask whether checking serum 25(OH)D is appropriate before supplementing, rather than taking vitamin D3 solely to prevent statin-related muscle aches. When starting or substantially changing vitamin D3 supplementation, discuss with your clinician whether periodic lipid monitoring (LDL-C) is warranted to confirm stable simvastatin efficacy. Promptly report unexplained muscle pain, tenderness, weakness, or dark urine to your healthcare provider. Do not attempt off-label combination regimens (such as migraine prevention) without direct specialist oversight.",
  "pmids": [
    "26418341",
    "36416841",
    "18754003",
    "28233459",
    "38177036",
    "34296397",
    "23307906",
    "23288870"
  ],
  "refs": [
    {
      "label": "Buettner et al. (2015) — Ann Neurol RCT: Simvastatin + Vitamin D3 in migraine (PMID 26418341)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26418341/"
    },
    {
      "label": "Hlatky et al. (2023) — JAMA Cardiol VITAL RCT: Vitamin D & SAMS (PMID 36416841)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36416841/"
    },
    {
      "label": "Schwartz (2009) — Clin Pharmacol Ther: Vitamin D & atorvastatin PK (PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Singla et al. (2017) — J Diabetes RCT: Simvastatin, vitamin D & fitness (PMID 28233459)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28233459/"
    },
    {
      "label": "Robien et al. (2013) — Nutr Clin Pract: Drug-vitamin D systematic review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "NIH Office of Dietary Supplements — Vitamin D Fact Sheet (Health Professionals)",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```