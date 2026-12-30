<!-- task_key=generics_evidence_audit:low_dose_doxycycline | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Low-Dose (Subantimicrobial) Doxycycline — Evidence Audit (Rx-Only)

**Clinical framing:** Prescription-only (`rx: true`), doctor-discussion summary ONLY — **not** personal dosing or self-medication advice. Low-dose / subantimicrobial-dose doxycycline (SDD) is FDA-approved in adults only for chronic periodontitis (Periostat 20 mg IR BID) and papulopustular rosacea (Oracea 40 mg MR QD). Any longevity, inflammaging, or cardiometabolic use is **strictly off-label**.

## Verdict: `TIER_3` — Biomarker Signal Only, Unproven for Longevity

No human RCT has evaluated SDD for lifespan, healthspan, mortality, frailty, or cardiovascular events. Evidence supports modest host-modulation anti-inflammatory effects (MMP-8/-9 inhibition, hs-CRP/IL-6 lowering) in local inflammatory diseases and surrogate biomarker studies, alongside **null primary results** on key structural aging and autoimmune endpoints.

## Landmark Human Trials & Observed Trial Regimens

- **Rosacea meta-analysis (2021, PMID 32989925):** Versus placebo, SDD improved papulopustular rosacea (RR 1.45, 95% CI 1.22–1.72, I²=31%). Versus active comparators (minocycline, isotretinoin), no superiority was seen (RR 0.52, 95% CI 0.17–1.63, I²=90%).
- **Payne et al., 2011 (*JADA*, PMID 21357860):** Double-blind RCT in 128 postmenopausal women with chronic periodontitis; observed trial regimen 20 mg BID × 2 yr vs placebo. Median **hs-CRP fell 18%** (p=0.02) and serum MMP-9 dropped (−28.44 units, p<0.001). Overall lipids were unchanged; subgroup >5 yr postmenopausal showed HDL +5.99 mg/dL (p=0.01). No CV events assessed.
- **MIDAS pilot — Brown et al., 2004 (*ATVB*, PMID 14962945):** Double-blind RCT in CAD (n=50; biomarkers n=30); observed regimen 20 mg BID × 6 mo. hs-CRP fell 46% (4.8 to 2.6 μg/mL, p=0.007), IL-6 declined (22.1 to 14.7 pg/mL, p=0.025), pro-MMP-9 dropped 50% (p=0.011). **No clinical CV event difference** (8.4% vs 0%, p=0.491).
- **Payne et al., 2007 (*J Clin Periodontol*, PMID 17716313):** Same 2-yr cohort (n=128, 20 mg BID). **Null primary ITT outcomes** for alveolar bone density (RA p=0.8; CADIA p=0.2) and height (p=0.2); exploratory subgroup signals only.
- **Sjögren's cross-over RCT (2007, PMID 18163919):** 22 patients, 20 mg BID × 10 wk. **Null** on subjective sicca/pain symptoms; slightly higher fatigue on LDD (p<0.05).
- **Chronic blepharitis Cochrane review (2021, PMID 34107053):** 2 RCTs (n=220; 40 mg QD × 3 mo; 20 mg vs 200 mg BID × 1 mo). Very low-certainty evidence. Serious AEs were higher at 200 mg BID (39% vs 6%, RR 6.13) and numerically elevated at 20 mg BID (17% vs 6%, RR 2.72, 95% CI 0.77–9.64).
- **Antimicrobial-dose comparators (NOT SDD — context only):**
  - *N-TA3CT (Baxter et al., JAMA 2020, PMID 32453369):* 261 adults with small AAA, 100 mg BID × 2 yr — **null** (0.36 vs 0.36 cm growth, p=0.93; primary rank score p=0.71).
  - *TIPTOP (Cerisano et al., Eur Heart J 2014, PMID 24104875):* 110 post-STEMI, open-label 100 mg BID × 7 d — smaller 6-mo %LVEDVi rise (0.4% vs 13.4%, p=0.012); phase II only.
  - *Knee OA (Brandt et al., Arthritis Rheum 2005, PMID 15986343):* 431 obese women, 100 mg BID × 30 mo — 33% less index-knee JSN, no pain gain, no contralateral effect.

## Microbiome, PK, Hepatic Safety & Monitoring

- **Resistance:** 9-mo RCT (Walker et al., 2005, PMID 16212578, n=69, 20 mg BID) found no shift in fecal/vaginal flora or doxycycline resistance vs placebo.
- **PK & LiverTox (NBK548443):** Near-complete oral absorption (>90% protein-bound, lipophilic), reduced by dairy/fat and Ca²⁺/Mg²⁺/Al³⁺/Fe²⁺/Zn²⁺. Cleared mainly via non-renal, non-CYP intestinal/biliary excretion; severe CKD/dialysis do not prolong half-life. Hepatic insufficiency PK is unstudied (use caution). Idiosyncratic DILI is very rare (~1:16,000–1:50,000; latency 1–60 d).
- **Contraindications & cautions:** Tetracycline hypersensitivity; avoid in pregnancy, lactation, and children <8 yr; photosensitivity; pill esophagitis (water + upright); rare intracranial hypertension (avoid isotretinoin); *C. difficile* class warning; warfarin INR elevation; enzyme inducers; theoretical hormonal contraceptive interaction.
- **Monitoring:** Per FDA labels, periodic **CBC, hepatic panel (AST/ALT/ALP/bilirubin), and renal panel (creatinine/eGFR, BUN)**. Optional cardiometabolic context: hs-CRP, fasting lipids/HDL, HbA1c, INR if on warfarin. K⁺ is **not** a specific doxycycline toxicity target.

## Key Open Questions

Hard aging endpoints (MACE, frailty, multimorbidity) remain untested with SDD; N-TA3CT suggests MMP inhibition alone does not arrest structural vascular degeneration.

```json
{
  "id": "low_dose_doxycycline",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Doxycycline à faible dose (sous-antimicrobienne)",
  "name_en": "Low-Dose (Subantimicrobial) Doxycycline",
  "subtitle_fr": "Inhibiteur des MMP · Modulation inflammatoire · Hors AMM longévité",
  "subtitle_en": "MMP Inhibitor · Host Inflammation Modulator · Off-Label for Aging",
  "verdict_fr": "Signal biomarqueur uniquement (hs-CRP, MMP-9), sans preuve de longévité ni bénéfice clinique dur. Hors AMM — discussion médicale requise.",
  "verdict_en": "Biomarker signal only (hs-CRP, MMP-9); unproven for longevity or hard clinical endpoints. Off-label — physician discussion required.",
  "profile_fr": "Doxycycline à dose sous-antimicrobienne (SDD), modulateur de l'hôte inhibant les métalloprotéinases matricielles (MMP-8/-9) sans pression antibiotique clinique. Autorisée chez l'adulte uniquement dans la parodontite chronique (adjuvant) et la rosacée papulopustuleuse. Toute utilisation visant l'inflammaging ou la longévité est strictement hors AMM. À discuter uniquement avec un médecin prescripteur ; résumé informatif, sans conseil posologique individuel.",
  "profile_en": "Subantimicrobial-dose doxycycline (SDD) is a host-modulating tetracycline analog inhibiting matrix metalloproteinases (MMP-8/-9) without clinical antibiotic selection pressure. FDA-approved in adults solely for chronic periodontitis (adjunct) and papulopustular rosacea. Any longevity or inflammaging use is strictly off-label. Informative doctor-discussion summary only — not personal dosing or self-medication advice.",
  "dose_form_fr": "Schémas observés en essais et AMM (à titre informatif uniquement, jamais d'automédication) : comprimés à libération immédiate 20 mg ×2/j (Periostat, parodontite ; étudié 9–24 mois) ou gélules à libération modifiée 40 mg (30 mg LI + 10 mg LR) ×1/j (Oracea, rosacée). La forme 40 mg LM n'est pas bioéquivalente aux doses antimicrobiennes (50/100 mg) et n'est pas indiquée contre les infections. Les essais AAA/arthrose/STEMI ont testé 100 mg ×2/j (dose antimicrobienne).",
  "dose_form_en": "Observed trial and labeled regimens (informational only — not personal dosing advice): 20 mg immediate-release tablets twice daily (Periostat, periodontitis; studied 9–24 mo) or 40 mg modified-release capsules (30 mg IR + 10 mg DR) once daily (Oracea, rosacea). The 40 mg MR formulation is not bioequivalent to antimicrobial 50/100 mg doses and cannot treat infections. Major AAA, OA, and STEMI trials used antimicrobial 100 mg twice daily, not SDD.",
  "safety_fr": "Contre-indications : hypersensibilité aux tétracyclines ; à éviter pendant la grossesse, l'allaitement et avant 8 ans (coloration dentaire/os). Risques : photosensibilité, œsophagite médicamenteuse (eau abondante, rester droit), céphalées, hypertension intracrânienne bénigne rare (éviter l'isotrétinoïne), diarrhée à C. difficile (avertissement de classe). Interactions : cations (Ca/Mg/Al/Fe/Zn), warfarine (hausse INR), inducteurs enzymatiques, contraceptifs hormonaux. Suivi biologique long terme : NFS, bilan hépatique (ASAT/ALAT/PAL/bilirubine), eGFR/créatinine ; K+ non spécifique. Optionnels : hs-CRP, lipides, HbA1c.",
  "safety_en": "Contraindications: tetracycline hypersensitivity; avoid in pregnancy, lactation, and children <8 yr (tooth/bone toxicity). Risks: photosensitivity, pill esophagitis (ample water, stay upright), headache, rare intracranial hypertension (avoid systemic retinoids/isotretinoin), class C. difficile warning. Interactions: divalent/trivalent cations (Ca/Mg/Al/Fe/Zn), warfarin (elevated INR), enzyme inducers, theoretical hormonal contraceptive effect. Long-term label labs: CBC, liver panel (AST/ALT/ALP/bilirubin), creatinine/eGFR; K+ is not drug-specific. Optional context labs: hs-CRP, lipids, HbA1c.",
  "human_evidence_fr": "Aucun ECR humain de mortalité, longévité ou événements cardiovasculaires durs. Positifs : méta-analyse rosacée 2021 (vs placebo RR 1,45 ; non supérieure aux actifs) ; Payne 2011 (n=128, 2 ans, 20 mg ×2/j) : hs-CRP −18 % (p=0,02), MMP-9 réduite, HDL +5,99 mg/dL en sous-groupe ; pilote MIDAS 2004 (n=50, 6 mois) : hs-CRP −46 %, IL-6 et pro-MMP-9 réduits, sans baisse d'événements CV. Négatifs : N-TA3CT 2020 (AAA, 100 mg ×2/j, p=0,93), Payne 2007 (os alvéolaire ITT, p≥0,2), Sjögren 2007 (fatigue accrue). Blépharite Cochrane 2021 : certitude très faible.",
  "human_evidence_en": "No human mortality, lifespan, or hard CV event RCTs exist. Positive: 2021 rosacea meta-analysis (RR 1.45 vs placebo; no edge over active drugs); Payne 2011 (n=128, 2 yr, 20 mg BID) cut median hs-CRP 18% (p=0.02) and MMP-9, with subgroup HDL +5.99 mg/dL; MIDAS pilot 2004 (n=50, 6 mo) lowered hs-CRP 46%, IL-6, and pro-MMP-9 with no CV event difference. Null: N-TA3CT 2020 (AAA, 100 mg BID, p=0.93), Payne 2007 (alveolar bone ITT, p>=0.2), Sjögren's 2007 (higher fatigue). 2021 Cochrane blepharitis review: very low-certainty evidence.",
  "pk_liver_fr": "Absorption orale quasi complète (réduite par repas gras/laitiers et cations ; prise recommandée 1 h avant ou 2 h après repas selon l'étiquetage). Liaison protéique >90 %, lipophilie élevée. Élimination majoritairement non rénale et non CYP par voie intestinale/biliaire sous forme inchangée ; l'insuffisance rénale sévère ou l'hémodialyse ne prolongent pas significativement la demi-vie. Pharmacocinétique non étudiée en insuffisance hépatique (prudence). LiverTox : hépatotoxicité idiosyncrasique très rare (~1:16 000–1:50 000, latence 1–60 j). Aucune modification du microbiote fécal/vaginal ni résistance à 9 mois (Walker 2005, n=69).",
  "pk_liver_en": "Near-complete oral absorption (reduced by dairy/high-fat meals and cations; FDA labels advise 1 h before or 2 h after meals). >90% protein-bound, high lipid solubility. Eliminated mainly via non-renal, non-CYP intestinal/biliary excretion of unchanged drug; severe CKD and hemodialysis do not meaningfully prolong half-life. PK is unstudied in hepatic insufficiency (use caution). LiverTox: idiosyncratic DILI is very rare (~1:16,000–1:50,000 exposures; latency 1–60 days). A 9-month RCT (Walker 2005, n=69) found no shift in fecal/vaginal flora or doxycycline resistance.",
  "pmids": [
    "32989925",
    "21357860",
    "14962945",
    "32453369",
    "17716313",
    "16212578",
    "34107053",
    "18163919"
  ],
  "refs": [
    {
      "label": "Payne et al. 2011 (JADA) — SDD hs-CRP & MMP-9 RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21357860/"
    },
    {
      "label": "Brown et al. 2004 (ATVB) — MIDAS Pilot RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14962945/"
    },
    {
      "label": "Baxter et al. 2020 (JAMA) — N-TA3CT AAA Trial",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32453369/"
    },
    {
      "label": "Rosacea SDD Meta-Analysis 2021 (JDDG)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32989925/"
    },
    {
      "label": "Walker et al. 2005 (J Clin Periodontol) — Microbiome Safety",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16212578/"
    },
    {
      "label": "NCBI LiverTox — Doxycycline (NBK548443)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK548443/"
    }
  ]
}
```