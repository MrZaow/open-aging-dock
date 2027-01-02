<!-- task_key=supplement_evidence_audit:carrot_rhamnogalacturonan_i_crg_i | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Carrot Rhamnogalacturonan-I (cRG-I)

## Executive Verdict: **TIER_3** (Emerging Human Evidence, Strong Safety)

Carrot rhamnogalacturonan-I (**cRG-I**, trade name **BeniCaros**) is an upcycled, water-soluble pectic polysaccharide enriched (~80%) in the RG-I domain from carrot (*Daucus carota*) pomace (MW 7–250 kDa). As an OTC gut–immune fiber, cRG-I has an **excellent regulatory safety profile** and biologically coherent prebiotic and innate-immune activity, but human evidence rests on **two manufacturer-linked RCTs** lacking independent replication, meta-analyses, or aging-specific clinical outcomes.

## 1. Human Clinical Evidence (No Meta-Analyses)

1. **Experimental RV16 Challenge RCT — Lutter et al., *Nutrients* 2021 (`PMID: 34959949`)**
   - Double-blind RCT in **177 healthy adults (18–65 y)** receiving 0, 0.3, or 1.5 g/d cRG-I for 8 weeks prior to intranasal rhinovirus-16 inoculation.
   - **Findings:** Accelerated local innate/interferon responses. At **0.3 g/d**, earlier *EIF2AK2* induction, faster viral clearance, and reduced symptom severity (**−20%**) and duration (**−25%**) occurred. Paradoxically, **1.5 g/d yielded intermediate effects** between placebo and 0.3 g/d (non-monotonic response, hypothesized negative feedback loop).
   - **Same-cohort companion analyses (not independent RCTs):** *McKay et al. 2022* (`PMID: 36296939`, ex vivo TLR3/NK function and QoL); *Jian et al. 2024* (`PMID: 38593705`, placebo n=46, 0.3 g/d n=49, 1.5 g/d n=51: higher *Bifidobacterium adolescentis/longum*, lower microbiota heterogeneity); *Mol et al. 2026* (`PMID: 41954262`, nasal epithelial transcriptomics: earlier *IRF4, IRF8, RFX3, IL-1B, CASP1* induction at 0.3 g/d; pre-challenge inflammasome gene induction at 1.5 g/d).

2. **Microbiota & Immune Biomarker RCT — Kerezoudi et al., *Microorganisms* 2025 (`PMID: 41011488`, NCT06081972)**
   - Double-blind RCT in **54 healthy adults (18–70 y)**, **500 mg/d cRG-I vs. maltodextrin** for 4 weeks.
   - **Findings:** Higher fecal *Bifidobacterium* (week 3 peak), higher isobutyric acid (other SCFAs unchanged), elevated % circulating myeloid dendritic cells expressing **CD86 and HLA-DR**, and slight stool-consistency improvement. No clinical infection or aging endpoints were measured.

### Why TIER_3 Rather Than TIER_2
- **Single-sponsor concentration:** Both RCTs were supported by or co-authored with **NutriLeads B.V.** employees, advisors, or co-founders.
- **Cohort counting:** Four of five clinical papers reuse one RV16 cohort; only `NCT06081972` (n=54) is a second independent cohort.
- **Aging-endpoint gap:** Controlled viral challenge in healthy adults and surrogate DC/microbiota biomarkers do not establish reduced community-acquired URTI incidence, frailty, inflammaging, or geriatric immunosenescence.
- **Non-monotonic dosing:** Why 0.3 g/d outperformed 1.5 g/d clinically—while 1.5 g/d upregulated inflammasome transcripts pre-challenge—needs independent dose-finding trials.

## 2. Oral Bioavailability, Gut Fermentation & First-Pass

- **ADME:** EFSA (2025, `PMID: 40894468`) notes **no formal animal or human ADME studies** exist.
- **Non-digestibility:** In vitro models (α-amylase, brush-border enzymes) confirm resistance to host digestion (`PMID: 32610452`). Intact systemic oral bioavailability is negligible, bypassing hepatic first-pass metabolism.
- **Colonic fate:** Primary degraders (*Bacteroides*, *Prevotella*) release arabinan/galactan side chains utilized by *Bifidobacterium*, yielding SCFAs (acetate, propionate, butyrate) and indole-3-propionic acid (**IPA**, +45.8% at 1.5 g/d HED ex vivo, `PMID: 39728503`).

## 3. Regulatory Limits, Toxicology, LiverTox & Interactions

- **EU Novel Food:** EFSA NDA positive opinion (`PMID: 40894468`); authorized under **Regulation (EU) 2026/1306** (supplements max **1,500 mg/d**, excluded for ages <3 y; meal replacements 500 mg/meal).
- **US FDA GRAS:** **GRN 972** (March 25, 2022, "no questions"). No NIH/ODS tolerable upper intake level (UL) exists.
- **Toxicology:** 90-day OECD 408 rat study (`PMID: 32151604`): **NOAEL 10% diet** (6.9 g/kg/d males, 7.8 g/kg/d females; **7,753 mg/kg/d** in EFSA assessment, MoE **22–106**). Genotoxicity battery negative (initial weak Ames TA1537 signal linked to microbial contamination; negative upon irradiated repeat).
- **LiverTox & Interactions:** Not listed in **LiverTox** (dietary fiber, not a drug). No hepatotoxicity or CYP450 interaction signals expected. May retain **carrot allergenicity**; theoretically separate dosing from narrow-therapeutic-index oral drugs with high fiber loads.

```json
{
  "id": "carrot_rhamnogalacturonan_i_crg_i",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Rhamnogalacturonane-I de carotte (cRG-I)",
  "name_en": "Carrot Rhamnogalacturonan-I (cRG-I)",
  "subtitle_fr": "Polysaccharide pectique prébiotique (BeniCaros) ciblant le microbiote et l’immunité innée ; preuves humaines émergentes.",
  "subtitle_en": "Prebiotic pectic polysaccharide (BeniCaros) targeting gut microbiota and innate immunity; emerging human evidence.",
  "verdict_fr": "Niveau 3 — Preuves émergentes prometteuses mais limitées. Deux essais contrôlés randomisés (ECR) humains liés au fabricant montrent une modulation bifidogène et une réponse antivirale innée accélérée lors d’un challenge rhinovirus-16. Absence de réplication indépendante, de méta-analyse et de données sur le vieillissement clinique. Profil de sécurité très favorable (EFSA 2025, GRN 972).",
  "verdict_en": "Tier 3 — Promising but limited emerging evidence. Two manufacturer-linked human RCTs report bifidogenic shifts and accelerated innate antiviral responses in an experimental rhinovirus-16 challenge. Independent replication, meta-analyses, and aging-specific clinical endpoints are lacking. Safety profile is strong (EFSA 2025, FDA GRN 972).",
  "profile_fr": "Le cRG-I (BeniCaros) est une fibre alimentaire soluble pectique de haut poids moléculaire (7 à 250 kDa), enrichie à ~80 % en domaine rhamnogalacturonane-I et issue du marc de carotte (Daucus carota). Il associe un squelette rhamnose/acide galacturonique à des chaînes latérales d’arabinane et de galactane. Son action repose sur la fermentation colique ciblée (stimulation de Bifidobacterium et Bacteroides, production de SCFA et d’acide indole-3-propionique ex vivo) et sur l’éducation de l’immunité innée mucosale (interféron, cellules dendritiques myéloïdes, NK). Aucun essai ne démontre à ce jour un effet sur des biomarqueurs de longévité ou l’immunosénescence.",
  "profile_en": "cRG-I (BeniCaros) is a high-molecular-weight (7–250 kDa) soluble pectic fiber enriched (~80%) in the rhamnogalacturonan-I domain, extracted from upcycled carrot pomace (Daucus carota). Its rhamnose/galacturonic-acid backbone carries arabinan and galactan side chains. Proposed mechanisms involve targeted colonic fermentation (stimulating Bifidobacterium and Bacteroides, shifting SCFAs and ex vivo indole-3-propionic acid) and priming mucosal innate immunity (interferon pathways, myeloid dendritic cells, NK activity). No human trial has yet tested longevity biomarkers or clinical immunosenescence.",
  "dose_form_fr": "Poudre hydrosoluble d’extrait de carotte enrichi en RG-I (BeniCaros), en gélules, sticks ou matrices alimentaires. Doses cliniques testées : 300 mg/j et 1 500 mg/j pendant 8 semaines (challenge RV16) et 500 mg/j pendant 4 semaines (NCT06081972). Remarque importante : la réponse clinique au RV16 n’était pas monotone (300 mg/j plus efficace que 1 500 mg/j), suggérant une rétroaction négative. Plafond UE dans les compléments (Règlement 2026/1306) : 1 500 mg/j maximum (dès 3 ans) ; 500 mg/repas en substitut de repas. La fourchette pragmatique étudiée est de 300 à 500 mg/j.",
  "dose_form_en": "Water-soluble powder of RG-I enriched carrot extract (BeniCaros) used in capsules, sachets, or functional foods. Clinically tested doses: 300 mg/day and 1,500 mg/day for 8 weeks (RV16 challenge) and 500 mg/day for 4 weeks (NCT06081972). Notably, RV16 clinical outcomes were non-monotonic (300 mg/day outperformed 1,500 mg/day), suggesting negative feedback dampening. EU Novel Food cap for supplements (Regulation 2026/1306): max 1,500 mg/day (ages 3+); 500 mg/meal for meal replacements. Pragmatic studied range is 300–500 mg/day.",
  "safety_fr": "Autorisé comme nouvel aliment dans l’UE (avis EFSA 2025, Règlement 2026/1306, plafond compléments 1 500 mg/j, déconseillé aux moins de 3 ans) et statut FDA GRAS (GRN 972, mars 2022). Aucune limite supérieure (UL) NIH/ODS dédiée. Toxicité subchronique 90 jours chez le rat (OECD 408) : NOAEL à 10 % du régime (6,9 g/kg/j mâles ; 7,8 g/kg/j femelles ; ~7 753 mg/kg/j retenus par l’EFSA, marges d’exposition 22–106). Génotoxicité négative (premier Ames TA1537 faiblement positif attribué à une contamination microbienne, non reproductible). Risque allergique : peut conserver le potentiel allergène de la carotte. Bonne tolérance clinique dans les deux ECR.",
  "safety_en": "Authorized EU Novel Food (EFSA 2025 opinion; Regulation 2026/1306, supplement cap 1,500 mg/day, not for children under 3) and US FDA GRAS (GRN 972, March 2022). No dedicated NIH/ODS tolerable upper intake level (UL). In a 90-day OECD 408 rat study, the NOAEL was 10% diet (6.9 g/kg/day males; 7.8 g/kg/day females; 7,753 mg/kg/day cited by EFSA, MoE 22–106). In vitro genotoxicity battery was negative (initial weak Ames TA1537 signal attributed to microbial contamination, negative on repeat). May retain carrot allergenicity. Well tolerated in both human RCTs with placebo-like adverse event rates.",
  "human_evidence_fr": "Preuves reposant sur 2 ECR publiés, tous liés à NutriLeads : (1) Lutter et al. 2021 (n=177 adultes sains, 18–65 ans, 0/0,3/1,5 g/j, 8 semaines puis infection expérimentale RV16). À 0,3 g/j : réponse interféron plus précoce, clairance virale accélérée, sévérité (-20 %) et durée (-25 %) réduites ; effets intermédiaires à 1,5 g/j. Analyses secondaires de cette même cohorte : fonction NK/TLR3 et qualité de vie (McKay 2022), hausse de Bifidobacterium adolescentis/longum (Jian 2024), transcriptomique nasale (Mol 2026). (2) Kerezoudi et al. 2025 (NCT06081972, n=54, 18–70 ans, 500 mg/j, 4 semaines) : hausse de Bifidobacterium (pic sem. 3), acide isobutyrique accru et activation CD86/HLA-DR des cellules dendritiques myéloïdes. Aucune étude communautaire, aucune méta-analyse ni essai dédié aux sujets âgés.",
  "human_evidence_en": "Human evidence derives from 2 RCTs, both manufacturer-linked (NutriLeads): (1) Lutter et al. 2021 (n=177 healthy adults, 18–65 y, 0/0.3/1.5 g/d for 8 weeks, followed by experimental RV16 challenge). At 0.3 g/d: faster interferon induction, faster viral clearance, reduced symptom severity (-20%) and duration (-25%), whereas 1.5 g/d yielded intermediate effects. Three companion papers re-analyze this same cohort: NK/TLR3 & QoL (McKay 2022), Bifidobacterium adolescentis/longum increases (Jian 2024), and nasal transcriptomics (Mol 2026). (2) Kerezoudi et al. 2025 (NCT06081972, n=54, 18–70 y, 500 mg/d, 4 weeks): increased fecal Bifidobacterium (week 3 peak), higher isobutyric acid, and higher CD86/HLA-DR+ myeloid DCs. No community infection trial, meta-analysis, or older-adult-only trial exists.",
  "pk_liver_fr": "Aucune étude ADME formelle n’a été conduite chez l’animal ou l’humain (EFSA 2025). Les tests in vitro (α-amylase, enzymes de la bordure en brosse) confirment que le cRG-I n’est pas digéré par les enzymes humaines ; sa biodisponibilité orale systémique intacte est négligeable, sans effet de premier passage hépatique classique. Il est fermenté dans le côlon par des dégradeurs primaires (Bacteroides, Prevotella) libérant des oligosaccharides consommés par Bifidobacterium, puis convertis en acides gras à chaîne courte (acétate, propionate, butyrate) et métabolites du tryptophane (ex. IPA ex vivo). Non répertorié dans LiverTox (fibre alimentaire, non un médicament) ; aucun signal d’hépatotoxicité ni d’interaction CYP450 attendu. Précaution théorique : espacer la prise des médicaments oraux sensibles en cas de forte charge en fibres.",
  "pk_liver_en": "No formal animal or human ADME studies have been conducted (EFSA 2025). In vitro digestion (α-amylase and brush-border enzymes) confirms cRG-I resists host enzymatic hydrolysis; intact systemic oral bioavailability is negligible, with no classic hepatic first-pass metabolism. It undergoes colonic fermentation by primary degraders (Bacteroides, Prevotella), cross-feeding Bifidobacterium and generating SCFAs (acetate, propionate, butyrate) plus tryptophan metabolites (e.g., IPA ex vivo). Not indexed in LiverTox (dietary fiber, not a drug); no hepatotoxicity signals or CYP450-mediated interactions are expected. Only theoretical caution: separate timing from narrow-therapeutic-index oral drugs when taking high fiber loads.",
  "pmids": [
    "34959949",
    "36296939",
    "38593705",
    "41954262",
    "41011488",
    "40894468",
    "32151604",
    "32610452"
  ],
  "refs": [
    {
      "label": "Lutter et al. (2021) — RV16 RCT (PMID 34959949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34959949/"
    },
    {
      "label": "Kerezoudi et al. (2025) — NCT06081972 (PMID 41011488)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41011488/"
    },
    {
      "label": "EFSA NDA Panel (2025) — Safety Opinion (PMID 40894468)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40894468/"
    },
    {
      "label": "Jonker et al. (2020) — 90-Day Toxicology (PMID 32151604)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32151604/"
    },
    {
      "label": "FDA GRAS Notice GRN 972 — Carrot RG-I",
      "url": "https://www.hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=972"
    },
    {
      "label": "ClinicalTrials.gov — NCT06081972 (NUTRIGUT)",
      "url": "https://clinicaltrials.gov/study/NCT06081972"
    }
  ]
}
```