<!-- task_key=generics_evidence_audit:simvastatin | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## Clinical & Translational Longevity Audit — Simvastatin (Rx-Only)

**Verdict: TIER_2 (`cardio`, `rx: true`)** — Proven human survival benefit via atherosclerotic cardiovascular disease (ASCVD) prevention in high-risk/secondary-prevention adults, **not** an intrinsic geroprotector or universal off-label anti-aging drug. Summary strictly for physician discussion; never personal dosing or self-medication advice.

### 1. Landmark Human RCTs & Meta-Analyses
- **4S (PMID 7968073, *Lancet* 1994):** Double-blind RCT, 4,444 CHD patients (median 5.4 y). LDL-C −35%, TC −25%, HDL-C +8%. All-cause mortality fell from 12% (256) to 8% (182; RR 0.70, 95% CI 0.58–0.85, p=0.0003); coronary death RR 0.58 (0.46–0.73); major coronary events RR 0.66 (0.59–0.75, p<0.00001); revascularization −37%; non-CV deaths 46 vs 49.
- **HPS 11-Year Follow-Up (PMID 22115874, *Lancet* 2011):** 20,536 high-risk adults randomized to simvastatin 40 mg/d vs placebo (5.3 y in-trial, 11.0 y total). LDL-C fell 1.0 mmol/L; in-trial major vascular events fell 23% (19–28, p<0.0001). At 11 y: no excess cancer incidence (RR 0.98, 0.92–1.05), cancer mortality (1.01, 0.92–1.11), or non-vascular mortality (0.96, 0.89–1.03).
- **SEARCH (PMID 21067805, *Lancet* 2010):** 12,064 MI survivors, 80 vs 20 mg/d (6.7 y). Further LDL-C drop 0.35 mmol/L gave MVE RR 0.94 (0.88–1.01, p=0.10; 24.5% vs 25.7%) but **53 myopathy cases (0.9%) vs 2 (0.03%)**, driving the FDA 80 mg restriction.
- **CTT IPD Meta-Analyses:** Across 26 RCTs / ~170,000 subjects (PMID 21067804, *Lancet* 2010), per 1.0 mmol/L LDL-C drop: MVE RR 0.78 (0.76–0.80), all-cause mortality RR 0.90 (0.87–0.93), cancer/non-vascular death RR 0.97 (0.92–1.03). Across 28 RCTs / 186,854 subjects (14,483 aged >75 y; PMID 30712900, *Lancet* 2019), MVE RR 0.79 (0.77–0.81), with less direct primary-prevention evidence >75 y (p_trend=0.05).

### 2. Geroscience, Cognition & Off-Label Status
- **NIA ITP (PMID 20974732, *J Gerontol* 2011):** Oral simvastatin (12 and 120 ppm) did not extend median or maximal lifespan in male or female UM-HET3 mice (unlike rapamycin).
- **Alzheimer RCT (PMID 21795660, *Neurology* 2011):** 406 adults with mild-to-moderate AD, normal lipids (20 mg/d × 6 wk then 40 mg/d × 18 mo); null on ADAS-Cog (Class I negative evidence).
- **Off-label status:** Approved for dyslipidemia / ASCVD risk reduction only—not healthy aging, normolipidemic longevity, or dementia.

### 3. Observed Trial Regimens & Regulatory Limits
Landmark RCTs studied 20 mg/d, 40 mg/d (HPS, SEARCH control, AD trial), and 80 mg/d (SEARCH). FDA labeling restricts **80 mg/d to chronic tolerant users (≥12 months)** (no new starts/titrations) and caps dose with interacting drugs (≤10 mg/d with verapamil/diltiazem; ≤20 mg/d with amiodarone, amlodipine, ranolazine). When high-intensity LDL-C lowering is needed, alternative statins (e.g., atorvastatin, rosuvastatin) are generally preferred.

### 4. PK, Pharmacogenetics & Safety
- **PK (PMID 8343198; 41568406):** Lipophilic lactone prodrug; ~7% intact systemic availability after high hepatic first-pass extraction; active simvastatin acid peaks at 2–4 h and clears mainly via biliary/fecal excretion. Aging raises parent Cmax; *SLCO1B1*/*PON* variants drive cross-population exposure differences.
- **Myopathy & *SLCO1B1* (PMID 18650507; 35152405; 39488449):** In SEARCH GWAS, rs4149056 C allele (15% prevalence) yielded myopathy OR 4.5 (2.6–7.7)/allele and 16.9 (4.7–61.1) CC vs TT (>60% of 80 mg cases). CPIC 2022 advises lower ceilings or alternatives for reduced-function genotypes; a 2025 analysis noted publication bias in broader observational *SLCO1B1*–SAMS reports (OR 1.31 → RoBMA 1.02 [1.00–1.33]).
- **Dysglycemia (PMID 38554713, *Lancet DE* 2024):** CTT IPD (19 placebo RCTs, n=123,940): new-onset diabetes RR 1.10 (1.04–1.16; HbA1c +0.06%) low/moderate intensity and RR 1.36 (1.25–1.48; HbA1c +0.08%) high intensity; ~62% of cases occurred in the top baseline glycemia quartile.
- **Tendon signal (PMID 43262127):** Mixed observational links with Achilles tendinitis (e.g., Korean cohort HR 1.52, 1.38–1.67); causality unproven.
- **Contraindications:** Strong CYP3A4 inhibitors (itraconazole, ketoconazole, posaconazole, clarithromycin, erythromycin, telithromycin, HIV protease inhibitors, nefazodone), gemfibrozil, cyclosporine, danazol, acute liver failure, decompensated cirrhosis.

### 5. Lab Monitoring for Physician Discussion
Lipid panel/LDL-C (e.g., from 4 wk post-initiation/change); baseline and clinically indicated ALT/AST; prompt CK for unexplained muscle pain/weakness; periodic HbA1c/fasting glucose near diagnostic thresholds; baseline eGFR/K+ context.

```json
{
  "id": "simvastatin",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Simvastatine",
  "name_en": "Simvastatin",
  "subtitle_fr": "Statine générique sur ordonnance (prévention ASCVD, CYP3A4)",
  "subtitle_en": "Generic Rx statin (ASCVD prevention, CYP3A4-metabolized)",
  "verdict_fr": "Niveau 2 — Mortalité réduite en haut risque CV (4S, HPS), sans preuve d'allongement intrinsèque de la longévité.",
  "verdict_en": "Tier 2 — Proven survival benefit in high CV risk (4S, HPS), without evidence of intrinsic aging-rate slowing.",
  "profile_fr": "Inhibiteur lipophile de l'HMG-CoA réductase (prodrogue lactone hors brevet, sur ordonnance) réduisant le LDL-C et les événements athérothrombotiques. Son intérêt en longévité humaine repose sur la prévention cardiovasculaire et la réduction de mortalité dans les essais majeurs chez les sujets à haut risque (4S, HPS, CTT), et non sur un effet géroprotecteur intrinsèque : aucun gain de survie chez la souris UM-HET3 (NIA ITP) ni bénéfice cognitif dans la maladie d'Alzheimer. En pratique clinique contemporaine, son profil d'interactions CYP3A4, le plafonnement FDA à 80 mg et sa vulnérabilité SLCO1B1 limitent sa place face à des statines génériques alternatives lorsqu'une intensité élevée est requise. Synthèse réservée au dialogue médical, jamais pour l'automédication.",
  "profile_en": "Off-patent, prescription-only lipophilic HMG-CoA reductase inhibitor (lactone prodrug) that lowers LDL-C and prevents atherothrombotic events. Its human longevity relevance stems strictly from atherosclerotic cardiovascular risk reduction and mortality gains in high-risk populations (4S, HPS, CTT)—not intrinsic geroprotection, as oral simvastatin showed null lifespan extension in NIA ITP mice and no cognitive benefit in Alzheimer's disease. Compared with newer off-patent statins, extensive CYP3A4 interactions, the FDA 80 mg myopathy restriction, and SLCO1B1 sensitivity limit its modern role when high-intensity LDL-C lowering is needed. This summary is solely for structured discussion with a physician, never self-medication.",
  "dose_form_fr": "Comprimés oraux uniquement sur prescription (aucune recommandation posologique personnelle). Les schémas observés dans les essais randomisés clés incluaient 20 mg/j et 40 mg/j (HPS 40 mg/j, groupe contrôle SEARCH 20 mg/j, essai Alzheimer 20 mg/j puis 40 mg/j), ainsi que 80 mg/j (bras intensif SEARCH, associé à 0,9 % de myopathies contre 0,03 % à 20 mg/j). La FDA restreint strictement 80 mg/j aux patients tolérant déjà cette dose depuis au moins 12 mois, sans nouvelle initiation ni titration, et plafonne l'exposition avec certains traitements (10 mg/j max avec vérapamil/diltiazem ; 20 mg/j max avec amiodarone, amlodipine ou ranolazine). Toute stratégie dépend du médecin selon le risque CV et les interactions.",
  "dose_form_en": "Oral prescription tablets only (no personal dosing advice). Regimens observed in landmark RCTs included 20 mg/day and 40 mg/day (HPS 40 mg/day, SEARCH control 20 mg/day, Alzheimer RCT 20 mg/day then 40 mg/day), plus 80 mg/day (SEARCH experimental arm, linked to 0.9% myopathy vs 0.03% at 20 mg/day). FDA labeling strictly restricts 80 mg/day to patients already tolerant for ≥12 months (no new starts or titrations) and imposes label ceilings with interacting drugs (≤10 mg/day with verapamil or diltiazem; ≤20 mg/day with amiodarone, amlodipine, or ranolazine). Any therapeutic choice requires physician review of CV risk and co-medications.",
  "safety_fr": "Contre-indications majeures : inhibiteurs puissants du CYP3A4 (itraconazole, kétoconazole, posaconazole, clarithromycine, érythromycine, télithromycine, inhibiteurs de protéase VIH, néfazodone), gemfibrozil, ciclosporine, danazol, insuffisance hépatique aiguë ou cirrhose décompensée. Risques principaux : myopathie/rhabdomyolyse (majorés à 80 mg/j et chez les porteurs SLCO1B1 rs4149056 C ; OR 4,5/allèle et 16,9 CC vs TT dans SEARCH GWAS) et hausse dose-dépendante du diabète incident (CTT 2024 : RR 1,10 intensité faible/modérée, 1,36 élevée ; HbA1c +0,06 % à +0,08 %). Surveillance médicale à discuter : bilan lipidique (LDL-C dès 4 sem.), transaminases (ALT/AST) initiales puis si indiqué, CK devant toute myalgie inexpliquée, HbA1c/glycémie chez les sujets à risque et contexte rénal (eGFR).",
  "safety_en": "Major contraindications: strong CYP3A4 inhibitors (itraconazole, ketoconazole, posaconazole, clarithromycin, erythromycin, telithromycin, HIV protease inhibitors, nefazodone), gemfibrozil, cyclosporine, danazol, acute liver failure, or decompensated cirrhosis. Key risks: myopathy/rhabdomyolysis (elevated at 80 mg/day and with SLCO1B1 rs4149056 C; OR 4.5/allele, 16.9 CC vs TT in SEARCH GWAS) and dose-dependent new-onset diabetes (CTT 2024: RR 1.10 low/moderate intensity, 1.36 high; HbA1c +0.06% to +0.08%). Lab monitoring for physician review: lipids/LDL-C (from 4 weeks), baseline and clinically indicated ALT/AST, CK for unexplained muscle pain or weakness, periodic HbA1c/glucose in borderline glycemia, and renal context (eGFR).",
  "human_evidence_fr": "4S (n=4 444 coronariens, 5,4 ans) : LDL-C −35 %, mortalité totale RR 0,70 (IC 95 % 0,58–0,85, p=0,0003), décès coronaires RR 0,58, événements majeurs RR 0,66. HPS suivi 11 ans (n=20 536 haut risque, 40 mg/j vs placebo) : −23 % d'événements vasculaires majeurs durant l'essai (5,3 ans), sans excès de cancer (RR 0,98) ni de mortalité non vasculaire (RR 0,96) à 11 ans. SEARCH (n=12 064 post-IDM, 80 vs 20 mg/j, 6,7 ans) : MVE RR 0,94 (p=0,10) mais myopathies 0,9 % vs 0,03 %. Méta-analyses CTT : −22 % MVE et −10 % mortalité totale par 1,0 mmol/L de LDL-C (170 000 sujets) ; preuves plus limitées en prévention primaire après 75 ans (p_trend=0,05). Essai Alzheimer (n=406, 40 mg/j, 18 mois) : négatif sur ADAS-Cog. Non approuvé hors indication CV.",
  "human_evidence_en": "4S (n=4,444 CHD, 5.4 y): LDL-C −35%, all-cause mortality RR 0.70 (95% CI 0.58–0.85, p=0.0003), coronary death RR 0.58, major coronary events RR 0.66. HPS 11-year follow-up (n=20,536 high-risk, 40 mg/d vs placebo): 23% fewer major vascular events in-trial (5.3 y) and no excess cancer (RR 0.98) or non-vascular mortality (RR 0.96) over 11 y. SEARCH (n=12,064 MI survivors, 80 vs 20 mg/d, 6.7 y): MVE RR 0.94 (p=0.10) but myopathy 0.9% vs 0.03%. CTT meta-analyses: 22% fewer MVE and 10% lower all-cause mortality per 1.0 mmol/L LDL-C drop (n=170,000); less direct evidence in primary prevention >75 y (p_trend=0.05). Alzheimer RCT (n=406, 40 mg/d, 18 mo): null on ADAS-Cog. Not approved for off-label healthy aging.",
  "pk_liver_fr": "Prodrogue lactone hydrophobe inactive, bien absorbée mais fortement extraite au premier passage hépatique : seuls ~7 % atteignent la circulation systémique sous forme intacte. Convertie en métabolite actif acide simvastatine (pic d'inhibition HMG-CoA à 2–4 h), principalement éliminée par voie biliaire et fécale. La captation hépatique dépend du transporteur OATP1B1 (SLCO1B1) : les variants à fonction réduite augmentent l'exposition systémique et le risque musculaire (recommandations CPIC 2022 : plafonds réduits ou statine alternative). Forte dépendance au métabolisme CYP3A4 expliquant les nombreuses interactions médicamenteuses. L'insuffisance hépatique aiguë ou la cirrhose décompensée contre-indiquent son usage. L'âge élève la Cmax de la forme mère et des différences pharmacogénétiques inter-ethniques influencent l'exposition active.",
  "pk_liver_en": "Inactive hydrophobic lactone prodrug with good absorption but high hepatic first-pass extraction: only ~7% reaches systemic circulation intact. Hydrolyzed to active simvastatin acid (peak HMG-CoA inhibition at 2–4 h) and eliminated primarily via biliary/fecal excretion. Hepatic uptake relies heavily on OATP1B1 (SLCO1B1): reduced-function variants raise systemic exposure and myopathy risk (CPIC 2022 recommends lower ceilings or alternative statins). Extensive CYP3A4 metabolism drives major drug-drug interactions requiring contraindications and dose caps. Acute liver failure or decompensated cirrhosis are strict contraindications. Aging raises parent simvastatin Cmax, and cross-population pharmacogenetic variation alters active simvastatin acid exposure.",
  "pmids": [
    "7968073",
    "22115874",
    "21067805",
    "21067804",
    "30712900",
    "38554713",
    "18650507",
    "21795660"
  ],
  "refs": [
    {
      "label": "4S Survival RCT (Lancet 1994)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/7968073/"
    },
    {
      "label": "HPS 11-Year Follow-Up (Lancet 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22115874/"
    },
    {
      "label": "SEARCH 80 vs 20 mg RCT (Lancet 2010)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21067805/"
    },
    {
      "label": "CTT New-Onset Diabetes IPD (Lancet DE 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38554713/"
    },
    {
      "label": "CPIC 2022 SLCO1B1/Statin Guideline",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35152405/"
    },
    {
      "label": "NIA ITP Simvastatin Lifespan (J Gerontol 2011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20974732/"
    }
  ]
}
```