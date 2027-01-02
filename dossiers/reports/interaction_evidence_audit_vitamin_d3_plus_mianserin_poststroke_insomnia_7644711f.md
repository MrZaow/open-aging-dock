<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_mianserin_poststroke_insomnia | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Mianserin (Poststroke Insomnia)

**Classification:** `NEUTRAL` (Severity: `1/4`) | **Class:** OTC × Rx | **Framing:** Physician/pharmacist discussion only (not personal dosing advice)

## 1. Executive Summary
No human clinical trial has evaluated co-administration of cholecalciferol (vitamin D3) and mianserin for poststroke insomnia, and no direct pharmacokinetic (PK) or pharmacodynamic (PD) conflict is established. Separate studies link mianserin to faster recovery from poststroke insomnia and associate adequate 25(OH)D status with better sleep quality, but this does not prove combined synergy. The sole direct hit—a 1984 *Lancet* letter reporting altered vitamin D metabolism during mianserin therapy—remains unreplicated over four decades later.

## 2. Pharmacokinetic Evaluation
- **Mianserin metabolism:** Mianserin undergoes extensive hepatic biotransformation primarily via **CYP2D6** (8-hydroxylation), with secondary CYP1A2 and CYP3A4 pathways. In a 2025 retrospective TDM study (n=474 mianserin patients, PMID `40010695`), concentration-to-dose ratios were **80% higher** in CYP2D6 poor metabolizers and **45% higher** in intermediate metabolizers vs normal metabolizers (p < 0.001); ultrarapid metabolizers did not differ (p ≥ 0.3).
- **Vitamin D3 and CYP3A4:** Active calcitriol can upregulate *CYP3A4* via VDR in vitro. However, in a placebo-controlled RCT (n=44 adults with abnormal glucose regulation, vitamin D3 30,000 IU/week orally for 8 weeks, NCT01497132, PMID `25835492`), 25(OH)D increased from 46±16 to 85±13 nmol/L with no change in the hepatic CYP3A4 marker **4β-hydroxycholesterol:cholesterol** (between-group Δ difference −0.0010; 95% CI −0.0093 to 0.0072; p = 0.80). The authors noted intestinal first-pass CYP3A4 modulation was not excluded.
- **Poststroke co-medication note:** In a 6-week clinical study of atorvastatin-treated patients (n=16, vitamin D 800 IU/day, PMID `18754003`), plasma atorvastatin and active metabolite levels fell (p < 0.001) while LDL-C (97±28 vs 83±30 mg/dL) and total cholesterol (169±35 vs 157±37 mg/dL) decreased further (p < 0.005). Because stroke survivors frequently take CYP3A4-substrate statins, full regimen review is clinically relevant even though mianserin relies predominantly on CYP2D6.
- **Historical direct signal:** Lo Cascio et al. (*Lancet* 1984, PMID `6143887`) published *"Aberration in vitamin D metabolism during mianserin treatment."* No PubMed abstract is available, and no controlled human study has replicated it.

## 3. Pharmacodynamic & Efficacy Evidence
- **Mianserin alone (poststroke insomnia):** In a 1-year double-blind RCT of 100 consecutive acute ischemic stroke patients (mianserin 60 mg/day, n=51, vs placebo; 6-month follow-up, PMID `12499712`), insomnia complaints affected 68% on admission and 49% at 18 months. Recovery was faster on mianserin, with lower Hamilton insomnia scores at 2 months (0.8 vs 1.3 on placebo, p = 0.02), despite low baseline depression severity. *(Dose reflects the published trial protocol only, not clinical advice.)*
- **Vitamin D and sleep / stroke cohorts:** A systematic review and meta-analysis (19 intervention studies, 13 RCTs; PMID `35268051`) pooled 3 RCTs and showed improved PSQI scores with vitamin D vs placebo (MD −2.33; 95% CI −3.09 to −1.57; p < 0.001; I² = 0%; moderate certainty), though effects on sleep quantity and sleep disorders were inconsistent. In early acute ischemic stroke cohorts, lower admission 25(OH)D predicted poor 1-month sleep quality (n=301; 29.6% affected; lowest vs highest quartile OR 6.199, 95% CI 2.066–18.600; non-depressed subgroup OR 8.174; PMID `35938109`), and prestroke poor sleep with vitamin D deficiency raised poststroke depression risk (n=233; OR 4.047, 95% CI 1.300–12.600, p = 0.016; PMID `35429540`).
- **PD clash assessment:** No evidence indicates additive H1 sedation, serotonin toxicity, bleeding synergy, QT conflict, or chelation.

## 4. Safety Framing for Clinician Discussion
- Coordinate all poststroke sleep therapies and supplements with the treating physician, neurologist, or pharmacist.
- **Mianserin Rx risks:** Residual sedation, orthostatic hypotension, falls/fractures (especially in older stroke survivors), reduced clearance with age, CYP2D6 variability, and rare severe agranulocytosis/neutropenia (urgent blood count for fever, sore throat, or infection).
- **Vitamin D3 guardrails:** Check serum 25(OH)D and calcium during long-term care; avoid exceeding the EFSA 2023 adult upper limit (100 µg / 4,000 IU/day from all sources, hypercalciuria endpoint) unless medically supervised.

## 5. Key Evidence Gaps
1. No combined PK or efficacy RCT of vitamin D3 plus mianserin.
2. No modern replication of the 1984 *Lancet* report.
3. Unresolved intestinal CYP3A4 first-pass effects of vitamin D3 in polymedicated stroke patients.

```json
{
  "id": "vitamin_d3_plus_mianserin_poststroke_insomnia",
  "pair_a": "Vitamin D3",
  "pair_b": "Mianserin (Poststroke Insomnia)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Miansérine (insomnie post-AVC)",
  "name_en": "Vitamin D3 + Mianserin (Poststroke Insomnia)",
  "subtitle_fr": "Aucune interaction directe ou synergie clinique confirmée ; contexte post-AVC et sécurité de la miansérine à discuter avec le médecin.",
  "subtitle_en": "No confirmed direct interaction or combined synergy; poststroke context and mianserin safety warrant clinician review.",
  "verdict_fr": "Neutre (gravité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique directe établie, ni synergie démontrée par essai combiné chez l'humain. Les deux agents disposent de données séparées sur le sommeil ou l'AVC, mais une seule correspondance isolée du Lancet (1984) a évoqué une anomalie du métabolisme de la vitamine D sous miansérine, sans réplication ultérieure. La prudence reste liée au terrain post-AVC et au profil propre de la miansérine (prescription médicale uniquement).",
  "verdict_en": "Neutral (severity 1/4): no established direct pharmacokinetic or pharmacodynamic interaction and no combined-trial synergy exist in humans. Each agent has separate sleep or stroke literature, while a single unreplicated 1984 Lancet letter reported aberrant vitamin D metabolism during mianserin therapy. Clinical caution stems primarily from poststroke vulnerability and mianserin's intrinsic prescription risks rather than a direct clash.",
  "mechanism_fr": "La miansérine est principalement métabolisée par le CYP2D6 (8-hydroxylation), avec une contribution secondaire des voies CYP1A2 et CYP3A4. Une étude TDM de 2025 (n=474, PMID 40010695) montre un ratio concentration/dose supérieur de 80 % chez les métaboliseurs lents CYP2D6 et de 45 % chez les intermédiaires vs normaux (p<0,001). Le cholécalciférol suit des hydroxylations distinctes (CYP2R1/CYP27A1, CYP27B1, CYP24A1). Si le calcitriol active la transcription du CYP3A4 in vitro, un essai contrôlé (n=44, 30 000 UI/semaine, PMID 25835492) n'a montré aucun effet sur le biomarqueur hépatique CYP3A4 (4β-OHC/cholestérol, p=0,80), sans exclure un effet intestinal de premier passage. Aucun conflit pharmacodynamique direct (sérotoninergique, hémorragique ou chélation) n'est identifié.",
  "mechanism_en": "Mianserin undergoes hepatic metabolism predominantly via CYP2D6 (8-hydroxylation), with secondary CYP1A2 and CYP3A4 pathways. A 2025 TDM cohort (n=474, PMID 40010695) found 80% higher mianserin concentration-to-dose ratios in CYP2D6 poor metabolizers and 45% higher in intermediate metabolizers versus normal metabolizers (p<0.001). Cholecalciferol uses distinct hydroxylases (CYP2R1/CYP27A1, CYP27B1, CYP24A1). Although calcitriol induces CYP3A4 transcription in vitro, an RCT (n=44, 30,000 IU/week, PMID 25835492) showed no hepatic CYP3A4 effect via 4β-OHC:cholesterol (p=0.80), though intestinal first-pass effects were not excluded. No direct pharmacodynamic conflict (serotonergic, bleeding, or chelation) is established.",
  "clinical_evidence_fr": "Aucun essai clinique n'a évalué l'association vitamine D3 + miansérine dans l'insomnie post-AVC. Le seul signal direct est une lettre du Lancet de 1984 (PMID 6143887, sans résumé PubMed ni réplication) évoquant une anomalie du métabolisme de la vitamine D sous miansérine. Séparément, un essai randomisé double aveugle post-AVC ischémique (n=100, PMID 12499712) a observé une amélioration plus rapide du score d'insomnie à 2 mois sous miansérine (score 0,8 vs 1,3 sous placebo ; p=0,02). Hors AVC, une méta-analyse (3 essais poolés, PMID 35268051) montre une baisse du score PSQI sous vitamine D (−2,33 ; IC95 % −3,09 à −1,57). Deux cohortes post-AVC associent un faible 25(OH)D à un mauvais sommeil (OR 6,199 ; PMID 35938109) et à la dépression post-AVC (OR 4,047 si mauvais sommeil préalable ; PMID 35429540).",
  "clinical_evidence_en": "No clinical trial has tested combined vitamin D3 and mianserin for poststroke insomnia. The sole direct hit is a 1984 Lancet letter (PMID 6143887, no PubMed abstract, unreplicated) describing aberrant vitamin D metabolism during mianserin treatment. Separately, a double-blind acute ischemic stroke RCT (n=100, PMID 12499712) showed faster insomnia score recovery with mianserin versus placebo at 2 months (0.8 vs 1.3 on placebo; p=0.02). Outside stroke, a meta-analysis (3 pooled RCTs, PMID 35268051) found lower PSQI scores with vitamin D (−2.33; 95% CI −3.09 to −1.57). Observational stroke cohorts linked low 25(OH)D to poor sleep (OR 6.199; PMID 35938109) and poststroke depression (OR 4.047 with poor prestroke sleep; PMID 35429540).",
  "guidance_fr": "Ne pas initier ni ajuster la miansérine ou une supplémentation en vitamine D3 sans en discuter avec le médecin traitant, le neurologue ou le pharmacien. Après un AVC, il est pertinent de faire vérifier le statut biologique en 25(OH)D (en restant sous la limite supérieure EFSA 2023 adulte de 100 µg/4 000 UI par jour hors suivi médical) et de revoir l'ensemble du traitement : la vitamine D3 a réduit les concentrations d'atorvastatine dans un petit essai (n=16, PMID 18754003), fréquent après AVC. Concernant la miansérine (médicament d'ordonnance), discuter les risques propres de sédation résiduelle, d'hypotension orthostatique et de chutes, le polymorphisme CYP2D6 et le risque rare d'agranulocytose (numération formule sanguine en cas de fièvre ou d'angine).",
  "guidance_en": "Do not start, stop, or adjust mianserin or vitamin D3 without discussing with your physician, neurologist, or pharmacist. In poststroke care, reviewing baseline serum 25(OH)D (respecting the EFSA 2023 adult upper limit of 100 µg/4,000 IU per day unless medically supervised) and the full medication list is prudent, as vitamin D lowered atorvastatin concentrations in a small study (n=16, PMID 18754003), a common poststroke drug. Because mianserin is a prescription antidepressant, clinician review should cover intrinsic sedation, orthostatic hypotension and fall risks, CYP2D6 variability, and rare agranulocytosis/neutropenia (urgent blood count for fever or sore throat). This overview is not personal dosing advice.",
  "pmids": [
    "6143887",
    "12499712",
    "40010695",
    "18754003",
    "25835492",
    "35268051",
    "35938109",
    "35429540"
  ],
  "refs": [
    {
      "label": "Lo Cascio et al., Lancet 1984 — Vitamin D metabolism during mianserin",
      "url": "https://pubmed.ncbi.nlm.nih.gov/6143887/"
    },
    {
      "label": "Palomäki et al., Cerebrovasc Dis 2003 — Mianserin in poststroke insomnia RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12499712/"
    },
    {
      "label": "Hole & Molden, Basic Clin Pharmacol Toxicol 2025 — CYP2D6 and mianserin TDM",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40010695/"
    },
    {
      "label": "Mannheimer et al., PLoS One 2015 — Vitamin D and hepatic CYP3A biomarker RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25835492/"
    },
    {
      "label": "Schwartz, Clin Pharmacol Ther 2009 — Vitamin D and atorvastatin interaction",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Abboud, Nutrients 2022 — Vitamin D supplementation and sleep meta-analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35268051/"
    }
  ]
}
```