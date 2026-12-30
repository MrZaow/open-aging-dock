<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_hydralazine_isosorbide_dinitrate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict & Classification: NEUTRAL (Severity 1/4)

No direct pharmacokinetic (PK) or pharmacodynamic (PD) interaction is documented between over-the-counter **vitamin D3 (cholecalciferol)** and prescription **hydralazine + isosorbide dinitrate (H-ISDN)**, and regulatory labeling for the fixed-dose combination (BiDil) lists no cholecalciferol interaction. At the same time, **no clinical synergy** has been established for this co-therapy. A disease-context caveat applies: because H-ISDN is prescribed primarily in advanced heart failure with reduced ejection fraction (HFrEF), trial safety signals from long-term high-dose vitamin D3 in advanced HF warrant physician or pharmacist oversight.

### Pharmacokinetic Assessment
- **Hydralazine (PMID 40974042):** The 2025 CPIC guideline confirms that hydralazine is inactivated primarily by polymorphic phase II **N-acetyltransferase 2 (NAT2)**. Poor metabolizers experience elevated systemic exposure and increased risk of drug-induced systemic lupus erythematosus. No evidence indicates that cholecalciferol inhibits or induces NAT2.
- **Isosorbide dinitrate (PMID 4017416):** ISDN exhibits high total plasma clearance (136 L/h, indicating hepatic and extrahepatic denitration), ~29% oral/sublingual bioavailability, and a terminal half-life of ~48–55 minutes, generating active metabolites IS-5-MN (t1/2 4.33 h) and IS-2-MN (t1/2 1.83 h). No evidence indicates that vitamin D3 interferes with organic nitrate denitration or absorption.
- **Conclusion:** Non-overlapping metabolic and elimination pathways argue against clinically relevant PK interference.

### Pharmacodynamic & Mechanistic Context
- **Blood pressure / hypotension risk (PMID 25801871):** In the Styrian Vitamin D Hypertension Trial (2,800 IU/day for 8 weeks, n = 200; 188 completed), mean 24-hour systolic BP changed by -0.4 mm Hg (95% CI -2.8 to 1.9; p = 0.712), arguing against meaningful additive acute hypotension alongside H-ISDN. By contrast, BiDil labeling highlights severe hypotensive contraindications with PDE5 inhibitors and soluble guanylate cyclase stimulators (riociguat).
- **Nitric oxide (NO) pathway (PMID 32857616):** Oral vitamin D (2,000 IU/day for 4 weeks) improved NO-mediated cutaneous microvascular dilation in young healthy African American adults (p ≤ 0.04; not in European Americans, p ≥ 0.41). While conceptually aligned with H-ISDN's NO-enhancing rationale, this small healthy-volunteer surrogate study does **not** prove clinical synergy in HFrEF.

### Human Clinical Evidence
- **Direct pair data:** Live PubMed searches found **0** clinical studies combining vitamin D3 and isosorbide dinitrate and no relevant interaction study combining vitamin D3 and hydralazine.
- **Pivotal H-ISDN evidence (PMID 15533851, A-HeFT):** Fixed-dose ISDN + hydralazine added to standard therapy in 1,050 Black patients with advanced HF reduced mortality (6.2% vs 10.2%, p = 0.02; HR 0.57) and first HF hospitalization (16.4% vs 22.4%, p = 0.001).
- **Vitamin D3 in HF trials:**
  - **VINDICATE (PMID 27058906):** 4,000 IU/day cholecalciferol for 1 year in 229 vitamin D-deficient LVSD HF patients improved LVEF (+6.07%, p < 0.0001) and reduced LV dimensions, without improving 6-minute walk distance.
  - **EVITA (PMID 28498942):** 4,000 IU/day for 3 years in 400 advanced HF patients (25(OH)D < 75 nmol/L) showed **no mortality reduction** (19.6% vs 17.9%; HR 1.09, p = 0.726), a **higher need for mechanical circulatory support implants** (15.4% vs 9.0%; HR 1.96, 95% CI 1.04–3.66; p = 0.031), and numerically higher hypercalcemia (6.2% vs 3.1%, p = 0.192).
  - **Meta-analysis (PMID 31032644):** Across chronic HF RCTs, vitamin D improved QoL (WMD 6.75) and CRP (SMD -0.41), with **neutral mortality** (RR 1.11, p = 0.53) and ΔLVEF improvement restricted to non-calcium-supplemented subgroups; higher adverse-event rates were flagged in trials achieving elevated vitamin D levels.

### Clinical Discussion Points (Physician / Pharmacist Only)
This audit is strictly informational and does not provide personal dosing instructions. Patients prescribed H-ISDN should consult their physician or pharmacist before taking vitamin D3—especially at sustained high doses—to evaluate 25(OH)D status, serum calcium, renal function, and concomitant agents affecting calcium balance (such as thiazide diuretics or calcium supplements). Unsupervised long-term high-dose supplementation should be avoided in advanced HF given EVITA's safety signal.

```json
{
  "id": "vitamin_d3_plus_hydralazine_isosorbide_dinitrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Hydralazine + Isosorbide Dinitrate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Hydralazine / Dinitrate d'isosorbide",
  "name_en": "Vitamin D3 + Hydralazine / Isosorbide Dinitrate",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou pharmacodynamique directe établie ; prudence de contexte pour les fortes doses dans l'insuffisance cardiaque avancée.",
  "subtitle_en": "No direct pharmacokinetic or pharmacodynamic interaction established; disease-context caution applies to high doses in advanced heart failure.",
  "verdict_fr": "Neutre sur le plan médicamenteux direct (sévérité 1/4) : aucun essai clinique humain ni aucune notice réglementaire ne documente d'interaction directe entre le cholécalciférol (vitamine D3) et l'association hydralazine + dinitrate d'isosorbide (H-ISDN). Aucune synergie clinique n'a été prouvée non plus. Toutefois, chez les patients en insuffisance cardiaque avancée — population cible du H-ISDN — les essais évaluant une forte dose au long cours (4 000 UI/jour) invitent à la retenue et imposent un avis médical avant toute supplémentation soutenue.",
  "verdict_en": "Neutral for direct drug-drug interaction (severity 1/4): neither human clinical trials nor regulatory labeling document a direct interaction between cholecalciferol (vitamin D3) and hydralazine + isosorbide dinitrate (H-ISDN). No clinical synergy has been proven either. However, in patients with advanced heart failure — the primary H-ISDN indication — trials of sustained high-dose vitamin D3 (4,000 IU/day) show safety signals warranting medical review before long-term or high-dose supplementation.",
  "mechanism_fr": "Les voies métaboliques sont distinctes. L'hydralazine est principalement inactivée par acétylation hépatique via NAT2 (recommandation CPIC 2025), dont le phénotype module l'exposition et le risque de lupus induit. Le dinitrate d'isosorbide subit une dénitration hépatique et extrahépatique rapide en mononitrates actifs (IS-5-MN et IS-2-MN), sans passer par la voie de la vitamine D. Aucune donnée n'indique que le cholécalciférol inhibe ou induit NAT2 ou la bioactivation des nitrates, et il ne montre pas d'effet hypotenseur aigu significatif en essai contrôlé. Si la vitamine D peut moduler le tonus microvasculaire dépendant du monoxyde d'azote (NO) chez l'adulte sain, aucune potentialisation hémodynamique avec le H-ISDN n'est démontrée.",
  "mechanism_en": "Metabolic pathways are distinct. Hydralazine is predominantly inactivated via phase II N-acetyltransferase 2 (NAT2; CPIC 2025 guideline), whose phenotype governs drug exposure and drug-induced lupus risk. Isosorbide dinitrate undergoes rapid hepatic and extrahepatic denitration into active mononitrates (IS-5-MN and IS-2-MN), independent of vitamin D handling. No evidence indicates that cholecalciferol inhibits or induces NAT2 or nitrate bioactivation, and it showed no meaningful acute blood-pressure-lowering effect in controlled hypertension testing. Although vitamin D can enhance nitric oxide-mediated microvascular dilation in healthy volunteers, no hemodynamic potentiation with H-ISDN has been demonstrated.",
  "clinical_evidence_fr": "La recherche PubMed directe retrouve 0 essai clinique combinant vitamine D3 et dinitrate d'isosorbide, et aucune étude pertinente avec l'hydralazine. L'efficacité du H-ISDN repose sur A-HeFT (n = 1 050 patients noirs avec insuffisance cardiaque avancée ; mortalité 6,2 % vs 10,2 %, p = 0,02). Sur le versant vitamine D3 dans l'insuffisance cardiaque, VINDICATE (4 000 UI/j, 1 an, n = 229) a amélioré la FEVG (+6,07 %) sans gain au test de marche de 6 min, mais EVITA (4 000 UI/j, 3 ans, n = 400) n'a montré aucun bénéfice de mortalité (HR 1,09 ; p = 0,726) avec davantage d'implantations d'assistance circulatoire mécanique (15,4 % vs 9,0 % ; HR 1,96 ; p = 0,031) et plus d'hypercalcémies (6,2 % vs 3,1 %, p = 0,192). L'essai Styrian (2 800 UI/j, 8 sem.) était neutre sur la PA 24 h (-0,4 mmHg, p = 0,712). Une méta-analyse (2019) confirme l'absence de gain de mortalité (RR 1,11).",
  "clinical_evidence_en": "Direct PubMed searches yield 0 clinical trials combining vitamin D3 with isosorbide dinitrate and no relevant interaction study with hydralazine. H-ISDN efficacy rests on A-HeFT (n = 1,050 Black patients with advanced HF; mortality 6.2% vs 10.2%, p = 0.02). For vitamin D3 in HF, VINDICATE (4,000 IU/day, 1 year, n = 229) improved LVEF (+6.07%) without changing 6-minute walk distance, whereas EVITA (4,000 IU/day, 3 years, n = 400) showed no mortality benefit (HR 1.09; p = 0.726), increased mechanical circulatory support implants (15.4% vs 9.0%; HR 1.96; p = 0.031), and numerically more hypercalcemia (6.2% vs 3.1%, p = 0.192). The Styrian RCT (2,800 IU/day, 8 weeks) found no 24-hour systolic BP drop (-0.4 mm Hg, p = 0.712). A 2019 CHF meta-analysis confirmed neutral mortality (RR 1.11).",
  "guidance_fr": "Association à discuter avec le médecin ou le pharmacien (aucune adaptation posologique personnelle). La vitamine D3 ne figure pas parmi les interactions du H-ISDN (contrairement aux inhibiteurs de la PDE5 et au riociguat, contre-indiqués pour hypotension sévère). Avant de débuter ou poursuivre du cholécalciférol sous H-ISDN, faire vérifier la 25(OH)D, la calcémie, la fonction rénale et les co-médications à risque d'hypercalcémie (ex. diurétiques thiazidiques ou suppléments calciques). Éviter toute supplémentation prolongée à forte dose en automédication en cas d'insuffisance cardiaque avancée, au vu du signal observé dans EVITA. Signaler tout symptôme évocateur d'hypotension, d'hypercalcémie ou de lupus induit par l'hydralazine.",
  "guidance_en": "Discuss this combination with your physician or pharmacist (not personal dosing advice). Vitamin D3 is not listed as an H-ISDN interaction (unlike PDE5 inhibitors and riociguat, which are contraindicated due to severe hypotension). Before starting or continuing cholecalciferol alongside H-ISDN, review baseline 25(OH)D, serum calcium, renal function, and concomitant drugs that affect calcium balance (e.g., thiazide diuretics or calcium supplements). Avoid unsupervised long-term high-dose vitamin D3 in advanced heart failure given the EVITA trial safety signal, and report symptoms of hypotension, hypercalcemia, or hydralazine-associated lupus.",
  "pmids": [
    "15533851",
    "28498942",
    "27058906",
    "31032644",
    "25801871",
    "32857616",
    "40974042",
    "4017416"
  ],
  "refs": [
    {
      "label": "DailyMed BiDil (Isosorbide Dinitrate / Hydralazine HCl) Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=25c8cc38-6f68-45d3-832f-a9cb57aa7533"
    },
    {
      "label": "EVITA Trial: Vitamin D 4000 IU in HF (Eur Heart J 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28498942/"
    },
    {
      "label": "VINDICATE Study: Cholecalciferol in HF (JACC 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27058906/"
    },
    {
      "label": "A-HeFT Trial: ISDN + Hydralazine in HF (NEJM 2004)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15533851/"
    },
    {
      "label": "CPIC Guideline: NAT2 Genotype & Hydralazine (CPT 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40974042/"
    },
    {
      "label": "Wang et al.: Vitamin D in Chronic HF Meta-analysis (2019)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31032644/"
    }
  ]
}
```