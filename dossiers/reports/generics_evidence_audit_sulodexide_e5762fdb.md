<!-- task_key=generics_evidence_audit:sulodexide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Sulodexide — Clinical Evidence Audit (`rx: true`, Off-Label Longevity)

> **Doctor-discussion summary only.** Sulodexide is an Rx-only glycosaminoglycan. This audit reviews published human trials, observed trial regimens, monitoring, and contraindications — **not** personal dosing or self-medication advice.

## Verdict: TIER_3 (Emerging / Mixed Vascular Evidence)

Sulodexide (~80% fast-moving/low-MW heparin fraction, ~20% dermatan sulfate; mean MW ~9 kDa; PMID 21872376) targets endothelial homeostasis and the glycocalyx (PMID 43163110). It shows convincing *niche* vascular/thrombotic RCT efficacy with a mild monotherapy bleeding profile, yet **failed two large diabetic nephropathy RCTs** (n=2,304 combined), lacks **FDA approval** and **centralized EMA authorization**, has unresolved **oral absorption uncertainty**, and has **zero healthy-adult longevity RCTs**.

## Landmark Human RCTs & Meta-Analyses

### Supportive Vascular Evidence
- **SURVET — Secondary VTE Prevention (PMID 26408273; Andreozzi et al., *Circulation* 2015):** Double-blind RCT, n=615 with first unprovoked VTE after 3–12 mo oral anticoagulation. Observed trial regimen: oral **500 LSU twice daily** × 2 yrs with compression stockings. VTE recurrence: **15/307 vs 30/308 (HR 0.49, 95% CI 0.27–0.92, p=0.02)**; LTFU-as-failure RR 0.54 (0.35–0.85, p=0.009). Zero major bleeds; 2 clinically relevant bleeds/arm. Consistent with a 2025 VTE meta-analysis (11 studies, n=3,364; recurrence RR 0.59, 0.44–0.80, p<0.001; PMID 40484836).
- **CV & Mortality Meta-Analysis (PMID 33086402; Bikdeli et al., *Semin Thromb Hemost* 2020):** Random-effects pooling of **6 RCTs (n=7,596; median follow-up 11.6 mo)** in post-MI, VTE, PAD, or CV-risk/nephropathy. Odds ratios: **all-cause mortality OR 0.67 (0.52–0.85, p=0.001)**, **CV mortality OR 0.44 (0.22–0.89, p=0.02)**, **MI OR 0.70 (0.51–0.96, p=0.03)**, **VTE OR 0.44 (0.24–0.81, p=0.008)**, **DVT OR 0.41 (0.26–0.65, p<0.001)**; stroke (OR 0.78, NS), PE (OR 0.92, NS), bleeding (OR 1.14, 0.47–2.74, p=0.48). *Caveat:* heterogeneous cohorts, short follow-up, no healthy-aging trials.
- **Chronic Venous Disease & Ulcers:** Cochrane review (PMID 27251175; 4 RCTs, n=463): 3 pooled RCTs improved complete ulcer healing with compression (**49.4% vs 29.8%; RR 1.66, 1.30–2.12**, **low quality**); AEs very low quality (RR 1.44, 0.48–4.34). Bignamini & Matuška (PMID 31989486; 23 studies, n=7,153; 13 quantitative, n=1,901): reduced pain, cramps, heaviness, edema, and inflammatory mediators; 3% overall AE incidence (RR 1.31 vs control, NS).
- **Glycocalyx Pilot (PMID 20865240; Broekhuizen et al., *Diabetologia* 2010):** Mechanistic study (10 T2D males vs 10 controls; observed regimen **200 mg/d oral × 2 mo**). Sublingual (0.64→0.93 µm) and retinal (5.38→5.88 µm) glycocalyx rose (p<0.05), hyaluronidase fell (78→72 U/mL, p<0.05), TER(alb) trended lower (5.6%→4.0%).

### Negative / Inconclusive Trials
- **Sun-micro (PMID 21872376; Lewis et al., *AJKD* 2011):** n=1,056, T2D + microalbuminuria on max ACEi/ARB (observed **200 mg/d oral**). Primary endpoint (normoalbuminuria or ≥50% ACR drop): **16.5% vs 18.4% (failed)**; authors could not confirm GI absorption.
- **Sun-MACRO (PMID 22034636; Packham et al., *JASN* 2012):** T2D + renal impairment + macroalbuminuria (>900 mg/d) on max ARB. Planned n=2,240; **halted early at n=1,248** (1,029 person-yrs). Composite (SCr doubling, ESRD, or SCr ≥6.0 mg/dL): **26 vs 30 events** — no renoprotection (echoed in PMID 42667964).
- **Vascular Dementia (PMID 42635820; 2026 SR/MA):** 16 RCTs (n=5,668); only 1 non-poolable sulodexide trial — no established cognitive benefit.
- **2026 Endothelial Review (PMID 43163110):** Adequately powered RCTs remain needed for hard CV/renal outcomes.

## PK, Contraindications & Lab Monitoring
- **PK / Clearance:** Oral bioavailability ~40–60% in PK literature (lower ~20% estimates exist; GI absorption unverified in Sun-micro). Oral `t1/2` ~18–25 h (~12 h IV), reflecting endothelial/renal/hepatic uptake. Negligible CYP450 metabolism. Excretion: ~55% renal (96 h) + ~23% biliary/fecal; caution in severe renal or hepatic impairment.
- **Contraindications (national SmPCs):** Hypersensitivity to sulodexide/heparin/heparinoids; active bleeding or hemorrhagic diathesis; concurrent therapeutic anticoagulants without specialist oversight; pregnancy and lactation.
- **Labs to Discuss with a Clinician:** CBC/platelets, coagulation (aPTT, bleeding signs), eGFR/creatinine & UACR, lipids, HbA1c, AST/ALT, and K+ in CKD/RAAS-blockade settings.

## Regulatory & Off-Label Status
- **US:** Not FDA-approved. **EU:** No central EMA authorization; nationally licensed in select countries (e.g., Italy, Spain, Eastern Europe; Vessel Due F / Aterina / Angioflux) for vascular/venous indications. **Longevity:** Strictly off-label.

```json
{
  "id": "sulodexide",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Sulodexide",
  "name_en": "Sulodexide",
  "subtitle_fr": "Glycosaminoglycane oral — endothélium et prévention veineuse (Rx, hors AMM longévité)",
  "subtitle_en": "Oral glycosaminoglycan — endothelium and venous prevention (Rx, off-label longevity)",
  "verdict_fr": "Signaux vasculaires prometteurs, deux grands essais rénaux négatifs — aucun essai en longévité saine (à discuter avec un médecin).",
  "verdict_en": "Promising vascular signals, two large negative renal trials — zero healthy-aging RCTs (doctor discussion only).",
  "profile_fr": "Mélange purifié de glycosaminoglycanes (env. 80 % fraction héparine à migration rapide / bas poids moléculaire, env. 20 % dermatane sulfate ; masse moyenne ~9 kDa) ciblant l'homéostasie endothéliale et le glycocalyx. Action antithrombotique, profibrinolytique et anti-inflammatoire avec faible impact sur la coagulation systémique. Non approuvé par la FDA aux États-Unis ni par procédure centralisée EMA ; autorisé nationalement dans certains pays européens (ex. Italie, Espagne) pour la maladie veineuse chronique et les ulcères veineux. Strictement hors AMM pour le vieillissement ou la longévité.",
  "profile_en": "Purified glycosaminoglycan mixture (~80% fast-moving/low-molecular-weight heparin fraction, ~20% dermatan sulfate; mean MW ~9 kDa) targeting endothelial homeostasis and the glycocalyx. Exhibits antithrombotic, profibrinolytic, and anti-inflammatory effects with minimal systemic anticoagulation at studied oral exposures. Not FDA-approved in the US and not centrally authorized by the EMA; approved via national procedures in select European countries (e.g., Italy, Spain) for chronic venous disease and venous leg ulcers. Strictly off-label for aging or longevity.",
  "dose_form_fr": "Synthèse destinée à la discussion médicale uniquement (aucune posologie personnelle ni automédication). Formulations Rx étudiées : capsules orales (unités lipasémiques LSU ou mg) et formes parentérales IM/IV. Schémas observés dans les essais : 500 LSU deux fois par jour par voie orale pendant 2 ans en relais d'anticoagulation dans SURVET (prévention secondaire de la MTEV) ; 200 mg/jour par voie orale dans Sun-micro (néphropathie diabétique, résultat négatif) et sur 2 mois dans l'étude pilote sur le glycocalyx (Broekhuizen 2010). La biodisponibilité orale varie selon la formulation et reste incertaine cliniquement.",
  "dose_form_en": "Doctor-discussion summary only (no personal dosing or self-medication advice). Studied Rx formulations include oral capsules (lipasemic units [LSU] or mg) and parenteral IM/IV preparations. Observed trial regimens only: oral 500 LSU twice daily for 2 years post-anticoagulation in SURVET (secondary VTE prevention); oral 200 mg/day in Sun-micro (diabetic nephropathy, negative outcome) and for 2 months in the small glycocalyx pilot (Broekhuizen 2010). Oral bioavailability varies by formulation and remains clinically uncertain.",
  "safety_fr": "Contre-indications classiques (RCP nationaux) : hypersensibilité au sulodexide, à l'héparine ou aux héparinoïdes, syndrome hémorragique actif ou diathèse hémorragique, anticoagulation concomitante (héparine/AVK/AOD) sans suivi spécialisé, grossesse et allaitement. Risque hémorragique faible en monothérapie (OR 1,14 ; IC 95 % 0,47–2,74, p=0,48 dans Bikdeli 2020 ; 0 hémorragie majeure dans SURVET) mais additif avec antiagrégants/anticoagulants. Suivi biologique à discuter avec le médecin : NFS/plaquettes, hémostase (TCA, signes de saignement), DFGe/créatinine et rapport albuminurie/créatininurie, lipides, HbA1c, bilan hépatique et K+ en contexte rénal/blocage du SRAA.",
  "safety_en": "Standard SmPC contraindications: hypersensitivity to sulodexide, heparin, or heparinoids; active bleeding or hemorrhagic diathesis; concurrent therapeutic anticoagulation (heparin/oral anticoagulants) without specialist oversight; pregnancy and lactation. Monotherapy bleeding risk appears low (OR 1.14, 95% CI 0.47–2.74, p=0.48 in Bikdeli 2020; zero major bleeds in SURVET) yet additive with antiplatelets or anticoagulants. Lab monitoring to discuss with a clinician: CBC/platelets, coagulation (aPTT, bleeding signs), eGFR/creatinine and UACR, lipids, HbA1c, liver enzymes, and K+ in CKD/RAAS-blockade settings.",
  "human_evidence_fr": "Positif ciblé : SURVET (Circulation 2015, n=615, 2 ans) réduit la récidive de MTEV (15/307 vs 30/308 ; HR 0,49, IC 95 % 0,27–0,92, p=0,02) sans hémorragie majeure. Méta-analyse Bikdeli 2020 (6 ECR, n=7 596, suivi médian 11,6 mois) : mortalité toutes causes OR 0,67 (0,52–0,85), mortalité CV OR 0,44 (0,22–0,89), IDM OR 0,70 (0,51–0,96), TVP OR 0,41 (0,26–0,65), AVC/EP non significatifs ; cohortes hétérogènes. Ulcères veineux (Cochrane 2016, 4 ECR, n=463) : RR 1,66 (faible certitude). Glycocalyx DT2 (Broekhuizen 2010, n=10+10) : hausse sublinguale/rétinienne. Échecs majeurs : Sun-micro (n=1 056, 16,5 % vs 18,4 %) et Sun-MACRO (n=1 248, arrêté tôt, 26 vs 30 événements) sans néphroprotection diabétique.",
  "human_evidence_en": "Targeted positives: SURVET (Circulation 2015, n=615, 2 yrs) cut VTE recurrence (15/307 vs 30/308; HR 0.49, 95% CI 0.27–0.92, p=0.02) with zero major bleeds. Bikdeli 2020 meta-analysis (6 RCTs, n=7,596, median follow-up 11.6 mo): all-cause mortality OR 0.67 (0.52–0.85), CV mortality OR 0.44 (0.22–0.89), MI OR 0.70 (0.51–0.96), DVT OR 0.41 (0.26–0.65); stroke/PE NS; heterogeneous indications. Venous ulcers (Cochrane 2016, 4 RCTs, n=463): RR 1.66 (low certainty). T2D glycocalyx pilot (Broekhuizen 2010, n=10+10): thicker sublingual/retinal layer. Major failures: Sun-micro (n=1,056, 16.5% vs 18.4%) and Sun-MACRO (n=1,248, halted early, 26 vs 30 events) showed no diabetic renoprotection.",
  "pk_liver_fr": "Biodisponibilité orale rapportée d'environ 40–60 % dans la littérature pharmacocinétique (estimations parfois dès 20 % selon les sources), mais Sun-micro n'a pas pu confirmer l'absorption digestive effective du produit étudié. Demi-vie d'élimination prolongée après prise orale (~18–25 h ; ~12 h en IV) liée au captage endothélial, rénal et hépatique puis au relargage lent. Polymère glycosaminoglycane sans métabolisme hépatique significatif via le cytochrome P450 (faible risque d'interaction CYP). Élimination principalement rénale (~55 % sur 96 h) et biliaire/fécale (~23 %) : prudence et suivi de l'hémostase en cas d'insuffisance rénale ou hépatique sévère.",
  "pk_liver_en": "Reported oral bioavailability is roughly 40–60% in pharmacokinetic reviews (ranges from ~20% cited elsewhere), yet Sun-micro could not confirm effective gastrointestinal absorption of the administered capsules. Prolonged terminal half-life after oral dosing (~18–25 h; ~12 h IV) reflects endothelial, renal, and hepatic tissue uptake with slow release. As a glycosaminoglycan polymer, it undergoes negligible hepatic CYP450 metabolism (low CYP interaction liability). Excretion is primarily renal (~55% over 96 h) plus biliary/fecal (~23%), warranting caution and coagulation monitoring in severe renal or hepatic impairment.",
  "pmids": [
    "26408273",
    "33086402",
    "22034636",
    "21872376",
    "27251175",
    "31989486",
    "20865240",
    "43163110"
  ],
  "refs": [
    {
      "label": "SURVET RCT — Andreozzi et al. (Circulation, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26408273/"
    },
    {
      "label": "CV & mortality meta-analysis — Bikdeli et al. (Semin Thromb Hemost, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33086402/"
    },
    {
      "label": "Sun-MACRO RCT — Packham et al. (JASN, 2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22034636/"
    },
    {
      "label": "Sun-micro RCT — Lewis et al. (AJKD, 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21872376/"
    },
    {
      "label": "Venous leg ulcers — Cochrane Review (Wu et al., 2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27251175/"
    },
    {
      "label": "Glycocalyx pilot — Broekhuizen et al. (Diabetologia, 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20865240/"
    }
  ]
}
```