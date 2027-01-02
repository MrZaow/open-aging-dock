<!-- task_key=evidence_refresh:otc:andrographis_paniculata_standardized_extract_par:q2027q1 | type=evidence_refresh | verdict=UPDATED | by=@MrZaow (gemini-pro) -->

### Living-Evidence Refresh Summary (Q1 2027)

Because the pre-fetched 2024–2026 PubMed query hit HTTP 429, this review ran targeted live NCBI PubMed lookups (`esearch`/`esummary`/`efetch`) and verified full-text PMC regulatory reporting (`PMC13869402`) plus regulatory safety notices. **Verdict: `UPDATED` (retaining `tier: 3` safely within the existing integer schema while substantially revising the core verdict, safety alerts, quality warnings, and evidence copy).** If the atlas supports a separate restricted/avoid Tier 4 for OTC botanicals withdrawn by major regulators, this entry is a strong candidate for downgrade review.

#### 1. Major New Safety Alert — Regulatory Withdrawal in Australia (`PMID 43190241`)
- *Australian Prescriber* (Dec 2026; 49(6):254; `PMC13869402`) reports that medicines containing *Andrographis paniculata* are **no longer eligible to be listed on the Australian Register of Therapeutic Goods (ARTG)**, and all listed OTC medicines containing *Andrographis* have been withdrawn or recalled.
- The Therapeutic Goods Administration (TGA) safety review logged **287 reports of anaphylaxis through the end of 2025, including 1 fatal case reported in June 2024**, plus **approximately 600 reports of ageusia or dysgeusia** (loss or distortion of taste).
- Severe allergic reactions were unpredictable (occurring on first exposure or after prior uneventful use), and prior label warnings/public education were judged insufficient for the low-risk listed OTC pathway. Any future products require full registered-medicine efficacy and safety review.
- This markedly escalates the risk picture beyond the existing Thai HPVC report (`PMID 25539642`, 106 monotherapy hypersensitivity reports, 2001–2012) and the 2021 RCT safety meta-analysis (`PMID 33372366`, pooled serious AEs 0.02/1,000 in controlled trials).

#### 2. Commercial Supplement Quality & Contamination (`PMID 41397381`)
- A Dec 2025 *Swiss Medical Weekly* audit (40 *A. paniculata* supplements from 13 countries: 13 pharmacy, 27 online) found measured andrographolide ranged from **29% to 174%** of the labelled dose: only **2 products were accurately labelled**, 20 were underdosed, 1 overdosed, and 1 lacked *A. paniculata*.
- Three online-purchased supplements contained **toxic contaminants** (mercury, strychnine, or butralin). Note that branded extracts such as ParActin® were not individually isolated as the contaminated products, so this is a market-wide OTC quality warning.

#### 3. New Human Efficacy & Meta-Analysis Evidence (2025–2026)
- **COVID-19 systematic review & meta-analysis (`PMID 40822451`, *Front Pharmacol* 2025; 6 RCTs, n=660):** Single-herb *A. paniculata* vs antivirals or supportive care showed **no significant benefit** for fever resolution (RR 1.12; 95% CI 0.90–1.38; I²=0%), cough resolution (RR 0.98; 95% CI 0.74–1.31; I²=47%), CRP (MD −0.04; 95% CI −0.26 to 0.18), or IL-6 (MD −0.07; 95% CI −0.17 to 0.03). Mild AEs were primarily transient liver enzyme elevations.
- **TCIM COVID-19 network meta-analysis (`PMID 42735469`, *Phytomedicine* Nov 2026; 69 analyzed RCTs, n=18,627):** Direct evidence suggested *A. paniculata* extract probably reduced conversion to severe disease/hospitalization proxy only in moderate-risk patients (risk difference −15 per 1,000; 95% CI −24.9 to 12.3, moderate certainty; CI crosses zero). No compelling evidence for low-/high-risk patients, mortality, or mechanical ventilation, and insufficient data on discontinuations for AEs.
- **Additional verified context (not added to 4-PMID cap):** A small 2026 RCT of a distinct cyclodextrin-carried extract (Bio-Immune, n=56 enrolled/55 completed, `PMID 42760788`) showed short-term URTI symptom score reductions over 5 days; a 2026 multicenter CAP trial (`PMID 41489779`, n=482) tested **IV andrographolide sulfonate injection**, a prescription derivative not equivalent to oral OTC ParActin® (consistent with `PMID 35153776`). Earlier AP-Bio® (`PMID 36842634`) and APFaVi (`PMID 37625206`) RCTs also showed modest URTI relief vs null add-on benefit to favipiravir.

#### 4. Impact on Existing Entry
Existing citations (`PMID 30968986` ParActin® knee OA 84-day RCT, `PMID 28783743` RTI meta-analysis, `PMID 41908819` 2026 mild COVID-19 PK/PD, and `PMID 43041746` 2026 HLM CYP3A4/macrolide depletion study) remain accurate, and **no human longevity/geroprotection RCT exists**. Updating the entry ensures readers see the Dec 2026 Australian OTC withdrawal/fatal anaphylaxis alert, the Dec 2025 contamination/mislabelling audit, and the null/mixed 2025–2026 COVID-19 meta-analyses.

```json
{
  "id": "andrographis_paniculata_standardized_extract_par",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Extrait standardisé d'Andrographis paniculata (ParActin)",
  "name_en": "Andrographis paniculata Standardized Extract (ParActin)",
  "subtitle_fr": "Données symptomatiques courtes (arthrose/ORL) ; retiré de l'OTC en Australie (anaphylaxie)",
  "subtitle_en": "Short-term OA/URTI symptom data; withdrawn from Australian OTC list over anaphylaxis risk",
  "verdict_fr": "Non validé pour la longévité et désormais sous forte alerte de sécurité OTC : le soulagement symptomatique court (arthrose, ORL) ne compense pas le retrait australien 2026 (anaphylaxie fatale), ~600 troubles du goût et les défauts de qualité du marché.",
  "verdict_en": "Not supported for longevity and now carries major OTC safety caution: modest short-term knee OA and URTI symptom relief is outweighed for routine use by Australia's 2026 recall over fatal anaphylaxis, ~600 taste-disorder reports, and poor supplement quality control.",
  "profile_fr": "L'*Andrographis paniculata* (extrait standardisé en diterpènes lactones dont l'andrographolide, commercialisé sous le nom ParActin®) est vendu sans ordonnance pour les douleurs articulaires et les infections respiratoires aiguës. Il dispose d'ECR symptomatiques courts, mais d'aucun essai humain de géroprotection. Fin 2026, l'Australie a retiré tous les produits OTC listés à base d'*Andrographis* pour risque d'anaphylaxie imprévisible et de troubles du goût (PMID 43190241), orientant le rapport bénéfice-risque vers une grande prudence.",
  "profile_en": "*Andrographis paniculata* (standardized diterpenoid lactone extract rich in andrographolide, branded as ParActin®) is marketed OTC for joint discomfort and acute upper respiratory symptoms. It has short-term human RCTs for symptom relief, but zero human geroprotection or lifespan trials. As of late 2026, Australia withdrew all OTC listed *Andrographis* products because of unpredictable life-threatening anaphylaxis and taste disorders (PMID 43190241), shifting the risk–benefit balance firmly toward caution.",
  "dose_form_fr": "Aucune dose longévité n'est établie. ParActin® (extrait standardisé d'*A. paniculata*) a été étudié à 300–600 mg/jour pendant 84 jours dans la gonarthrose légère à modérée (PMID 30968986). Dans les infections respiratoires aiguës, des extraits oraux hétérogènes ont été testés sur 5–7 jours ; une étude PK/PD COVID-19 légère (2026) a utilisé 30 mg éq. andrographolide toutes les 8 h (90 mg/j) sur 5 jours (PMID 41908819). Les compléments du marché montrent de forts écarts d'étiquetage (29 % à 174 % ; PMID 41397381).",
  "dose_form_en": "No longevity dose is established. ParActin® (standardized *A. paniculata* extract) was studied at 300–600 mg/day for 84 days in mild-to-moderate knee OA (PMID 30968986). For acute URTI, heterogeneous oral extracts have been tested over 5–7 days; in a 2026 mild COVID-19 PK/PD study, 30 mg andrographolide eq. every 8 h (90 mg/day) for 5 days was used (PMID 41908819). Marketed supplements show wide dosing inaccuracies (29%–174% of label; PMID 41397381).",
  "safety_fr": "VIGILANCE ÉLEVÉE : fin 2026, la TGA australienne a retiré/rappelé tous les produits OTC listés contenant *Andrographis* après 287 cas d'anaphylaxie (fin 2025), dont 1 décès (juin 2024), et ~600 troubles du goût (agueusie/dysgueusie ; PMID 43190241). Ces réactions surviennent de façon imprévisible (1re prise ou ultérieure), rendant l'étiquetage insuffisant. S'ajoutent les signaux thaïlandais (PMID 25539642), des EI digestifs/cutanés fréquents (102,6/1 000 ; PMID 33372366) et des contaminants (mercure, strychnine, butraline) dans 3/40 compléments en ligne (PMID 41397381). Les dérivés injectables ont plus d'EIM (4,04 % ; PMID 35153776).",
  "safety_en": "HIGH CAUTION: In late 2026, Australia's TGA withdrew/recalled all ARTG-listed OTC *Andrographis* products after 287 anaphylaxis reports (through end-2025), including 1 fatal case (June 2024), and ~600 reports of ageusia/dysgeusia (PMID 43190241). Reactions can occur unpredictably on first or repeat use; label warnings were deemed inadequate. This builds on Thai HPVC hypersensitivity data (PMID 25539642) and common GI/skin AEs in RCTs (102.6/1,000; PMID 33372366). Online supplements showed mercury, strychnine, or butralin contamination in 3/40 products tested (PMID 41397381). Injectable derivatives carry higher ADR risk (4.04%; PMID 35153776).",
  "human_evidence_fr": "Aucun ECR humain sur la longévité n'existe. Des essais symptomatiques courts montrent une baisse de la douleur/WOMAC sous ParActin® (300–600 mg/j, 84 jours, n=103) dans la gonarthrose (PMID 30968986) et un soulagement modeste des infections respiratoires aiguës (33 ECR, n=7 175 ; PMID 28783743), limité par l'hétérogénéité des extraits. Dans la COVID-19, une méta-analyse 2025 (6 ECR, n=660) ne trouve aucun gain significatif sur la fièvre (RR 1,12), la toux (RR 0,98), la CRP ou l'IL-6 (PMID 40822451) ; une méta-analyse en réseau 2026 (n=18 627) reste incertaine (DR −15/1 000 ; IC95 % −24,9 à 12,3 ; PMID 42735469).",
  "human_evidence_en": "No human longevity or healthspan RCT exists. Short-term symptom trials support pain/WOMAC improvements with ParActin® (300–600 mg/d, 84 days, n=103) in knee OA (PMID 30968986) and modest acute RTI symptom relief across 33 RCTs (n=7,175; PMID 28783743), limited by heterogeneous manufacturing. For COVID-19, a 2025 meta-analysis (6 RCTs, n=660) found no significant benefit for fever (RR 1.12), cough (RR 0.98), CRP, or IL-6 (PMID 40822451), and a 2026 NMA (69 RCTs, n=18,627) noted only uncertain moderate-risk hospitalization-proxy evidence (RD −15/1,000; 95% CI −24.9 to 12.3; PMID 42735469).",
  "pk_liver_fr": "La PK/PD humaine dans la COVID-19 légère (90 mg/j éq. andrographolide × 5 jours) montre une absorption et une élimination rapides, une exposition systémique limitée, et l'absence d'hépato- ou néphrotoxicité observée sur cette courte durée (PMID 41908819). Toutefois, de légères élévations transitoires des enzymes hépatiques ont été signalées dans les ECR COVID-19 (PMID 40822451). Sur microsomes hépatiques humains (2–20 µM, ~10–100× Cmax), l'andrographolide modifie la déplétion de l'érythromycine (33,5–66,2 %) et de la clarithromycine à 20 µM seulement (CYP3A4 ; PMID 43041746).",
  "pk_liver_en": "Human PK/PD in mild COVID-19 (90 mg/day andrographolide eq. × 5 days) showed rapid absorption and elimination with limited systemic exposure, mild AEs, and no hepatotoxicity or renal toxicity observed in that short cohort (PMID 41908819). However, transient mild liver enzyme elevations were noted in COVID-19 RCTs (PMID 40822451). In pooled human liver microsomes, andrographolide (2–20 µM, ~10–100× Cmax) altered erythromycin depletion (33.5%–66.2%, p<0.0001) and clarithromycin only at 20 µM, warranting caution with CYP3A4 substrates (PMID 43041746).",
  "pmids": [
    "30968986",
    "28783743",
    "33372366",
    "35153776",
    "25539642",
    "41908819",
    "43041746",
    "43190241"
  ],
  "refs": [
    {
      "label": "Australian Prescriber (2026) — TGA withdrawal: serious allergy risk (PMID 43190241)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43190241/"
    },
    {
      "label": "Swiss Med Wkly (2025) — Supplement quality & contaminants (PMID 41397381)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41397381/"
    },
    {
      "label": "Front Pharmacol (2025) — COVID-19 systematic review & MA (PMID 40822451)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40822451/"
    },
    {
      "label": "Phytomedicine (2026) — TCIM COVID-19 network MA (PMID 42735469)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42735469/"
    },
    {
      "label": "Phytother Res (2019) — ParActin knee OA RCT (PMID 30968986)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30968986/"
    },
    {
      "label": "PLoS One (2017) — Acute RTI systematic review & MA (PMID 28783743)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28783743/"
    }
  ]
}
```