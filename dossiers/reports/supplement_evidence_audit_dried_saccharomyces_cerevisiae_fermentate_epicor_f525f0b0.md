<!-- task_key=supplement_evidence_audit:dried_saccharomyces_cerevisiae_fermentate_epicor | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Dried *Saccharomyces cerevisiae* Fermentate (EpiCor)

**Verdict:** `TIER_3` (Preliminary / low-certainty human evidence; no aging/longevity RCTs)  
**Category:** `inflammation` | **Studied Adult Dose:** 500 mg/day oral (inactivated yeast postbiotic)

## 1. Search Curation
All 8 pre-fetched PubMed hits were livestock/veterinary studies (calves, hens, cats, broilers, cows, steers) and were **excluded**. Live NCBI PubMed queries also excluded homonyms (`EPICOR` ACS registry and `Epicor` HIFU ablation device). Eight relevant records (7 DB-RCTs + 1 toxicology/CYP paper) were verified live via `esummary.fcgi`/`efetch.fcgi`, plus 1 *in vitro* gut model (PMID `38410391`).

## 2. Human Clinical Trials (7 DB-RCTs, n = 706)
| Study (PMID) | Design & Population | Key Results vs Placebo | Key Limitations |
| :--- | :--- | :--- | :--- |
| Moyad 2008 (`18335698`) | 12-wk, n=116 vaccinated adults | Fewer cold/flu symptoms, shorter duration | Niche journal; no effect sizes in abstract; industry-linked |
| Moyad 2009 (`19672568`) | 12-wk, n=96 allergic rhinitis | Congestion p=0.04 (-12.5 d), rhinorrhea p=0.005, sIgA↑ p=0.03 | Ocular symptoms NS; Embria product |
| Moyad 2010 (`20180695`) | 12-wk, n=116 non-vaccinated | Incidence↓ p=0.01; **duration p=0.10, severity p=0.90** | Embria employees/consultants co-authored |
| Jensen 2011 (`21501093`) | Acute crossover, n=12 adults | 1–2 h NK CD69/CD25↑, antioxidants↑ p<0.04, IFN-γ↑ (p<0.05 post-outlier removal) | Tiny pilot; biomarker-only; outlier exclusion |
| Pinheiro 2017 (`28870194`) | 6-wk, n=80 constipation | Moderate subgroup bloating↓ (p=0.024–0.033); stool consistency↑ (p=0.023); frequency borderline (p=0.083–0.090) | Retrospectively registered (NCT03051399); Embria-commissioned |
| Singh 2024 (`38942887`) | 84-d, n=256 children 4–12 y | CARIFS severity↓ (p≤0.05); meds 1.73× lower (p=0.04); **incidence NS** | Pediatric (NCT05492370); Cargill + KGK CRO |
| Jensen 2026 (`42625679`) | Acute crossover, n=30 adults | 1–2 h IFN-γ, IL-1ra, IL-4, IL-7, IL-8↓ (p≤0.05); CD25+ dip | Cargill ran stats/publication; IFN-γ opposite to 2011 |

### Major Evidence Gaps
- **100% manufacturer-funded/co-authored** (Embria Health Sciences / Cargill Inc.); **zero independent replications or meta-analyses**.
- **Endpoint flips:** Cold/flu incidence dropped in 2010 (severity null), whereas severity dropped in 2024 (incidence null). Acute IFN-γ rose in 2011 vs fell at 1 h in 2026.
- **No longevity/aging trials:** Zero RCTs on lifespan, epigenetic clocks, VO2max, frailty, CVD events, or cognitive aging.

## 3. Bioavailability, Gut & Hepatic Metabolism
Because EpiCor is a complex macromolecular whole-food fermentate (beta-glucans, mannans, peptides, polyphenols, metabolites), classic plasma PK (`Cmax`, `Tmax`, `AUC`, `t1/2`) does not apply. Effects are driven locally in the GI lumen and GALT, plus colonic microbial fermentation (*Bifidobacterium* and butyrate↑ in SHIME *in vitro*, PMID `38410391`), with fecal elimination. Rapid 1–3 h biomarker shifts suggest gut-immune signaling and/or absorption of minor metabolites. *In vitro* testing showed **no CYP1A2 or CYP3A4 induction/interaction** (PMID `22222580`); human CYP2D6/2C9/transporter DDI studies are absent.

## 4. Regulatory Limits, Toxicology & LiverTox
- **Toxicology (`22222580`):** Non-genotoxic (Ames, mouse lymphoma, human lymphocyte mitogenicity negative). Rat oral NOAEL: **1,500 mg/kg/d** (90-d) and **800 mg/kg/d** (1-yr, highest tested).
- **FDA / EFSA / NIH:** US FDA issued a **no questions letter for GRN 928** (May 14, 2021; Cargill; typical 500 mg/serving). No NIH or EFSA UL is set. *S. cerevisiae* holds EFSA QPS baseline status, but **no EFSA-authorized Article 13 health claim** applies to EpiCor.
- **LiverTox & Safety:** No NCBI LiverTox entry for direct DILI. Fungemia/liver abscess reports concern **live** *S. cerevisiae*/*S. boulardii* probiotics in critically ill or central-line hosts, not inactivated fermentates. Still, exercise caution in yeast allergy, severe immunosuppression, organ transplant, active autoimmunity, and pregnancy/lactation (insufficient human data).

## 5. Verdict Rationale (`TIER_3`)
EpiCor has strong GRAS/toxicology safety and modest, short-term human RCT signals at 500 mg/day for seasonal respiratory comfort, allergic rhinitis, and bloating. However, exclusive industry sponsorship, zero independent replication or meta-analysis, shifting endpoints, contradictory acute IFN-γ direction, and complete absence of aging/longevity RCTs cap the evidence at **`TIER_3`**.

```json
{
  "id": "dried_saccharomyces_cerevisiae_fermentate_epicor",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Fermentat séché de Saccharomyces cerevisiae (EpiCor)",
  "name_en": "Dried Saccharomyces cerevisiae Fermentate (EpiCor)",
  "subtitle_fr": "Postbiotique de levure inactivée étudié pour l'immunité respiratoire et le confort digestif, sans preuve de longévité.",
  "subtitle_en": "Inactivated yeast postbiotic studied for respiratory immunity and GI comfort, with no human longevity trials.",
  "verdict_fr": "Niveau 3 — Preuves humaines préliminaires et à certitude limitée. Sept essais randomisés en double aveugle (n = 706 au total, de la dose unique à 12 semaines) rapportent des signaux modestes sur les symptômes ORL saisonniers, la congestion nasale allergique et les ballonnements à 500 mg/j. Toutefois, 100 % des essais sont financés ou co-signés par le fabricant (Embria/Cargill), sans réplication indépendante ni méta-analyse. Les critères principaux varient d'un essai à l'autre (incidence vs sévérité) et la direction de l'IFN-γ aigu diverge entre 2011 et 2026. Aucun essai humain n'évalue le vieillissement, la longévité ou les événements cliniques majeurs.",
  "verdict_en": "Tier 3 — Preliminary, low-certainty human evidence. Seven double-blind placebo-controlled RCTs (n = 706 total, single dose to 12 weeks) report modest signals on seasonal cold/flu symptoms, allergic rhinitis nasal congestion, and bloating at 500 mg/day. However, 100% of clinical trials are manufacturer-sponsored or co-authored (Embria/Cargill), with zero independent replication or meta-analyses. Primary outcomes flip across trials (incidence vs severity), and acute IFN-γ direction diverges between 2011 and 2026. Zero human trials assess aging, longevity, frailty, or hard clinical endpoints.",
  "profile_fr": "EpiCor est un postbiotique propriétaire composé d'un fermentat entier séché et inactivé (non vivant) de la levure Saccharomyces cerevisiae (développé par Embria Health Sciences, acquis par Cargill). Sa matrice complexe associe polysaccharides pariétaux (bêta-glucanes, mannanes), peptides, polyphénols, acides aminés et métabolites de fermentation. Il se distingue des probiotiques vivants comme S. boulardii et cible principalement l'immunité muqueuse (IgA salivaire), la modulation cytokinique et l'axe intestin-immunité.",
  "profile_en": "EpiCor is a proprietary postbiotic consisting of a dried, heat-inactivated (non-live) whole-food fermentate of Saccharomyces cerevisiae (developed by Embria Health Sciences, acquired by Cargill). Its complex matrix contains cell-wall polysaccharides (beta-glucans, mannans), peptides, polyphenols, amino acids, and fermentation metabolites. Distinct from live probiotic yeasts like S. boulardii, it primarily targets mucosal immunity (salivary IgA), cytokine modulation, and the gut-immune axis.",
  "dose_form_fr": "La dose adulte standardisée dans la quasi-totalité des essais humains (aigus et chroniques jusqu'à 12 semaines) est de 500 mg/jour par voie orale, en gélule ou matrice alimentaire fonctionnelle (dose unique quotidienne, avec ou sans repas). Aucune courbe dose-réponse robuste chez l'adulte n'a été publiée au-delà de 500 mg/j. Chez l'enfant de 4 à 12 ans, l'essai randomisé 2024 (n = 256) a évalué la formulation pédiatrique dédiée durant 84 jours. En Europe, aucune allégation santé EFSA (article 13) n'est autorisée pour cet ingrédient.",
  "dose_form_en": "The standardized adult dose across virtually all human trials (acute and up to 12 weeks) is 500 mg/day orally, as a capsule or functional food ingredient (once daily). No robust adult dose-response curve above 500 mg/day has been published in peer-reviewed RCTs. A 2024 pediatric RCT (n = 256, ages 4–12 y) tested daily EpiCor for 84 days. No EU/EFSA Article 13 health claim is authorized specifically for EpiCor immune or aging claims, and no NIH or EFSA tolerable upper intake level (UL) is established.",
  "safety_fr": "Tolérance favorable chez l'adulte sain jusqu'à 12 semaines (événements indésirables proches du placebo). Toxicologie (Schauss 2012, PMID 22222580) : non génotoxique, non mitogène, sans lésion histopathologique; NOAEL rat 1 500 mg/kg/j (90 j) et 800 mg/kg/j (1 an, dose max testée). Statut FDA GRAS GRN 928 (lettre sans objection, 14 mai 2021). Aucune entrée LiverTox d'hépatotoxicité directe (les fongémies/abcès hépatiques concernent les levures vivantes S. cerevisiae/S. boulardii chez le patient critique, pas ce fermentat inactivé). Prudence en cas d'allergie aux levures, immunosuppression sévère, greffe, auto-immunité active, grossesse/allaitement (données insuffisantes). Aucune induction CYP1A2/CYP3A4 in vitro; pas d'étude clinique DDI.",
  "safety_en": "Favorable tolerability in healthy adults up to 12 weeks, with adverse events comparable to placebo across RCTs. Toxicology (Schauss 2012, PMID 22222580): non-genotoxic, non-mitogenic, no histopathological lesions; rat oral NOAEL 1,500 mg/kg/day (90-day) and 800 mg/kg/day (1-year, highest tested). FDA GRAS GRN 928 received a 'no questions' letter (May 14, 2021). No LiverTox DILI entry for direct hepatotoxicity; invasive fungemia and liver abscess reports involve live S. cerevisiae/S. boulardii probiotics in critically ill or central-line hosts, not dried inactivated fermentates. Caution/medical advice is warranted in yeast allergy, severe immunosuppression, organ transplant, active autoimmune disease, and pregnancy/lactation (insufficient human data). No CYP1A2/CYP3A4 induction in vitro; formal human clinical drug-interaction trials are lacking.",
  "human_evidence_fr": "7 ECR double aveugle vs placebo (n=706) : Moyad 2008 (PMID 18335698, n=116 vaccinés, 12 sem.) : moins de symptômes grippaux et durée réduite. Moyad 2009 (PMID 19672568, n=96 rhinite allergique, 12 sem.) : congestion nasale (p=0,04; -12,5 j), rhinorrhée (p=0,005), IgA salivaire (p=0,03). Moyad 2010 (PMID 20180695, n=116 non vaccinés, 12 sem.) : incidence réduite (p=0,01), durée (p=0,10) et sévérité (p=0,90) NS. Pinheiro 2017 (PMID 28870194, n=80 constipation, 6 sem., rétrospectif) : ballonnements réduits (p=0,024–0,033, modérés), consistance (p=0,023), fréquence limite (p=0,083–0,090). Singh 2024 (PMID 38942887, n=256 enfants 4–12 ans, 84 j) : sévérité CARIFS et médicaments réduits (1,73× placebo, p=0,04), incidence NS. Aigus 2011 (n=12) et 2026 (n=30) : IFN-γ opposé.",
  "human_evidence_en": "7 DB placebo-controlled RCTs (n=706): Moyad 2008 (PMID 18335698, n=116 vaccinated, 12 wk): fewer cold/flu symptoms, shorter duration. Moyad 2009 (PMID 19672568, n=96 allergic rhinitis, 12 wk): lower congestion (p=0.04; -12.5 d), rhinorrhea (p=0.005), higher salivary IgA (p=0.03). Moyad 2010 (PMID 20180695, n=116 non-vaccinated, 12 wk): lower incidence (p=0.01); duration (p=0.10) & severity (p=0.90) NS. Pinheiro 2017 (PMID 28870194, n=80 constipation, 6 wk, retrospective): reduced bloating (p=0.024–0.033, moderate), stool consistency (p=0.023), frequency borderline (p=0.083–0.090). Singh 2024 (PMID 38942887, n=256 children 4–12 y, 84 d): lower CARIFS severity & meds (1.73× placebo, p=0.04), incidence NS. Acute 2011 (n=12) & 2026 (n=30): opposite IFN-γ shift.",
  "pk_liver_fr": "Pharmacocinétique classique non applicable : EpiCor étant un fermentat macromoléculaire complexe et non une petite molécule isolée, aucun paramètre plasmatique (Cmax, Tmax, AUC, demi-vie d'élimination) n'est défini chez l'homme. Les fractions insolubles/solubles (bêta-glucanes, mannanes, peptides) agissent localement dans la lumière intestinale et sur le tissu lymphoïde associé à l'intestin (GALT), puis sont fermentées par le microbiote colique (hausse des Bifidobacterium et du butyrate en modèle SHIME in vitro, PMID 38410391) ou éliminées par voie fécale. Des biomarqueurs systémiques évoluent en 1 à 3 h après 500 mg (activation NK, cytokines, capacité antioxydante). Sur le plan hépatique, les tests in vitro n'ont montré aucune induction ni interaction avec CYP1A2 et CYP3A4 (PMID 22222580), et aucune toxicité hépatique n'est signalée en clinique courte ni à 1 an chez le rat.",
  "pk_liver_en": "Classical systemic pharmacokinetics do not apply: as a complex macromolecular whole-food fermentate rather than a single small-molecule drug, human plasma Cmax, Tmax, AUC, and elimination half-life are not defined. Structural fractions (beta-glucans, mannans, peptides) act locally within the GI lumen and on gut-associated lymphoid tissue (GALT), undergo colonic microbial fermentation (increasing Bifidobacterium and butyrate in SHIME in vitro, PMID 38410391), and are excreted fecally. Rapid systemic immune/antioxidant biomarker shifts occur within 1–3 h of a 500 mg oral dose (PMID 21501093, 42625679), indicating gut-immune signaling and/or absorption of minor metabolites. Hepatically, in vitro assays showed no CYP1A2 or CYP3A4 induction or interaction (PMID 22222580), with no liver injury signal in short-term RCTs or 1-year rat chronic toxicology.",
  "pmids": [
    "18335698",
    "19672568",
    "20180695",
    "21501093",
    "22222580",
    "28870194",
    "38942887",
    "42625679"
  ],
  "refs": [
    {
      "label": "FDA GRAS Notice GRN 928 — Dried S. cerevisiae fermentate (2021)",
      "url": "https://www.hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=928"
    },
    {
      "label": "EU Novel Food Catalogue Search Portal (EC)",
      "url": "https://ec.europa.eu/food/food-feed-portal/screen/novel-food-catalogue/search"
    },
    {
      "label": "NCBI Bookshelf — LiverTox Database (NIDDK)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    },
    {
      "label": "PubMed 38942887 — Singh et al. 2024 (Pediatr Res, n=256 RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38942887/"
    },
    {
      "label": "PubMed 28870194 — Pinheiro et al. 2017 (BMC Complement Altern Med, n=80)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28870194/"
    },
    {
      "label": "PubMed 22222580 — Schauss et al. 2012 (Int J Toxicol, NOAEL & CYP)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22222580/"
    }
  ]
}
```