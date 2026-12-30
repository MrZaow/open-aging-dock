<!-- task_key=generics_evidence_audit:bezafibrate | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Bezafibrate — Translational Clinical Audit (Rx-Only, Doctor-Discussion Summary)

**Verdict: TIER_3 (Targeted / Conditional Evidence — Unproven for General Longevity)**
*Prescription-only drug reviewed strictly for physician-patient discussion. No personal dosing or self-medication advice.*

### 1. Class & Regulatory Status
Bezafibrate is an off-patent fibric acid derivative and non-selective **pan-PPAR agonist** (PPAR-α/γ/δ). It is **not FDA-approved** in the U.S. for general marketing (orphan designations exist for rare investigational indications), though approved in Europe, the UK, Canada, and Japan for dyslipidemia/hypertriglyceridemia. Longevity extension, mitochondrial disease, T2DM prevention, and primary biliary cholangitis (PBC; second-line add-on to UDCA) are **off-label** indications.

### 2. Landmark Human Clinical Trials & Meta-Analyses
- **BIP (PMID 10880410, *Circulation* 2000):** Double-blind RCT, n=3,090 CAD patients, **400 mg/day** bezafibrate retard vs placebo (mean 6.2 yrs). HDL-C rose 18% and TG fell 21%, yet the primary composite (fatal/nonfatal MI or sudden death) was **neutral** (13.6% vs 15.0%, P=0.26; cumulative probability −7.3%, P=0.24). Total mortality was similar. Post-hoc TG ≥200 mg/dL subgroup showed −39.5% cumulative probability (P=0.02).
- **BIP 20-Yr Follow-Up (PMID 26794137, *Cardiovasc Diabetol* 2016):** Registry tracking of n=3,090 (1,869 deaths). Adjusted all-cause mortality HR was **0.90 (0.82–0.98, p=0.026)** overall and **0.75 (0.60–0.94, p=0.012)** if baseline TG ≥200 mg/dL (n=458); null otherwise. Caveat: post-trial observational phase.
- **LEADER (PMID 12433762, *BMJ* 2002):** Double-blind RCT, n=1,568 men with lower extremity arterial disease (mean age 68.2 yrs; **400 mg/day** vs placebo). CHD+stroke composite was **neutral** (RR 0.96, 0.76–1.21); all-cause death RR 1.03 (0.83–1.26); stroke RR 1.34 (0.80–2.01). Non-fatal coronary events fell (RR 0.60, 0.36–0.99), as did claudication severity up to 3 yrs.
- **Fibrate Meta-Analysis (PMID 20462635, *Lancet* 2010):** 18 RCTs (n=45,058). Major CV events −10% (p=0.048) and coronary events −13% (p<0.0001), but **null** on all-cause mortality (0%, p=0.92), CV death (+3%, p=0.59), and stroke (−3%, p=0.69). Albuminuria progression fell 14% (p=0.028); serum creatinine increases rose (RR 1.99, p<0.0001).
- **BIP Post-Hoc Metabolic Subgroups (Pre-Statin Era):** Metabolic syndrome (n=1,470, PMID 15911729): MI HR 0.71 (0.54–0.95); cardiac death HR 0.44 (0.25–0.80) with 4–5 features. Impaired fasting glucose (n=303, PMID 15123532): new T2DM 42.3% vs 54.4% (HR 0.70, 0.49–0.99; onset 4.6 vs 3.8 yrs).
- **BEZURSO Phase 3 (PMID 29874528, *N Engl J Med* 2018):** PBC with inadequate UDCA response (n=100, 24 mos, **400 mg/day** + UDCA vs placebo + UDCA). Complete biochemical response **31% vs 0%** (P<0.001); normal ALP **67% vs 2%**; improved pruritus and liver stiffness. Creatinine +5% vs −3%; myalgia 20% vs 10%.
- **Mitochondrial Probe (PMID 32107855, *EMBO Mol Med* 2020):** Open-label (n=6, m.3243A>G myopathy; **600–1,200 mg/day**, 12 wks). Fewer COX-deficient fibers and improved cardiac indices, **but elevated serum FGF-21 and GDF-15** with fatty acid/amino acid dysregulation—tempering mitochondrial longevity repurposing claims.

### 3. Observed Trial Regimens (Context Only)
Major CV and PBC trials studied **400 mg/day prolonged-release**; the small mitochondrial probe used **600–1,200 mg/day**. International labels adjust immediate-release forms downward in CKD and contraindicate 400 mg PR when CrCl <60 mL/min.

### 4. PK, Lab Monitoring & Contraindications
- **PK/Renal:** High protein binding (94–96%, non-dialysable); t½ ~1–2 h normal, markedly prolonged in CKD. ~95% renal elimination (~50% unchanged, ~20–25% glucuronide); **minimal CYP metabolism**.
- **Monitoring:** Baseline and periodic **creatinine/eGFR (± cystatin C for reversible fibrate Cr rise), fasting lipids, AST/ALT/ALP/bilirubin, CK (myalgia), HbA1c/glucose, CBC, and K+/electrolytes** (especially with RAAS blockers, diuretics, or statins).
- **Contraindications & Risks:** CrCl <60 mL/min (PR 400 mg) or <15 mL/min / dialysis (all forms); significant liver disease (outside steatosis or supervised PBC); gallbladder disease/cholelithiasis; nephrotic hypoalbuminemia; pregnancy/lactation; hypersensitivity. **Statin co-use** elevates myopathy/rhabdomyolysis risk and is contraindicated with renal impairment or myopathy risk factors.

### 5. Verdict Rationale (TIER_3)
Zero human longevity RCTs exist; BIP and LEADER missed primary endpoints; fibrates show zero all-cause mortality reduction on meta-analysis; human mitochondrial data flagged elevated FGF-21/GDF-15; and renal/statin myopathy risks restrict value to physician-supervised high-TG or PBC niches.

```json
{
  "id": "bezafibrate",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Bézafibrate",
  "name_en": "Bezafibrate",
  "subtitle_fr": "Agoniste pan-PPAR hors brevet — RCT CV neutres, signal TG élevés / CBP",
  "subtitle_en": "Off-patent pan-PPAR agonist — neutral primary CV RCTs, targeted high-TG & PBC signal",
  "verdict_fr": "Preuve ciblée / conditionnelle (hors AMM longévité)",
  "verdict_en": "Targeted / conditional evidence (off-label for longevity)",
  "profile_fr": "Dérivé de l'acide fibrique hors brevet (sur ordonnance), agoniste non sélectif pan-PPAR (PPAR-α, PPAR-γ et PPAR-δ) étudié dans les dyslipidémies mixtes et, hors AMM, dans la cholangite biliaire primitive (CBP) et la biogenèse mitochondriale. Non approuvé par la FDA américaine (hors désignations orphelines), mais commercialisé en Europe, au Royaume-Uni, au Canada et au Japon pour l'hypertriglycéridémie et les dyslipidémies. Aucun essai clinique de longévité humaine n'existe : discussion médicale uniquement, jamais en automédication.",
  "profile_en": "Off-patent, prescription-only fibric acid derivative acting as a non-selective pan-PPAR agonist (PPAR-α, PPAR-γ, PPAR-δ). Approved in Europe, the UK, Canada, and Japan for dyslipidemia/hypertriglyceridemia, but not approved by the U.S. FDA for general marketing (orphan designations exist for rare investigational indications). Investigated off-label in primary biliary cholangitis (PBC) and mitochondrial biology. No prospective human longevity RCT exists; strictly a physician-discussion summary, not self-medication guidance.",
  "dose_form_fr": "Schémas observés en essais cliniques uniquement (aucune posologie personnelle) : les grands essais cardiovasculaires (BIP, LEADER) et de phase 3 dans la CBP (BEZURSO) ont étudié des comprimés à libération prolongée à 400 mg/jour contre placebo. Une petite étude exploratoire mitochondriale (12 semaines, n=6) a évalué 600 à 1 200 mg/jour. Les RCP internationaux distinguent formes à libération immédiate (200 mg) et prolongée (400 mg), cette dernière étant contre-indiquée sous une clairance de créatinine de 60 mL/min.",
  "dose_form_en": "Observed clinical trial regimens only (zero personal dosing advice): landmark CV trials (BIP, LEADER) and the BEZURSO phase 3 PBC trial evaluated 400 mg/day prolonged-release tablets versus placebo. A small 12-week exploratory mitochondrial study (n=6) examined 600–1,200 mg/day. International labels separate immediate-release (200 mg) and prolonged-release (400 mg) formulations, with the 400 mg PR form contraindicated below a creatinine clearance of 60 mL/min.",
  "safety_fr": "Contre-indications (RCP) : insuffisance rénale (PR 400 mg si ClCr <60 mL/min ; toute forme si ClCr <15 mL/min ou dialyse), hépatopathie significative (hors CBP suivie/stéatose), lithiase/pathologie biliaire, syndrome néphrotique hypoalbuminémique et association aux statines en cas de facteur prédisposant à la myopathie. Risques clés : myalgies/rhabdomyolyse, hausse fréquente et généralement réversible de la créatinine (RR 1,99 en méta-analyse). Suivi biologique : créatinine/DFGe (± cystatine C), bilan lipidique, ASAT/ALAT/PAL/bilirubine, CK, HbA1c et potassium/ionogramme. Usage longévité strictement hors AMM.",
  "safety_en": "Key contraindications (SmPC): renal impairment (PR 400 mg if CrCl <60 mL/min; all forms if CrCl <15 mL/min or dialysis), significant liver disease (outside steatosis or supervised PBC), gallbladder disease/cholelithiasis, nephrotic hypoalbuminemia, and statin co-use when myopathy risk factors exist. Major risks: myopathy/rhabdomyolysis and common reversible serum creatinine elevation (RR 1.99 in meta-analysis). Lab monitoring: creatinine/eGFR (consider cystatin C), lipids, AST/ALT/ALP/bilirubin, CK, HbA1c, and K+/electrolytes. Longevity use is strictly off-label.",
  "human_evidence_fr": "BIP (n=3 090, 6,2 ans) : critère primaire neutre (13,6 % vs 15,0 %, p=0,26) ; post-hoc TG ≥200 mg/dL : −39,5 % (p=0,02). Suivi registre 20 ans BIP : mortalité globale ajustée HR 0,90 (0,82–0,98) et HR 0,75 (0,60–0,94) si TG ≥200 (limite : phase observationnelle). LEADER (n=1 568 hommes AOMI) : critère CHD+AVC neutre (RR 0,96 ; AVC RR 1,34 ; mortalité RR 1,03). Méta-analyse fibrates (18 RCT, n=45 058) : −10 % événements CV majeurs (p=0,048), effet nul sur mortalité globale (0 %, p=0,92). Sous-groupes BIP post-hoc : IDM réduit dans le syndrome métabolique (HR 0,71) et DT2 retardé (HR 0,70). BEZURSO (CBP, n=100) : réponse complète 31 % vs 0 % (p<0,001). Étude mitochondriale (n=6) : hausse FGF-21 et GDF-15.",
  "human_evidence_en": "BIP (n=3,090, 6.2 yrs): primary endpoint neutral (13.6% vs 15.0%, p=0.26); post-hoc TG ≥200 mg/dL: −39.5% (p=0.02). BIP 20-yr registry follow-up: adjusted all-cause mortality HR 0.90 (0.82–0.98) overall and HR 0.75 (0.60–0.94) if TG ≥200 (observational caveat). LEADER (n=1,568 men, PAD): CHD+stroke neutral (RR 0.96; stroke RR 1.34; death RR 1.03). Fibrate meta-analysis (18 RCTs, n=45,058): major CV −10% (p=0.048), all-cause death null (0%, p=0.92). Post-hoc BIP: lower MI in MetS (HR 0.71) and delayed T2DM (HR 0.70). BEZURSO (PBC, n=100): complete response 31% vs 0% (p<0.001). Mitochondrial study (n=6): elevated FGF-21 and GDF-15.",
  "pk_liver_fr": "Absorption rapide et quasi complète (BCS classe II ; pic ~3–4 h en libération prolongée). Forte liaison aux protéines plasmatiques (94–96 %), ce qui rend la molécule non dialysable. Demi-vie brève de 1 à 2 h en fonction rénale normale, mais fortement allongée en cas d'insuffisance rénale avec risque d'accumulation toxique. Élimination rénale majoritaire (~95 % : ~50 % sous forme inchangée, ~20–25 % en glucuronide) ; métabolisme CYP minimal. La hausse de créatinine liée aux fibrates peut mimer une baisse de DFGe (intérêt de la cystatine C). Sur le plan hépatobiliaire : risque de lithiase et cytolyse rare à surveiller.",
  "pk_liver_en": "Rapid, near-complete absorption (BCS Class II; PR Cmax at ~3–4 h). High plasma protein binding (94–96%), rendering bezafibrate non-dialysable. Short elimination half-life of 1–2 h with normal renal function, markedly prolonged in CKD with systemic accumulation risk. Eliminated predominantly via kidneys (~95%: ~50% unchanged, ~20–25% glucuronide conjugate) with minimal CYP-mediated metabolism. Fibrate-associated reversible creatinine rises can mimic true eGFR decline (cystatin C helps differentiate). Hepatobiliary profile includes cholelithiasis risk and rare transaminase elevations requiring monitoring.",
  "pmids": [
    "10880410",
    "26794137",
    "12433762",
    "20462635",
    "29874528",
    "15911729",
    "15123532",
    "32107855"
  ],
  "refs": [
    {
      "label": "BIP Trial (Circulation, 2000)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10880410/"
    },
    {
      "label": "BIP 20-Year Mortality Follow-Up (2016)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26794137/"
    },
    {
      "label": "LEADER Trial in Men with PAD (BMJ, 2002)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/12433762/"
    },
    {
      "label": "Fibrates Meta-Analysis (Lancet, 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20462635/"
    },
    {
      "label": "BEZURSO PBC Phase 3 Trial (NEJM, 2018)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29874528/"
    },
    {
      "label": "Bezafibrate Mitochondrial Study (EMBO Mol Med, 2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32107855/"
    }
  ]
}
```