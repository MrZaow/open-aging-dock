<!-- task_key=generics_evidence_audit:ibudilast | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Translational Audit — Ibudilast (MN-166)

**Category:** Brain / Neuroinflammation | **Rx:** Yes | **Verdict:** **TIER_3**  
*Doctor-discussion summary ONLY — no personal dosing advice.*

### 1. Regulatory & Off-Label Status
- **Japan (PMDA):** Approved since 1989 (Ketas®) for bronchial asthma and later post-stroke dizziness.
- **US (FDA) / EU (EMA):** **Not approved** for any indication. Holds FDA/EMA Orphan Drug designation for ALS and FDA Fast Track status for ALS and progressive MS. Outside Japan, use is investigational.

### 2. Mechanism & Longevity Rationale
Ibudilast crosses the blood-brain barrier and modulates neuroinflammation via relatively non-selective **PDE3/4/10/11** inhibition, allosteric **MIF** inhibition, and **TLR4**/microglial attenuation. **Zero human trials test lifespan, mortality, or healthy aging.** In a 2026 screen (PMID 42968304), ibudilast showed anti-inflammatory activity but **did not extend nematode lifespan**.

### 3. Landmark Human Clinical Evidence
- **Progressive MS — SPRINT-MS Phase 2 (NCT01982942; Fox et al., *NEJM* 2018, PMID 30157388):** n=255 (PPMS/SPMS), oral ibudilast ≤100 mg/day vs placebo for 96 weeks. Primary MRI endpoint met: brain parenchymal fraction change −0.0010/yr vs −0.0019/yr (diff. 0.0009; 95% CI 0.00004–0.0017; P=0.04; ~2.5 mL less tissue loss). Secondary analyses showed effects driven by PPMS (P<0.01) vs SPMS (P=0.97; PMID 33460301) and 23% lower slowly enlarging lesion volume (P=0.003; PMID 38286755). **Limitations:** no benefit on cognition (SDMT/SRT; PMID 40338019) or serum/CSF GFAP/contactin (PMID 41342004). A 2025 PRISMA review (13 studies; PMID 41135262) confirmed ~48% slower whole-brain atrophy (P=0.04) but **no EDSS disability or serum NfL benefit**. No Phase 3 MS trial.
- **Relapsing MS Phase 2 (Barkhof et al., 2010, PMID 20200338):** n=297, 30 or 60 mg/day × 12 mo. Missed primary active MRI lesion count and relapse rate; 60 mg lowered brain volume loss (0.8% vs 1.2%, P=0.04) and 2-yr EDSS progression (P=0.026).
- **ALS — Open-Label PD (Babu et al., 2021, PMID 34016561) & COMBAT-ALS (NCT04057898):** Babu et al. (n=35, ≤100 mg/day × 36 wks) showed no PBR28-PET or NfL benefit, with 37% dose reductions and 31% AE-related discontinuations. COMBAT-ALS Phase 2b/3 topline (n=234, ≤50 mg BID × 12 mo; announced Dec 23, 2026) **missed its primary CAFS endpoint** (mean 112.6 vs 118.5; median 119.0 vs 113.5; NS).
- **Other CNS/Inflammatory Trials:** Methamphetamine RCT (n=125, 50 mg BID × 12 wks; PMID 31820289) missed abstinence (14% vs 16%, NS). Small AUD RCT (n=52 × 2 wks; PMID 35754106) reduced frontal white-matter choline and nominally lowered CRP and TNF-α/IL-10. COVID-19 Phase 2 RCT (n=34, 50 mg BID × 7 d; PMID 41928198) showed higher Day 7 respiratory-failure-free rate (70.6% vs 35.3%; P<0.02; 0 vs 2 deaths) — preliminary only.

### 4. Observed Trial Regimens (Non-Prescriptive)
- **Japan (Ketas®):** Extended-release oral capsules (lower 10–30 mg/day range).
- **Trials (MN-166):** Oral titration ≤60–100 mg/day (30–50 mg BID), 1–96 wks. None validated for longevity.

### 5. Pharmacokinetics, Safety & Lab Monitoring
- **Human PK (Rolan et al., 2008, PMID 19032723; n=18, 30 mg BID × 14 d):** t½ 19 h, Tmax 4–6 h, steady state ~2 days (Cmax 60 ± 25 ng/mL; AUC0–24 1004 ± 303 ng·h/mL), protein binding ≥95%, major metabolite 6,7-dihydrodiol-ibudilast (~30% of parent).
- **Bioactivation:** Cleared hepatically (CYP2B6/CYP2E1 cited in pharmacology summaries). Dong & Hao (2025, PMID 40021515) identified **CYP3A4-mediated reactive epoxide adducts** in human/mouse microsomes and mouse hepatocyte cytotoxicity (attenuated by ketoconazole), explaining rare AST/ALT rises.
- **Safety & Contraindications:** GI upset (nausea, vomiting, diarrhea, anorexia), headache, hyperhidrosis, **depression** (SPRINT-MS); rare **hepatic dysfunction/jaundice** and **thrombocytopenia**. Contraindicated: hypersensitivity, acute intracranial hemorrhage, pregnancy/lactation; caution in hepatic/renal impairment.
- **Labs for Physician Discussion:** Baseline/periodic **AST, ALT, ALP, γ-GTP, bilirubin**, **CBC/platelets**, **creatinine/eGFR** (plus routine older-adult context: **K+, HbA1c, lipids**), and **mood screening**.

### 6. Verdict — TIER_3
Phase 2 progressive MS MRI signal offset by zero longevity RCTs, negative COMBAT-ALS (Dec 2026), unconfirmed disability/cognitive/GFAP outcomes, no FDA/EMA approval, GI/depression intolerance, and CYP3A4 hepatotoxicity signal. Specialist discussion only.

```json
{
  "id": "ibudilast",
  "tier": 3,
  "category": "brain",
  "rx": true,
  "name_fr": "Ibudilast",
  "name_en": "Ibudilast",
  "subtitle_fr": "Inhibiteur PDE/MIF/TLR4 neuro-anti-inflammatoire (Ketas®, Japon 1989) — hors AMM UE/US",
  "subtitle_en": "CNS-penetrant PDE/MIF/TLR4 modulator (Ketas®, Japan 1989) — unapproved in US/EU",
  "verdict_fr": "Niveau 3 — Signal IRM encourageant (SEP progressive), zéro essai longévité et échec SLA phase 2b/3",
  "verdict_en": "Tier 3 — Phase 2 progressive MS MRI signal, zero longevity RCTs, negative Phase 2b/3 ALS",
  "profile_fr": "Petite molécule pyrazolopyridine générique pénétrant la barrière hémato-encéphalique, approuvée au Japon depuis 1989 (Ketas®) contre l'asthme bronchique et les vertiges post-AVC. Elle inhibe de façon non sélective les phosphodiestérases PDE3, PDE4, PDE10 et PDE11, le facteur MIF et la signalisation TLR4, réduisant l'activation microgliale et la neuro-inflammation. Aucune AMM FDA ni EMA (désignations orphelines SLA / Fast Track SEP progressive et SLA uniquement). Aucun essai humain de longévité ni de mortalité ; dans un criblage 2026 (PMID 42968304), il n'a pas prolongé la durée de vie chez C. elegans.",
  "profile_en": "Off-patent, BBB-penetrant pyrazolopyridine small molecule approved in Japan since 1989 (Ketas®) for bronchial asthma and post-stroke dizziness. It non-selectively inhibits PDE3, PDE4, PDE10, and PDE11, allosterically blocks macrophage migration inhibitory factor (MIF), and dampens TLR4/microglial neuroinflammation. Not approved by the FDA or EMA (holds Orphan Drug / Fast Track designations only for ALS and progressive MS). Zero human lifespan, mortality, or healthy-aging trials exist; in a 2026 drug-repurposing screen (PMID 42968304), it did not extend C. elegans lifespan.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement — aucun conseil de posologie personnelle ni d'automédication. Forme approuvée au Japon (Ketas®) : gélules orales à libération prolongée, historiquement prescrites à faibles doses journalières dans l'asthme et les séquelles vasculaires cérébrales. Schémas observés dans les essais cliniques expérimentaux (MN-166) : gélules orales titrées jusqu'à 60–100 mg/jour en deux prises (30–50 mg 2×/j) sur 1 à 96 semaines (SPRINT-MS, COMBAT-ALS, troubles liés à l'alcool/méthamphétamine, COVID-19). Aucun schéma n'est validé pour la prévention du vieillissement.",
  "dose_form_en": "Doctor-discussion summary ONLY — no personal dosing or self-medication advice. Approved Japanese formulation (Ketas®): extended-release oral capsules used at lower daily doses for asthma and post-stroke cerebrovascular sequelae. Regimens observed in investigational CNS trials (MN-166): oral titration up to 60–100 mg/day in divided doses (30–50 mg twice daily) across 1–96 weeks (SPRINT-MS, COMBAT-ALS, AUD/methamphetamine, COVID-19). No regimen is validated or approved for healthy aging or longevity.",
  "safety_fr": "Effets indésirables fréquents aux doses élevées d'essais : nausées, vomissements, diarrhées, anorexie, céphalées, hyperhidrose et dépression (surrisque dans SPRINT-MS ; 37 % de réductions de dose et 31 % d'arrêts dans l'essai SLA ouvert). Risques rares graves de la notice japonaise : cytolyse hépatique/ictère et thrombocytopénie (purpura, saignements). Contre-indications : hypersensibilité, hémorragie intracrânienne aiguë, grossesse/allaitement ; prudence majeure si insuffisance hépatique ou rénale. Suivi biologique à discuter avec un médecin : ASAT, ALAT, PAL, γ-GT, bilirubine, NFS/plaquettes, créatinine/DFGe, dépistage dépressif (contexte : K+, HbA1c, lipides).",
  "safety_en": "Common adverse effects at high trial regimens include nausea, vomiting, diarrhea, anorexia, headache, hyperhidrosis, and depression (higher in SPRINT-MS; 37% dose reductions and 31% early discontinuations in open-label ALS). Rare serious Japanese-label warnings: hepatic dysfunction/jaundice and thrombocytopenia (bruising/bleeding). Contraindications: hypersensitivity, acute intracranial hemorrhage, pregnancy/lactation; extreme caution in hepatic or renal impairment. Labs to discuss with a physician: AST, ALT, ALP, GGT, bilirubin, CBC/platelets, creatinine/eGFR, and depression screening (routine context: K+, HbA1c, lipids).",
  "human_evidence_fr": "Aucun ECR de longévité humaine. Signal majeur en phase 2 dans la SEP progressive (SPRINT-MS, NCT01982942, n=255, 96 sem., PMID 30157388) : ralentissement de l'atrophie cérébrale (−0,0010 vs −0,0019/an ; P=0,04 ; ~48 %, porté par la forme primaire progressive), mais aucun gain sur la cognition SDMT/SRT (PMID 40338019), la GFAP/contactine ni la progression EDSS/NfL en revue systématique 2025 (PMID 41135262). SEP rémittente 2010 (n=297, PMID 20200338) : critère principal IRM négatif. SLA COMBAT-ALS phase 2b/3 (n=234, déc. 2026) : échec du critère CAFS. Addictions : méthamphétamine négatif ; alcool exploratoire. COVID-19 phase 2 (n=34, PMID 41928198) : moins d'insuffisance respiratoire à J7 (70,6 % vs 35,3 %, P<0,02), préliminaire.",
  "human_evidence_en": "Zero human longevity RCTs. Strongest trial: Phase 2 progressive MS (SPRINT-MS, NCT01982942, n=255, 96 wks, PMID 30157388) slowed whole-brain atrophy (−0.0010 vs −0.0019/yr; P=0.04; ~48%, driven by PPMS), yet showed no benefit on cognition (SDMT/SRT, PMID 40338019), GFAP/contactin, or EDSS/NfL in a 2025 systematic review (PMID 41135262). RRMS 2010 (n=297, PMID 20200338) missed its primary active-lesion endpoint. ALS COMBAT-ALS Phase 2b/3 (n=234, Dec 2026 topline) missed CAFS. Addiction: methamphetamine negative; AUD exploratory anti-inflammatory signals. Small COVID-19 Phase 2 (n=34, PMID 41928198): higher Day 7 respiratory-failure-free rate (70.6% vs 35.3%, P<0.02), preliminary.",
  "pk_liver_fr": "Pharmacocinétique humaine (Rolan et al., 2008, n=18, 30 mg 2×/j × 14 j, PMID 19032723) : demi-vie moyenne de 19 h, Tmax médian 4–6 h, état d'équilibre atteint en ~2 jours (Cmax 60 ± 25 ng/mL, AUC0–24 1 004 ± 303 ng·h/mL), forte liaison protéique (≥95 %), métabolite majeur 6,7-dihydrodiol-ibudilast (~30 % du parent). Clairance principalement hépatique (CYP2B6/CYP2E1 décrits dans la littérature pharmacologique). En 2025, Dong & Hao (Arch Toxicol, PMID 40021515) ont identifié une bioactivation dominée par le CYP3A4 formant un époxyde réactif (adduits protéiques en microsomes humains/murins, cytotoxicité hépatocytaire murine atténuée par kétoconazole), éclairant le risque rare d'élévation d'ASAT/ALAT.",
  "pk_liver_en": "Human PK (Rolan et al., 2008, n=18, 30 mg BID × 14 d, PMID 19032723): mean half-life 19 h, median Tmax 4–6 h, steady state in ~2 days (Cmax 60 ± 25 ng/mL, AUC0–24 1004 ± 303 ng·h/mL), high plasma protein binding (≥95%), and major metabolite 6,7-dihydrodiol-ibudilast (~30% of parent). Predominantly hepatic clearance (CYP2B6/CYP2E1 cited in pharmacology summaries). Crucially, Dong & Hao (Arch Toxicol 2025, PMID 40021515) demonstrated CYP3A4-dominated formation of a reactive epoxide intermediate causing protein adduction in human/mouse liver microsomes and mouse hepatocyte cytotoxicity (attenuated by ketoconazole), informing rare AST/ALT rises.",
  "pmids": [
    "30157388",
    "20200338",
    "41135262",
    "40338019",
    "34016561",
    "41928198",
    "19032723",
    "40021515"
  ],
  "refs": [
    {
      "label": "Fox RJ et al., N Engl J Med 2018 — SPRINT-MS (PMID 30157388)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30157388/"
    },
    {
      "label": "SPRINT-MS Phase 2 Trial Record (NCT01982942)",
      "url": "https://clinicaltrials.gov/study/NCT01982942"
    },
    {
      "label": "COMBAT-ALS Phase 2b/3 Trial Record (NCT04057898)",
      "url": "https://clinicaltrials.gov/study/NCT04057898"
    },
    {
      "label": "Ramezani A et al., Mult Scler Relat Disord 2025 (PMID 41135262)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41135262/"
    },
    {
      "label": "Rolan P et al., Br J Clin Pharmacol 2008 — PK (PMID 19032723)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19032723/"
    },
    {
      "label": "Dong L & Hao X, Arch Toxicol 2025 — CYP3A4 (PMID 40021515)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40021515/"
    }
  ]
}
```