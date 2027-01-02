<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_moclobemide_late_life_depression_with_cognitive | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Moclobemide (Late-Life Depression With Cognitive Decline)

### Verdict: NEUTRAL (Severity 1/4)
No direct human pharmacokinetic (PK) or pharmacodynamic (PD) study has evaluated **vitamin D3 (cholecalciferol)** combined with **moclobemide**, and targeted PubMed searches for vitamin D plus moclobemide or MAOIs returned zero hits. Mechanistically, co-administration appears compatible at standard supplemental intakes, while randomized geriatric evidence does not demonstrate a reliable antidepressant synergy in late-life depression with cognitive decline.

### Pharmacokinetic Assessment
- **Moclobemide (Rx — RIMA):** Reversible MAO-A inhibitor metabolized hepatically, primarily as a **CYP2C19 substrate**, and acting as an inhibitor of **CYP1A2, CYP2C19, and CYP2D6** (Bonnet 2003, PMID 12595913). The DPWG 2024 guideline concluded that even CYP2C19 genetic variability requires **no therapy adjustment** for moclobemide because no clinical impact on efficacy or side effects has been shown (Beunk et al. 2024, PMID 38956296). Hepatic impairment markedly lowers clearance; renal impairment and age alone do not substantially alter disposition.
- **Vitamin D3 (OTC):** Activated via hepatic **CYP2R1/CYP27A1** and renal **CYP27B1**, and inactivated via **CYP24A1** (minor CYP3A4 involvement). Standard intakes do not meaningfully inhibit or induce CYP2C19, CYP2D6, or CYP1A2, and no chelation or absorption competition with moclobemide is expected.
- **Drug–Vitamin D Class Review:** Across 109 human reports (mostly low-quality evidence), key concerns involved atorvastatin/CYP3A4 interplay and **hypercalcemia from thiazide diuretics plus calcium and vitamin D** in older adults or renal impairment—not MAO-A inhibitors (Robien et al. 2013, PMID 23307906).

### Clinical Evidence Synthesis
- **Moclobemide alone:** In an international double-blind RCT of **694 elderly patients** (511 dementia+depression; 183 MDE+cognitive decline), moclobemide 400 mg/day for 42 days improved HAM-D scores (`p = 0.001`, both groups) and SCAG Factor 1 cognitive ratings (`p = 0.005` DEM+D; `p = 0.02` MDE+CD) without cognitive worsening or tyramine reactions (Roth et al. 1996, PMID 8837903). Negligible anticholinergic activity is advantageous in cognitive vulnerability.
- **Vitamin D3 in late-life and adult depression:**
  - **VITAL-DEP (RCT, n = 18,353, age ≥50 y, mean 67.5 y):** Cholecalciferol 2,000 IU/day over a median 5.3 years did **not** lower depression risk (`HR 0.97`, 95% CI `0.87–1.09`, `p = 0.62`) or alter PHQ-8 mood scores (diff `0.01`, 95% CI `-0.04 to 0.05`) in adults without clinically relevant baseline symptoms (Okereke et al. 2020, PMID 32749491).
  - **Older adults meta-analysis (7 RCTs, age ≥60 y):** No significant improvement in pre-post change (5 trials, n = 752; `SMD -0.49`, `p = 0.10`) or post-intervention score (7 trials, n = 4,385; `SMD -0.10`, `p = 0.25`) (Park et al. 2023, PMID 37415914).
  - **Adult meta-analysis (41 RCTs, n = 53,235):** Small pooled effect (`Hedges' g = -0.317`, `p < 0.001`), but **extreme heterogeneity (`I² = 88.16%`) and GRADE very low certainty** (Mikola et al. 2023, PMID 35816192).
  - **Earlier review:** Sarris et al. (2016, PMID 27113121) noted positive adjunctive vitamin D signals with antidepressants, but predated VITAL-DEP and Park 2023 and contained no moclobemide trials.

### Safety & Physician/Pharmacist Discussion Only
For prescription moclobemide or OTC vitamin D3, all decisions belong strictly to **physician/pharmacist discussion** (no personal dosing advice):
1. **Status-guided use:** Measure baseline 25(OH)D to address true deficiency; avoid exceeding the NIH ODS adult Tolerable Upper Intake Level (**4,000 IU / 100 mcg/day**) without clinical monitoring.
2. **Hypercalcemia & cognition:** Excess vitamin D3—especially with **thiazide diuretics plus calcium** or renal impairment—can trigger hypercalcemia, worsening confusion or cognitive decline.
3. **Moclobemide precautions:** Review hepatic function, incompatible serotonergic agents or opioids (pethidine/dextropropoxyphene), and tyramine sensitivity above 900 mg/day (Bonnet 2003, PMID 12595913).

```json
{
  "id": "vitamin_d3_plus_moclobemide_late_life_depression_with_cognitive",
  "pair_a": "Vitamin D3",
  "pair_b": "Moclobemide (Late-Life Depression With Cognitive Decline)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Moclobémide (dépression tardive)",
  "name_en": "Vitamin D3 + Moclobemide (Late-Life Depression)",
  "subtitle_fr": "Aucune interaction pharmacologique établie ; absence de preuve de synergie spécifique chez le sujet âgé avec déclin cognitif.",
  "subtitle_en": "No established pharmacological interaction; specific clinical synergy remains unproven in older adults with cognitive decline.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune étude humaine directe n'identifie d'interaction pharmacocinétique ou pharmacodynamique entre la vitamine D3 (cholécalciférol) et le moclobémide (IMAO-A réversible). Sur le plan clinique, la vitamine D3 n'apporte pas de bénéfice antidépresseur démontré en prévention ni chez les sujets âgés (essais et méta-analyses récents non significatifs), et ne doit jamais être présentée comme une synergie établie avec le moclobémide. La correction d'une carence documentée peut rester pertinente pour la santé générale et osseuse, uniquement dans le cadre d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no direct human study identifies a pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and moclobemide (reversible MAO-A inhibitor). Clinically, vitamin D3 shows no proven antidepressant benefit for late-life prevention or in older adults overall (recent large RCT and meta-analysis are null), and it should not be presented as an established synergy with moclobemide. Correcting documented deficiency may still support general and bone health, strictly within physician or pharmacist supervision.",
  "mechanism_fr": "Le moclobémide est métabolisé par le foie (substrat principal du CYP2C19) et inhibe les CYP1A2, CYP2C19 et CYP2D6 ; même les polymorphismes du CYP2C19 ne nécessitent aucun ajustement selon les recommandations DPWG 2024. La vitamine D3 est activée par hydroxylation via CYP2R1/CYP27A1 puis CYP27B1 rénal et catabolisée par CYP24A1 (implication mineure de CYP3A4), sans inhibition ni induction cliniquement significative de CYP2C19, CYP2D6 ou CYP1A2 aux apports usuels. Aucun risque de chélation digestive, de syndrome sérotoninergique ou d'effet fromage (tyramine) n'est attendu. La vigilance concerne surtout le risque d'hypercalcémie lié à l'excès de vitamine D3 (ou à une co-prescription de thiazidiques et de calcium), pouvant aggraver confusion ou troubles cognitifs chez le sujet âgé.",
  "mechanism_en": "Moclobemide undergoes hepatic metabolism primarily via CYP2C19 and acts as an inhibitor of CYP1A2, CYP2C19, and CYP2D6; even CYP2C19 genetic variation requires no dose adjustment per the 2024 DPWG guideline. Vitamin D3 (cholecalciferol) is activated via CYP2R1/CYP27A1 and renal CYP27B1, and inactivated by CYP24A1 (with minor CYP3A4 involvement), without clinically meaningful modulation of CYP2C19, CYP2D6, or CYP1A2 at standard intakes. No gastrointestinal chelation, serotonin syndrome risk, or tyramine pressor potentiation is expected. The main physiological caveat is indirect: excess vitamin D3—especially alongside thiazide diuretics and calcium—can precipitate hypercalcemia, worsening confusion or cognitive symptoms in older adults.",
  "clinical_evidence_fr": "Aucun essai clinique n'a évalué l'association directe vitamine D3 + moclobémide. Pour le moclobémide seul, l'essai randomisé de Roth et al. (1996, n=694 patients âgés avec dépression et déclin cognitif, 400 mg/j pendant 42 jours) a montré une amélioration significative des scores HAM-D (p=0,001) et cognitifs SCAG (p=0,005 démence+dépression ; p=0,02 dépression majeure+déclin cognitif) sans réaction à la tyramine. Pour la vitamine D3, VITAL-DEP (Okereke et al., 2020, n=18 353, 2 000 UI/j, 5,3 ans) n'a pas réduit le risque dépressif (HR 0,97 ; IC95 % 0,87–1,09 ; p=0,62). La méta-analyse de Park et al. (2023, 7 ECR chez les ≥60 ans) est non significative (p=0,10 et p=0,25), tandis que Mikola et al. (2023, 41 ECR adultes) rapportent un effet modeste mais à très forte hétérogénéité (I²=88,16 %, certitude GRADE très faible).",
  "clinical_evidence_en": "No clinical trial directly evaluated vitamin D3 plus moclobemide. For moclobemide alone, Roth et al. (1996, n=694 elderly patients with depression and cognitive decline; 400 mg/day for 42 days) demonstrated significant HAM-D (p=0.001) and SCAG cognitive factor improvements (p=0.005 dementia+depression; p=0.02 MDE+cognitive decline) without tyramine reactions. For vitamin D3, VITAL-DEP (Okereke et al., 2020, n=18,353 adults ≥50 y; 2,000 IU/day, median 5.3 y) showed no reduction in depression risk (HR 0.97; 95% CI 0.87–1.09; p=0.62) or PHQ-8 change. Park et al. (2023, 7 RCTs in adults ≥60 y) found no significant benefit (p=0.10 pre-post; p=0.25 post-intervention). Mikola et al. (2023, 41 adult RCTs) noted a small pooled effect but extreme heterogeneity (I²=88.16%, GRADE very low certainty). Earlier adjunct reviews (Sarris 2016) predated these larger null geriatric datasets.",
  "guidance_fr": "Toute décision concernant le moclobémide (traitement sur ordonnance) ou l'ajout de vitamine D3 relève exclusivement d'une discussion avec le médecin prescripteur ou le pharmacien ; aucune recommandation posologique personnelle ne s'applique. En contexte gériatrique avec déclin cognitif, les cliniciens évaluent généralement la 25(OH)D avant de supplémenter afin de cibler une carence avérée sans dépasser la limite supérieure tolérable NIH ODS de 4 000 UI (100 µg)/j pour les adultes sains sans suivi spécifique. Ils vérifient aussi la fonction hépatique (moclobémide sensible à l'insuffisance hépatique), la fonction rénale, la calcémie et les co-médications (notamment diurétiques thiazidiques et calcium) ainsi que tout agent sérotoninergique ou opioïde incompatible avec un IMAO-A.",
  "guidance_en": "Any decision regarding moclobemide (a prescription antidepressant) or adding vitamin D3 belongs strictly to a discussion with the prescribing physician or pharmacist; no personal dosing advice is provided here. In older adults with cognitive decline, clinicians typically check baseline serum 25(OH)D to address documented deficiency while avoiding routine intakes above the NIH ODS Tolerable Upper Intake Level of 4,000 IU (100 mcg)/day for healthy adults without medical monitoring. They also review hepatic function (moclobemide clearance drops markedly in liver impairment), renal status, serum calcium, co-prescribed medications (especially thiazide diuretics plus calcium for hypercalcemia risk), and any serotonergic drugs or incompatible opioids.",
  "pmids": [
    "8837903",
    "32749491",
    "37415914",
    "35816192",
    "27113121",
    "23307906",
    "12595913",
    "38956296"
  ],
  "refs": [
    {
      "label": "Roth et al. 1996 - Moclobemide in elderly depression and cognitive decline (Br J Psychiatry)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8837903/"
    },
    {
      "label": "Okereke et al. 2020 - VITAL-DEP vitamin D3 RCT (JAMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32749491/"
    },
    {
      "label": "Park et al. 2023 - Vitamin D RCT meta-analysis in older adults (Front Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37415914/"
    },
    {
      "label": "Mikola et al. 2023 - Vitamin D and depressive symptoms meta-analysis (Crit Rev Food Sci Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35816192/"
    },
    {
      "label": "Robien et al. 2013 - Drug-vitamin D interactions systematic review (Nutr Clin Pract)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Beunk et al. 2024 - DPWG CYP2C19/moclobemide guideline (Eur J Hum Genet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38956296/"
    }
  ]
}
```