<!-- task_key=generics_evidence_audit:canagliflozin | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

# Canagliflozin — Translational Clinical Evidence Audit (TIER 2)

## Medical Framing & Regulatory Status
This is an evidence summary **strictly for physician discussion** — not personal dosing, self-medication advice, or a prescription. Canagliflozin (Invokana) is a **prescription-only** SGLT2 inhibitor approved for T2DM, CV risk reduction, and albuminuric diabetic CKD. **All longevity, senescence, or anti-aging uses are off-label.**

**Patent Status Note:** Secondary patents expired in 2024–2025 and FDA tentative generic approvals exist, but core US/EU patents and SPCs run into **2027–2029**; commercial generic launch is still pending in 2026.

## Landmark Human RCTs & Meta-Analyses
- **CANVAS Program (Neal et al., *N Engl J Med* 2017; PMID 28605608, n=10,142, T2DM + high CV risk, mean 188.2 wk):** MACE fell 14% (**HR 0.86**, 95% CI 0.75–0.97; P=0.02 superiority). Albuminuria progression (HR 0.73, 0.67–0.79) and the renal composite (HR 0.60, 0.47–0.77) favored canagliflozin but were not formally significant per testing hierarchy. Standalone CV death (**HR 0.87**, 0.72–1.06) and all-cause mortality (**HR 0.87**, 0.74–1.01) were NS. Safety flags: doubled **lower-limb amputations** (6.3 vs 3.4/1,000 PY; **HR 1.97**, 1.41–2.75) and increased **fractures** (15.4 vs 11.9/1,000 PY; **HR 1.26**, 1.04–1.52).
- **CREDENCE (Perkovic et al., *N Engl J Med* 2019; PMID 30990260, n=4,401, T2DM + albuminuric CKD [eGFR 30–<90, UACR >300–5000 mg/g], median 2.62 yr):** Stopped early for efficacy. Primary renal/CV composite fell 30% (**HR 0.70**, 0.59–0.82; P=0.00001), renal-specific composite 34% (**HR 0.66**, 0.53–0.81), ESKD 32% (**HR 0.68**, 0.54–0.86), MACE 20% (**HR 0.80**, 0.67–0.95), and HHF 39% (**HR 0.61**, 0.47–0.80). All-cause mortality was NS (**HR 0.83**, 0.68–1.02); amputation (**HR 1.11**, 0.79–1.56) and fracture rates showed no excess.
- **CHIEF-HF (Spertus et al., *Nat Med* 2022; PMID 35228753, n=476, remote RCT, HFrEF/HFpEF ± diabetes):** Stopped early; 100 mg/d improved 12-wk KCCQ Total Symptom Score by **+4.3 pts** (0.8–7.8; P=0.016).
- **Class Meta-Analyses:** Nuffield *Lancet* 2022 (PMID 36351458, 13 trials, **n=90,409**, 17.3% non-diabetic) reported kidney progression **RR 0.63** (0.58–0.69), AKI **RR 0.77** (0.70–0.84), CV death/HHF **RR 0.77** (0.74–0.81), CV death **RR 0.86** (0.81–0.92), and null **non-CV death (RR 0.94, 0.88–1.02)**. McGuire et al. (*JAMA Cardiol* 2021; PMID 33031522, 6 T2DM trials, n=46,969) confirmed MACE (HR 0.90), HHF (HR 0.68), and kidney protection (HR 0.62), with CV death heterogeneity (I2=64.3%).

## Aging, Healthy-Adult & Preclinical Evidence
- **Human Longevity Gap:** No Phase 3 RCT tests canagliflozin for mortality, frailty, cognition, or cancer in healthy non-diabetic adults. NCT06301529 (open-label, non-randomized Phase 4, n=30) examined only short-term pulsatile glucose response and tolerability.
- **Preclinical Lifespan & Senolysis (Sexual Dimorphism):** In the NIA ITP (Miller et al., *JCI Insight* 2020; PMID 32990681), 180 ppm from 7 mo extended **male** UM-HET3 median lifespan by **+14%** (90th percentile +9%) with no female benefit. Late-start dosing at 16 mo (*GeroScience* 2024; PMID 38753230) still extended **males** (+14%, P=0.004) but **reduced female lifespan by −6% (P=0.03)**, linked to ~20-fold higher drug exposure in aged females. Katsuumi et al. (*Nat Aging* 2024; PMID 38816549) showed indirect immune-mediated senolysis (AICAR/PD-L1) in mice — awaiting human translation.

## Safety, Monitoring & PK
- **Trial Regimens (context only):** 100 mg/d (optional 300 mg in CANVAS) in T2DM; 100 mg/d in CREDENCE and CHIEF-HF.
- **Risks & Monitoring:** Do not initiate if eGFR < 30 mL/min/1.73 m² (continue 100 mg/d in diabetic CKD until dialysis). Monitor eGFR/SCr, K+, HbA1c, LDL-C, ketones during illness/fasting (euglycemic DKA), BP, hydration, urogenital infections (rare Fournier's gangrene), bone health, and foot care (FDA removed the amputation boxed warning in Aug 2020; warnings remain).
- **PK & DDIs:** Hepatic **UGT1A9/UGT2B4** O-glucuronidation (CYP3A4 ~7%), t1/2 10.6–13.1 h, ~99% albumin-bound, ~33% urine / ~41.5% unchanged feces. Avoid strong UGT inducers; monitor digoxin (P-gp: AUC +20%, Cmax +36%).

## Rationale for TIER 2
Canagliflozin warrants **TIER 2** rather than TIER 1: (1) standalone all-cause mortality was NS in CANVAS and CREDENCE individually, and class non-CV death is null; (2) hard outcomes are limited to T2DM/diabetic CKD (no healthy-adult aging RCTs); (3) CANVAS flagged amputation/fracture excess; and (4) late-start female mouse harm cautions against extrapolating rodent lifespan gains to humans.

```json
{
  "id": "canagliflozin",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Canagliflozine",
  "name_en": "Canagliflozin",
  "subtitle_fr": "Inhibiteur SGLT2 sur ordonnance : protection cardiorénale prouvée (DT2/MRC), preuves gérontologiques humaines absentes",
  "subtitle_en": "Rx-only SGLT2 inhibitor: proven cardiorenal protection (T2DM/CKD), human geroprotection still unproven",
  "verdict_fr": "Preuves de niveau modéré/ciblé (Palier 2). Deux grands ECR de phase 3 démontrent une baisse robuste des événements cardiovasculaires majeurs (CANVAS) et de l'insuffisance rénale (CREDENCE) dans le diabète de type 2 et la néphropathie diabétique, complétés par des méta-analyses de classe solides (Lancet 2022). Toutefois, la mortalité toutes causes n'est pas statistiquement significative isolément dans CANVAS ni CREDENCE, et aucun ECR de longévité n'existe chez l'adulte sain non diabétique. L'usage en gérontologie reste hors AMM et nécessite une évaluation médicale stricte face aux signaux d'amputation/fracture (CANVAS), d'acidocétose euglycémique et à l'effet délétère observé chez la souris femelle âgée (ITP 2024).",
  "verdict_en": "Moderate, indication-specific evidence (Tier 2). Two landmark Phase 3 RCTs establish substantial reductions in MACE (CANVAS) and kidney failure progression (CREDENCE) in type 2 diabetes and albuminuric diabetic CKD, supported by large class-level meta-analyses (Lancet 2022). However, standalone all-cause mortality did not reach statistical significance in either CANVAS or CREDENCE individually, and no definitive human longevity or frailty RCT exists in healthy non-diabetic adults. Aging/longevity use remains strictly off-label and requires physician oversight given CANVAS amputation and fracture signals, euglycemic DKA risk, and late-start female lifespan decline in mice (ITP 2024).",
  "profile_fr": "Inhibiteur sélectif du cotransporteur sodium-glucose de type 2 (SGLT2) avec faible activité anti-SGLT1 intestinale, favorisant la glycosurie, la natriurèse et l'écrêtage des pics glycémiques postprandiaux. En préclinique, le NIA ITP (2020, 2024) rapporte +14 % de médiane de vie chez la souris mâle UM-HET3 mais -6 % en initiation tardive chez la femelle, et une étude de 2024 (Nature Aging) décrit une clairance immunitaire indirecte des cellules sénescentes (axe AICAR/PD-L1). Indications autorisées (ordonnance uniquement) : diabète de type 2, néphropathie diabétique albuminurique et réduction du risque cardiovasculaire. Point réglementaire : brevets principaux/CCP encore actifs aux États-Unis et en UE jusqu'en 2027-2029 (génériques américains approuvés à titre provisoire uniquement).",
  "profile_en": "Selective sodium-glucose cotransporter-2 (SGLT2) inhibitor with mild intestinal SGLT1 activity, promoting glucosuria, natriuresis, and blunting of postprandial glucose excursions. Preclinically, the NIA Interventions Testing Program (2020, 2024) found +14% median lifespan in male UM-HET3 mice but -6% in late-start females (with ~20-fold higher drug exposure), and a 2024 study (Nature Aging) reported indirect immune clearance of senescent cells via AICAR/PD-L1 modulation in mice. Approved Rx indications cover T2DM glycemic control, CV risk reduction, and albuminuric diabetic CKD. Patent status note: core US/EU patents and SPCs extend into 2027-2029 (US generic ANDAs hold tentative approvals only; not yet widely commercialized as a generic).",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques publiés (à discuter avec un médecin uniquement, aucune posologie personnelle ni automédication) : comprimés pelliculés oraux pris avant le premier repas de la journée. Dans CANVAS (PMID 28605608), les patients DT2 recevaient 100 mg/j (titration possible vers 300 mg/j) ou placebo. Dans CREDENCE (PMID 30990260, MRC diabétique) et CHIEF-HF (PMID 35228753, insuffisance cardiaque), le protocole était de 100 mg 1 fois/j. En contexte exploratoire hors AMM chez le volontaire sain (pilote ouvert NCT06301529, n=30, non randomisé), des schémas courts de 100 mg/j ou 150 mg un jour sur deux ont été évalués uniquement pour la tolérance glycémique. La posologie dépend strictement du DFGe et de l'indication approuvée.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only; not personal dosing or self-medication advice): oral film-coated tablets taken once daily before the first meal. In CANVAS (PMID 28605608), T2DM participants received 100 mg daily (with optional uptitration to 300 mg daily) or placebo. In CREDENCE (PMID 30990260, diabetic CKD) and CHIEF-HF (PMID 35228753, heart failure), the studied regimen was 100 mg once daily. In a small open-label non-randomized healthy-volunteer pilot (NCT06301529, n=30), short courses of 100 mg daily or 150 mg every other day were tested solely for glucose response and tolerability. Actual clinical prescribing depends strictly on eGFR thresholds and approved indications.",
  "safety_fr": "USAGE HORS AMM en longévité (ordonnance uniquement). Contre-indications/limites : DT1, antécédent d'acidocétose (ACD), dialyse, hypersensibilité ; initiation déconseillée si DFGe < 30 mL/min/1,73 m² (poursuite possible à 100 mg/j en néphropathie diabétique jusqu'à dialyse). Risques : mycoses génitales, infections urinaires, déplétion volémique/hypotension, ACD euglycémique (pause si jeûne/maladie aiguë/chirurgie), gangrène de Fournier (rare), hausse modeste du LDL-C. Signaux CANVAS : amputation (HR 1,97 ; encadré noir FDA retiré en 2020, précaution maintenue) et fractures (HR 1,26), non répliqués dans CREDENCE. Surveillance requise : DFGe/créatinine, ionogramme (K+), HbA1c, lipides (LDL-C), cétones si symptômes, tension artérielle et examen des pieds.",
  "safety_en": "OFF-LABEL for longevity/aging (prescription-only). Contraindications/limits: T1DM, prior DKA, dialysis, hypersensitivity; do not initiate if eGFR < 30 mL/min/1.73 m² (may continue 100 mg/d in diabetic CKD until dialysis). Key risks: genital mycotic infections, UTIs, volume depletion/hypotension, euglycemic DKA (hold for fasting, acute illness, or surgery), rare Fournier's gangrene, and modest LDL-C rise. CANVAS flagged excess lower-limb amputations (HR 1.97; FDA boxed warning removed Aug 2020, precaution retained) and fractures (HR 1.26), not replicated in CREDENCE. Required monitoring: eGFR/creatinine, K+, HbA1c, lipids (LDL-C), ketones if symptomatic, BP, hydration, and foot exams.",
  "human_evidence_fr": "CANVAS (PMID 28605608, n=10 142, DT2, 188,2 sem.) : MACE réduits (HR 0,86 ; IC 95 % 0,75-0,97 ; p=0,02), albuminurie (HR 0,73), mortalité CV (HR 0,87 ; 0,72-1,06) et totale (HR 0,87 ; 0,74-1,01) non significatives, hausse amputations (HR 1,97) et fractures (HR 1,26). CREDENCE (PMID 30990260, n=4 401, DT2+MRC, 2,62 ans) : critère rénal/CV HR 0,70 (0,59-0,82), IRCT HR 0,68, MACE HR 0,80, HHF HR 0,61 ; mortalité totale HR 0,83 (0,68-1,02, NS) ; pas d'excès d'amputation/fracture. CHIEF-HF (PMID 35228753, n=476) : KCCQ TSS +4,3 pts à 12 sem. Méta-analyses : Lancet 2022 (PMID 36351458, n=90 409) MRC RR 0,63, mortalité CV RR 0,86, non CV RR 0,94 (NS) ; JAMA Cardiol 2021 (PMID 33031522). Aucun ECR de longévité/cognition/cancer concluant chez l'adulte sain.",
  "human_evidence_en": "CANVAS (PMID 28605608, n=10,142, T2DM, 188.2 wk): MACE HR 0.86 (95% CI 0.75-0.97; P=0.02), albuminuria HR 0.73, CV death (HR 0.87, 0.72-1.06) and all-cause mortality (HR 0.87, 0.74-1.01) NS; higher amputations (HR 1.97) and fractures (HR 1.26). CREDENCE (PMID 30990260, n=4,401, T2DM+CKD, 2.62 yr): renal/CV composite HR 0.70 (0.59-0.82), ESKD HR 0.68, MACE HR 0.80, HHF HR 0.61; all-cause mortality NS (HR 0.83, 0.68-1.02); no excess amputation/fracture. CHIEF-HF (PMID 35228753, n=476): KCCQ TSS +4.3 pts (P=0.016). Meta-analyses: Lancet 2022 (PMID 36351458, n=90,409) kidney RR 0.63, CV death RR 0.86, non-CV death RR 0.94 (NS); JAMA Cardiol 2021 (PMID 33031522). No healthy-adult aging/cognition/cancer RCTs.",
  "pk_liver_fr": "Absorption rapide (Tmax 1-2 h), biodisponibilité ~65 %, liaison protéique ~99 % (albumine, peu modifiée en IR/IH). Demi-vie : 10,6 h (100 mg) et 13,1 h (300 mg) ; équilibre en 4-5 jours. Métabolisme principal par O-glucuronidation hépatique (UGT1A9, UGT2B4) en métabolites inactifs (M7, M5) ; CYP3A4 mineur (~7 %). Élimination : ~33 % urinaire (30,5 % O-glucuronides, <1 % inchangée) et ~41,5 % inchangée dans les fèces. IH légère à modérée : pas d'ajustement ; sévère (Child-Pugh C) : non recommandée. Interactions : inducteurs UGT puissants (rifampicine, phénytoïne, phénobarbital, ritonavir, millepertuis) réduisant l'exposition ; faible inhibition P-gp haussant la digoxine (ASC +20 %, Cmax +36 %, suivi requis) ; effets additifs avec diurétiques/insuline/sulfamides.",
  "pk_liver_en": "Rapid oral absorption (Tmax 1-2 h), ~65% bioavailability, and ~99% protein binding (albumin, largely unchanged in renal/hepatic impairment). Half-life is 10.6 h (100 mg) and 13.1 h (300 mg); steady state in 4-5 days. Cleared mainly via hepatic O-glucuronidation (UGT1A9, UGT2B4) to inactive metabolites (M7, M5); CYP3A4 ~7%. Excretion: ~33% urine (30.5% O-glucuronides, <1% unchanged) and ~41.5% unchanged in feces. Mild-to-moderate hepatic impairment: no adjustment; severe (Child-Pugh C): not recommended. DDIs: strong UGT inducers (rifampicin, phenytoin, phenobarbital, ritonavir, St. John's wort) reduce exposure; weak P-gp inhibition raises digoxin (AUC +20%, Cmax +36% — monitor); additive effects with diuretics, insulin, or sulfonylureas.",
  "pmids": [
    "28605608",
    "30990260",
    "35228753",
    "36351458",
    "33031522",
    "32990681",
    "38753230",
    "38816549"
  ],
  "refs": [
    {
      "label": "CANVAS Program — Neal et al., N Engl J Med 2017",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28605608/"
    },
    {
      "label": "CREDENCE Trial — Perkovic et al., N Engl J Med 2019",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30990260/"
    },
    {
      "label": "CHIEF-HF Trial — Spertus et al., Nat Med 2022",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35228753/"
    },
    {
      "label": "SGLT2i Kidney Meta-analysis — Lancet 2022",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36351458/"
    },
    {
      "label": "NIA ITP Late-Start Canagliflozin — GeroScience 2024",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38753230/"
    },
    {
      "label": "FDA Drugs@FDA — Invokana (NDA 204042)",
      "url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&ApplNo=204042"
    }
  ]
}
```