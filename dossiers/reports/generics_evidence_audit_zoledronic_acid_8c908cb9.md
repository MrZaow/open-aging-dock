<!-- task_key=generics_evidence_audit:zoledronic_acid | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Zoledronic Acid (`zoledronic_acid`)

> **Doctor-Discussion Summary Only (`rx: true`, off-label for longevity):** Synthesizes published trials and regulatory labels. Not personal medical advice or a dosing recommendation.

## Verdict: `TIER_2` — Strong Skeletal Healthspan Evidence; Unproven Pure Longevity Agent

Zoledronic acid is an off-patent IV bisphosphonate approved by the FDA and EMA for osteoporosis (postmenopausal, male, glucocorticoid-induced), post-hip-fracture secondary prevention, and Paget's disease. It earns **TIER_2** (not **TIER_1**) because Phase III RCTs prove major reductions in fragility fractures and a -28% post-hip-fracture mortality drop (`PMID 17878149`), whereas the largest mortality meta-analysis (`PMID 31424486`) found **no significant pooled all-cause mortality reduction** with zoledronate alone. Use solely for longevity, cancer/CV prevention, or senotherapy remains **off-label**.

## 1. Landmark Human RCTs & Meta-Analyses

| Study (PMID) | Cohort / Duration | Observed Trial Regimen | Key Outcomes |
| :--- | :--- | :--- | :--- |
| **HORIZON-PFT** — Black 2007 (`17476007`) | n=7,765 women (mean 73 yr), 3 yr | 5 mg IV (15 min) at 0, 12, 24 mo | Vertebral -70% (RR 0.30, 0.24–0.38); hip -41% (HR 0.59, 0.42–0.83); nonvertebral -25%; serious AF 50 vs 20 (P<0.001). |
| **HORIZON-RFT** — Lyles 2007 (`17878149`) | n=2,127 post-hip fx (mean 74.5 yr), 1.9 yr | 5 mg IV yearly ≤90 d post-op + Ca/Vit D | Clinical fx -35% (8.6% vs 13.9%, P=0.001); **all-cause death -28%** (9.6% vs 13.3%, P=0.01); no ONJ. |
| **Boonen 2012** (`23113482`) | n=1,199 men 50–85 yr, 24 mo | 5 mg IV at 0, 12 mo + Ca/Vit D | Vertebral -67% (1.6% vs 4.9%, RR 0.33, P=0.002); death 2.6% vs 2.9% (NS). |
| **Reid 2018** (`30575489`) | n=2,000 osteopenic women ≥65 yr, 6 yr | 5 mg IV q18 mo ×4 + Vit D | Fragility fx HR 0.63 (0.50–0.79, P<0.001; NNT=15); vertebral OR 0.45 (P=0.002). |
| **Reid 2020** (`31603996`) | Secondary safety analysis, n=2,000 | Same as Reid 2018 | Cancer HR 0.67 (0.51–0.89); MI HR 0.60 (0.36–1.00; rate ratio 0.58, 0.35–0.94); death HR 0.65 (0.40–1.06, p=0.08). |
| **Bolland 2025** (`39813642`) | n=1,054 women 50–60 yr (T 0 to −2.5), 10 yr | 5 mg IV at 0+5 yr or 0 only vs PBO | Morphometric vertebral: 6.3% vs 6.6% vs 11.1%; RR 0.56 (0.34–0.92, P=0.04) and 0.59 (0.36–0.97, P=0.08); major osteoporotic RR 0.60 (0.42–0.86). |
| **Cummings 2019** (`31424486`) | 38 RCTs (n=101,642); 6 ZOL (n=13,870) | Approved osteoporosis doses (≥1 yr) | Mortality null: all drugs RR 0.98 (0.91–1.05), bisphosphonates RR 0.95 (0.86–1.04), **ZOL RR 0.88 (0.68–1.13; I²=48.2%)**. |

*Mechanistic & follow-up context:* Secondary analysis (`PMID 41106822`) showed Bolland 2025 vertebral reductions arose in years 5–10 (58% zol-zol, 57% zol-placebo). Preclinically, Samakkarnthai 2023 (*Aging*; `PMID 37154858`) found senolytic activity *in vitro* and lowered SASP factors (CCL7, IL-1β, TNFRSF1A, TGFβ1), improved grip strength, and reduced p16/p21 in CD115+ pre-osteoclasts in aged mice; **no human senescence/epigenetic-clock RCT confirms this.**

## 2. Pharmacokinetics & Clearance

Per the FDA Reclast label (DailyMed `5a9b3737-9ce6-4a89-b76e-6aab79eba9cf`), zoledronic acid is **not metabolized**, does not inhibit human CYP450 enzymes *in vitro*, and is excreted intact in urine (<3% fecal in animals). Terminal half-life (`t1/2γ`) is **146 hours**, reflecting skeletal binding and slow release. Clearance tracks GFR directly; impaired kidneys raise exposure and nephrotoxicity risk.

## 3. Monitoring, Contraindications & Safety

- **Contraindications (FDA/EMA):** CrCl <35 mL/min, acute renal impairment, uncorrected hypocalcemia, hypersensitivity. Avoid/discontinue in pregnancy.
- **Monitoring:** Serum creatinine/eGFR before *each* infusion plus hydration; serum calcium and 25-OH vitamin D (correct deficits first); prior dental review. General panels (lipids, HbA1c, K+) are optional clinical context, not label-mandated.
- **Risks & Interactions:** Acute-phase reaction (>10%: pyrexia, myalgia, headache, arthralgia, extremity pain); rare acute kidney injury, ONJ, atypical femoral fracture, eye inflammation. Serious AF rose in HORIZON-PFT (50 vs 20, P<0.001) but not HORIZON-RFT; observational meta-analysis (`PMID 35130642`) found OR 1.171 (1.011–1.356; I²=84.74%). Interactions: aminoglycosides and loop diuretics (hypocalcemia risk).

## 4. Off-Label Status

Rx-only and **off-label** for longevity, cancer prevention, cardioprotection, or senotherapy. Current RCT evidence justifies physician discussion primarily for skeletal fracture-risk reduction, where infrequent IV infusions (`30575489`, `39813642`) provide durable protection.

```json
{
  "id": "zoledronic_acid",
  "tier": 2,
  "category": "cells",
  "rx": true,
  "name_fr": "Acide zolédronique",
  "name_en": "Zoledronic Acid",
  "subtitle_fr": "Bisphosphonate IV — prévention des fractures et piste sénothérapeutique exploratoire",
  "subtitle_en": "IV bisphosphonate — fracture prevention and exploratory senotherapeutic candidate",
  "verdict_fr": "Preuve solide pour la prévention des fractures (y compris en ostéopénie) ; bénéfice longévité/mortalité seul non confirmé en méta-analyse.",
  "verdict_en": "Strong RCT evidence for fracture prevention (including osteopenia); standalone longevity/mortality benefit unproven in pooled RCTs.",
  "profile_fr": "Bisphosphonate azoté administré par perfusion IV (générique Rx, hors AMM pour la longévité). Approuvé par la FDA/EMA dans l'ostéoporose post-ménopausique et masculine, la corticothérapie prolongée, la prévention après fracture de hanche et la maladie de Paget. Sur le plan géroscientifique, il suscite un intérêt pour le signal de mortalité après fracture de hanche (-28 %) et des données précliniques sur la sénescence cellulaire (p16, p21, SASP). Résumé destiné exclusivement à une discussion médicale ; ne constitue aucune recommandation de prescription.",
  "profile_en": "Prescription nitrogen-containing IV bisphosphonate (off-patent generic; off-label for longevity). FDA/EMA-approved for postmenopausal and male osteoporosis, glucocorticoid-induced osteoporosis, post-hip-fracture prevention, and Paget's disease. In geroscience, interest stems from the post-hip-fracture mortality signal (-28%), secondary cancer/cardiovascular trends in osteopenic women, and preclinical senolytic/senomorphic activity (p16, p21, SASP). Strictly a physician-discussion summary, not personal medical or prescribing advice.",
  "dose_form_fr": "Formulation IV sur ordonnance uniquement (perfusion d'au moins 15 minutes en milieu médical). Schémas observés dans les essais cliniques publiés (pas de posologie personnelle) : 5 mg IV une fois par an dans l'ostéoporose établie (HORIZON-PFT/RFT, Boonen 2012), 5 mg IV tous les 18 mois chez les femmes ostéopéniques ≥65 ans (Reid 2018), ou 5 mg IV à l'inclusion puis à 5 ans chez les femmes de 50–60 ans (Bolland 2025). Les essais associaient généralement vitamine D et apports calciques adéquats. Toute décision thérapeutique relève exclusivement d'un médecin.",
  "dose_form_en": "Rx-only IV infusion (administered over ≥15 minutes in a clinical setting). Regimens strictly as observed in published RCTs (not personal dosing advice): 5 mg IV yearly in established osteoporosis or post-hip fracture (HORIZON-PFT/RFT, Boonen 2012), 5 mg IV every 18 months in osteopenic women aged ≥65 (Reid 2018), or 5 mg IV at baseline and year 5 in women aged 50–60 (Bolland 2025). Trials routinely paired infusions with vitamin D repletion and adequate calcium intake. Any regimen decision requires physician oversight.",
  "safety_fr": "Contre-indications FDA/EMA : clairance de la créatinine (ClCr/eGFR) <35 mL/min, insuffisance rénale aiguë, hypocalcémie non corrigée, hypersensibilité ; à éviter/arrêter pendant la grossesse. Surveillance médicale usuelle : créatinine/eGFR avant chaque perfusion, calcémie, vitamine D (25-OH-D), statut dentaire et hydratation (lipides/HbA1c/K+ selon contexte clinique). Effets fréquents (>10 %) : réaction de phase aiguë (fièvre, myalgies, céphalées, arthralgies, douleurs des extrémités). Risques rares graves : néphrotoxicité aiguë, ostéonécrose de la mâchoire (ONM), fracture fémorale atypique, inflammation oculaire. Signal de FA grave dans HORIZON-PFT (50 vs 20), non répliqué dans HORIZON-RFT.",
  "safety_en": "FDA/EMA contraindications: CrCl <35 mL/min, acute renal impairment, uncorrected hypocalcemia, hypersensitivity; discontinue/avoid in pregnancy. Typical clinician monitoring: serum creatinine/eGFR before each infusion, serum calcium, 25-OH vitamin D, hydration status, and dental review (plus lipids/HbA1c/K+ if clinically indicated in aging care). Common AEs (>10%): acute-phase reaction (pyrexia, myalgia, headache, arthralgia, extremity pain). Rare serious risks: acute kidney injury, ONJ, atypical femoral fracture, eye inflammation. Serious AF signal occurred in HORIZON-PFT (50 vs 20), not replicated in HORIZON-RFT.",
  "human_evidence_fr": "HORIZON-PFT (n=7 765, 3 ans) : -70 % de fractures vertébrales morphométriques et -41 % de fractures de hanche. HORIZON-RFT (n=2 127, post-fracture de hanche) : -35 % de fractures cliniques et -28 % de mortalité toutes causes (9,6 % vs 13,3 %, P=0,01). Boonen 2012 (n=1 199 hommes) : -67 % de fractures vertébrales (mortalité 2,6 % vs 2,9 %, NS). Reid 2018/2020 (n=2 000 femmes ostéopéniques) : fractures HR 0,63 (NNT=15) ; cancers HR 0,67, IDM HR 0,60, décès HR 0,65 (p=0,08). Bolland 2025 (n=1 054 femmes 50–60 ans, 10 ans) : vertébrales RR 0,56 (0+5 ans). Contrepoids majeur — Cummings 2019 (38 ECR, n=101 642) : aucune baisse significative de mortalité globale pour le zolédronate (RR 0,88 ; IC95 % 0,68–1,13).",
  "human_evidence_en": "HORIZON-PFT (n=7,765, 3 yr): -70% morphometric vertebral and -41% hip fractures. HORIZON-RFT (n=2,127, post-hip fracture): -35% clinical fractures and -28% all-cause mortality (9.6% vs 13.3%, P=0.01). Boonen 2012 (n=1,199 men): -67% vertebral fractures (mortality 2.6% vs 2.9%, NS). Reid 2018/2020 (n=2,000 osteopenic women, 6 yr): fragility fractures HR 0.63 (NNT=15); secondary cancer HR 0.67, MI HR 0.60, death HR 0.65 (p=0.08). Bolland 2025 (n=1,054 women 50–60 yr, 10 yr): vertebral RR 0.56 (0+5 yr). Key counterbalance — Cummings 2019 (38 RCTs, n=101,642): no significant pooled mortality drop for zoledronate (RR 0.88; 95% CI 0.68–1.13).",
  "pk_liver_fr": "Aucun métabolisme hépatique ; aucune inhibition des enzymes CYP450 humaines in vitro et aucune biotransformation in vivo. Élimination exclusivement rénale sous forme inchangée dans les urines (<3 % dans les fèces chez l'animal). Forte affinité pour l'os minéralisé avec redistribution prolongée ; demi-vie d'élimination terminale t1/2γ de 146 heures (label FDA). La clairance dépend directement de la fonction rénale, exposant à une accumulation systémique et une néphrotoxicité en cas d'insuffisance rénale. Interactions notables : aminosides (hypocalcémie prolongée) et diurétiques de l'anse (risque accru d'hypocalcémie).",
  "pk_liver_en": "Not metabolized hepatically; does not inhibit human CYP450 enzymes in vitro and undergoes no in vivo biotransformation. Excreted intact via the kidney in urine (<3% fecal excretion in animal studies). Rapidly binds mineralized bone with prolonged skeletal retention; terminal elimination half-life t1/2γ is 146 hours per FDA labeling. Clearance depends directly on renal function, increasing systemic exposure and renal toxicity risk in impaired kidneys. Key drug interactions include aminoglycosides (prolonged hypocalcemia) and loop diuretics (increased hypocalcemia risk).",
  "pmids": [
    "17878149",
    "17476007",
    "23113482",
    "30575489",
    "31603996",
    "39813642",
    "31424486",
    "37154858"
  ],
  "refs": [
    {
      "label": "Lyles et al., NEJM 2007 (HORIZON-RFT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17878149/"
    },
    {
      "label": "Black et al., NEJM 2007 (HORIZON-PFT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17476007/"
    },
    {
      "label": "Reid et al., NEJM 2018 (Osteopenia RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30575489/"
    },
    {
      "label": "Bolland et al., NEJM 2025 (10-Year Trial)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39813642/"
    },
    {
      "label": "Cummings et al., JAMA Intern Med 2019",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31424486/"
    },
    {
      "label": "FDA Reclast Label (DailyMed)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5a9b3737-9ce6-4a89-b76e-6aab79eba9cf"
    }
  ]
}
```