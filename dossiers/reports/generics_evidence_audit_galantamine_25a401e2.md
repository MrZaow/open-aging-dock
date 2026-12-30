<!-- task_key=generics_evidence_audit:galantamine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Galantamine (Rx-Only — Doctor-Discussion Summary)

**Verdict: `TIER_3` (Conditional / Indication-Limited — Not Supported for Healthy Aging or MCI)**

> **Clinical notice:** Galantamine is **prescription-only (`rx: true`)**, approved solely for symptomatic mild-to-moderate Alzheimer's dementia. This audit summarizes published evidence strictly for clinician discussion — never personal dosing or self-medication advice.

## 1. Mechanism & Off-Label Status
Galantamine combines reversible competitive acetylcholinesterase inhibition (AChEI) with positive allosteric modulation of nicotinic acetylcholine receptors (nAChRs). Outside mild-to-moderate Alzheimer's dementia, **all longevity, healthy-aging, mild cognitive impairment (MCI), vascular dementia, and metabolic syndrome uses are off-label**.

## 2. Landmark Human Clinical Trials & Cohorts
- **Alzheimer's dementia (Cochrane 2024, PMID 39498781):** 21 double-blind RCTs (n = 10,990; mean age 74 yrs). At 6 mo with observed trial regimens of 16–24 mg/day (8–12 mg twice daily), galantamine improved ADAS-cog (MD −2.86, 95% CI −3.29 to −2.43; 6 RCTs, n = 3,049; high certainty), DAD (+2.12, 95% CI 0.75–3.49), and NPI (−1.63, 95% CI −3.07 to −0.20). Global impression (CIBIC-plus) OR was 1.58 (95% CI 1.36–1.84; low certainty). Six-month mortality was lower (1.3% vs 2.3%; OR 0.56, 95% CI 0.33–0.96; 6 RCTs, n = 3,493), though higher discontinuation (22.7% vs 17.2%; OR 1.41) and nausea (20.9% vs 8.4%) occurred, and reviewers noted LOCF/attrition bias risk on cognition.
- **Real-world cohorts:** Swedish Dementia Registry **SveDem** (PMID 33741639; matched 11,652 ChEI users vs 5,826 nonusers; mean 5-yr follow-up) linked galantamine to lower mortality (HR 0.71, 95% CI 0.65–0.76), slower MMSE decline (+0.18 pts/yr), and lower severe dementia risk (HR 0.69, 95% CI 0.47–1.00; Class III observational, confounding risk). A 2026 German active-comparator cohort (PMID 43093436; n = 6,248) showed no progression difference vs donepezil (HR 1.02, 95% CI 0.90–1.16).
- **Mild Cognitive Impairment — Failed & Flagged (PMIDs 18322263, 39498781):** Two 24-mo RCTs (n = 2,048; observed trial regimen 16–24 mg/day) showed **no reduction in conversion to dementia** (Study 1: 22.9% vs 22.6%, p = 0.146; Study 2: 25.4% vs 31.2%, p = 0.619). Cochrane 2024 pooled ADAS-cog/MCI MD −0.21 (95% CI −0.78 to 0.37; low certainty), with discontinuation 40.7% vs 28.6% and nausea 29.4% vs 10.7%. Retrospective 24-mo tracing (98.3%) showed 1.4% vs 0.3% mortality (RR 1.70, 95% CI 1.00–2.90; Cochrane OR 5.03, 95% CI 0.87–29.10), though post hoc review was consistent with no excess risk. This drove **FDA Warning 5.8**.
- **Vascular dementia (PMID 42635820, 2026):** Two RCTs (n = 1,332) showed small short-term ADAS-Cog/11 gains (MD −2.01, 95% CI −3.18 to −0.85; moderate certainty) without clear NPI benefit.
- **Metabolic syndrome (off-label biomarker RCTs, PMIDs 28724799 & 33776997):** Two 12-wk RCTs (NCT02283242; n = 60 and n = 44) reported lower TNF (−2.57 pg/mL), leptin (−12.02 ng/mL), insulin, and HOMA-IR, plus higher adiponectin (+2.71 μg/mL), IL-10 (+1.32 pg/mL), SOD (+1.65 U_SOD/mg protein), and CAT (+0.93 nmol/mg), alongside lower lipid peroxidation and improved HRV. Small size and short follow-up preclude hard-outcome conclusions.

## 3. Observed Trial Regimens (Context Only)
- AD RCTs: 16–24 mg/day oral (IR 8–12 mg twice daily) × 6 mo.
- MCI RCTs: 16–24 mg/day oral × 24 mo (null primary endpoint).
- MetS RCTs: 8 mg/day × 4 wk, then 16 mg/day × 8 wk.

## 4. Pharmacokinetics, Safety & Lab Monitoring
- **PK (PMIDs 11936568, 14674789, 20156150):** Oral bioavailability ~90%; Tmax ~1 h (IR) / ~4 h (ER); protein binding 28.3–33.8%; t½ ~7–8 h; 20–25% unchanged renal excretion + CYP2D6/CYP3A4 metabolism. Exposure increases +37% (moderate renal), +67% (severe renal), and ~+30–33% AUC / +30% t½ (Child-Pugh 7–9; clearance −23%).
- **Contraindications / Warnings (DailyMed):** Hypersensitivity; **not recommended** if CrCl < 9 mL/min or Child-Pugh 10–15. Label warnings: SJS/AGEP skin reactions, vagotonic bradycardia/AV block/syncope/falls (FAERS PMID 42851720), GI bleed/ulcer/weight loss, urinary obstruction, seizures, severe asthma/COPD, anesthesia interaction, and MCI deaths (Warning 5.8).
- **Clinician monitoring:** eGFR/CrCl, hepatic panel (AST/ALT, bilirubin, Child-Pugh), pulse/BP/ECG, weight/appetite, and K+ if GI losses occur. HbA1c, fasting insulin/HOMA-IR, and lipids apply only to investigational metabolic contexts.

## 5. Audit Conclusion
Lacking healthy-aging RCTs — and carrying failed MCI trials with mortality warnings plus cholinergic GI/CV burdens — galantamine is **`TIER_3`**: established for physician-managed Alzheimer's dementia, unproven for longevity.

```json
{
  "id": "galantamine",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Galantamine",
  "name_en": "Galantamine",
  "subtitle_fr": "Inhibiteur de l'AChE et modulateur nicotinique (Rx) — Démence d'Alzheimer uniquement",
  "subtitle_en": "Dual AChEI & nicotinic modulator (Rx) — Alzheimer's dementia label only",
  "verdict_fr": "Preuve symptomatique solide dans la maladie d'Alzheimer légère à modérée, mais aucun essai de longévité chez le sujet sain, échec dans le MCI avec signal de mortalité (alerte FDA 5.8) et signaux exploratoires dans le syndrome métabolique.",
  "verdict_en": "Solid symptomatic efficacy in mild-to-moderate Alzheimer's dementia, yet zero healthy-aging longevity RCTs, failed MCI trials carrying an FDA mortality warning (5.8), and only small biomarker RCTs in metabolic syndrome.",
  "profile_fr": "Alcaloïde générique sur ordonnance (Rx) combinant une inhibition réversible et compétitive de l'acétylcholinestérase (AChE) et une modulation allostérique positive des récepteurs nicotiniques (nAChR). Autorisé uniquement pour le traitement symptomatique de la maladie d'Alzheimer légère à modérée. Toute utilisation en prévention du vieillissement, en déficit cognitif léger (MCI) ou en syndrome métabolique est strictement hors AMM. Synthèse réservée au dialogue médical : ne constitue pas une recommandation de prescription.",
  "profile_en": "Off-patent prescription-only (Rx) alkaloid combining reversible competitive acetylcholinesterase inhibition (AChEI) with positive allosteric modulation of nicotinic acetylcholine receptors (nAChR). Approved solely for symptomatic mild-to-moderate Alzheimer's dementia. Any use for longevity, healthy aging, mild cognitive impairment (MCI), or metabolic syndrome is strictly off-label. Intended exclusively as a physician-discussion summary, not personal medical or dosing guidance.",
  "dose_form_fr": "Formes Rx étudiées : comprimés/solution à libération immédiate (IR) et gélules à libération prolongée (ER). Schémas observés uniquement dans les essais publiés (aucun conseil posologique personnel) : 16 à 24 mg/j sur 6 mois dans les RCT Alzheimer (Cochrane 2024) et sur 24 mois dans les essais MCI ; 8 mg/j pendant 4 semaines puis 16 mg/j pendant 8 semaines dans les essais pilotes du syndrome métabolique (NCT02283242). Toute décision thérapeutique relève exclusivement du médecin prescripteur.",
  "dose_form_en": "Prescription formulations studied: immediate-release (IR) tablets/solution and extended-release (ER) capsules. Regimens framed strictly as published trial observations (not personal dosing advice): 16 to 24 mg/day over 6 months in Alzheimer's RCTs (Cochrane 2024) and 24 months in MCI trials; 8 mg/day for 4 weeks followed by 16 mg/day for 8 weeks in metabolic syndrome pilot RCTs (NCT02283242). Any therapeutic decision belongs solely to the prescribing clinician.",
  "safety_fr": "Contre-indication FDA : hypersensibilité connue ; non recommandé si clairance créatinine (CrCl) < 9 mL/min ou insuffisance hépatique sévère (Child-Pugh 10–15). Avertissements officiels : réactions cutanées graves (Stevens-Johnson, AGEP), bradycardie/bloc AV/syncope et chutes (confirmés dans FAERS), nausées/vomissements/perte de poids/saignement digestif, rétention urinaire, convulsions, asthme/BPCO sévère et majoration de relaxation sous curares. Alerte FDA 5.8 sur les décès dans le MCI. Suivi médical à discuter : créatinine/eGFR, bilan hépatique, poids, pouls/ECG, électrolytes (K+ si pertes GI) ; HbA1c/HOMA-IR/lipides seulement en suivi métabolique hors AMM.",
  "safety_en": "FDA contraindication: hypersensitivity; not recommended if CrCl < 9 mL/min or severe hepatic impairment (Child-Pugh 10–15). Official label warnings: serious skin reactions (Stevens-Johnson, AGEP), vagotonic bradycardia/AV block/syncope and falls (echoed in FAERS), nausea/vomiting/weight loss/GI bleeding, urinary outflow obstruction, seizures, severe asthma/COPD, and exaggerated anesthesia relaxation. FDA Warning 5.8 highlights deaths in MCI. Monitoring to discuss: eGFR/CrCl, hepatic panel (Child-Pugh), weight, pulse/ECG, K+ if GI loss; HbA1c/lipids/HOMA-IR apply only to investigational metabolic contexts.",
  "human_evidence_fr": "Alzheimer : méta-analyse Cochrane 2024 (21 RCT, n=10 990) montrant à 6 mois (16–24 mg/j) une amélioration ADAS-cog (DM -2,86 ; IC95% -3,29 à -2,43), DAD (+2,12), NPI (-1,63) et une mortalité moindre (1,3 % vs 2,3 % ; OR 0,56 ; IC95% 0,33–0,96), mais plus d'arrêts (22,7 % vs 17,2 %) et nausées (20,9 % vs 8,4 %). Cohorte suédoise SveDem (n=17 478, suivi 5 ans) : décès HR 0,71 (IC95% 0,65–0,76) et démence sévère HR 0,69. Démence vasculaire (2026, n=1 332) : ADAS-Cog/11 DM -2,01. MCI (2 RCT, n=2 048, 24 mois) : échec sur la conversion (22,9 % vs 22,6 % ; 25,4 % vs 31,2 %) et mortalité accrue en analyse initiale (1,4 % vs 0,3 % ; RR 1,70). Syndrome métabolique (2 RCT, 12 sem., n=60 et n=44) : baisse TNF/leptine/insuline/HOMA-IR et hausse adiponectine/IL-10/SOD/CAT.",
  "human_evidence_en": "Alzheimer's: Cochrane 2024 (21 RCTs, n=10,990) shows 6-mo benefit (16–24 mg/d) on ADAS-cog (MD -2.86, 95% CI -3.29 to -2.43), DAD (+2.12), NPI (-1.63), and lower death rate (1.3% vs 2.3%, OR 0.56, 95% CI 0.33–0.96), alongside higher discontinuation (22.7% vs 17.2%) and nausea (20.9% vs 8.4%). SveDem cohort (n=17,478, 5-yr avg): lower death (HR 0.71, 95% CI 0.65–0.76) and severe dementia (HR 0.69). Vascular dementia (2026, n=1,332): ADAS-Cog/11 MD -2.01. MCI (2 RCTs, n=2,048, 24 mo): null conversion (22.9% vs 22.6%; 25.4% vs 31.2%) with initial mortality excess (1.4% vs 0.3%; RR 1.70). MetS (12-wk RCTs, n=60 and n=44): lower TNF/leptin/insulin/HOMA-IR; higher adiponectin/IL-10/SOD/CAT.",
  "pk_liver_fr": "Biodisponibilité orale élevée (~90 %), faible liaison protéique (28,3–33,8 %), volume de distribution ~193 L et demi-vie d'élimination ~7–8 h. Pic plasmatique (Tmax) ~1 h (IR) vs ~4 h (ER), sans effet alimentaire cliniquement notable. Double élimination : 20–25 % excrétés sous forme inchangée dans les urines et métabolisme hépatique via CYP2D6 et CYP3A4 (interactions avec inhibiteurs puissants comme kétoconazole ou paroxétine). Exposition accrue de +37 % (insuffisance rénale modérée) et +67 % (sévère), et AUC/t½ augmentés d'environ +30–33 % en atteinte hépatique modérée (Child-Pugh 7–9 ; clairance réduite de 23 % selon Zhao 2002). Plafond usuel du RCP : 16 mg/j en insuffisance rénale ou hépatique modérée.",
  "pk_liver_en": "High oral bioavailability (~90%), low protein binding (28.3–33.8%), apparent Vss ~193 L, and elimination half-life ~7–8 h. Time to peak (Tmax) is ~1 h (IR) vs ~4 h (ER) with no clinically important food effect. Dual clearance: 20–25% excreted unchanged in urine plus hepatic metabolism via CYP2D6 and CYP3A4 (sensitive to strong inhibitors such as ketoconazole). Systemic exposure rises +37% (moderate renal impairment) and +67% (severe renal impairment), and AUC/t½ increase ~30–33% in moderate hepatic impairment (Child-Pugh 7–9; total clearance -23% in Zhao 2002). Labeling caps regimens at 16 mg/day for moderate renal or hepatic impairment; avoid in CrCl < 9 mL/min or Child-Pugh 10–15.",
  "pmids": [
    "39498781",
    "33741639",
    "18322263",
    "28724799",
    "33776997",
    "42635820",
    "42851720",
    "11936568"
  ],
  "refs": [
    {
      "label": "Lim et al., Cochrane Syst Rev 2024 (PMID 39498781)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39498781/"
    },
    {
      "label": "Xu et al., Neurology 2021 — SveDem (PMID 33741639)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33741639/"
    },
    {
      "label": "Winblad et al., Neurology 2008 — MCI RCTs (PMID 18322263)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18322263/"
    },
    {
      "label": "Consolim-Colombo et al., JCI Insight 2017 (PMID 28724799)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28724799/"
    },
    {
      "label": "DailyMed — Galantamine Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=56f365e5-0a23-4f69-e054-00144ff8d46c"
    },
    {
      "label": "MedlinePlus — Galantamine Drug Information",
      "url": "https://medlineplus.gov/druginfo/meds/a699058.html"
    }
  ]
}
```