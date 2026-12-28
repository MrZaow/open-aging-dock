<!-- task_key=supplement_evidence_audit:5_htp | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 (Preliminary Pilot Evidence & Safety Caveats)

5-Hydroxytryptophan (5-HTP) is the direct metabolic intermediate between L-tryptophan and serotonin (5-HT), bypassing tryptophan hydroxylase. Sold OTC mainly from *Griffonia simplicifolia* seeds, it is marketed for mood, sleep, cognition, and satiety. No human trials demonstrate geroprotection, biological age slowing, or healthspan extension.

### 1. Human Clinical Evidence vs. Study Quality
- **Depression:** Javelle et al. (2020, *Nutr Rev*, PMID `31504850`) reviewed 13 studies and meta-analyzed 7, reporting a 0.65 remission rate (95% CI 0.55–0.78) and Hedges' *g* = 1.11 (0.53–1.69). Heterogeneity was high (I² = 76%, τ² = 0.379) and OHAT grading flagged weak designs with few placebo arms. Earlier, Shaw et al. (2002, *Cochrane Database Syst Rev*, PMID `11869656`) screened 108 trials and retained only 2 (n = 64 pooled with L-tryptophan; Peto OR 4.10, 95% CI 1.28–13.15), judging evidence insufficient to be conclusive.
- **Older Adults (Sleep, Microbiota, Cognition, Mood):** Two papers share the **same** single-blind 12-week parallel RCT in Singapore (n = 30, age 66 ± 3 y, 100 mg/day 5-HTP vs no supplementation — no placebo arm; NCT04078724):
  - *Sutanto et al. (2024, Clin Nutr, PMID `38309227`):* Raised serum serotonin and improved a sleep metric in poor sleepers (PSQI GSS > 5; abstract ΔSL −2.80 ± 1.10 min, p = 0.005) plus Simpson gut diversity (0.037 ± 0.032 vs −0.007 ± 0.022, p_interaction = 0.013).
  - *Li et al. (2025, Nutrients, PMID `40944161`):* Modest MoCA rise (26.6 ± 1.4 → 27.6 ± 1.4, p < 0.05) and GDS reduction (1.2 ± 1.7 → 0.7 ± 1.2 at wk 8, p < 0.05); no effects on anxiety (GAI) or Aβ40/Aβ42/GABA. Authors warn larger, longer trials are needed.
- **Parkinson's RBD & Fibromyalgia:** In a 4-week double-blind placebo-controlled crossover RCT (n = 18, 50 mg/day; Meloni et al., 2022, *Sleep Breath*, PMID `34403081`), 5-HTP raised stage REM % without worsening RBD episodes and improved UPDRS Part II, though RBD frequency and CGI improved with both 5-HTP and placebo. An older fibromyalgia RCT (n = 50; Caruso et al., 1990, *J Int Med Res*, PMID `2193835`) showed symptom gains with mild side effects, without modern replication.
- **EU Claims:** EFSA NDA panels found no cause-and-effect link for mood/attention (2009) or satiety/energy intake (2011); no EU health claims are authorized.

### 2. Oral Bioavailability, First-Pass Metabolism & Delivery Forms
Oral 5-HTP is rapidly absorbed but undergoes extensive gut and liver first-pass decarboxylation via AADC into peripheral serotonin, which cannot cross the blood-brain barrier and causes GI distress.
- **Human PK (+ carbidopa):** Westenberg et al. (1982, *Psychiatry Res*, PMID `6187038`) reported 48% ± 15% oral bioavailability, half-life 2.2–7.4 h, clearance 0.10–0.23 L/kg/h, and double plasma peaks; carbidopa lowered 5-HIAA AUC.
- **Tolerability:** Smarius et al. (2008, *J Psychopharmacol*, PMID `18308795`, n = 15 healthy males, 100–300 mg + carbidopa) found mean oral clearance 28 L/h (CV 31%) and nausea/vomiting dropouts of **6.6% (100 mg)** to **45.5% (300 mg)**.
- **Slow-Release (SR):** Mouse proof-of-concept (Jacobsen et al., 2019, *Neuropsychopharmacology*, PMID `31035282`) shows SR blunts spikes while sustaining brain 5-HT; clinical SR 5-HTP is not an established OTC standard.

### 3. Safety, Upper Limits, LiverTox, Contaminants & Interactions
- **Upper Limits & EU Status:** No formal UL from EFSA or NIH. MedlinePlus lists ≤400 mg/day orally for ≤1 year as possibly safe in adults; pregnancy/lactation safety is unestablished. Isolated 5-HTP faces EU Novel Food limits, and *Griffonia simplicifolia* is banned in Belgian supplements.
- **LiverTox:** No dedicated NIH LiverTox monograph exists (no established intrinsic DILI pattern), though poorly regulated botanicals carry adulteration risks.
- **Peak X / EMS:** Klarskov et al. (2003, *J Rheumatol*, PMID `12508395`) identified "Peak X1" in EMS-linked 5-HTP and **6 OTC samples** (0.5%–10.3% of case levels) as 4,5-tryptophan-dione (Trp-4,5D), a putative neurotoxin.
- **Interactions:** High **serotonin syndrome** risk with SSRIs, SNRIs, MAOIs, TCAs, triptans, tramadol, St. John's wort, or SAMe. Stop ≥2 weeks before surgery.

### Bottom Line
**TIER_3**: preliminary human pilot signals exist for mood, sleep stability, and global cognition, but weak trial controls, small samples, lack of aging endpoints, GI intolerance, Peak X risks, and serious serotonergic interactions weigh against routine OTC anti-aging use.

```json
{
  "id": "5_htp",
  "tier": 3,
  "category": "brain",
  "name_fr": "5-HTP (5-hydroxytryptophane)",
  "name_en": "5-HTP (5-Hydroxytryptophan)",
  "subtitle_fr": "Précurseur direct de la sérotonine : signaux cliniques pilotes (sommeil, humeur), mais preuves fragiles et risques sérotoninergiques.",
  "subtitle_en": "Direct serotonin precursor: preliminary pilot signals (sleep, mood), yet fragile trial quality and serotonergic safety risks.",
  "verdict_fr": "Palier 3 (preuves préliminaires) : le 5-HTP augmente la sérotonine circulante et montre des signaux favorables dans de petits essais pilotes (dépression, sommeil des seniors, troubles du sommeil paradoxal dans Parkinson, fibromyalgie). Toutefois, l'hétérogénéité méthodologique, l'absence fréquente de bras placebo et l'absence d'allégation santé autorisée par l'EFSA empêchent toute recommandation anti-âge solide.",
  "verdict_en": "Tier 3 (preliminary evidence): 5-HTP raises circulating serotonin and shows favorable signals in small pilot trials (depression, older-adult sleep, Parkinson's RBD, fibromyalgia). However, severe heterogeneity, frequent lack of placebo controls, small cohorts, and rejected EFSA health claims preclude any robust longevity or clinical recommendation.",
  "profile_fr": "Le 5-HTP est l'intermédiaire métabolique direct entre le L-tryptophane et la sérotonine (5-HT), elle-même précurseur de la mélatonine. Contrairement au tryptophane, il contourne l'étape limitante de la tryptophane hydroxylase. Commercialisé surtout à partir de graines de Griffonia simplicifolia, il est promu pour l'humeur, le sommeil et la satiété. Aucune donnée humaine ne démontre d'effet géroprotecteur ou de prolongation de la longévité en bonne santé.",
  "profile_en": "5-HTP is the direct metabolic intermediate between L-tryptophan and serotonin (5-HT), which in turn converts to melatonin. Unlike tryptophan, it bypasses the rate-limiting tryptophan hydroxylase step. Sold OTC mainly from Griffonia simplicifolia seeds, it is marketed for mood, sleep, and satiety. No human trials demonstrate geroprotection, slowing of biological aging, or healthspan extension.",
  "dose_form_fr": "Les essais pilotes chez l'adulte et le senior utilisent généralement 50 à 100 mg/jour (jusqu'à 300 mg/j en dépression ou fibromyalgie à court terme). En raison de la demi-vie courte (2,2–7,4 h) et des nausées liées aux pics plasmatiques, les formes à libération immédiate sont mal tolérées à haute dose. Les formes à libération prolongée restent surtout précliniques (souris, 2019). Privilégier un extrait standardisé testé contre les contaminants (Peak X / Trp-4,5D), si utilisé sous avis médical.",
  "dose_form_en": "Pilot trials in adults and older adults typically use 50–100 mg/day (occasionally up to 300 mg/day short-term in depression or fibromyalgia). Because of rapid absorption, a short half-life (2.2–7.4 h), and dose-dependent nausea tied to plasma spikes, high-dose immediate-release capsules are poorly tolerated. Slow-release 5-HTP remains mainly preclinical (mouse proof-of-concept, 2019). Any medical use warrants batch-tested extracts screened for Peak X (Trp-4,5D).",
  "safety_fr": "Aucune limite supérieure (UL) n'est fixée par l'EFSA ni le NIH (MedlinePlus cite jusqu'à 400 mg/j sur 1 an comme « possiblement sûr »). Risque majeur de syndrome sérotoninergique avec ISRS, IRSN, IMAO, tricycliques, triptans, tramadol, millepertuis ou SAMe. Arrêt conseillé 2 semaines avant chirurgie. Nausées/vomissements fréquents (45,5 % d'abandons à 300 mg + carbidopa). Impureté neurotoxique potentielle « Peak X » (Trp-4,5D) détectée dans 6 échantillons OTC analysés (Klarskov, 2003). En UE, les extraits isolés relèvent des nouveaux aliments ; Griffonia est interdit en Belgique.",
  "safety_en": "No formal upper limit (UL) is established by EFSA or NIH (MedlinePlus lists up to 400 mg/day for up to 1 year as possibly safe). Major risk of serotonin syndrome with SSRIs, SNRIs, MAOIs, TCAs, triptans, tramadol, St. John's wort, or SAMe; discontinue 2 weeks before surgery. Dose-limiting nausea/vomiting caused 45.5% dropout at 300 mg with carbidopa. Contaminant 'Peak X' (Trp-4,5D), a putative neurotoxin, was found in 6 OTC samples (Klarskov, 2003). Isolated 5-HTP faces EU Novel Food limits; Griffonia is banned in Belgium.",
  "human_evidence_fr": "En dépression, la méta-analyse Javelle 2020 (13 études, 7 méta-analysées) rapporte une rémission de 65 % (IC95 % 0,55–0,78) et g = 1,11 (0,53–1,69), mais avec forte hétérogénéité (I² = 76 %) et biais élevés (peu de placebo). La revue Cochrane 2002 n'a retenu que 2 essais sur 108 (n = 64, 5-HTP/tryptophane combinés), jugeant la qualité insuffisante pour conclure. Chez les seniors (66 ± 3 ans, 100 mg/j, 12 sem., n = 30, simple insu sans placebo), la même cohorte montre des gains modestes de sommeil chez les mauvais dormeurs (ΔSL −2,80 min, p = 0,005 ; diversité microbienne p = 0,013), de MoCA (+1,0 point, p < 0,05) et de GDS. Dans Parkinson (n = 18, 50 mg/j, 4 sem.), le sommeil paradoxal augmente sans aggravation des épisodes RBD.",
  "human_evidence_en": "In depression, Javelle 2020 (13 studies, 7 meta-analyzed) reported 65% remission (95% CI 0.55–0.78) and Hedges' g = 1.11 (0.53–1.69), yet with high heterogeneity (I² = 76%) and OHAT risk of bias (few placebo controls). Cochrane 2002 kept only 2 of 108 trials (n = 64, pooled with L-tryptophan), deeming evidence inconclusive. In older adults (66 ± 3 y, 100 mg/d, 12 wk, n = 30, single-blind, no placebo), the same cohort reported modest gains in poor sleepers (ΔSL −2.80 min, p = 0.005; gut diversity p = 0.013), MoCA (+1.0 pt, p < 0.05), and GDS, with no anxiety effect. A 4-week Parkinson's RBD crossover RCT (n = 18, 50 mg/d) increased REM sleep percentage without worsening RBD episodes.",
  "pk_liver_fr": "Absorption orale rapide, mais forte décarboxylation périphérique intestinale et hépatique par l'AADC en sérotonine (qui ne traverse pas la barrière hémato-encéphalique), expliquant les troubles digestifs et le besoin pharmacologique d'inhibiteur périphérique (carbidopa). Chez l'humain avec carbidopa (Westenberg, 1982), la biodisponibilité orale est de 48 % ± 15 %, la demi-vie de 2,2 à 7,4 h et la clairance de 0,10–0,23 L/kg/h (double pic plasmatique). Avec doses croissantes + carbidopa (Smarius, 2008), clairance orale moyenne de 28 L/h (CV 31 %). Le 5-HTP n'a pas de monographie dédiée dans LiverTox (pas d'hépatotoxicité intrinsèque établie), mais l'adultération botanique reste à surveiller.",
  "pk_liver_en": "Orally absorbed quickly, yet extensive gut and liver first-pass decarboxylation via AADC converts 5-HTP to peripheral serotonin (which cannot cross the blood-brain barrier), driving GI side effects and limiting unchanged brain delivery without carbidopa. With carbidopa pretreatment (Westenberg, 1982), oral bioavailability averaged 48% ± 15%, half-life 2.2–7.4 h, and clearance 0.10–0.23 L/kg/h (with double plasma peaks). Rising oral doses with carbidopa (Smarius, 2008) showed mean oral clearance of 28 L/h (CV 31%). 5-HTP lacks a dedicated NIH LiverTox monograph (no established intrinsic DILI pattern), though unregulated botanical impurities warrant caution.",
  "pmids": [
    "31504850",
    "11869656",
    "38309227",
    "40944161",
    "34403081",
    "6187038",
    "18308795",
    "12508395"
  ],
  "refs": [
    {
      "label": "Javelle et al. (2020), Nutr Rev — Meta-analysis in depression (PMID 31504850)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31504850/"
    },
    {
      "label": "Shaw et al. (2002), Cochrane — Tryptophan & 5-HTP review (PMID 11869656)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11869656/"
    },
    {
      "label": "Sutanto et al. (2024), Clin Nutr — Older-adult sleep RCT (PMID 38309227)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38309227/"
    },
    {
      "label": "Li et al. (2025), Nutrients — Older-adult cognition & mood RCT (PMID 40944161)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40944161/"
    },
    {
      "label": "Klarskov et al. (2003), J Rheumatol — Peak X contaminant (PMID 12508395)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12508395/"
    },
    {
      "label": "MedlinePlus (NIH/NLM) — 5-HTP Monograph",
      "url": "https://medlineplus.gov/druginfo/natural/794.html"
    }
  ]
}
```