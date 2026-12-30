<!-- task_key=supplement_evidence_audit:delta_tocotrienol | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Delta-Tocotrienol (`delta_tocotrienol`)

**Verdict: `TIER_3` (Preliminary / Targeted Human Signal — Unproven for Aging)**
**Category: `inflammation`**

### 1. Human Clinical Evidence (RCTs & Meta-Analyses)
Annatto-derived delta-tocotrienol (δ-T3) shows encouraging short-to-medium-term biomarker effects in NAFLD and bone turnover, yet fails Tier 2 standards for broad aging/longevity efficacy:

- **NAFLD (3 double-blind RCT reports, single research group, 300 mg BID):**
  - *12-wk pilot (n=71 enrolled: 35 vs 36; 64 completed; PMID 29749323):* Lowered ALT, AST, hs-CRP, MDA, and FLI (p<0.001) vs placebo, with **no ultrasound steatosis improvement**. No adverse effects reported.
  - *24-wk placebo RCT (n=71 ITT: 35 vs 36; SLCTR/2015/023; PMID 32951743):* Reduced FLI (MD −8.52, 95% CI −10.7 to −6.3), HOMA-IR (−0.37), hs-CRP (−0.61), MDA (−0.91), ALT (−8.86), and AST (−6.6; all p<0.001); ultrasound steatosis p=0.047. No adverse events. *(Note: identical 35/36 allocation strongly suggests possible cohort overlap between the 12-wk and 24-wk reports.)*
  - *48-wk active RCT vs α-tocopherol 268 mg BID (n=100 ITT; SLCTR/2019/038; PMID 35933083):* Both arms improved primary endpoints (FLI, CT liver-to-spleen attenuation ratio, HOMA-IR) and MDA vs baseline (p<0.001) with **no between-group difference**. δ-T3 outperformed α-tocopherol only on secondary markers (body weight, IL-6, TNF-α, leptin, cytokeratin-18, adiponectin; p<0.05). No adverse events.
  - *Limitation:* All three reports come from one research group, lack liver biopsies (fibrosis/NASH histology), and lack independent multicenter replication. Chin et al. (2023 systematic review; 8 animal, 4 human studies; PMID 36839192) likewise calls for more comprehensive human studies.
- **Postmenopausal Osteopenia (n=89, 12 wk; NCT02058420; PMID 29330573):** Annatto extract (70% purity: 90% δ-T3, 10% γ-T3) at 430 or 860 mg/day lowered urine NTX, serum sRANKL, sRANKL/OPG ratio, and urine 8-OHdG and increased BALP/NTX vs placebo, with **no added effect at 860 mg/day**. Strictly surrogate markers (no DEXA BMD or fracture outcomes).
- **Lipid Meta-Analysis (15 RCTs, 20 arms; PMID 32951713):** Zuo et al. (mostly mixed tocotrienol/TRF trials, not isolated δ-T3) found **null pooled effects on LDL-C (+0.095 mmol/L, I²=87.4%), TC (+0.010, I²=64.5%), and TG (−0.112, I²=67.4%)**. Only HDL-C rose (+0.146 mmol/L, I²=85.9%), with TG dropping (−0.177 mmol/L) only in the ≥200 mg/day subgroup.
- **Aging Gap:** Zero human RCTs test mortality, cardiovascular events, cognition, frailty, or validated aging clocks.

### 2. Oral Bioavailability & First-Pass Metabolism
Because δ-T3 binds weakly to hepatic α-TTP, it escapes VLDL retention and undergoes rapid **CYP4F2 ω-hydroxylation** to 13'-COOH metabolites and β-oxidation/sulfation to CEHC/CMBHC (Jiang, PMID 34785321). In Phase I healthy volunteers (n=36, 100–1,600 mg single or BID × 14 d; PMID 27278668), Tmax was 4–9.3 h (4.7–7.3 h multiple), t½ was 1.7–5.9 h (2.3–6.9 h multiple), multiple-dose AUC0–12 ranged 1,988–22,171 ng·h/mL, and **δ-CEHC/δ-CMBHC metabolites exceeded parent δ-T3 by 30–60×**. Presurgical Phase I data (n=25, NCT00985777; PMID 26844278) confirmed t½ ~4 h and high inter-individual variability; fed PK at 750–1,000 mg/day (n=6; PMID 27493840) showed Tmax 3.33–4 h and t½ ~2.7 h. Preclinically, 13'-COOH metabolites inhibit COX-1/-2 and 5-LOX and activate PPARγ/PXR.

### 3. Safety, Upper Limits, LiverTox & Interactions
- **Tolerability:** No adverse events at 600 mg/day × 48 wk (PMID 35933083) or up to 1,600 mg BID × 14 d (PMID 27278668); 1/25 oncology patients reported diarrhea at 3,200 mg/day (PMID 26844278).
- **Upper Limits:** EFSA’s adult UL (**300 mg/day**, bleeding risk) and NIH/IOM’s supplemental UL (**1,000 mg/day**) apply strictly to **α-tocopherol**; **no isomer-specific UL exists for δ-T3**. Notably, the NAFLD RCT dose (600 mg/day) is double EFSA’s α-tocopherol UL. FDA GRAS Notice No. 471 covers only specified food uses of annatto extracts.
- **LiverTox:** Monograph `NBK547852` (vitamin E broadly) shows **no idiosyncratic DILI**; no isolated δ-T3 LiverTox monograph exists.
- **Interactions:** Theoretical additive bleeding risk with **anticoagulants/antiplatelets** (warfarin, aspirin); monitor alongside **statins** (mevalonate pathway overlap) and **CYP450 substrates** (CYP4F2 clearance, preclinical PXR activation).

### 4. Verdict
Promising anti-inflammatory / metabolic-liver adjunct, but single-group NAFLD evidence (possible 12/24-wk overlap), non-superiority to α-tocopherol on primary endpoints, surrogate-only osteopenia data, null pooled LDL/TC/TG results, rapid CYP4F2 clearance, and no dedicated UL justify **`TIER_3`**.

```json
{
  "id": "delta_tocotrienol",
  "tier": 3,
  "category": "inflammation",
  "name_fr": "Delta-tocotriénol",
  "name_en": "Delta-Tocotrienol",
  "subtitle_fr": "Isomère de vitamine E issu du rocou (annatto) : signaux prometteurs sur la stéatose hépatique et l’inflammation, mais preuves de longévité encore préliminaires.",
  "subtitle_en": "Annatto-derived vitamin E isomer: promising signals for hepatic steatosis and inflammation, but human aging and hard-endpoint evidence remains preliminary.",
  "verdict_fr": "Niveau 3 — Preuves préliminaires / ciblées. Le delta-tocotriénol (δ-T3) se distingue de l’alpha-tocophérol par des signaux cliniques encourageants sur les marqueurs hépatiques et inflammatoires de la stéatose hépatique non alcoolique (NAFLD) et sur la résorption osseuse à court terme. Toutefois, son intérêt anti-âge global n’est pas démontré : aucun essai n’évalue la mortalité, les événements cardiovasculaires, la fibrose histologique ou la densité minérale osseuse. Les trois essais NAFLD proviennent d’une seule équipe, l’essai actif à 48 semaines n’a pas surpassé l’alpha-tocophérol sur ses critères principaux, et la méta-analyse lipides est nulle pour le LDL-C, le CT et les TG. Son usage reste exploratoire en attente d’essais multicentriques indépendants.",
  "verdict_en": "Tier 3 — Preliminary / targeted evidence. Delta-tocotrienol (δ-T3) stands out from alpha-tocopherol with encouraging short-to-medium-term human signals on hepatic, inflammatory, and oxidative-stress biomarkers in NAFLD and bone-turnover surrogates in osteopenia. However, broad anti-aging efficacy is unproven: no human trials measure mortality, cardiovascular events, biopsy-confirmed fibrosis, bone mineral density, or fractures. All three isolated δ-T3 NAFLD RCTs originate from one research group, the 48-week head-to-head trial did not outperform alpha-tocopherol on its primary endpoints, and the pooled tocotrienol lipid meta-analysis is null for LDL-C, total cholesterol, and triglycerides. Until independent multicenter trials with hard endpoints appear, δ-T3 remains exploratory rather than an established longevity supplement.",
  "profile_fr": "Le delta-tocotriénol est l’une des huit formes naturelles de vitamine E, caractérisée par une chaîne latérale isoprénoïde insaturée (trois doubles liaisons) et un noyau chromanol faiblement méthylé. Sa source commerciale dominante est l’extrait de graine de rocou (Bixa orellana / annatto), naturellement quasi exempt d’alpha-tocophérol (~90 % δ-T3 et ~10 % γ-T3 dans les extraits titrés étudiés). Mécaniquement, il module l’inflammation (hs-CRP, IL-6, TNF-α), le stress oxydatif (MDA, 8-OHdG) et l’apoptose hépatocytaire (cytokératine-18). Ses métabolites à longue chaîne (13'-COOH) générés par le foie inhibent COX-1/-2 et 5-LOX et activent PPARγ et PXR dans les modèles précliniques, suggérant qu’une part importante de son activité biologique passe par ses métabolites.",
  "profile_en": "Delta-tocotrienol is one of eight natural vitamin E vitamers, distinguished by an unsaturated isoprenoid side chain (three double bonds) and a monomethylated chromanol ring. The primary supplemental source is annatto seed extract (Bixa orellana), which is naturally nearly free of alpha-tocopherol (~90% δ-T3 and ~10% γ-T3 in studied extracts). Mechanistically, δ-T3 reduces inflammatory and oxidative biomarkers (hs-CRP, IL-6, TNF-α, MDA, 8-OHdG) and hepatocyte apoptosis signaling (cytokeratin-18). Its long-chain hepatic metabolites (13'-COOH) inhibit COX-1/-2 and 5-LOX and activate PPARγ and PXR in preclinical studies, suggesting that bioactive metabolites may drive much of the anti-inflammatory and metabolic activity attributed to non-α-tocopherol forms.",
  "dose_form_fr": "Aucune dose officielle ni apport recommandé spécifique au delta-tocotriénol n’existe. Dans les essais NAFLD sur l’humain, la dose étudiée est de 300 mg deux fois par jour (600 mg/j) pendant 12 à 48 semaines — soit le double de la limite supérieure (UL) européenne EFSA fixée à 300 mg/j pour l’alpha-tocophérol seul. Dans l’essai ostéopénie, 430 mg/j d’extrait de rocou (pureté 70 %, soit ~270 mg/j de δ-T3) ont eu des effets biomarqueurs comparables à 860 mg/j, sans bénéfice supplémentaire à haute dose. Privilégier une forme issue du rocou, pauvre en alpha-tocophérol, et prise au cours d’un repas contenant des lipides pour optimiser l’absorption micellaire. La sécurité à long terme au-delà de 48 semaines n’est pas établie.",
  "dose_form_en": "No official recommended intake or dosing standard exists specifically for delta-tocotrienol. Human NAFLD trials used 300 mg twice daily (600 mg/day) for 12 to 48 weeks — double EFSA’s 300 mg/day tolerable upper intake level (UL) established for alpha-tocopherol alone. In the 12-week postmenopausal osteopenia RCT, 430 mg/day of annatto tocotrienol extract (70% purity, ~270 mg/day δ-T3) matched 860 mg/day on bone turnover biomarkers with no added dose-response benefit. Annatto-derived preparations low in alpha-tocopherol taken with a fat-containing meal support micellar absorption and avoid competitive α-TTP interactions. Long-term safety beyond 48 weeks at high daily doses has not been formally established in humans.",
  "safety_fr": "Les essais cliniques rapportent une excellente tolérance à court terme : aucun événement indésirable signalé à 600 mg/j sur 48 semaines ni jusqu’à 1 600 mg deux fois par jour pendant 14 jours en phase I (diarrhée isolée à 3 200 mg/j chez 1/25 patient oncologique). Limites réglementaires : l’EFSA (300 mg/j) et le NIH/IOM (1 000 mg/j en suppléments) ne couvrent que l’alpha-tocophérol ; aucune UL dédiée n’existe pour le δ-T3. La notice GRAS n° 471 de la FDA concerne uniquement l’usage alimentaire d’extraits de rocou. LiverTox (NBK547852, vitamine E au sens large) ne rapporte pas d’hépatotoxicité idiosyncrasique. Précautions : risque théorique accru de saignement avec anticoagulants ou antiagrégants (warfarine, aspirine), suivi requis avec statines et substrats CYP450.",
  "safety_en": "Short-to-medium-term human tolerability appears favorable: no adverse events were reported at 600 mg/day over 48 weeks or up to 1,600 mg twice daily for 14 days in Phase I healthy volunteers (one case of diarrhea at 3,200 mg/day in 25 oncology patients). Regulatory limits — EFSA’s 300 mg/day UL and NIH/IOM’s 1,000 mg/day supplemental UL — apply exclusively to alpha-tocopherol; no isomer-specific UL exists for δ-T3. FDA GRAS Notice No. 471 covers annatto tocotrienols only for specified food uses. NIH LiverTox (NBK547852, vitamin E broadly) reports no idiosyncratic DILI. Key precautions include additive bleeding risk with anticoagulants/antiplatelets (warfarin, aspirin) and potential interactions with statins or CYP450-metabolized drugs.",
  "human_evidence_fr": "Trois rapports NAFLD d’une même équipe (SLCTR, δ-T3 300 mg ×2/j) : pilote 12 sem. (n=71, 64 completers, PMID 29749323) abaissant ALT, AST, hs-CRP, MDA et FLI sans gain échographique ; 24 sem. (n=71, chevauchement probable 35/36, PMID 32951743) améliorant FLI (−8,52), HOMA-IR (−0,37), hs-CRP, MDA, ALT, AST et stéatose (p=0,047) ; 48 sem. vs α-tocophérol 268 mg ×2/j (n=100, PMID 35933083) : parité sur FLI, ratio TDM foie/rate et HOMA-IR, mais baisse supérieure du poids, IL-6, TNF-α, leptine et CK-18. Ostéopénie (n=89, 12 sem., NCT02058420, PMID 29330573) : baisse de NTX, sRANKL et 8-OHdG (biomarqueurs seuls). Méta-analyse lipides (15 essais, PMID 32951713) : HDL-C +0,146 mmol/L (I²=85,9 %), nul sur LDL-C, CT et TG globaux.",
  "human_evidence_en": "Three double-blind NAFLD RCT reports from one group (SLCTR, δ-T3 300 mg BID): 12-wk pilot (n=71, 64 completed; PMID 29749323) lowered ALT, AST, hs-CRP, MDA, and FLI without ultrasound change; 24-wk trial (n=71, likely overlapping 35/36 cohort; PMID 32951743) improved FLI (−8.52), HOMA-IR (−0.37), hs-CRP, MDA, ALT, AST, and steatosis (p=0.047); 48-wk trial vs α-tocopherol 268 mg BID (n=100; PMID 35933083) matched control on primary endpoints (FLI, CT L/S ratio, HOMA-IR) while further reducing weight, IL-6, TNF-α, leptin, and CK-18. Osteopenia RCT (n=89, 12 wk, NCT02058420; PMID 29330573) lowered NTX, sRANKL, and 8-OHdG (surrogates only). Lipid meta-analysis (15 RCTs; PMID 32951713): HDL-C +0.146 mmol/L (I²=85.9%), null for LDL-C, TC, and TG overall.",
  "pk_liver_fr": "Biodisponibilité orale modérée, dépendante d’un repas gras et très variable entre individus. En phase I chez 36 sujets sains (100 à 1 600 mg, dose unique ou ×2/j pendant 14 jours, PMID 27278668), le Tmax atteint 4–9,3 h (4,7–7,3 h en répété), la demi-vie reste courte (1,7–5,9 h ; 2,3–6,9 h en répété) et l’AUC0-12 en doses multiples varie de 1 988 à 22 171 ng·h/mL. Contrairement à l’alpha-tocophérol, le δ-T3 se lie très faiblement à l’α-TTP hépatique : mal retenu dans les VLDL, il subit un fort premier passage via CYP4F2 (ω-hydroxylation en 13'-COOH puis β-oxydation en CEHC/CMBHC). Les métabolites atteignent 30 à 60× le taux de δ-T3 intact (PMID 27278668, PMID 34785321). Aucun signal d’hépatotoxicité n’est documenté.",
  "pk_liver_en": "Oral bioavailability is modest, fat-dependent, and highly variable across individuals. In Phase I healthy subjects (n=36, 100–1,600 mg single or BID × 14 d; PMID 27278668), Tmax ranged 4–9.3 h (4.7–7.3 h multiple dose), elimination half-life was short (1.7–5.9 h single; 2.3–6.9 h multiple), and multiple-dose AUC0–12 spanned 1,988–22,171 ng·h/mL. Unlike alpha-tocopherol, δ-T3 binds weakly to hepatic α-TTP, limiting VLDL retention and exposing it to extensive CYP4F2-initiated first-pass metabolism (ω-hydroxylation to 13'-COOH, then β-oxidation to CEHC/CMBHC). Plasma and urine metabolites reach 30–60× parent δ-T3 levels (PMID 27278668; PMID 34785321). No drug-induced liver injury signal has been documented.",
  "pmids": [
    "35933083",
    "32951743",
    "29749323",
    "29330573",
    "32951713",
    "36839192",
    "27278668",
    "34785321"
  ],
  "refs": [
    {
      "label": "Pervez et al. (2022) — NAFLD 48-wk RCT (PMID 35933083)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35933083/"
    },
    {
      "label": "Pervez et al. (2020) — NAFLD 24-wk RCT (PMID 32951743)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32951743/"
    },
    {
      "label": "Shen et al. (2018) — Osteopenia 12-wk RCT (PMID 29330573)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29330573/"
    },
    {
      "label": "Zuo et al. (2020) — Lipid Meta-Analysis (PMID 32951713)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32951713/"
    },
    {
      "label": "NIH LiverTox — Vitamin E Monograph (NBK547852)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK547852/"
    },
    {
      "label": "FDA GRAS Notice No. 471 — Annatto Tocotrienols",
      "url": "https://hfpappexternal.fda.gov/scripts/fdcc/index.cfm?set=GRASNotices&id=471"
    }
  ]
}
```