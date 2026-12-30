<!-- task_key=generics_evidence_audit:bosentan | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Bosentan (Off-Patent Rx Generic)

**Doctor-Discussion Summary Only (`rx: true`).** Summarizes published trial and regulatory data strictly for physician review. Contains **no** personal dosing, titration, or self-medication advice.

## 1. Verdict & Off-Label Status: TIER_4 (Unfavorable Risk-Benefit)
Bosentan (ex-Tracleer) is an off-patent oral dual endothelin-1 (ETA/ETB) receptor antagonist approved solely for **WHO Group 1 PAH** and (EU/selected regions) **prevention of new digital ulcers in systemic sclerosis (SSc)**. Despite renewed interest in legacy drugs targeting the endothelin system (PMID 42378327), **off-label longevity use is Tier 4 / not recommended**: zero healthy-aging RCTs exist, ENABLE failed in chronic HF with early fluid retention, and boxed-warning toxicities require specialist hepatic surveillance.

## 2. Landmark Human Trials
- **Study 351 (Channick et al., *Lancet* 2001; PMID 11597664):** PAH RCT (`n=32`, 12 wk). 6MWD +70 m vs -6 m placebo (diff 76 m, 95% CI 12–139; p=0.021); cardiac index +1.0 L/min/m² (p<0.0001); PVR -415 dyn·s·cm⁻⁵ (p=0.0002).
- **BREATHE-1 (Rubin et al., *N Engl J Med* 2002; PMID 11907289):** Pivotal PAH RCT (`n=213`, WHO FC III–IV, 16 wk). 6MWD +44 m vs placebo (95% CI 21–67; p<0.001); improved Borg dyspnea, WHO FC, and time to clinical worsening.
- **EARLY (Galiè et al., *Lancet* 2008; PMID 18572079):** WHO FC II PAH RCT (`n=185`, 6 mo). PVR 83.2% vs 107.5% baseline (-22.6%, p<0.0001); 6MWD +19.1 m (p=0.0758, NS). SAEs: 13% vs 9%.
- **RAPIDS-1 (PMID 15593188, `n=122`, 16 wk) & RAPIDS-2 (PMID 20805294, `n=188`, 24 wk):** SSc digital ulcers. Reduced *new* ulcers by 48% (1.4 vs 2.7; p=0.0083) and 30% (1.9±0.2 vs 2.7±0.3; p=0.04); **no effect on healing existing ulcers**, pain, or disability.
- **ENABLE (Packer et al., *JACC Heart Fail* 2017; PMID 28449795):** Two severe chronic HF RCTs (`n=1,613`, NYHA IIIb–IV, EF <35%, median 1.5 yr). **Negative:** 9-mo clinical composite NS (p=0.928, p=0.263); death/HF hospitalization HR 1.01 (95% CI 0.86–1.18; p=0.90); mortality 160 vs 173 (HR 0.94, 95% CI 0.75–1.16). Caused early fluid retention (wk 2–4), weight gain, hemoglobin drop, and more HF hospitalizations despite intensified diuretics; ~10% significant transaminase rises (no liver failure).
- **EUSTAR 2026 (PMID 42991134):** Retrospective case-control study (`n=944` SSc) associating prior bosentan with lower precapillary PH detection at RHC; disease-specific, non-causal.

## 3. Observed Trial Regimens (Informational Only)
Adult trials (Study 351, BREATHE-1, RAPIDS-2, ENABLE) studied oral tablets of 62.5 mg BID for 4 weeks, then 125 mg BID (BREATHE-1 also evaluated 250 mg BID with higher hepatic risk). These describe published protocols only, not personal advice.

## 4. Safety, REMS, Contraindications & Lab Monitoring
- **Boxed Warnings & April 2025 REMS Update:** Hepatotoxicity (ALT/AST >3x ULN ~11%; rare liver failure) and teratogenicity. In **April 2025**, FDA removed pregnancy REMS requirements (PMID 43163842) **but kept hepatotoxicity REMS active** (Bosentan Shared System REMS). Pregnancy remains strictly contraindicated.
- **Contraindications & DDIs:** Pregnancy; **cyclosporine A**; **glyburide**; hypersensitivity; moderate-to-severe hepatic impairment (EMA contraindicated / FDA avoid). Harms: edema/fluid retention, anemia, reduced sperm count. CYP2C9/CYP3A4 induction lowers hormonal contraceptives (dual contraception required), warfarin, and simvastatin; avoid dual CYP2C9+3A4 inhibitors (e.g., fluconazole, ketoconazole).
- **Lab Monitoring:** Label-specified: **ALT/AST + bilirubin baseline & monthly**; **hemoglobin/hematocrit baseline, M1, M3, q3m**; pregnancy tests; weight/edema checks. General cardio-metabolic comorbidity review (not label mandates): **eGFR, K+/electrolytes, lipids, HbA1c** (noting glyburide contraindication).

## 5. Pharmacokinetics & DILI Mechanism
Oral bioavailability ~50% (food-independent), Tmax 3–5 h, protein binding >98%, t1/2 ~5 h (~2x exposure in PAH). Cleared via CYP2C9/CYP3A4 (auto-induction) and OATP uptake. In human hepatocytes (PMID 20628435), bosentan inhibited **BSEP by 78%** (attenuating NTCP at higher levels), driving bile-acid-mediated cholestatic/mixed DILI (onset 1–6 mo).

## 6. Bottom Line
Outside specialist-managed PAH or SSc digital ulcers, bosentan lacks longevity evidence, failed in chronic HF, and poses major hepatic, teratogenic, and DDI risks. Not appropriate for off-label geroprotection.

```json
{
  "id": "bosentan",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Bosentan",
  "name_en": "Bosentan",
  "subtitle_fr": "Antagoniste dual ETA/ETB (HTAP, ulcères digitaux) — balance défavorable en longévité",
  "subtitle_en": "Dual ETA/ETB antagonist (PAH, digital ulcers) — unfavorable longevity risk-benefit",
  "verdict_fr": "Niveau 4 — Déconseillé hors AMM pour la longévité (risques hépatiques et rétention hydrique)",
  "verdict_en": "Tier 4 — Not recommended off-label for longevity (hepatotoxicity and fluid retention risks)",
  "profile_fr": "Antagoniste oral dual des récepteurs de l'endothéline-1 (ETA et ETB), générique hors brevet (ex-Tracleer). En bloquant la vasoconstriction et la prolifération vasculaire médiées par l'ET-1, il traite des pathologies vasculaires orphelines sévères : HTAP (groupe 1 OMS) et prévention des nouveaux ulcères digitaux dans la sclérodermie systémique (UE). Bien que l'ET-1 augmente avec l'âge, aucun essai clinique de longévité ou de vieillissement sain n'existe. Synthèse strictement informative pour discussion médicale — aucun usage personnel ni automédication.",
  "profile_en": "Off-patent oral dual endothelin-1 receptor antagonist (ETA and ETB; formerly Tracleer). By blocking ET-1-mediated vasoconstriction and vascular remodeling, it treats severe orphan vascular diseases: WHO Group 1 PAH and prevention of new digital ulcers in systemic sclerosis (EU). Although ET-1 rises with aging, zero human healthy-aging or longevity trials exist. Strictly an educational summary for physician discussion — never personal dosing or self-medication advice.",
  "dose_form_fr": "Formes génériques sur ordonnance restreinte : comprimés pelliculés 62,5 mg et 125 mg. Schémas observés dans les essais publiés (à titre documentaire uniquement, non prescriptifs) : initiation à 62,5 mg deux fois par jour pendant 4 semaines, puis 125 mg deux fois par jour (un bras 250 mg × 2/j a aussi été testé dans BREATHE-1 sans avantage de tolérance). Toute initiation, surveillance et adaptation relèvent exclusivement d'un médecin spécialiste.",
  "dose_form_en": "Restricted-prescription generic film-coated tablets: 62.5 mg and 125 mg. Observed regimens in published trials (informational only, NOT prescribing advice): 62.5 mg twice daily for 4 weeks, followed by 125 mg twice daily (a 250 mg twice-daily arm was also evaluated in BREATHE-1 with higher hepatotoxicity concerns). Initiation, titration, and specialist oversight must be determined solely by a qualified physician.",
  "safety_fr": "Avertissements encadrés FDA : hépatotoxicité (ALAT/ASAT >3× LSN chez ~11 %, rares insuffisances hépatiques ; REMS hépatique toujours actif aux États-Unis après avril 2025) et tératogénicité (retrait du volet grossesse du REMS américain en avril 2025, mais contre-indication stricte maintenue). Autres contre-indications/précautions : ciclosporine A, glibenclamide, insuffisance hépatique modérée à sévère (CI EMA / à éviter FDA). Effets notables : œdèmes/rétention hydrique, anémie, baisse des spermatozoïdes. Suivi : ALAT/ASAT et bilirubine mensuels, hémoglobine (M0, M1, M3 puis trimestriel), tests de grossesse et poids ; eGFR, K+, lipides et HbA1c si comorbidités cardio-métaboliques.",
  "safety_en": "FDA Boxed Warnings: hepatotoxicity (ALT/AST >3x ULN in ~11%, rare liver failure; US hepatotoxicity REMS remains active post-April 2025) and embryo-fetal toxicity (US pregnancy REMS requirements removed April 2025, yet pregnancy remains strictly contraindicated). Other contraindications/precautions: cyclosporine A, glyburide, moderate-to-severe hepatic impairment (EMA contraindication / FDA avoid). Key harms: fluid retention/edema, anemia, reduced sperm count. Monitoring: baseline and monthly ALT/AST (plus bilirubin), hemoglobin (baseline, M1, M3, q3m), pregnancy testing, fluid/weight checks; periodic eGFR, K+, lipids, and HbA1c for general cardio-metabolic comorbidity review.",
  "human_evidence_fr": "HTAP (essais pivots) : Channick 2001 (n=32, TM6 +76 m, p=0,021), BREATHE-1 (n=213, TM6 +44 m à S16, p<0,001), EARLY (n=185, classe II OMS, RVP −22,6 %, p<0,0001 ; TM6 +19,1 m NS). Ulcères digitaux/sclérodermie : RAPIDS-1 (n=122, −48 % nouveaux ulcères, p=0,0083) et RAPIDS-2 (n=188, −30 %, p=0,04), sans effet sur la cicatrisation. Insuffisance cardiaque sévère : ENABLE (n=1 613, 1,5 an) NÉGATIF — décès/hospitalisation IC HR 1,01 (p=0,90), mortalité globale HR 0,94 (IC 95 % 0,75–1,16), rétention hydrique précoce (2–4 sem). Aucun ECR en vieillissement sain ou longévité.",
  "human_evidence_en": "PAH (pivotal RCTs): Study 351 (n=32, 6MWD +76 m, p=0.021), BREATHE-1 (n=213, 6MWD +44 m at wk 16, p<0.001), EARLY (n=185, WHO FC II, PVR -22.6%, p<0.0001; 6MWD +19.1 m NS). SSc digital ulcers: RAPIDS-1 (n=122, -48% new ulcers, p=0.0083) and RAPIDS-2 (n=188, -30%, p=0.04), with no ulcer-healing effect. Severe chronic heart failure: ENABLE (n=1,613, median 1.5 yr) NEGATIVE — death/HF hospitalization HR 1.01 (p=0.90), all-cause mortality HR 0.94 (95% CI 0.75-1.16), early fluid retention (2-4 wk). Zero healthy-aging or longevity RCTs.",
  "pk_liver_fr": "Biodisponibilité orale ~50 % (peu affectée par les repas), Tmax 3–5 h, liaison aux protéines plasmatiques >98 %. Demi-vie terminale ~5 h chez l'adulte sain ; exposition ~2× plus élevée dans l'HTAP. Métabolisme hépatique via CYP2C9 et CYP3A4 avec auto-induction enzymatique (baisse des taux à l'état d'équilibre et diminution d'efficacité des contraceptifs hormonaux, warfarine, simvastatine). Captation hépatique dépendante d'OATP (interaction majeure avec la ciclosporine A). Inhibition marquée de la pompe d'efflux biliaire BSEP (−78 % in vitro), mécanisme clé de la cholestase et des élévations de transaminases (1–6 mois).",
  "pk_liver_en": "Oral bioavailability ~50% (unaffected by food), Tmax 3-5 h, plasma protein binding >98%. Terminal elimination half-life ~5 h in healthy adults; ~2-fold higher systemic exposure in PAH patients. Hepatically metabolized via CYP2C9 and CYP3A4 with auto-induction (lowering steady-state exposure and reducing efficacy of hormonal contraceptives, warfarin, and simvastatin). Hepatic uptake is OATP-dependent (explaining marked cyclosporine A interaction). In sandwich-cultured human hepatocytes, bosentan inhibited BSEP efflux by 78%, supporting bile-acid-mediated cholestatic DILI risk (typically onset within 1-6 months).",
  "pmids": [
    "11907289",
    "11597664",
    "18572079",
    "15593188",
    "20805294",
    "28449795",
    "20628435",
    "43163842"
  ],
  "refs": [
    {
      "label": "Rubin et al., N Engl J Med 2002 (BREATHE-1)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11907289/"
    },
    {
      "label": "Galiè et al., Lancet 2008 (EARLY)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18572079/"
    },
    {
      "label": "Matucci-Cerinic et al., Ann Rheum Dis 2011 (RAPIDS-2)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20805294/"
    },
    {
      "label": "Packer et al., JACC Heart Fail 2017 (ENABLE)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28449795/"
    },
    {
      "label": "Olsson et al., Pulm Circ 2026 (Pregnancy Safety / REMS)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43163842/"
    },
    {
      "label": "EMA — Tracleer (bosentan) EPAR / SmPC",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/tracleer"
    }
  ]
}
```