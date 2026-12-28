<!-- task_key=generics_evidence_audit:sildenafil | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Sildenafil — Translational Clinical Evidence Audit

**Verdict: `TIER_3` (tier=3, Rx-only, strictly off-label for aging/longevity)**  
*Doctor-discussion summary ONLY — NOT personal dosing advice, prescription, or self-medication guidance.*

### 1. Biological Rationale
Sildenafil is an off-patent selective PDE5 inhibitor approved for erectile dysfunction (ED) and WHO Group I pulmonary arterial hypertension (PAH). By blocking cGMP breakdown, it amplifies NO–cGMP signaling, lowering pulmonary and systemic vascular resistance and enhancing microvascular reactivity. Yet **no RCT has shown reduced mortality, MACE, dementia incidence, or lifespan extension for healthy aging**.

### 2. Landmark RCTs & Hard Endpoints
- **SUPER-1 (PAH, approved indication):** Galiè et al., *N Engl J Med* 2005 (PMID `16291984`, n=278; 20, 40, or 80 mg TID × 12 wk). 6-minute walk distance improved (+45, +46, +50 m vs placebo; all p<0.001), alongside mPAP and WHO class. Clinical worsening was unchanged; **not powered for mortality**.
- **RELAX (HFpEF, neutral):** Redfield et al., *JAMA* 2013 (PMID `23478662`, n=216, EF ≥50%; 20 mg TID × 12 wk then 60 mg TID × 12 wk). No gain in 24-wk peak VO2 (−0.20 vs −0.20 mL/kg/min, p=0.90), 6MWD (p=0.92), or clinical rank (95.8 vs 94.2, p=0.85). SAEs: 22% vs 16%.
- **FGR IPD meta-analysis (neutral):** Groom et al., *NEJM Evid* 2026 (PMID `43076474`, 4 RCTs, n=492). Survival without serious adverse outcome showed no benefit (RR 0.96).

### 3. Early Surrogate / Pilot RCTs
- **OxHARP (cerebral small vessel disease):** Webb et al., *Circ Res* 2024 (PMID `38832504`, crossover, n=65/75 valid, 50 mg TID × 3 wk). **Missed primary endpoint** (MCA pulsatility Δ=0.02, p=0.18). Secondary surrogates improved: TCD-CVR (+0.83 cm/s/mmHg, p=0.007), WMH CVR (p=0.043), ASL WMH perfusion (+1.82 mL/100 g/min, p=0.008), and cerebrovascular resistance (p=4.9×10⁻⁸). No cognitive/stroke endpoint.
- **Prediabetes (insulin sensitivity):** Ramirez et al., *J Clin Endocrinol Metab* 2015 (PMID `26580240`, n=42 completers, 25 mg TID × 3 mo). Improved clamp insulin sensitivity (+1.84 mg/kg/min per μU/mL×100, 95% CI 0.01–3.67, p=0.049), lowered PAI-1 (p=0.01), and reduced UACR (12.67→6.84 μg/mg Cr). Small, borderline surrogate signal; no T2DM/renal hard outcomes.

### 4. Observational Cohorts (Confounded & Conflicting)
- **MACE & mortality:** Kloner et al., *J Sex Med* 2023 (PMID `36897243`, US claims, n=23,816 exposed vs 48,682 unexposed ED men). Lower MACE (HR 0.87, 0.79–0.95), CV death (HR 0.61, 0.41–0.90), and all-cause mortality (HR 0.75, 0.65–0.87); T2DM subgroup (n=6,503) MACE HR 0.79 (0.64–0.97). Vulnerable to **healthy-user bias**.
- **Alzheimer's disease:** Fang et al., *Nat Aging* 2021 (PMID `35572351`, 7.23M claims; HR 0.31, 0.25–0.39) and Adesuyan et al., *Neurology* 2024 (PMID `38324745`, n=269,725; HR 0.82, 0.72–0.93 — **attenuated to null with 3-yr lag: HR 0.93, 0.80–1.08**) diverge from the active-comparator **DREAM** study (Desai et al., *Brain Commun* 2022, PMID `36330433`, Medicare PAH vs ERA: HRs 0.99 [0.69–1.43], 1.00 [0.71–1.42], 0.67 [0.43–1.06], 1.15 [0.57–2.34]). Pooled observational meta-analyses (*Neurol Sci* 2024, PMID `38795271`, very low-quality rating; *Aging* 2025, PMID `40096550`) inherit this bias.

### 5. PK, Interactions, Safety & Monitoring
- **PK (FDA DailyMed):** Bioavailability ~41%, fasting Tmax 60 min (high-fat meal: Cmax −29%, Tmax +60 min), protein binding ~96%, Vd ~105 L. Hepatic **CYP3A4** (major) / CYP2C9 (minor) clearance to active N-desmethylsildenafil (~50% potency); t½ ~4 h; excreted ~80% feces / ~13% urine. Exposure doubles at CrCl <30 mL/min and rises +84% (AUC) in Child-Pugh A/B cirrhosis (Child-Pugh C unstudied).
- **Contraindications & risks:** Nitrates / NO donors and **riociguat** (fatal hypotension); alpha-blockers/antihypertensives; strong CYP3A4 inhibitors (ritonavir, ketoconazole, itraconazole); rare NAION, sudden hearing loss, priapism, and acute neuropsychiatric events (Song & Yuan, *BMC Psychiatry* 2026, PMID `43193953`).
- **Monitoring to discuss with a physician:** Orthostatic BP, eGFR/creatinine, LFTs (ALT/AST), HbA1c, lipids, K+ (if co-medicated), and cardio-ophthalmologic screening.

### 6. Rationale for `TIER_3`
Proven RCT efficacy is confined to ED and PAH. Aging/longevity data consist of neutral clinical trials (RELAX, FGR), small surrogate pilots (OxHARP, prediabetes), and confounded, conflicting observational cohorts (AD). Large RCTs are required before any longevity use.

```json
{
  "id": "sildenafil",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Sildénafil (inhibiteur de la PDE5)",
  "name_en": "Sildenafil (PDE5 inhibitor)",
  "subtitle_fr": "Signaux vasculaires et cérébrovasculaires prometteurs, essais de longévité inexistants et preuves Alzheimer contradictoires.",
  "subtitle_en": "Promising vascular and cerebrovascular signals, no longevity RCTs, and conflicting observational Alzheimer's data.",
  "verdict_fr": "Niveau 3 (exploration clinique précoce, sur ordonnance uniquement). Le sildénafil est solidement validé dans la dysfonction érectile et l'hypertension artérielle pulmonaire (HTAP), mais aucune étude randomisée contrôlée (ERC) ne prouve qu'il réduit la mortalité, les événements cardiovasculaires majeurs (MACE) ou la démence en prévention du vieillissement. Les cohortes observationnelles suggèrent un risque réduit de MACE et de maladie d'Alzheimer, mais restent vulnérables aux biais de sélection (contredites par l'étude active-comparateur DREAM). L'essai RELAX dans l'insuffisance cardiaque à fraction d'éjection préservée est neutre. Les signaux métaboliques et cérébrovasculaires (OxHARP, prédiabète) sont des biomarqueurs précoces qui ne justifient pas un usage longévité hors AMM en routine. Résumé destiné uniquement à la discussion médicale.",
  "verdict_en": "Tier 3 (early translational hypothesis, Rx-only). Sildenafil has established randomized efficacy for erectile dysfunction (ED) and pulmonary arterial hypertension (PAH), yet no randomized controlled trial (RCT) shows reduced all-cause mortality, major adverse cardiovascular events (MACE), or dementia incidence for healthy aging. Observational cohorts report lower MACE and Alzheimer's risk, but remain susceptible to healthy-user and reverse-causation biases (not replicated in the active-comparator DREAM study). The landmark RELAX trial in heart failure with preserved ejection fraction (HFpEF) was neutral. Early microvascular and insulin-sensitivity trials (OxHARP, prediabetes) capture surrogate endpoints only and do not justify routine off-label longevity use. Strictly a summary for physician discussion.",
  "profile_fr": "Inhibiteur sélectif de la phosphodiestérase de type 5 (PDE5), le sildénafil empêche la dégradation du GMP cyclique (GMPc) dans les cellules musculaires lisses vasculaires, amplifiant la voie monoxyde d'azote (NO)–GMPc. Cela induit une vasodilatation endothélium-dépendante, une baisse de la résistance vasculaire pulmonaire et périphérique et, dans des modèles précliniques, des effets potentiels sur la perfusion microvasculaire, la fibrinolyse et la signalisation tau. Générique hors brevet approuvé (dysfonction érectile, HTAP groupe I de l'OMS), il présente un intérêt géroscientifique centré sur la santé endothéliale et cérébrovasculaire plutôt que sur des voies canoniques de longévité cellulaire. En dehors de ses indications autorisées, son emploi en longévité demeure strictement hors AMM.",
  "profile_en": "A selective phosphodiesterase type 5 (PDE5) inhibitor, sildenafil blocks cyclic guanosine monophosphate (cGMP) breakdown in vascular smooth muscle cells, amplifying endogenous nitric oxide (NO)–cGMP signaling. This drives endothelium-dependent vasodilation, lowers pulmonary and systemic vascular resistance, and in preclinical models may modulate microvascular perfusion, fibrinolytic balance, and tau-related pathways. As an off-patent generic approved for ED and WHO Group I PAH, its geroscience appeal centers on endothelial, microvascular, and cerebrovascular function rather than canonical cellular longevity pathways. Any use for healthy aging, cardiometabolic prevention, or neuroprotection remains strictly off-label and investigational.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques publiés (à titre informatif pour discussion médicale uniquement, aucune recommandation personnelle ni automédication) : comprimés oraux de citrate de sildénafil. Indications autorisées : HTAP à 20 mg trois fois par jour (espacés de 4 à 6 h ; essai SUPER-1 : 20, 40 et 80 mg ×3/j) ; dysfonction érectile à 50 mg (25 à 100 mg) à la demande, max 1 fois par jour. Essais de repositionnement hors AMM : prédiabète à 25 mg ×3/j pendant 3 mois (Ramirez 2015) ; maladie des petits vaisseaux cérébraux à 50 mg ×3/j pendant 3 semaines (OxHARP 2024) ; HFpEF à 20 mg ×3/j (12 sem.) puis 60 mg ×3/j (12 sem.) (RELAX 2013, résultat neutre). Toute prescription relève exclusivement d'un médecin.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; NOT personal dosing or self-medication advice): oral sildenafil citrate tablets. Labeled indications: PAH 20 mg three times daily (4–6 h apart; SUPER-1 tested 20, 40, or 80 mg TID); ED 50 mg (range 25–100 mg) as needed, maximum once daily. Off-label investigational trials studied 25 mg TID for 3 months in prediabetes (Ramirez 2015), 50 mg TID for 3 weeks in cerebral small vessel disease (OxHARP 2024), and 20 mg TID (12 wk) titrated to 60 mg TID (12 wk) in HFpEF (RELAX 2013, neutral result). No longevity dosing regimen exists; any clinical decision requires physician evaluation.",
  "safety_fr": "Médicament sur ordonnance ; tout usage longévité, cognitif ou préventif cardiovasculaire est strictement hors AMM. Contre-indications absolues : dérivés nitrés / donneurs de NO (dont nitrites récréatifs) et riociguat (risque d'hypotension fatale) ; hypersensibilité. Précautions : alpha-bloquants, antihypertenseurs, cardiopathie instable, NOIA (perte visuelle brusque), surdité brusque, priapisme, rares réactions neuropsychiatriques (cas 2026). Effets fréquents : céphalées, bouffées vasomotrices, dyspepsie, troubles visuels. Suivi clinique/biologique à discuter avec un médecin : pression artérielle (orthostatisme), DFG/créatinine, bilan hépatique (ALAT/ASAT), HbA1c, lipides, kaliémie (si co-traitements) et évaluation cardio-ophtalmologique.",
  "safety_en": "Prescription-only; any longevity, cognitive, or primary cardiovascular-prevention use is strictly off-label. Absolute contraindications: organic nitrates or nitric oxide donors (including recreational nitrites) and soluble guanylate cyclase stimulators (riociguat) due to potentially fatal hypotension; hypersensitivity. Key warnings: additive hypotension with alpha-blockers or antihypertensives, rare non-arteritic anterior ischemic optic neuropathy (NAION), sudden hearing loss, priapism, unstable cardiovascular disease, and rare neuropsychiatric reactions (2026 case report). Common adverse effects: headache, flushing, dyspepsia, visual disturbance. Clinical/lab monitoring to discuss with a physician: blood pressure (including orthostatic), eGFR/creatinine, LFTs (ALT/AST), HbA1c, lipid panel, K+ (when on co-medications), and cardiovascular/ophthalmologic screening.",
  "human_evidence_fr": "HTAP (indication autorisée) : SUPER-1 (2005, n=278) augmente le test de marche de 6 min (+45 à +50 m vs placebo, p<0,001), sans puissance pour la mortalité. Essais neutres : RELAX dans l'HFpEF (2013, n=216, 24 sem.) sans gain de VO2 max (p=0,90) ni statut clinique (p=0,85 ; EIG 22 % vs 16 %) ; méta-analyse RCF (2026, n=492, RR 0,96). Essais pilotes sur biomarqueurs : Ramirez (2015, n=42, prédiabète) améliore la sensibilité à l'insuline (+1,84, p=0,049), le PAI-1 et le RAC ; OxHARP (2024, n=65) échoue sur la pulsatilité cérébrale (p=0,18) mais améliore la réactivité (p=0,007) et la perfusion (p=0,008). Cohortes : Kloner (2023) associe PDE5i à moins de MACE (HR 0,87) et mortalité (HR 0,75) ; Alzheimer diverge entre Fang (2021, HR 0,31), Adesuyan (2024, HR 0,82 ; neutre à 3 ans : 0,93) et DREAM (2022, HR 0,67–1,15).",
  "human_evidence_en": "Approved indication: SUPER-1 (2005, n=278, PAH) improved 6-minute walk distance (+45 to +50 m vs placebo, p<0.001), not powered for mortality. Neutral trials: RELAX in HFpEF (2013, n=216, 24 wk) showed no gain in peak VO2 (p=0.90) or clinical rank (p=0.85; SAEs 22% vs 16%); a 2026 FGR IPD meta-analysis (n=492) was neutral (RR 0.96). Surrogate pilots: Ramirez (2015, n=42, prediabetes) improved insulin sensitivity (+1.84, p=0.049), PAI-1, and UACR; OxHARP (2024, n=65) missed MCA pulsatility (p=0.18) but improved CVR (p=0.007) and perfusion (p=0.008). Observational data: Kloner (2023) linked PDE5i use to lower MACE (HR 0.87) and mortality (HR 0.75); AD cohorts conflict—Fang (2021, HR 0.31) and Adesuyan (2024, HR 0.82; 3-yr lag null: 0.93) vs null DREAM (2022, HRs 0.67–1.15).",
  "pk_liver_fr": "Absorption rapide (biodisponibilité ~41 %, Tmax médian 60 min à jeun ; repas gras : Cmax −29 %, Tmax retardé de ~60 min). Liaison protéique : ~96 % ; Vd ~105 L. Métabolisme hépatique via CYP3A4 (majeure) et CYP2C9 (mineure) en N-desméthyl-sildénafil actif (~50 % de la puissance PDE5). Demi-vie terminale : ~4 h (parent et métabolite). Excrétion surtout fécale (~80 %) et urinaire (~13 %). Exposition accrue en cirrhose Child-Pugh A/B (ASC +84 %, Cmax +47 % ; Child-Pugh C non étudié) et en insuffisance rénale sévère (ClCr < 30 mL/min : exposition ~2× ; inchangée pour ClCr 30–80 mL/min). Interactions majeures : inhibiteurs puissants du CYP3A4 (ritonavir, kétoconazole, itraconazole — forte hausse de l'ASC), dérivés nitrés, riociguat et alpha-bloquants.",
  "pk_liver_en": "Rapid oral absorption (~41% bioavailability; median Tmax 60 min fasting; high-fat meal reduces Cmax by 29% and delays Tmax by ~60 min). Plasma protein binding ~96%; Vd ~105 L. Cleared predominantly by hepatic CYP3A4 (major) and CYP2C9 (minor) to active N-desmethylsildenafil (~50% PDE5 potency). Terminal half-life ~4 h (parent and metabolite). Excreted mainly in feces (~80%) and urine (~13%). Exposure rises in hepatic impairment (Child-Pugh A/B cirrhosis: AUC +84%, Cmax +47%; Child-Pugh C unstudied) and severe renal impairment (CrCl <30 mL/min: ~2× exposure; unchanged at CrCl 30–80 mL/min). Major DDIs: strong CYP3A4 inhibitors (ritonavir, ketoconazole, itraconazole), nitrates, riociguat, and alpha-blockers.",
  "pmids": [
    "16291984",
    "23478662",
    "26580240",
    "38832504",
    "35572351",
    "36330433",
    "38324745",
    "36897243"
  ],
  "refs": [
    {
      "label": "FDA DailyMed Label — Revatio (sildenafil citrate)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f158fe10-d5dc-4432-b2c9-fc665401291b"
    },
    {
      "label": "OxHARP RCT — Webb et al., Circ Res 2024 (PMID 38832504)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38832504/"
    },
    {
      "label": "RELAX RCT — Redfield et al., JAMA 2013 (PMID 23478662)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23478662/"
    },
    {
      "label": "SUPER-1 RCT — Galie et al., N Engl J Med 2005 (PMID 16291984)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16291984/"
    },
    {
      "label": "DREAM Cohort — Desai et al., Brain Commun 2022 (PMID 36330433)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36330433/"
    },
    {
      "label": "ED MACE/Mortality Cohort — Kloner et al., J Sex Med 2023 (PMID 36897243)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36897243/"
    }
  ]
}
```