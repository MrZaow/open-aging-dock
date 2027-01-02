<!-- task_key=generics_evidence_audit:mizoribine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Mizoribine — Translational Evidence Audit (OpenAgingLab)

**Verdict:** `TIER_4` (Unfavorable Risk-Benefit for Longevity)  
**Status:** Rx-only (`rx: true`), off-patent nucleoside antimetabolite. Doctor-discussion summary only — not personal dosing or self-medication advice.

## 1. Regulatory Status
Mizoribine (**Bredinin**, from *Eupenicillium brefeldianum*) is approved by Japan's **PMDA** for renal transplant rejection (1984), lupus nephritis (1990), rheumatoid arthritis (1992), and primary nephrotic syndrome (1995), with generics in Japan and select Asian markets. It is **not FDA- or EMA-approved**; any longevity use is strictly off-label and unapproved outside Asia.

## 2. Mechanism & Geroscience Rationale
Mizoribine-5'-monophosphate selectively inhibits **IMPDH** (Ki ~10^-8 M) and GMP synthetase (Ki ~10^-5 M), blocking *de novo* guanine nucleotide synthesis and T/B lymphocyte proliferation without nucleic acid incorporation (PMID 10390602). Two preclinical studies drew geroscience interest:
- **Mouse HFD preprint:** *bioRxiv* 2024 (PMID 39553975) found 30-day mizoribine prevented high-fat-diet (60% kcal) but not low-fat-diet weight gain, cutting fat mass (preserving lean mass) via lower food intake and sarcolipin-linked muscle thermogenesis, with improved glucose tolerance.
- **In vitro HSP60/IL-6:** *Int J Mol Sci* 2024 (PMID 38928158) showed high concentrations promoted HSP60/HSP10 complex formation and suppressed IL-6.

**Gap:** PubMed (`mizoribine AND (aging OR longevity OR lifespan OR senescence OR healthspan)`) returned only 3 unrelated papers. There are **zero human longevity/healthspan RCTs** and **no mammalian lifespan studies**.

## 3. Landmark Human RCTs & Meta-Analyses (Disease Only)
- **Lupus Nephritis Phase 3 RCT — PMID 40085084 (*JAMA Netw Open*, 2025; NCT02256150):** 40 centers, China; n=250 randomized, 243 treated (mean age 34.6 y, 87.7% female). Oral mizoribine (50 mg TID = 150 mg/d) vs IV cyclophosphamide (0.5–1.0 g/m2, max 1.0 g/d x 6) plus oral glucocorticoid for 52 wk. Total remission: 66.1% (76/115) vs 76.8% (86/112); RR 0.861 (95% CI 0.729–1.016; margin 0.726). Treatment-related TEAEs: 80.5% vs 78.7% (URTI 33.3% vs 30.3%).
- **SRPNS Phase 3 RCT — PMID 43068040 (*MedComm*, 2026; NCT02257697):** Steroid-resistant primary nephrotic syndrome, China (n=239). Oral mizoribine (150 mg/d, 50 mg TID) vs IV cyclophosphamide with steroid taper. Week 52 remission: 50.9% vs 51.9%; RR 0.981 (95% CI 0.756–1.274; margin 0.674). TEAEs: 84.3% vs 85.0%.
- **Lupus Nephritis Meta-Analysis — PMID 41995998 (*Rheumatol Ther*, 2026):** 19 studies (4 RCTs, n=1,489). Inferior in induction (≤6 mo; proteinuria WMD 0.73, SLEDAI WMD 2.60) but comparable in maintenance (>6 mo). AEs: hyperuricemia, respiratory infections, leukopenia.
- **Renal Transplant NMA — PMID 41788723 (*Front Med*, 2026):** 11 RCTs on CNI maintenance. Similar 3-yr patient/graft survival vs MPA/MMF/CTX; lower GI AEs (SUCRA 90.2%), **higher BK viremia** (SUCRA 16.2%), lowest rejection rank (21.7%).
- **Pediatric IgA Nephropathy — PMID 38864363 (*Cochrane*, 2024):** Uncertain effects on proteinuria or eGFR.
- **Renal Transplant Meta-Analysis — PMID 35909831 (2022, n=1,103):** Lower GI (RR 0.28) and CMV (RR 0.59), higher **hyperuricemia** (RR 1.79, 95% CI 1.17–2.75). Caveat: abstract contradicts itself claiming "no significant difference" for acute rejection despite RR 1.50 (95% CI 1.11–2.01, P=0.008).

## 4. Observed Regimens, PK, Monitoring & Contraindications
- **Observed regimens (NOT dosing advice):** 50 mg oral TID (150 mg/d) + glucocorticoid in adult LN and SRPNS RCTs; Japanese transplant labeling lists 1–3 mg/kg/d maintenance adjusted for renal function.
- **PK:** Tmax 2–3 h, negligible hepatic metabolism, 65–100% unchanged renal excretion, t1/2 ~3 h normal (up to ~18 h in renal impairment); wide variability tied to CrCl (PMID 30386911; PMID 32803290).
- **Monitoring:** eGFR/creatinine, CBC (leukopenia), serum uric acid (ureteral uric acid stones reported, PMID 38172705), LFTs (AST/ALT/bilirubin), HBV/HCV screen, BK virus in transplant; HbA1c, lipids, and K+ reflect baseline/steroid co-therapy.
- **Contraindications:** Pregnancy/nursing (teratogenicity), hypersensitivity, live vaccines, severe active infection, severe myelosuppression.

## 5. Bottom Line
Valid Asian-market immunosuppressant for select renal diseases, but **zero human longevity evidence** plus immunosuppression/hyperuricemia risks warrant **`TIER_4`**.

```json
{
  "id": "mizoribine",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Mizoribine",
  "name_en": "Mizoribine",
  "subtitle_fr": "Immunosuppresseur IMPDH (Bredinin) — hors AMM UE/US, aucune donnée longévité",
  "subtitle_en": "IMPDH immunosuppressant (Bredinin) — unapproved in US/EU, zero longevity data",
  "verdict_fr": "Rapport bénéfice-risque défavorable pour la longévité (TIER 4). Aucun essai humain sur le vieillissement ni donnée de survie animale, face à des risques majeurs d'immunosuppression et d'hyperuricémie.",
  "verdict_en": "Unfavorable longevity risk-benefit (TIER 4). Zero human aging trials or mammalian lifespan data, outweighed by substantial immunosuppression, viral reactivation, and hyperuricemia risks.",
  "profile_fr": "Nucléoside imidazole hors brevet (Bredinin, isolé d'Eupenicillium brefeldianum), approuvé au Japon (PMDA) dès 1984 pour la greffe rénale, puis la néphrite lupique, la polyarthrite rhumatoïde et le syndrome néphrotique. Non approuvé par la FDA ni l'EMA. Après phosphorylation, il inhibe sélectivement l'IMPDH (Ki ~10⁻⁸ M) et la synthèse de novo des purines guanylées, bloquant la prolifération des lymphocytes T et B sans s'incorporer aux acides nucléiques (PMID 10390602). In vitro, à forte concentration, il favorise le complexe chaperon HSP60/HSP10 et freine l'IL-6 (PMID 38928158). Aucune utilisation géroprotectrice validée : toute démarche hors AMM reste déconseillée hors cadre médical spécialisé.",
  "profile_en": "Off-patent imidazole nucleoside (Bredinin, from Eupenicillium brefeldianum), PMDA-approved in Japan since 1984 for renal transplant rejection, lupus nephritis, rheumatoid arthritis, and primary nephrotic syndrome. Not FDA- or EMA-approved. Its phosphorylated metabolite selectively inhibits IMPDH (Ki ~10⁻⁸ M) and de novo guanine nucleotide synthesis, suppressing T and B lymphocyte proliferation without nucleic acid incorporation (PMID 10390602). High concentrations promote HSP60/HSP10 complex formation and dampen IL-6 in vitro (PMID 38928158). No validated geroprotective indication; off-label longevity use is unsupported and strictly discouraged outside specialist care.",
  "dose_form_fr": "Synthèse destinée uniquement au dialogue médical — aucun conseil de posologie personnelle ni d'automédication. Comprimés oraux et comprimés orodispersibles (génériques japonais / Bredinin, non commercialisés aux États-Unis ni dans l'UE). Schémas observés exclusivement dans les essais cliniques publiés : 50 mg trois fois par jour (150 mg/jour) associés à un corticoïde oral sur 52 semaines dans la néphrite lupique active (NCT02256150, PMID 40085084) et dans le syndrome néphrotique corticorésistant (NCT02257697, PMID 43068040). L'AMM japonaise mentionne 1 à 3 mg/kg/jour en entretien de greffe rénale, adaptés impérativement à la fonction rénale.",
  "dose_form_en": "Doctor-discussion summary only — never personal dosing or self-medication advice. Available as oral and orally disintegrating tablets in Japan/select Asian markets (Bredinin and generics; unavailable via FDA/EMA). Strictly observed trial regimens in adult autoimmune renal studies: 50 mg three times daily (150 mg/day) combined with oral glucocorticoid therapy over 52 weeks in active lupus nephritis (NCT02256150, PMID 40085084) and steroid-resistant nephrotic syndrome (NCT02257697, PMID 43068040). Japanese transplant labeling describes 1–3 mg/kg/day maintenance doses requiring strict adjustment for renal function.",
  "safety_fr": "Contre-indications : grossesse/désir de grossesse et allaitement (risque tératogène/embryotoxique des antimétabolites), hypersensibilité, vaccins vivants, infections actives sévères et myélosuppression sévère. Effets indésirables fréquents dans les ECR : infections respiratoires (~33 %, taux globaux d'EI 80,5 à 84,3 %), hyperuricémie (pouvant provoquer des calculs uriques urétéraux), leucopénie, risque accru de virémie à virus BK en transplantation (PMID 41788723) et réactivation VHB/VHC. Suivi biologique requis sous prescription : DFGe/créatinine, NFS, acide urique, bilan hépatique (ASAT/ALAT/bilirubine), dépistage VHB/VHC et BK virus selon contexte ; HbA1c, lipides et K+ suivent la corticothérapie associée.",
  "safety_en": "Contraindications: pregnancy/planning pregnancy and breastfeeding (antimetabolite teratogenicity/embryotoxicity risk), hypersensitivity, live vaccines, severe active infections, and severe myelosuppression. Observed RCT/meta-analytic harms include frequent respiratory infections (~33%; overall TEAE rates 80.5–84.3%), hyperuricemia (rare uric acid ureteral stones reported), leukopenia, increased BK polyomavirus viremia risk in renal transplant regimens (PMID 41788723), and HBV/HCV reactivation. Required clinical monitoring: eGFR/creatinine, CBC, serum uric acid, LFTs (AST/ALT/bilirubin), HBV/HCV screening, and BK surveillance where relevant; HbA1c, lipids, and K+ reflect baseline/steroid co-therapy tracking.",
  "human_evidence_fr": "Aucun essai humain sur la longévité, le vieillissement ou la santé métabolique du sujet sain, et aucune étude de survie animale (recherche PubMed : 0 étude pertinente). Seules deux pistes précliniques existent : une prépublication bioRxiv 2024 chez la souris sous régime gras (PMID 39553975, baisse de prise alimentaire et thermogenèse) et une étude in vitro HSP60/HSP10 (PMID 38928158). Chez l'humain malade, deux ECR de phase 3 montrent la non-infériorité orale face au cyclophosphamide IV sur 52 semaines : néphrite lupique (n=243, 66,1 % vs 76,8 %, RR 0,861, PMID 40085084) et syndrome néphrotique corticorésistant (n=239, 50,9 % vs 51,9 %, RR 0,981, PMID 43068040). Une méta-analyse 2026 (n=1 489, PMID 41995998) juge l'induction inférieure (≤6 mois) mais l'entretien comparable (>6 mois) ; données incertaines en IgA pédiatrique (PMID 38864363).",
  "human_evidence_en": "Zero human trials evaluate longevity, healthspan, aging biomarkers, or healthy-adult prevention, and no mammalian lifespan survival studies exist (PubMed aging search: 0 relevant hits). Only preliminary signals exist: a non-peer-reviewed 2024 bioRxiv mouse high-fat-diet preprint (PMID 39553975; reduced food intake, muscle thermogenesis) and in vitro HSP60/HSP10 IL-6 suppression (PMID 38928158). In diseased patients, two phase 3 noninferiority RCTs match IV cyclophosphamide at 52 weeks: lupus nephritis (n=243, 66.1% vs 76.8%, RR 0.861, PMID 40085084) and steroid-resistant nephrotic syndrome (n=239, 50.9% vs 51.9%, RR 0.981, PMID 43068040). A 2026 meta-analysis (n=1,489, PMID 41995998) found inferior induction efficacy (≤6 mo) but comparable maintenance (>6 mo); pediatric IgA nephropathy data remain uncertain (PMID 38864363).",
  "pk_liver_fr": "Absorption orale rapide avec pic plasmatique (Tmax) atteint en 2 à 3 heures, faible liaison aux protéines plasmatiques et transport cellulaire dépendant des transporteurs de nucléosides (ENT/CNT). Métabolisme hépatique négligeable : 65 à 100 % de la dose est éliminée sous forme inchangée dans les urines. Demi-vie d'élimination d'environ 3 heures chez le sujet sain, mais prolongée de manière marquée (2 à >18 heures) en cas d'insuffisance rénale. Une forte variabilité pharmacocinétique interindividuelle d'absorption et d'élimination est documentée chez le greffé rénal, fortement corrélée à la clairance de la créatinine (PMID 32803290), imposant un suivi rénal rigoureux et une adaptation posologique médicale.",
  "pk_liver_en": "Rapid oral absorption reaching peak plasma concentration (Tmax) in 2–3 hours, low plasma protein binding, and cellular handling via nucleoside transporters (ENT/CNT). Negligible hepatic metabolism; 65–100% of an oral dose is excreted unchanged in urine. Terminal elimination half-life averages ~3 hours in healthy subjects but prolongs markedly (2 to >18 hours) with impaired renal function. Clinical PK profiling in renal transplant recipients reveals wide inter-individual variability in both absorption and elimination (PMID 32803290), closely tied to creatinine clearance—making eGFR/creatinine tracking mandatory to prevent drug accumulation and toxicity.",
  "pmids": [
    "40085084",
    "43068040",
    "41995998",
    "41788723",
    "38864363",
    "39553975",
    "38928158",
    "32803290"
  ],
  "refs": [
    {
      "label": "JAMA Netw Open 2025 — LN Phase 3 RCT (NCT02256150)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40085084/"
    },
    {
      "label": "MedComm 2026 — SRPNS Phase 3 RCT (NCT02257697)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43068040/"
    },
    {
      "label": "Rheumatol Ther 2026 — LN Meta-Analysis",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41995998/"
    },
    {
      "label": "Front Med 2026 — Renal Transplant NMA",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41788723/"
    },
    {
      "label": "bioRxiv 2024 — Mouse Purine/HFD Preprint",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39553975/"
    },
    {
      "label": "ClinicalTrials.gov — NCT02256150",
      "url": "https://clinicaltrials.gov/study/NCT02256150"
    }
  ]
}
```