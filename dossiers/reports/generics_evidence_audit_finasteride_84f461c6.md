<!-- task_key=generics_evidence_audit:finasteride | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_4 (Off-Label Longevity / Geroprotection)

**Finasteride** (off-patent Rx-only Type II 5α-reductase inhibitor) is effective for approved indications — **symptomatic BPH (5 mg)** and **male androgenetic alopecia (1 mg)** — but fails as a longevity drug in healthy adults. Large RCT mortality follow-up is **null**, no human aging-biomarker trials exist, preclinical *Drosophila* lifespan data are **negative**, and risks (sexual dysfunction, neuropsychiatric warnings incl. suicidal ideation, teratogenicity, ~50% PSA masking) outweigh unproven aging benefits.

> **Medical framing:** Physician-discussion evidence summary only — never personal dosing or self-medication advice. Longevity/aging use is **off-label**.

### 1. Landmark Human RCTs & Hard Endpoints

- **All-Cause Mortality (NULL) — PCPT 18-Yr (`PMID:23944298`, *NEJM* 2013):** In 18,880 men (5 mg/d vs placebo), 15-yr survival was **78.0% vs 78.2%** (**HR 1.02; 95% CI 0.97–1.08; P=0.46**; 2,538 vs 2,496 deaths). Prostate cancer incidence fell (10.5% vs 14.9%; RR 0.70, P<0.001), while Gleason 7–10 was modestly higher (3.5% vs 3.0%; RR 1.17, 1.00–1.37; P=0.05).
- **Prostate Cancer Mortality (NS) — PCPT 18.4-Yr (`PMID:30673548`, *NEJM* 2019):** Over 296,842 person-yr, **42 vs 56 deaths** (HR 0.75; 95% CI 0.50–1.12) showed no excess lethal tumor risk and no statistically significant survival gain.
- **PCa Incidence — PCPT 7-Yr (`PMID:12824459`, *NEJM* 2003):** In 18,882 men ≥55 yr (PSA ≤3.0 ng/mL), 5 mg/d reduced prevalence by **24.8%** (18.4% vs 24.4%; P<0.001) but raised Gleason 7–10 tumors (**6.4% vs 5.1%**, P=0.005; 37.0% vs 22.2% of tumors) and sexual side effects. FDA declined chemoprevention approval.
- **BPH — MTOPS (`PMID:14681504`, *NEJM* 2003):** In 3,047 men (4.5 yr), finasteride cut clinical progression **34%** (P=0.002; **66%** with doxazosin, P<0.001) and lowered retention/surgery (P<0.001) — organ-specific, not geroprotective.
- **Cardiovascular — TriNetX (`PMID:43223436`, *Am J Med* 2026):** Propensity-matched post-CV event men continuing tamsulosin vs switching to 5-ARI (n=1,451/arm, days 90–730) had more composite CV events (39.0% vs 29.8%; HR 1.331, 1.174–1.508), HF (30.5% vs 21.6%), and MI (8.1% vs 4.1%), but **identical mortality (HR 1.007; 0.814–1.245)**. Non-causal.
- **Aging Biomarkers & Preclinical:** No human epigenetic, frailty, or renal-aging trials exist. A 2026 *Drosophila*/mouse study (`PMID:42891761`, *Biogerontology*) showed **shortened lifespan in both sexes**, intestinal ROS, and NMJ/locomotor decline. For AGA, a 2026 NMA (`PMID:42512824`, *Medicina*) ranked topical minoxidil 5% above topical finasteride.

### 2. Neuropsychiatric, Dementia & PFS Nuance

- **Dementia:** Swedish cohort (`PMID:36547981`, *JAMA Netw Open* 2022; n=2,236,876) found early dementia HR 1.22 (1.17–1.28) attenuating to **NS >4 yr** (detection bias).
- **Depression & Suicide:** Older pooling (`PMID:33814544`, OR 2.14; 1.40–3.27) and Swedish data (depression HR 1.61; 1.48–1.75; suicide HR 1.22, NS) contrast with a 2024 meta-analysis (n=2,213,600; `PMID:38692949`, *Eur Urol Focus*: depression aHR 1.30, 0.85–2.00; suicide aHR 1.30, 0.65–2.61). **EMA PRAC (May 2025)** confirmed suicidal ideation on 1 mg/5 mg tablets (unknown frequency) with a 1 mg patient card.
- **PFS:** PCPT Medicare linkage (`PMID:42628582`, *Urology* 2026; 14,239 men, median 20 yr, 267,983 person-yr) linked **0/22 PFS conditions** to finasteride.

### 3. PK, Contraindications & Monitoring

- **PK (FDA/DailyMed PROSCAR, Mar 2026):** Bioavailability ~63% (food-independent), Tmax 1–2 h, Vd ~76 L, ~90% protein-bound. Hepatic **CYP3A4** metabolism (metabolites ≤20% active); t1/2 ~6 h (≥70 yr: ~8 h) with tight Type II enzyme binding. Excretion ~39% urine, ~57% feces. Caution in hepatic impairment; **no renal dose adjustment**. No clinically relevant CYP DDIs (warfarin, digoxin, theophylline, propranolol, antipyrine).
- **Monitoring:** Contraindicated in **pregnancy/women of childbearing potential** (male fetal teratogenicity; avoid crushed tablets) and hypersensitivity. Monitor serial **PSA** (~50% drop by 6 mo), **LFTs (ALT/AST)**, **mood/suicidality**, **sexual function**, and breast exam; `eGFR` for LUTS workup (`lipids`/`HbA1c`/BP routine; no drug-specific K+/CK monitoring).

```json
{
  "id": "finasteride",
  "tier": 4,
  "category": "cells",
  "rx": true,
  "name_fr": "Finastéride",
  "name_en": "Finasteride",
  "subtitle_fr": "Inhibiteur de la 5α-réductase de type II : survie neutre à 18 ans (PCPT), sans preuve géroprotectrice et à balance bénéfice/risque défavorable chez l'adulte sain.",
  "subtitle_en": "Type II 5α-reductase inhibitor: null 18-year survival in PCPT, no human geroprotection evidence, and unfavorable risk-benefit for longevity in healthy adults.",
  "verdict_fr": "Tier 4 (géroprotection / longévité chez l'adulte sain). Bien qu'approuvé et utile dans ses indications urogénitales et dermatologiques (hypertrophie bénigne de la prostate [HBP] à 5 mg, alopécie androgénétique masculine à 1 mg), le finastéride n'a démontré aucun bénéfice sur la mortalité toutes causes (HR 1,02 ; IC95 % 0,97–1,08 à 18 ans dans PCPT) ni sur la mortalité spécifique par cancer de la prostate. Aucun essai pilote de vieillissement humain (horloges épigénétiques, fragilité) n'existe, et une étude préclinique 2026 rapporte même un raccourcissement de la durée de vie chez la drosophile. Les risques sexuels, le masquage du PSA (~50 %), la tératogénicité et les alertes neuropsychiatriques (dépression, idées suicidaires confirmées par l'EMA en 2025) rendent la balance bénéfice/risque défavorable hors indication approuvée.",
  "verdict_en": "Tier 4 (longevity/geroprotection in healthy adults). Although approved and effective for symptomatic benign prostatic hyperplasia (BPH, 5 mg) and male androgenetic alopecia (1 mg), finasteride showed no all-cause mortality benefit over 18 years in the PCPT trial (HR 1.02; 95% CI 0.97–1.08; P=0.46) and no statistically significant reduction in prostate cancer mortality. No human aging pilot trials (epigenetic clocks, frailty, healthspan) exist, and a 2026 preclinical study even reported shortened lifespan and increased ROS in Drosophila. Sexual adverse events, ~50% PSA suppression, teratogenicity, and neuropsychiatric warnings (depression and EMA 2025-confirmed suicidal ideation on tablets) yield an unfavorable risk-benefit profile outside approved indications.",
  "profile_fr": "Le finastéride est un stéroïde synthétique 4-azastéroïde inhibant sélectivement la 5α-réductase de type II, bloquant la conversion intracellulaire de la testostérone en dihydrotestostérone (DHT) dans la prostate, le cuir chevelu et d'autres tissus androgénodépendants. Sur le plan de la biologie du vieillissement, l'intérêt théorique porte sur l'atténuation de la prolifération cellulaire prostatique (chimioprévention oncologique) et la modulation androgénique tissulaire. Toutefois, il ne cible pas de voie géroprotectrice conservée et la baisse de neurostéroïdes centraux (comme l'alloprégnanolone) soulève des signaux neuropsychiatriques. Médicament hors brevet sur ordonnance uniquement, non approuvé pour le vieillissement ou la prévention primaire du cancer de la prostate.",
  "profile_en": "Finasteride is a synthetic 4-azasteroid that selectively inhibits Type II 5α-reductase, blocking intracellular conversion of testosterone to dihydrotestosterone (DHT) in the prostate, scalp, and other androgen-sensitive tissues. Its theoretical aging relevance centers on attenuating androgen-driven prostatic cellular proliferation (cancer chemoprevention) and tissue remodeling. However, it does not target core conserved longevity pathways, and central neurosteroid depletion (e.g., allopregnanolone) raises neuropsychiatric safety concerns. Off-patent and prescription-only; not FDA/EMA-approved for longevity, aging, or primary prostate cancer chemoprevention.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (à discuter exclusivement avec un médecin — aucun conseil de posologie personnelle ni d'automédication) : comprimés pelliculés oraux de 5 mg/jour dans les grands essais prostatiques (PCPT pendant 7 ans pour la prévention du cancer de la prostate ; MTOPS pendant 4,5 ans en moyenne pour la progression de l'HBP, en monothérapie ou associé à la doxazosine), et 1 mg/jour oral dans l'indication approuvée d'alopécie androgénétique masculine. Des formulations topiques en spray ou solution sont également étudiées hors AMM dans l'alopécie (revue/méta-analyse en réseau 2026), mais sans donnée de longévité. L'usage pour le vieillissement ou la longévité est strictement hors AMM.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — no personal dosing or self-medication advice): oral film-coated tablets at 5 mg/day in landmark prostate trials (PCPT for 7 years in prostate cancer prevention; MTOPS for a mean 4.5 years in BPH progression, alone or with doxazosin), and 1 mg/day orally in approved male androgenetic alopecia. Topical finasteride sprays/solutions have also been evaluated off-label for male alopecia (2026 network meta-analysis), with no systemic longevity endpoints. Any use targeting aging or longevity is strictly off-label.",
  "safety_fr": "USAGE HORS AMM pour la longévité/vieillissement. Contre-indications absolues : grossesse et femmes en âge de procréer (risque tératogène sur les organes génitaux externes du fœtus mâle ; ne pas manipuler de comprimés écrasés/cassés), hypersensibilité ; non indiqué chez la femme ni l'enfant. Effets indésirables : dysfonctions sexuelles (libido, érection, éjaculation/orgasme), gynécomastie, signal post-commercialisation rare de cancer du sein masculin, dépression et idées suicidaires (confirmées en 2025 par le PRAC/EMA pour les comprimés 1 mg et 5 mg ; carte patient obligatoire pour 1 mg). Surveillance requise : PSA sérique régulier (baisse ~50 % dès 6 mois à corriger lors du dépistage), bilan hépatique (ALT/AST), évaluation de l'humeur et du risque suicidaire, fonction sexuelle et palpation mammaire ; eGFR si uropathie obstructive, sans ajustement rénal ni suivi spécifique K+/CK requis.",
  "safety_en": "OFF-LABEL for longevity/aging. Absolute contraindications: pregnancy and women of childbearing potential (teratogenic risk to male fetal external genitalia; avoid handling crushed/broken tablets), hypersensitivity; not indicated in women or children. Adverse effects: sexual dysfunction (decreased libido, ED, ejaculation/orgasm disorders), gynecomastia, rare postmarketing male breast cancer signal, depression, and suicidal ideation (confirmed by EMA PRAC in May 2025 for 1 mg and 5 mg tablets; patient card required for 1 mg). Required monitoring: serial serum PSA (drops ~50% by 6 months; adjust interpretation for prostate cancer screening), liver enzymes (ALT/AST), mood/suicidality screening, sexual function, and breast exam; eGFR/creatinine if assessing obstructive uropathy (no renal dose adjustment, no drug-specific K+/CK monitoring required).",
  "human_evidence_fr": "Mortalité/longévité : nul dans PCPT (18 ans, n=18 880) : survie à 15 ans 78,0 % vs 78,2 % (HR 1,02 ; IC95 % 0,97–1,08 ; P=0,46) et mortalité prostatique non significative à 18,4 ans (42 vs 56 décès ; HR 0,75 ; 0,50–1,12). Cancer prostatique (PCPT, 7 ans, n=18 882) : prévalence -24,8 % (18,4 % vs 24,4 % ; P<0,001) mais Gleason 7–10 accru (6,4 % vs 5,1 % ; P=0,005 ; RR 1,17 à 18 ans). HBP (MTOPS, n=3 047, 4,5 ans) : progression -34 % (-66 % avec doxazosine). Neuro/PFS : cohorte suédoise (2,24 M) avec démence atténuée >4 ans (biais de détection) et dépression persistante (HR 1,61), méta-analyse 2024 (2,21 M) non significative (aHR 1,30), et suivi PCPT-Medicare 2026 (267 983 personnes-années) sans lien avec les 22 affections du PFS. CV (TriNetX 2026) : non causal, mortalité neutre (HR 1,007).",
  "human_evidence_en": "Mortality/longevity: null in PCPT (18-year follow-up, n=18,880): 15-year survival 78.0% vs 78.2% (HR 1.02; 95% CI 0.97–1.08; P=0.46); 18.4-year prostate cancer mortality non-significant (42 vs 56 deaths; HR 0.75; 95% CI 0.50–1.12). Prostate cancer (PCPT 7-year RCT, n=18,882): 24.8% lower overall prevalence (18.4% vs 24.4%; P<0.001) offset by higher Gleason 7–10 disease (6.4% vs 5.1%; P=0.005; 18-year RR 1.17). BPH (MTOPS, n=3,047, 4.5 yr): 34% lower clinical progression (66% with doxazosin). Neuro/PFS safety: Swedish cohort (2.24M men) showed dementia attenuated >4 yr (detection bias) and persistent depression (HR 1.61), whereas a 2024 meta-analysis (2.21M) found NS depression/suicide (aHR 1.30) and 2026 PCPT-Medicare linkage (267,983 person-years) linked 0 of 22 PFS conditions to finasteride. CV (TriNetX 2026): non-causal, neutral mortality (HR 1.007).",
  "pk_liver_fr": "Absorption : biodisponibilité orale moyenne de 63 % (34–108 %) pour 5 mg, indépendante de l'alimentation ; Tmax 1–2 h, Cmax ~37 ng/mL. Distribution : Vd ~76 L, liaison aux protéines plasmatiques ~90 %. Métabolisme hépatique extensif principalement via CYP3A4 en deux métabolites peu actifs (≤20 % de l'activité inhibitrice). Élimination : clairance plasmatique ~165 mL/min ; demi-vie terminale moyenne ~6 h chez l'adulte jeune (3–16 h), portée à ~8 h dès 70 ans (6–15 h), mais dissociation lente du complexe enzymatique de type II prolongeant l'effet tissulaire. Excrétion : ~39 % dans les urines (métabolites) et ~57 % dans les fèces. Insuffisance hépatique : non étudiée formellement, prudence recommandée. Insuffisance rénale : aucun ajustement posologique requis. Interactions : n'affecte pas cliniquement les CYP (aucune interaction avec warfarine, digoxine, théophylline, propranolol, antipyrine).",
  "pk_liver_en": "Absorption: mean oral bioavailability 63% (range 34–108%) for the 5 mg tablet, unaffected by food; Tmax 1–2 h, Cmax ~37 ng/mL. Distribution: mean Vd ~76 L, ~90% plasma protein bound. Hepatic metabolism: extensively metabolized in the liver primarily via CYP3A4 into two metabolites with ≤20% of parent 5α-reductase inhibitory activity. Elimination: mean plasma clearance ~165 mL/min; terminal plasma half-life ~6 h in young adults (range 3–16 h) and ~8 h in men ≥70 years (range 6–15 h), though tight Type II enzyme-complex binding sustains pharmacodynamic DHT suppression with once-daily dosing. Excretion: ~39% urinary (metabolites) and ~57% fecal. Hepatic impairment: not formally studied; exercise caution. Renal impairment: no dosage adjustment required (compensatory fecal clearance). DDIs: does not clinically modulate CYP enzymes; no meaningful interactions with warfarin, digoxin, theophylline, propranolol, or antipyrine.",
  "pmids": [
    "12824459",
    "23944298",
    "30673548",
    "14681504",
    "36547981",
    "38692949",
    "42628582",
    "43223436"
  ],
  "refs": [
    {
      "label": "PCPT 18-year survival — Thompson et al., NEJM 2013 (PMID 23944298)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23944298/"
    },
    {
      "label": "PCPT 7-year primary RCT — Thompson et al., NEJM 2003 (PMID 12824459)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12824459/"
    },
    {
      "label": "MTOPS BPH progression RCT — McConnell et al., NEJM 2003 (PMID 14681504)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14681504/"
    },
    {
      "label": "Swedish 5-ARI cohort (2.24M men) — JAMA Netw Open 2022 (PMID 36547981)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36547981/"
    },
    {
      "label": "PCPT Medicare 20-yr PFS follow-up — Urology 2026 (PMID 42628582)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42628582/"
    },
    {
      "label": "DailyMed FDA Label — PROSCAR (finasteride) Organon LLC (Mar 2026)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b"
    }
  ]
}
```