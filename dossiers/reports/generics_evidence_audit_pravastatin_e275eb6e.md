<!-- task_key=generics_evidence_audit:pravastatin | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Pravastatin — Translational Clinical Evidence Audit (Rx-Only)

> **Doctor-discussion summary only:** Off-patent prescription (Rx) HMG-CoA reductase inhibitor. Summarizes published human trial data for physician discussion; provides **no** personal dosing or self-medication advice.

## Verdict: `TIER_2` — Cardiovascular Prevention (Hydrophilic, Low-CYP Niche)

Pravastatin has gold-standard randomized controlled trial (RCT) proof for lowering major cardiovascular (CV) events in hypercholesterolemia, post-MI secondary prevention, and older adults (70–82 y). It earns **TIER_2** (not TIER_1) as a *longevity* generic because: (1) LDL-C lowering is modest (18–34%) versus intensive statins; (2) non-CV geroprotection (cognition, disability, cancer) is unproved; (3) all-cause mortality was neutral in ALLHAT-LLT and borderline at ~30 years in WOSCOPS (HR 0.95, 95% CI 0.89–1.01); and (4) use in normolipidemic, low-risk healthy adults is **off-label**.

## Landmark Human RCTs & Meta-Analyses

- **WOSCOPS (Primary, men 45–64 y, LDL-C ≥155 mg/dL, n=6,595):** 40 mg/d vs placebo for 4.9 yr lowered LDL-C by 26%, definite coronary events by 31% (174 vs 248; 95% CI 17–43%; P<0.001), CV death by 32% (P=0.033), and all-cause death by 22% (0–40%; P=0.051) (`PMID: 7566020`).
- **WOSCOPS 20- & ~30-Year Legacy (`PMID: 26864092`, `PMID: 43159101`):** At 20 yr, all-cause mortality HR was 0.87 (0.80–0.94; P=0.0007) and CV death HR 0.79 (0.69–0.90). Up to 29.8 yr (median 25.9 yr; n=6,567; 77% posttrial statin use by yr 20), CV death remained 16% lower (RR 0.84, 0.75–0.94), MI hospitalization 20% lower (RR 0.80, 0.70–0.93), and RMST +0.41 yr (23.0 vs 22.6 yr; 0.01–0.80), while overall mortality HR was 0.95 (0.89–1.01), with no excess non-CV death or hospitalization.
- **CARE (Post-MI, mean LDL-C 139 mg/dL, n=4,159):** 40 mg/d for 5 yr reduced fatal CHD/nonfatal MI (10.2% vs 13.2%; -24% RR, P=0.003) and stroke (-31%, P=0.03); overall mortality unchanged (`PMID: 8801446`).
- **PROSPER (Ages 70–82 y, n=5,804):** 40 mg/d vs placebo (3.2 yr) cut LDL-C 34% and the primary composite (CHD death, nonfatal MI, stroke; HR 0.85, 0.74–0.97; P=0.014). Stroke (HR 1.03), cognition, and disability were unchanged; new cancer was higher (HR 1.25, 1.04–1.51; P=0.020), not confirmed in pooled statin meta-analyses (`PMID: 12457784`).
- **ALLHAT-LLT (Open-label, ≥55 y, n=10,355):** 40 mg/d vs usual care (4.8 yr) was neutral for all-cause mortality (RR 0.99, 0.89–1.11) and CHD events (RR 0.91, 0.79–1.04), likely blunted by 29–32% crossover and only 16.7% net LDL-C gap (`PMID: 12479764`).
- **MEGA (Japan primary, n=7,832):** 10–20 mg/d + diet vs diet (5.3 yr) lowered LDL-C 18.0% vs 3.2% and CHD events (HR 0.67, 0.49–0.91; P=0.01) (`PMID: 17011942`).
- **Glycemia & Diabetes:** Post-hoc WOSCOPS suggested -30% incident diabetes (`PMID: 11157685`, P=0.042), whereas pooled trials show a class effect: Sattar 2010 OR 1.09 (`PMID: 20167359`, NNH 255/4 yr) and CTT 2024 IPD meta-analysis (`PMID: 38554713`; 19 placebo RCTs, n=123,940) found low/moderate-intensity RR 1.10 (1.04–1.16; +0.04 mmol/L glucose, +0.06% HbA1c; ~62% of cases in top baseline glycemic quartile) vs high-intensity RR 1.36.

## Observed Trial Regimens & Formulations (Context Only)

Adult RCTs studied **10–20 mg/d** (MEGA) and **40 mg/d** (WOSCOPS, CARE, PROSPER, ALLHAT-LLT). FDA-listed tablets are 10, 20, 40, and 80 mg (some makers 30/60 mg); labeling cites a 10 mg/d starting tier in severe renal impairment or cyclosporine co-therapy. Decisions belong solely to the prescribing physician.

## Monitoring, Pharmacokinetics & Contraindications

- **Discussed labs:** Fasting lipid panel, baseline ALT/AST (repeat if clinically indicated), CK for muscle symptoms, fasting glucose/HbA1c (especially in prediabetes), and eGFR/creatinine (K+ only if AKI/rhabdomyolysis or interacting CV drugs).
- **PK & liver:** Hydrophilic with minimal CYP3A4 metabolism (fewer drug interactions than lipophilic statins); OATP1B1/1B3 substrate with lower affinity (Km 37/28 µM, `PMID: 40107569`). *SLCO1B1* variants can still alter exposure and SAMS risk (`PMID: 35152405`). LiverTox: ALT/AST >3× ULN in <1.2% (placebo-like); rare acute liver injury (~≤1/100,000, latency 2–9 mo).
- **Contraindications & interactions:** Hypersensitivity, active liver disease/unexplained persistent transaminase elevation, **pregnancy**, and **lactation**. Risks: myopathy, rhabdomyolysis, rare IMNM, modest dysglycemia. Interactants: **cyclosporine**, **clarithromycin**, and **bile acid sequestrants** (separate ≥1 h before or ≥4 h after).

```json
{
  "id": "pravastatin",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Pravastatine",
  "name_en": "Pravastatin",
  "subtitle_fr": "Statine hydrophile générique — faible risque CYP, preuves CV solides",
  "subtitle_en": "Generic hydrophilic statin — low CYP risk, strong CV trial evidence",
  "verdict_fr": "TIER 2 — Preuve CV solide ; niche tolérance hydrophile (hors-AMM si risque faible)",
  "verdict_en": "TIER 2 — Strong CV RCT evidence; hydrophilic low-CYP niche (off-label at low risk)",
  "profile_fr": "Inhibiteur générique de l'HMG-CoA réductase (statine hydrophile) sur ordonnance uniquement. Réduit modestement le LDL-C (18–34 % dans les essais) avec un profil d'interactions CYP3A4 très faible. Indiquée dans les dyslipidémies et la prévention cardiovasculaire (CV) selon le risque global ; son usage « longévité » chez l'adulte sain à faible risque est hors-AMM. À discuter exclusivement avec un médecin.",
  "profile_en": "Off-patent prescription hydrophilic HMG-CoA reductase inhibitor (statin). Produces low-to-moderate LDL-C reductions (18–34% in RCTs) with minimal CYP3A4 drug-interaction burden. Approved for dyslipidemia and risk-based cardiovascular (CV) prevention; use purely for longevity in normolipidemic, low-risk adults is off-label. For physician discussion only — never self-medication.",
  "dose_form_fr": "Comprimés oraux référencés sur les notices FDA : 10, 20, 40 et 80 mg (certains génériques 30/60 mg). Schémas observés dans les essais (contexte uniquement, aucun conseil personnel) : 10–20 mg/j (MEGA) et 40 mg/j (WOSCOPS, CARE, PROSPER, ALLHAT-LLT). La notice signale un palier initial réduit (10 mg/j) en cas d'insuffisance rénale sévère ou de ciclosporine. Tout choix thérapeutique relève du prescripteur.",
  "dose_form_en": "US FDA-listed oral tablet strengths: 10, 20, 40, and 80 mg (some makers 30/60 mg). Observed published trial regimens (informational only — not personal advice): 10–20 mg/day (MEGA) and 40 mg once daily (WOSCOPS, CARE, PROSPER, ALLHAT-LLT). Labeling notes lower initial strength (10 mg/day) for severe renal impairment or concomitant cyclosporine. Prescribing and titration belong strictly to a physician.",
  "safety_fr": "Contre-indications : hypersensibilité, hépatopathie active ou élévation inexpliquée persistante des transaminases, grossesse et allaitement. Risques : myopathie, rhabdomyolyse, rare myopathie nécrosante auto-immune (IMNM) et légère hausse du risque de diabète incident (effet de classe RR 1,10 à intensité faible/modérée, CTT 2024). Suivi biologique discuté avec le médecin : bilan lipidique, ALT/AST initiales (puis si clinique), CK si douleurs musculaires, HbA1c/glycémie, eGFR (et K+ uniquement si contexte rénal/interactions).",
  "safety_en": "Contraindications: hypersensitivity, active liver disease or unexplained persistent transaminase elevation, pregnancy, and lactation. Key risks: myopathy, rhabdomyolysis, rare immune-mediated necrotizing myopathy (IMNM), and a modest class-level increase in new-onset diabetes (RR 1.10 for low/moderate-intensity statins, CTT 2024). Discussed lab monitoring: lipid panel, baseline ALT/AST (then if indicated), CK if symptomatic, HbA1c/fasting glucose, eGFR (and K+ only if renal/AKI or drug-interaction context).",
  "human_evidence_fr": "WOSCOPS (6 595 hommes, 40 mg/j, 4,9 ans) : événements coronariens -31 % (p<0,001), décès CV -32 % (p=0,033). Suivi 20 ans : mortalité totale HR 0,87 (0,80–0,94). Suivi ~30 ans (JAMA 2026, n=6 567) : mortalité CV -16 % (RR 0,84), IDM -20 %, RMST +0,41 an (0,01–0,80), mortalité totale HR 0,95 (0,89–1,01). CARE (post-IDM, n=4 159) : -24 % d'événements coronariens. PROSPER (70–82 ans, n=5 804) : critère composite HR 0,85, mais cognition, AVC et handicap inchangés (cancers HR 1,25, non confirmé en méta-analyse). MEGA (n=7 832, 10–20 mg/j) : CHD HR 0,67. ALLHAT-LLT (n=10 355, ouvert) : neutre (crossover 29–32 %).",
  "human_evidence_en": "WOSCOPS (6,595 men, 40 mg/day, 4.9 yr): coronary events -31% (P<0.001), CV death -32% (P=0.033). 20-yr follow-up: all-cause mortality HR 0.87 (0.80–0.94). ~30-yr legacy (JAMA 2026, n=6,567): CV mortality -16% (RR 0.84), MI -20%, RMST +0.41 yr (0.01–0.80), all-cause HR 0.95 (0.89–1.01). CARE (post-MI, n=4,159): -24% coronary events. PROSPER (ages 70–82, n=5,804): primary composite HR 0.85; stroke, cognition, and disability unchanged (cancer HR 1.25, not replicated in pooled meta-analysis). MEGA (n=7,832, 10–20 mg/day): CHD HR 0.67. ALLHAT-LLT (n=10,355, open-label): neutral (29–32% crossover).",
  "pk_liver_fr": "Molécule hydrophile quasiment non métabolisée par CYP3A4, limitant les interactions médicamenteuses par rapport aux statines lipophiles. Substrat des transporteurs hépatiques OATP1B1/1B3 (affinité moindre : Km 37/28 µM vs statines hydrophobes) ; les variants SLCO1B1 (CPIC 2022) peuvent modifier l'exposition et le risque musculaire. LiverTox : ALT/AST >3× LSN chez <1,2 % des patients (proche placebo) ; hépatite clinique aiguë rare (~≤1/100 000, latence 2–9 mois). Interactions notables : ciclosporine, clarithromycine et résines chélatrices (espacer ≥1 h avant ou ≥4 h après).",
  "pk_liver_en": "Hydrophilic molecule with minimal CYP3A4 metabolism, giving fewer drug-drug interactions than lipophilic statins. Substrate of hepatic OATP1B1/1B3 transporters (lower affinity: Km 37/28 µM vs hydrophobic statins); SLCO1B1 variants (CPIC 2022) may still alter exposure and SAMS risk. LiverTox: ALT/AST >3× ULN in <1.2% of trial patients (similar to placebo); symptomatic acute liver injury is rare (~≤1/100,000, latency 2–9 mo). Key interactions: cyclosporine, clarithromycin, and bile acid sequestrants (space ≥1 h before or ≥4 h after).",
  "pmids": [
    "43159101",
    "7566020",
    "8801446",
    "12457784",
    "12479764",
    "17011942",
    "38554713",
    "35152405"
  ],
  "refs": [
    {
      "label": "WOSCOPS 30-Year Legacy (JAMA 2026) — PMID 43159101",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43159101/"
    },
    {
      "label": "WOSCOPS Primary RCT (NEJM 1995) — PMID 7566020",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7566020/"
    },
    {
      "label": "PROSPER Elderly RCT (Lancet 2002) — PMID 12457784",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12457784/"
    },
    {
      "label": "CTT New-Onset Diabetes Meta-Analysis (2024) — PMID 38554713",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38554713/"
    },
    {
      "label": "NCBI LiverTox Monograph: Pravastatin",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548232/"
    },
    {
      "label": "FDA DailyMed: Pravastatin Sodium Labeling Search",
      "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?labeltype=all&query=pravastatin"
    }
  ]
}
```