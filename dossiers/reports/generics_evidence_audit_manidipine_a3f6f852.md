<!-- task_key=generics_evidence_audit:manidipine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Verdict: TIER_3 — Cardiorenal Option, Indirect Longevity Evidence

Manidipine (ATC `C08CA11`) is a 3rd-generation lipophilic 1,4-dihydropyridine blocking **L- and T-type** voltage-dependent calcium channels, dilating both afferent and efferent renal arterioles with high vascular selectivity. It is off-patent and Rx-only in Europe (22 authorized products/EFG generics in Spain AEMPS, 10/20 mg tablets) and Japan (JP19 `D01553`), **not FDA-approved in the US** (absent from Drugs@FDA). **Scope:** doctor-discussion summary only — never personal dosing or self-medication advice.

Longevity/geroprotection, normotensive use, insulin resistance, isolated microalbuminuria, and calcific aortic valve disease are **off-label**. **TIER_3** reflects solid surrogate advantages over amlodipine in hypertension, tempered by **zero mortality, healthspan, or monotherapy CV-event RCTs**, plus a null primary renal endpoint in DEMAND.

## Landmark Human Trials & Meta-Analysis

- **DEMAND (PMID 21931073, *Hypertension* 2011; NCT00157586):** Double-blind, placebo-controlled 3-yr RCT in 380 hypertensive T2D adults (albuminuria <200 mg/min) comparing manidipine/delapril (10/30 mg/d, n=126), delapril (30 mg/d, n=127), or placebo (n=127). **Primary iohexol-GFR decline was null** (0.32 vs 0.36 vs 0.30 mL/min/1.73 m²/mo; P=0.87, P=0.53 vs placebo). Secondary benefits with *combination therapy* (not monotherapy): MACE HR 0.17 (0.04–0.78, P=0.023), retinopathy HR 0.27 (0.07–0.99, P=0.048), neuropathy OR 0.45 (0.24–0.87, P=0.017), and stabilized glucose disposal rate.
- **Head-to-head meta-analysis (PMID 20945994, *Blood Press* 2011):** Four RCTs ≥12 mo (n=838; manidipine 20 mg vs amlodipine 10 mg). Equivalent BP control (DBP ES −0.08, P=0.22; SBP ES −0.01, P=0.83), fewer total AEs (**RR 0.69**, 0.56–0.85), and less ankle edema (**RR 0.35**, 0.22–0.54).
- **AMANDHA (PMID 19018688, 2008; PMID 27885840, 2017):** 2:1 add-on RCT in 91 diabetic hypertensives with microalbuminuria on full-dose RAS blockade. With similar BP reductions, UAE fell **65.5% vs 20%** (6 mo) and **62.7% vs 16.6%** (end of 18-mo extension / 24 mo total; both P<0.01) for manidipine 20 mg vs amlodipine 10 mg.
- **MARCADOR (PMID 21155616, 2011) & MARIMBA (PMID 19589122, 2009):** In hypertensive metabolic syndrome (n=120, 14 wk; n=64, 12±2 wk), manidipine 20 mg outperformed amlodipine 10 mg on insulin resistance (−26.5% vs −3.0% in MARCADOR; HOMA-IR −21.3% vs −8.3% [NS] in MARIMBA), albuminuria (−28.2% ACR vs −3.6%; −37.3%), LDL (−6.8% vs +1.7% in MARCADOR), adiponectin (+32.9%), and TNF-α (−37.1%), with lower AE rate (3.3% vs 26.7% in MARCADOR).
- **Mechanistic & pipeline context:** In 104 hypertensives (PMID 23240643, 2013), 4 wk of manidipine 20 mg kept calculated intraglomerular pressure unchanged (P=0.951) while amlodipine 10 mg raised it (P=0.009; Δ1.2 mmHg, P=0.042). In 14 healthy volunteers (PMID 28179255, 2017), 3 d of 10 mg blunted L-NAME renal vasoconstriction and urinary 8-isoprostane surge. A 2025 review (PMID 40765180) supports manidipine/lercanidipine consideration in proteinuric CKD under ESH/ESC 2023 guidance. `NCT07091136` (Phase 2 calcific aortic valve disease) is `NOT_YET_RECRUITING`.

## Observed Trial Regimens & Pharmacokinetics

Observed oral regimens (reference only, not personal dosing): **10–20 mg/day** in HTN/metabolic RCTs and EU SmPC (10 mg/d initiation or older adults; 20 mg/d titration/comparator; 10 mg/d + delapril 30 mg/d in DEMAND).

Per PubChem CID 4008 and AEMPS SmPC: Tmax 1.5 h (2–3.5 h SmPC), high first-pass effect, **99% protein binding**, no repeat-dose accumulation, dose-dependent half-life (**3.94 h [5 mg], 5.02 h [10 mg], 7.95 h [20 mg]**), extensive hepatic CYP metabolism, and **63% fecal / 31% urinary** excretion as metabolites. Food raises AUC (19.1→27.2 ng·h/mL, P<0.01; PMID 9725481). Hepatic impairment (PMID 9707354): PK unchanged in Child-Pugh A, elevated AUC/MRT in Child-Pugh B (score ≥6).

## Safety, Contraindications, Interactions & Monitoring

- **Contraindications (AEMPS EU SmPC):** DHP hypersensitivity; children; unstable angina or ≤4 wk post-MI; untreated CHF; CrCl <10 mL/min; moderate-to-severe hepatic impairment. Avoid in pregnancy. Caution in older adults, LV outflow obstruction, and mild hepatic dysfunction.
- **Interactions:** Strong CYP3A4 inhibitors — grapefruit juice raises S-/R-enantiomer AUC **2.3×/3.0×** (PMID 16669846); Paxlovid (ritonavir) increases toxicity risk (PMID 39917926). Additive hypotension with other antihypertensives.
- **Monitoring:** Seated/orthostatic BP (or ABPM), eGFR/creatinine, uACR/UAE, fasting glucose/HbA1c, lipids, K+ (if on ACEi/ARB), LFTs, HR, and ankle edema.

```json
{
  "id": "manidipine",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Manidipine",
  "name_en": "Manidipine",
  "subtitle_fr": "Inhibiteur calcique L/T hors brevet (HTA) — signal cardiorénal indirect",
  "subtitle_en": "Off-patent L/T-type CCB (hypertension) — indirect cardiorenal signal",
  "verdict_fr": "Tier 3 — Option cardiorénale intéressante, preuves de longévité indirectes (hors AMM)",
  "verdict_en": "Tier 3 — Promising cardiorenal option, indirect longevity evidence (off-label)",
  "profile_fr": "Dihydropyridine lipophile de 3e génération (code ATC C08CA11) bloquant les canaux calciques L et T avec forte sélectivité vasculaire. Contrairement aux dihydropyridines L-sélectives comme l’amlodipine, elle dilate les artérioles glomérulaires afférente et efférente et favorise la natriurèse. Hors brevet et disponible sur ordonnance en Europe et au Japon pour l’HTA essentielle légère à modérée (absente de Drugs@FDA aux États-Unis). Ce résumé est réservé à la discussion médicale, sans conseil de posologie personnelle.",
  "profile_en": "Third-generation lipophilic dihydropyridine (ATC C08CA11) blocking both L- and T-type voltage-dependent calcium channels with high vascular selectivity. Unlike L-selective drugs such as amlodipine, it dilates both afferent and efferent renal arterioles and promotes natriuresis. Available off-patent by prescription in Europe and Japan for mild-to-moderate essential hypertension (not FDA-approved in the US, absent from Drugs@FDA). Intended strictly for physician discussion, never personal dosing or self-medication.",
  "dose_form_fr": "Formes orales Rx de 10 mg et 20 mg (comprimés/gélules selon pays ; génériques EFG autorisés en Espagne). Schémas observés dans les essais et le RCP européen (à titre informatif, hors prescription individuelle) : 10 mg/j en initiation ou chez le sujet âgé, titrés jusqu’à 20 mg/j si réponse tensionnelle insuffisante (AMANDHA, MARIMBA, MARCADOR et méta-analyse vs amlodipine 10 mg/j) ; 10 mg/j avec délapril 30 mg/j dans DEMAND. Prise alimentaire : biodisponibilité accrue (AUC 19,1→27,2 ng·h/mL).",
  "dose_form_en": "Prescription oral 10 mg and 20 mg tablets/capsules (generic EFG products authorized in Spain/EU). Regimens observed strictly in published trials and EU SmPC reference data (not personal dosing advice): 10 mg once daily as initial regimen or in older adults, titrated to 20 mg once daily for inadequate BP response (AMANDHA, MARIMBA, MARCADOR, and meta-analysis vs amlodipine 10 mg/day); 10 mg/day combined with delapril 30 mg/day in DEMAND. Food increases absorption (AUC 19.1→27.2 ng·h/mL; Cmax 1.3–1.6×).",
  "safety_fr": "Contre-indications (RCP AEMPS) : hypersensibilité aux dihydropyridines, enfant, angor instable ou <4 semaines post-infarctus, insuffisance cardiaque congestive non traitée, insuffisance rénale sévère (ClCr <10 mL/min), insuffisance hépatique modérée à sévère ; grossesse à éviter. Prudence : sujet âgé, obstacle à l’éjection VG, insuffisance hépatique légère. Effets fréquents (1–10 %) : œdème (RR 0,35 vs amlodipine), bouffées vasomotrices, céphalées, vertiges, palpitations. Suivi : PA, eGFR, créatinine, uACR, glycémie/HbA1c, lipides, K+ (si IEC/ARA2), bilan hépatique.",
  "safety_en": "Contraindications (EU AEMPS SmPC): hypersensitivity to dihydropyridines, children, unstable angina or within 4 weeks post-MI, untreated congestive heart failure, severe renal impairment (CrCl <10 mL/min), moderate-to-severe hepatic impairment; avoid in pregnancy. Caution in older adults, LV outflow obstruction, and mild hepatic dysfunction. Common vasodilatory AEs (1–10%): edema (RR 0.35 vs amlodipine), flushing, headache, dizziness, palpitations. Monitor: BP, eGFR, creatinine, uACR, glucose/HbA1c, lipids, K+ (with ACEi/ARB), LFTs.",
  "human_evidence_fr": "Aucun essai de mortalité globale ni de longévité en population normotendue. DEMAND (RCT 3 ans, n=380 DT2 hypertendus) : critère primaire (déclin du DFG par iohexol) négatif (0,32 vs 0,30 mL/min/1,73 m²/mois, p=0,87) ; bénéfices secondaires avec l’association manidipine/délapril (non en monothérapie) sur événements CV majeurs (HR 0,17 [0,04–0,78]), rétinopathie (HR 0,27) et neuropathie (OR 0,45). Comparaisons directes vs amlodipine : méta-analyse (4 RCT ≥12 mois, n=838) montrant une baisse de PA équivalente avec moins d’effets indésirables (RR 0,69) et d’œdèmes (RR 0,35) ; AMANDHA (n=91) : albuminurie -65,5 % vs -20 % à 6 mois ; MARCADOR/MARIMBA : sensibilité à l’insuline améliorée et pression intraglomérulaire préservée.",
  "human_evidence_en": "No human longevity or all-cause mortality RCTs exist, and none target normotensive adults. In DEMAND (3-yr RCT, n=380 hypertensive T2D), the primary endpoint (iohexol-GFR decline) was null (0.32 vs 0.30 mL/min/1.73 m²/month, p=0.87); secondary benefits with manidipine/delapril combination (not monotherapy) included fewer MACE (HR 0.17 [0.04–0.78]), retinopathy (HR 0.27), and neuropathy (OR 0.45). Versus amlodipine: meta-analysis (4 RCTs ≥12 mo, n=838) showed equivalent BP lowering with fewer AEs (RR 0.69) and ankle edema (RR 0.35); AMANDHA (n=91): UAE -65.5% vs -20% at 6 mo; MARCADOR/MARIMBA: improved insulin resistance and lower intraglomerular pressure.",
  "pk_liver_fr": "Absorption rapide (Tmax médian 1,5 h ; 2–3,5 h selon RCP), effet de premier passage important et liaison aux protéines plasmatiques de 99 %. Demi-vie d’élimination dose-dépendante : 3,94 h (5 mg), 5,02 h (10 mg), 7,95 h (20 mg), sans accumulation notable après prises répétées. Métabolisme hépatique extensif (CYP3A4 probable) ; élimination sous forme de métabolites à 63 % dans les selles et 31 % dans les urines. Insuffisance hépatique : AUC/MRT inchangées en Child-Pugh A mais significativement accrues en Child-Pugh B (score ≥6). Interactions majeures : inhibiteurs CYP3A4 (jus de pamplemousse : AUC S ×2,3 / R ×3,0 ; Paxlovid/ritonavir).",
  "pk_liver_en": "Rapid oral absorption (median Tmax 1.5 h; 2–3.5 h per SmPC), substantial first-pass metabolism, and 99% plasma protein binding. Dose-dependent elimination half-life: 3.94 h (5 mg), 5.02 h (10 mg), and 7.95 h (20 mg), with no significant accumulation after repeated dosing. Extensive hepatic CYP metabolism (likely CYP3A4); excreted as metabolites via feces (63%) and urine (31%). Hepatic impairment: PK unchanged in Child-Pugh A, but AUC and MRT rise significantly in Child-Pugh B (score ≥6). Major CYP3A4 interactions: grapefruit juice (AUC S-enantiomer 2.3×, R-enantiomer 3.0×) and Paxlovid (ritonavir).",
  "pmids": [
    "21931073",
    "19018688",
    "27885840",
    "20945994",
    "21155616",
    "19589122",
    "23240643",
    "40765180"
  ],
  "refs": [
    {
      "label": "DEMAND RCT (Hypertension 2011) — PMID 21931073",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21931073/"
    },
    {
      "label": "AMANDHA RCT (Expert Rev Cardiovasc Ther 2008) — PMID 19018688",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19018688/"
    },
    {
      "label": "Meta-analysis vs amlodipine (Blood Press 2011) — PMID 20945994",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20945994/"
    },
    {
      "label": "MARCADOR RCT (Clin Drug Investig 2011) — PMID 21155616",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21155616/"
    },
    {
      "label": "AEMPS EU SmPC — Manidipine 10 mg",
      "url": "https://cima.aemps.es/cima/dochtml/ft/73231/FT_73231.html"
    },
    {
      "label": "PubChem CID 4008 — Manidipine",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Manidipine"
    }
  ]
}
```