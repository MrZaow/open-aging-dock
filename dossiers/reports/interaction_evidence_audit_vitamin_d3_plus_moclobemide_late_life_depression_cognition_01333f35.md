<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_moclobemide_late_life_depression_cognition | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Moclobemide (Late-Life Depression & Cognition)

### Classification
- **Verdict / Interaction Type:** `NEUTRAL`
- **Severity:** `1 / 4` (no established pharmacokinetic or clinical adverse interaction)
- **Clinical Scope:** OTC×Rx pairing — **physician/pharmacist discussion only** for any supplementation or medication adjustment alongside prescription moclobemide.

### 1. Direct Human Evidence
A targeted NCBI PubMed query for `(cholecalciferol OR "vitamin D" OR "vitamin D3") AND moclobemide` returned **0 hits** — no randomized controlled trials, observational cohorts, DDI studies, or case reports evaluate this combination directly.

### 2. Pharmacokinetic Assessment
- **Moclobemide (RIMA):** Metabolized mainly via **CYP2C19** and inhibits **CYP1A2, CYP2C19, and CYP2D6**, though relatively few clinically important drug interactions are reported (Bonnet 2003, PMID 12595913). The **DPWG 2024 guideline** (Beunk et al., PMID 38956296) notes a gene-drug interaction with CYP2C19 but concludes **no therapy adjustment is required** because no clinical impact on efficacy or adverse effects has been shown. Near-100% oral bioavailability at steady state, short half-life (~24 h switching window), no renal dose adjustment, and caution in severe hepatic impairment (PMID 12595913).
- **Vitamin D3 (Cholecalciferol):** Activated via **CYP2R1/CYP27A1** and **CYP27B1**, catabolized partly by **CYP3A4**, and capable of inducing **CYP3A4/CYP3A5** transcription (largely intestinal, tissue-specific) through VDR/RXRα (Qin & Wang 2019, PMID 31867158).
- **PK Conclusion:** No clinically meaningful CYP overlap links vitamin D3 and moclobemide.

### 3. Pharmacodynamic Evidence — Depression, Cognition & Safety
- **Moclobemide in older adults:** In an international double-blind RCT of 694 elderly patients with dementia plus depression (n=511) or major depression plus cognitive decline (n=183), moclobemide 400 mg/day for 42 days improved HAM-D (*P*=0.001 in both groups) and SCAG Factor 1 cognition (*P*=0.005 and *P*=0.02), with no cognitive decline, good/excellent tolerance in 88% (vs 92% placebo), and no tyramine reactions without dietary restriction (Roth et al. 1996, PMID 8837903). At 300–600 mg/day, tyramine risk is negligible, rising potentially above 900 mg/day (PMID 12595913).
- **Vitamin D3 — Depression:**
  - *VITAL-DEP* (Okereke et al. 2020, PMID 32749491; n=18,353 ≥50 y, 2,000 IU/day, 5.3 y): null for depression prevention (HR 0.97, 95% CI 0.87–1.09, *P*=0.62; PHQ-8 MD 0.01).
  - *D-Health* (Rahman et al. 2023, PMID 36462182; n=21,315, 60–84 y, monthly D3): overall null (PHQ-9 MD 0.02; antidepressant initiation HR 1.04). An exploratory subgroup taking antidepressants at baseline showed slight PHQ-9 improvement (MD −0.25, 95% CI −0.49 to −0.01, *p*-interaction=0.02).
  - *Meta-analysis* (Ghaemi et al. 2024, PMID 39552387; 31 RCTs, n=24,189): modest symptom reduction (SMD −0.32 per 1,000 IU/day; GRADE moderate), driven by trials ≤24 weeks; >52-week trials were null (SMD 0.14).
- **Vitamin D3 — Cognition:** *SYNERGIC* (Montero-Odasso et al. 2023, PMID 37471089; n=175 MCI, 10,000 IU ×3/wk, 20 wk) found **no significant vitamin D effect** on ADAS-Cog-13. A 2026 meta-analysis of 9 RCTs ≥60 y (Behrouzi et al., PMID 42100929) reported gains in global cognition (SMD 0.66), language (1.29), working memory (1.58), and visuospatial function (0.31), but not executive function, attention, or perceptual speed.
- **Mechanism & Safety Ceiling:** Proposed *TPH2* activation (Patrick & Ames 2015, PMID 25713056) and preclinical vascular MAO-A downregulation in diabetic rat aortas (Sturza et al. 2019, PMID 30167938) do not establish clinical synergy or serotonin syndrome risk. Classic serotonin syndrome cautions with moclobemide involve SSRIs, clomipramine, or opioids like pethidine/dextropropoxyphene (PMID 12595913). EFSA NDA Panel (2023, PMID 37560437) sets the adult vitamin D UL at **100 µg/day (4,000 IU/day) VDE** based on persistent hypercalciuria (LOAEL 250 µg/day, UF 2.5).

### 4. Practical Guidance (Discussion Only)
Review any vitamin D3 supplementation with the **prescribing physician or pharmacist**. In patients on moclobemide, vitamin D3 targets documented deficiency and musculoskeletal health rather than unproven mood or cognitive synergy, keeping total intake within the EFSA UL (100 µg/day = 4,000 IU/day) and monitoring concurrent serotonergic agents, calcium/thiazide co-medications, and hepatic status.

```json
{
  "id": "vitamin_d3_plus_moclobemide_late_life_depression_cognition",
  "pair_a": "Vitamin D3",
  "pair_b": "Moclobemide (Late-Life Depression & Cognition)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Moclobémide (dépression du sujet âgé et cognition)",
  "name_en": "Vitamin D3 + Moclobemide (Late-Life Depression & Cognition)",
  "subtitle_fr": "Aucune interaction pharmacocinétique documentée ; synergie clinique directe non démontrée chez le sujet âgé (avis médical requis).",
  "subtitle_en": "No documented pharmacokinetic interaction; direct clinical synergy in late-life depression or cognition remains unproven (physician oversight).",
  "verdict_fr": "Verdict NEUTRE (sévérité 1/4). Aucune étude clinique humaine ni aucun cas rapporté ne documente d'interaction pharmacocinétique ou de toxicité additive directe entre la vitamine D3 (cholécalciférol) et le moclobémide, inhibiteur réversible de la MAO-A (RIMA). Aux apports nutritionnels usuels, la co-administration ne présente pas de signal d'alerte pharmacologique connu. Toutefois, aucune synergie clinique propre à ce duo n'a été démontrée pour la dépression tardive ou la cognition, et tout ajout au traitement prescrit relève d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "NEUTRAL verdict (severity 1/4). No human clinical trial or case report documents a pharmacokinetic interaction or direct additive toxicity between vitamin D3 (cholecalciferol) and moclobemide, a reversible MAO-A inhibitor (RIMA). At standard nutritional intakes, co-administration shows no known pharmacological safety signal. However, no clinical synergy specific to this pairing has been established for late-life depression or cognition, and any supplementation alongside this prescription antidepressant should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le moclobémide est métabolisé principalement par le CYP2C19 (sans ajustement thérapeutique requis selon la recommandation DPWG 2024) et agit comme inhibiteur des CYP1A2, CYP2C19 et CYP2D6. La vitamine D3 est activée via CYP2R1/CYP27A1 et CYP27B1, catabolisée notamment par CYP3A4 et peut induire la transcription de CYP3A4/5 via le récepteur VDR/RXRα. Ces voies enzymatiques ne se chevauchent donc pas de façon cliniquement significative. Sur le plan pharmacodynamique, l'hormone D active module théoriquement la synthèse cérébrale de sérotonine via TPH2 (données mécanistiques), mais sans entraîner le blocage de recapture à l'origine du syndrome sérotoninergique rarement observé avec les ISRS, la clomipramine ou certains opioïdes associés au moclobémide.",
  "mechanism_en": "Moclobemide is primarily metabolized via CYP2C19 (with DPWG 2024 concluding no dose adjustment is needed for CYP2C19 variation) and inhibits CYP1A2, CYP2C19, and CYP2D6. Vitamin D3 is activated by CYP2R1/CYP27A1 and CYP27B1, inactivated partly via CYP3A4, and can induce CYP3A4/5 transcription via VDR/RXRα. These metabolic pathways show no clinically meaningful overlap, making a CYP-mediated drug interaction unlikely. Pharmacodynamically, active vitamin D hormone is hypothesized to modulate central serotonin synthesis via TPH2 transcription (preclinical/mechanistic data), without causing the synaptic reuptake blockade behind the rare serotonin syndrome seen when moclobemide is combined with SSRIs, clomipramine, or certain opioids.",
  "clinical_evidence_fr": "La recherche PubMed directe (vitamine D3 + moclobémide) ne retrouve aucun essai clinique ni cas d'interaction. Le moclobémide (400 mg/j, 42 jours) a amélioré la dépression et le facteur cognitif SCAG-1 chez 694 patients âgés (Roth 1996, P=0,001 et P=0,005–0,02), avec bonne tolérance (88 % vs 92 % placebo) et sans réaction à la tyramine. Pour la vitamine D3, VITAL-DEP (n=18 353, 2 000 UI/j, 5,3 ans) est neutre sur la prévention dépressive (HR=0,97). D-Health (n=21 315) est globalement neutre (différence PHQ-9 : 0,02), mais suggère un modeste signal exploratoire chez les sujets déjà sous antidépresseur (−0,25 ; p-interaction=0,02). Une méta-analyse de 31 essais (Ghaemi 2024) rapporte une baisse modérée des symptômes dépressifs à court terme (≤24 sem.), tandis que SYNERGIC (n=175, troubles cognitifs légers) est négatif sur l'ADAS-Cog-13.",
  "clinical_evidence_en": "Direct PubMed searches for vitamin D3 plus moclobemide return zero clinical trials or interaction reports. In 694 older adults with depression and cognitive decline or dementia, moclobemide (400 mg/day, 42 days) improved HAM-D (P=0.001) and SCAG Factor 1 cognition (P=0.005–0.02) with good tolerance (88% vs 92% placebo) and no tyramine reactions (Roth 1996). For vitamin D3, VITAL-DEP (n=18,353, 2,000 IU/day, 5.3 years) was null for depression prevention (HR 0.97, 95% CI 0.87–1.09). D-Health (n=21,315) was overall null (PHQ-9 MD 0.02), though an exploratory subgroup on baseline antidepressants showed a small PHQ-9 improvement (MD −0.25, p-interaction=0.02). A 31-RCT meta-analysis (Ghaemi 2024) found modest short-term mood gains (≤24 weeks), whereas SYNERGIC (n=175, MCI) found no cognitive benefit on ADAS-Cog-13.",
  "guidance_fr": "Approche réservée à la discussion avec le médecin prescripteur ou le pharmacien (aucune prescription ni posologie personnalisée). En pratique gériatrique, la supplémentation en vitamine D3 s'envisage avant tout pour corriger une carence documentée (25(OH)D) et préserver la santé musculo-squelettique, sans en attendre un effet antidépresseur ou procognitif démontré en association au moclobémide. Respecter la limite supérieure de sécurité EFSA 2023 chez l'adulte (100 µg/j, soit 4 000 UI/j d'équivalents vitamine D) afin d'éviter hypercalciurie et hypercalcémie. Vérifier l'ensemble de la polymédication (autres agents sérotoninergiques, diurétiques thiazidiques, calcium) ainsi que la fonction hépatique et rénale.",
  "guidance_en": "Frame solely for discussion with the prescribing physician or pharmacist (no personal dosing advice). In geriatric care, vitamin D3 supplementation is primarily guided by documented 25(OH)D deficiency and musculoskeletal health rather than unproven antidepressant or cognitive synergy with moclobemide. Keep total intake within the EFSA 2023 adult tolerable upper intake level of 100 µg/day (4,000 IU/day vitamin D equivalents) to avoid persistent hypercalciuria and hypercalcemia. Review the full medication list with the clinician or pharmacist, especially other serotonergic agents, thiazide diuretics, or calcium supplements, alongside hepatic function (relevant to moclobemide) and renal/calcium status.",
  "pmids": [
    "8837903",
    "12595913",
    "38956296",
    "32749491",
    "36462182",
    "39552387",
    "37471089",
    "37560437"
  ],
  "refs": [
    {
      "label": "Roth et al. 1996 — Moclobemide in Elderly Depression & Cognitive Decline (Br J Psychiatry)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8837903/"
    },
    {
      "label": "Bonnet 2003 — Moclobemide Therapeutic Use & PK Review (CNS Drug Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12595913/"
    },
    {
      "label": "Beunk et al. 2024 — DPWG Guideline CYP2C19 & Moclobemide (Eur J Hum Genet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38956296/"
    },
    {
      "label": "Okereke et al. 2020 — VITAL-DEP Vitamin D3 Late-Life Depression RCT (JAMA)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32749491/"
    },
    {
      "label": "Rahman et al. 2023 — D-Health Vitamin D3 Depression in Older Adults (Int J Geriatr Psychiatry)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36462182/"
    },
    {
      "label": "EFSA NDA Panel 2023 — Tolerable Upper Intake Level for Vitamin D (EFSA J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```