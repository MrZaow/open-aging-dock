<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_rosuvastatin_statins | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

# Vitamin D3 + Rosuvastatin / Statins — Clinical Evidence Audit

**Classification:** `CAUTION` · **Severity:** `2/4` (mild, class-dependent nuance) · **Pair type:** OTC × Rx (physician/pharmacist discussion only)

## Executive Summary
The clinical interaction profile between **vitamin D3 (cholecalciferol)** and **statins** splits sharply across two domains:
1. **Pharmacokinetics (CYP3A4 class difference):** **Rosuvastatin** is not a primary CYP3A4 substrate (relying on OATP1B1 and BCRP transporters with limited CYP2C9 metabolism per DailyMed prescribing information), and systematic PK review confirms strong CYP3A4/OATP1B1 inhibition has little effect on rosuvastatin (PMID 31628882). By contrast, **CYP3A4-metabolized statins** (**atorvastatin, simvastatin, lovastatin**) carry a mild, mechanism-based caution noted by NIH ODS because high-dose vitamin D may reduce circulating drug levels.
2. **Pharmacodynamics / SAMS prevention:** Earlier observational studies linked low 25(OH)D to statin-associated muscle symptoms (SAMS). However, definitive randomized controlled trials—led by the **VITAL** secondary analysis (n=2,083; PMID 36416841) and a 2024 rechallenge RCT (PMID 38177036)—demonstrate **no benefit** of vitamin D3 for preventing or alleviating SAMS or reducing statin discontinuation.

## Pharmacokinetic Evaluation
- **VDR–CYP3A4 axis:** Active vitamin D metabolites bind the nuclear vitamin D receptor (VDR), which can upregulate CYP3A4 transcription. In **Schwartz (2009)** (n=16 adults on atorvastatin 45 ± 33 mg/d; PMID 18754003), adding vitamin D 800 IU/d for 6 weeks raised 25(OH)D (P<0.0001) without raising 1,25(OH)2D, **lowered atorvastatin and active metabolite concentrations (P<0.001)**, and paradoxically lowered **LDL-C (97 ± 28 vs 83 ± 30 mg/dL)** and **total cholesterol (169 ± 35 vs 157 ± 37 mg/dL, P<0.005)**.
- **Why rosuvastatin differs:** Systematic PK evaluation confirms that strong CYP3A4 and OATP1B1/OATP1B3 inhibition markedly raises simvastatin/lovastatin (>5-fold AUC) and atorvastatin (2–4-fold AUC) while exerting little effect on **rosuvastatin** (PMID 31628882).
- **Reverse direction (statin → 25(OH)D):** Reports of marked 25(OH)D increases on rosuvastatin remain disputed. In a 12-week randomized open-label pilot comparing **atorvastatin 20 mg/d (n=28)** vs **rosuvastatin 10 mg/d (n=24)**, neither statin significantly altered 25(OH)D (atorvastatin 21.7 ± 1.9 → 23.5 ± 2.3 ng/mL; rosuvastatin 25.3 ± 1.8 → 27.0 ± 2.4 ng/mL; no significant within- or between-group differences, p=0.172 and p=0.306 between groups; PMID 25110531).

## Human Clinical Evidence Summary

| Study (PMID) | Design / Population | Key Finding |
| :--- | :--- | :--- |
| **Michalska-Kasiczak 2015** (`25464233`) | Meta-analysis, 7 observational studies (n=2,420) | Lower 25(OH)D in myalgia vs asymptomatic (28.4 vs 34.86 ng/mL; WMD −9.41 ng/mL, P<0.00001); observational/non-causal. |
| **Taylor 2017** (`27993387`) | Double-blind crossover RCT, simvastatin 20 mg/d (n=120) | 43 (35.8%) verified SAMS; baseline/change in 25(OH)D did **not** predict SAMS (P=0.96), though inversely linked to CK change (P=0.01–0.02). |
| **Hlatky 2023 — VITAL** (`36416841`) | Secondary analysis of double-blind RCT (n=2,083 new users; 4.8 y) | Vitamin D3 2,000 IU/d vs placebo: SAMS **31% vs 31%** (aOR 0.97, 95% CI 0.80–1.18, P=0.78); discontinuation **13% vs 13%** (aOR 1.04, P=0.78). Null even at <20 ng/mL (interaction P=0.83). |
| **Peyrel 2024** (`38177036`) | Statin-rechallenge RCT (n=38, primary CV prevention) | No vitamin D benefit on CK, myoglobin, muscle strength, VAS pain, or SF-36 quality of life. |
| **Fadah & Mares 2025** (`40183368`) | Contemporary cardiology review | Large RCTs do **not** support routine vitamin D supplementation to prevent or treat SAMS (prevalence 10–20%). |

## Practical Clinical Framing (Discussion Only)
All decisions regarding prescribed statins or supplemental vitamin D3 belong strictly in consultation with the **prescribing physician or pharmacist**:
- **Do not self-discontinue or adjust** a prescribed statin or assume vitamin D3 prevents myopathy.
- **Evaluate muscle symptoms clinically:** Persistent pain, proximal weakness, or dark urine require prompt medical assessment rather than empirical OTC supplementation.
- **Deficiency vs routine use:** Testing and treating documented vitamin D deficiency remain medically appropriate when indicated, independent of statin-tolerance claims.
- **Class-aware follow-up:** Lipid monitoring may be considered by clinicians when high-dose vitamin D is paired with CYP3A4-metabolized statins (atorvastatin, simvastatin, lovastatin), while rosuvastatin poses minimal CYP3A4-interaction concern.

```json
{
  "id": "vitamin_d3_plus_rosuvastatin_statins",
  "pair_a": "Vitamin D3",
  "pair_b": "Rosuvastatin / Statins",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Rosuvastatine / Statines",
  "name_en": "Vitamin D3 + Rosuvastatin / Statins",
  "subtitle_fr": "Interaction dépendante de la statine (CYP3A4) et absence d'effet prouvé sur les myalgies (SAMS)",
  "subtitle_en": "Statin-dependent CYP3A4 nuance and no proven prevention of statin-associated muscle symptoms (SAMS)",
  "verdict_fr": "Prudence légère dépendante de la statine (2/4). L'association entre vitamine D3 et rosuvastatine ne présente pas d'interaction pharmacocinétique CYP3A4 documentée, la rosuvastatine étant très peu métabolisée. La vigilance vise surtout les statines dépendantes du CYP3A4 (atorvastatine, simvastatine, lovastatine), où la vitamine D3 à forte dose peut réduire l'exposition plasmatique. Par ailleurs, les grands essais randomisés n'étayent pas la vitamine D3 en prévention ou traitement systématique des douleurs musculaires.",
  "verdict_en": "Mild, class-dependent caution (2/4). Co-administering vitamin D3 with rosuvastatin carries no established CYP3A4 pharmacokinetic interaction because rosuvastatin undergoes minimal CYP3A4 metabolism. Caution applies mainly to CYP3A4-metabolized statins (atorvastatin, simvastatin, lovastatin), where high-dose vitamin D may reduce statin exposure and affect lipid control. Crucially, large randomized trials do not support routine vitamin D3 supplementation to prevent or treat statin-associated muscle symptoms (SAMS).",
  "mechanism_fr": "Le risque pharmacocinétique dépend de la voie métabolique de la statine. La simvastatine, la lovastatine et l'atorvastatine sont des substrats majeurs du CYP3A4 (et d'OATP1B1). Or les métabolites actifs de la vitamine D activent le récepteur nucléaire VDR, susceptible d'induire l'expression du CYP3A4 — mécanisme proposé pour expliquer la baisse des concentrations d'atorvastatine observée sous vitamine D, malgré une baisse paradoxale du LDL-C dans un petit essai. À l'inverse, la rosuvastatine dépend surtout des transporteurs OATP1B1/BCRP et marginalement du CYP2C9, évitant les inducteurs du CYP3A4. L'effet inverse des statines sur la 25(OH)D reste incohérent et non confirmé en essai pilote comparatif.",
  "mechanism_en": "Pharmacokinetic risk hinges on the specific statin pathway. Simvastatin, lovastatin, and atorvastatin rely substantially on CYP3A4 (plus OATP1B1 uptake). Active vitamin D metabolites bind the nuclear vitamin D receptor (VDR), which can upregulate CYP3A4 expression—a proposed mechanism for lower atorvastatin and active metabolite levels during supplementation, even though a small human study paradoxically noted lower LDL-C. By contrast, rosuvastatin relies mainly on OATP1B1/BCRP transporters with minimal CYP2C9 metabolism and negligible CYP3A4 clearance, sparing it from CYP3A4 induction. Reports that statins markedly raise serum 25(OH)D remain inconsistent and were not replicated in comparative pilot testing.",
  "clinical_evidence_fr": "Une méta-analyse observationnelle (n=2 420 ; PMID 25464233) associait les myalgies sous statines à une 25(OH)D plus basse (DMP −9,41 ng/mL ; p<0,00001). Mais l'essai croisé simvastatine vs placebo (n=120 ; PMID 27993387) montre que la 25(OH)D ne prédit pas les SAMS confirmés (p=0,96), malgré un lien inverse avec la CK. Dans VITAL (n=2 083 nouveaux utilisateurs, 2 000 UI/j sur 4,8 ans ; PMID 36416841), la vitamine D3 ne réduit ni les SAMS (31 % vs 31 % ; ORa 0,97 ; p=0,78) ni l'arrêt du traitement (13 % vs 13 % ; p=0,78), même sous 20 ng/mL (interaction p=0,83). L'essai de réintroduction 2024 (n=38 ; PMID 38177036) est également négatif. Côté pharmacocinétique, sous atorvastatine (n=16 ; PMID 18754003), 800 UI/j durant 6 semaines abaissent l'atorvastatine (p<0,001) et le LDL-C (97 vs 83 mg/dL). À 12 semaines, rosuvastatine 10 mg et atorvastatine 20 mg n'ont pas modifié significativement la 25(OH)D (PMID 25110531).",
  "clinical_evidence_en": "An observational meta-analysis (n=2,420; PMID 25464233) tied statin myalgia to lower 25(OH)D (WMD −9.41 ng/mL, P<0.00001). Yet a simvastatin crossover RCT (n=120; PMID 27993387) showed 25(OH)D did not predict verified SAMS (P=0.96), despite an inverse link with CK changes. In the VITAL RCT analysis (n=2,083 new users, 2,000 IU/d over 4.8 y; PMID 36416841), vitamin D3 did not cut SAMS (31% vs 31%; aOR 0.97, P=0.78) or statin discontinuation (13% vs 13%; P=0.78), even below 20 ng/mL (interaction P=0.83). A 2024 rechallenge RCT (n=38; PMID 38177036) was also null. Pharmacokinetically, in 16 atorvastatin users (PMID 18754003), 800 IU/d for 6 weeks lowered drug levels (P<0.001) yet lowered LDL-C (97 vs 83 mg/dL). Over 12 weeks, rosuvastatin 10 mg and atorvastatin 20 mg did not significantly alter 25(OH)D (PMID 25110531).",
  "guidance_fr": "Discutez toute supplémentation en vitamine D3 avec le médecin prescripteur ou le pharmacien, sans jamais modifier ni arrêter une statine de votre propre initiative. N'utilisez pas la vitamine D3 en automédication pour prévenir ou masquer des douleurs musculaires : toute myalgie persistante, faiblesse musculaire ou urine foncée impose un avis médical rapide. Le dépistage (25(OH)D) et la correction d'une vraie carence relèvent d'une décision médicale, indépendamment des statines. Chez les patients sous statine CYP3A4 (atorvastatine, simvastatine, lovastatine) prenant de fortes doses de vitamine D, le médecin peut suivre le bilan lipidique ; ce point concerne peu la rosuvastatine.",
  "guidance_en": "Discuss any vitamin D3 supplementation with your prescribing physician or pharmacist before starting, and never adjust or stop a prescribed statin on your own. Do not rely on vitamin D3 to prevent or self-treat statin-associated muscle symptoms; persistent muscle pain, weakness, or dark urine warrants prompt medical evaluation. Testing for and treating true vitamin D deficiency should follow clinician guidance rather than routine use for statin tolerance. When high-dose vitamin D is combined with CYP3A4-metabolized statins (atorvastatin, simvastatin, lovastatin), clinicians may monitor lipid efficacy; this CYP3A4 consideration generally does not apply to rosuvastatin.",
  "pmids": [
    "36416841",
    "38177036",
    "40183368",
    "18754003",
    "25464233",
    "27993387",
    "25110531",
    "31628882"
  ],
  "refs": [
    {
      "label": "Hlatky et al., JAMA Cardiol 2023 (VITAL RCT, PMID 36416841)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36416841/"
    },
    {
      "label": "Schwartz JB, Clin Pharmacol Ther 2009 (Atorvastatin PK, PMID 18754003)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Peyrel et al., J Clin Lipidol 2024 (SAMS RCT, PMID 38177036)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38177036/"
    },
    {
      "label": "Fadah & Mares, Curr Opin Cardiol 2025 (SAMS review, PMID 40183368)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40183368/"
    },
    {
      "label": "Michalska-Kasiczak et al., Int J Cardiol 2015 (Meta-analysis, PMID 25464233)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25464233/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```