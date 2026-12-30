<!-- task_key=generics_evidence_audit:acetazolamide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Acetazolamide — Translational Clinical Evidence Audit (Rx-Only)

**Verdict:** `TIER_3` (Targeted clinical efficacy; unvalidated for human longevity)  
**Scope:** Doctor-discussion summary ONLY (`rx: true`). Not personal dosing, prescribing, or self-medication advice.

## 1. Translational Status & Off-Label Context

Acetazolamide is an off-patent sulfonamide carbonic anhydrase (CA) inhibitor that blocks proximal tubular bicarbonate reabsorption, driving alkaline diuresis, mild hyperchloremic metabolic acidosis (stimulating ventilation), and reduced aqueous humor and CSF secretion. FDA-labeled indications cover glaucoma, edema (congestive heart failure or drug-induced), adjunctive epilepsy, and acute mountain sickness (AMS). Common off-label clinical uses include idiopathic intracranial hypertension (IIH), central/mixed sleep apnea, CSF-leak ICP elevation, COPD metabolic alkalosis, and methotrexate nephrotoxicity prevention (PMID 29626002; StatPearls NBK532282).

**Longevity/aging status:** Strictly off-label with **zero human RCTs** assessing lifespan, healthspan, mortality reduction, or vascular calcification prevention. Its geroscience signal is solely preclinical: in Klotho-hypomorphic (`kl/kl`) mice (PMID 26307633), acetazolamide (0.8 g/L drinking water) tripled lifespan, partly reversed growth deficits, and nearly cleared calcifications in trachea, lung, kidney, stomach, intestine, and vascular tissues while lowering aortic `Alpl` mRNA, osteoprotegerin, osteopontin, and fetuin-A (without reducing FGF23, 1,25(OH)2D3, Ca2+, or phosphate). Acidosis also blocked phosphate-induced `Alpl` mRNA in primary human aortic smooth muscle cells. This does not extrapolate to healthy human aging.

## 2. Landmark Human RCTs & Meta-Analyses

- **ADVOR — ADHF (PMID 36027559, NEJM 2022, n=519):** Observed regimen: 500 mg IV once daily vs placebo added to standardized IV loop diuretics. Day-3 decongestion: 42.2% (108/256) vs 30.5% (79/259); RR 1.46 (95% CI 1.17–1.82; P<0.001). **3-month death/HF rehospitalization was neutral:** 29.7% (76/256) vs 27.8% (72/259); HR 1.07 (95% CI 0.78–1.48).
- **IIHTT — IIH (PMID 24756514, JAMA 2014, n=165):** Observed regimen: oral titration up to 4 g/day vs placebo for 6 months plus low-sodium weight-reduction diet (mean age 29 y, mostly women). PMD improved +1.43 vs +0.71 dB (difference +0.71 dB; 95% CI 0–1.43; P=0.050).
- **Sleep Apnea Meta-Analysis (PMID 32768459, Chest 2020, 28 studies; n=542 vs 553):** Observed regimens: 36–1000 mg/day PO for 1–90 days (median 6 d). AHI SMD −0.7 (95% CI −0.83 to −0.58; ~37.7% reduction, ~13.8 events/h fewer), similar in OSA and CSA, dose-responsive up to ~500 mg/day; SpO2 nadir improved. Long-term hard endpoints remain absent.
- **DIABOLO — ICU COPD (PMID 26836730, JAMA 2016, n=380 ITT):** Observed regimen: 500–1000 mg IV twice daily up to 28 days. Median invasive ventilation: 136.5 vs 163.0 h (difference −16.0 h; 95% CI −36.5 to 4.0; P=0.17, NS). Weaning, ICU stay, and ICU mortality were unchanged.
- **AMS Meta-Analysis (PMID 22724610, High Alt Med Biol 2012, 24 RCTs; n=1011 vs 854):** Observed regimens: 250/500/750 mg/day PO. NNT: 6.5/5.9/5.3 (climbing, 34%), 3.7/3.3/3.0 (transport+climb, 60%), and 2.6/2.3/2.1 (hypobaric chamber, 86%). Paresthesia rose at all doses; polyuria/dysgeusia rose at 500–750 mg/day.

## 3. PK, Contraindications, Safety & Monitoring

- **PK (PMID 29626002):** Well absorbed orally (125/250 mg IR peak 1–4 h; 500 mg ER capsules; IV powder). High plasma protein binding (~70–90%) and erythrocyte CA affinity; plasma t1/2 4–8 h (longer PD effect). Minimal hepatic metabolism; ~90% (70–100%) excreted unchanged in urine within 24 h. For CrCl <50 mL/min, reviews advise dosing no more often than q12h; elderly face higher severe acidosis risk.
- **Contraindications (DailyMed/FDA):** Depressed Na+ or K+, marked renal or hepatic disease, cirrhosis (hepatic encephalopathy risk), suprarenal failure, hyperchloremic acidosis, long-term chronic non-congestive angle-closure glaucoma, and sulfonamide hypersensitivity.
- **Safety (IIHTT, PMID 26587993):** 44.1% (38/86) tolerated 4 g/day. Elevated AEs: paresthesia (OR 9.82; 95% CI 3.87–27.82), dysgeusia (OR ∞; 95% CI 3.99–∞), vomiting/diarrhea (OR 4.11; 95% CI 1.04–23.41), nausea (OR 2.99; 95% CI 1.26–7.49), fatigue (OR 16.48; 95% CI 2.39–702.40), plus nephrolithiasis and rare severe sulfonamide events (fulminant hepatic necrosis, blood dyscrasias).
- **Monitoring:** Serum Na+, K+, Cl−, bicarbonate/CO2, creatinine/eGFR, LFTs, CBC/platelets, stone history; HbA1c/lipids per comorbidities. Interactions: high-dose salicylates, loop/thiazide diuretics, bicarbonate, and topiramate/other CAIs.

```json
{
  "id": "acetazolamide",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Acétazolamide",
  "name_en": "Acetazolamide",
  "subtitle_fr": "Inhibiteur de l'anhydrase carbonique (Rx) — essais aigus solides, zéro essai longévité humain",
  "subtitle_en": "Carbonic anhydrase inhibitor (Rx) — solid acute trials, zero human longevity RCTs",
  "verdict_fr": "Niveau 3 — Outil clinique ciblé, non validé comme géroprotecteur humain. Aucun essai randomisé de longévité ou de survie à long terme n'existe chez l'humain. Les essais pivots (ADVOR, IIHTT, méta-analyses mal des montagnes et apnées du sommeil) valident des usages courts ou spécifiques. Le signal anti-âge reste préclinique (souris klotho). L'acidose métabolique chronique et les risques hydro-électrolytiques excluent tout usage préventif hors indication médicale.",
  "verdict_en": "Tier 3 — Targeted clinical tool, unvalidated as a human geroprotector. No randomized human longevity, healthspan, or long-term mortality trials exist. Landmark RCTs and meta-analyses (ADVOR, IIHTT, acute mountain sickness, sleep apnea) support specific short-term or disease-targeted indications only. Its aging signal remains strictly preclinical (klotho-hypomorphic mice). Chronic metabolic acidosis and electrolyte risks argue against off-label preventive use.",
  "profile_fr": "Dérivé sulfamide hors brevet inhibant l'anhydrase carbonique (CA). Il bloque la réabsorption proximale de bicarbonate et de sodium (diurèse alcaline, acidose métabolique hyperchlorémique légère stimulant la ventilation) et réduit la sécrétion d'humeur aqueuse et de liquide céphalorachidien (LCR). Intérêt géroscience : chez la souris klotho (kl/kl), l'acidose induite freine la signalisation ostéogénique (Alpl) et la calcification vasculaire. Chez l'humain, son statut AMM/FDA couvre glaucome, œdèmes, épilepsie adjuvante et mal aigu des montagnes ; l'usage longévité est strictement hors AMM.",
  "profile_en": "Off-patent sulfonamide carbonic anhydrase (CA) inhibitor that blocks proximal tubular bicarbonate and sodium reabsorption—driving alkaline diuresis and mild hyperchloremic metabolic acidosis that stimulates ventilation—while reducing aqueous humor and cerebrospinal fluid (CSF) production. Geroscience hypothesis: in klotho-hypomorphic (kl/kl) mice, induced acidosis suppresses osteogenic signaling (Alpl) and ectopic vascular calcification. FDA-labeled indications cover glaucoma, edema, adjunctive epilepsy, and acute mountain sickness; longevity or anti-calcification prophylaxis is strictly off-label.",
  "dose_form_fr": "Médicament sur ordonnance (Rx) uniquement — synthèse destinée à la discussion médicale, jamais une recommandation posologique personnelle. Formes existantes : comprimés à libération immédiate (125 mg, 250 mg), gélules à libération prolongée (500 mg) et poudre injectable IV. Schémas observés en essais cliniques : 500 mg/j IV sur 3 jours dans ADVOR (insuffisance cardiaque aiguë) ; titration jusqu'à 4 g/j PO sur 6 mois dans IIHTT (44,1 % de tolérance) ; 250–750 mg/j PO (mal des montagnes) ; 36–1000 mg/j PO sur 1–90 j (médiane 6 j) dans les apnées du sommeil ; 500–1000 mg ×2/j IV en réanimation (DIABOLO).",
  "dose_form_en": "Prescription-only (Rx) — physician-discussion summary ONLY, never personal dosing or self-medication advice. Available forms: immediate-release tablets (125 mg, 250 mg), extended-release capsules (500 mg), and IV injection. Observed clinical trial regimens (not dosing guidance): 500 mg IV once daily for 3 days in ADVOR (acute heart failure); titration up to 4 g/day PO for 6 months in IIHTT (44.1% tolerated max); 250–750 mg/day PO in AMS prophylaxis; 36–1000 mg/day PO for 1–90 days (median 6 d) in sleep apnea; and 500–1000 mg IV twice daily in ICU COPD (DIABOLO).",
  "safety_fr": "Contre-indications FDA/DailyMed : hyponatrémie ou hypokaliémie, insuffisance rénale ou hépatique marquée, cirrhose (risque d'encéphalopathie hépatique), insuffisance surrénalienne, acidose hyperchlorémique, glaucome chronique non congestif à angle fermé au long cours, hypersensibilité aux sulfamides. Effets fréquents (IIHTT) : paresthésies (OR 9,82), dysgueusie, nausées (OR 2,99), vomissements/diarrhées (OR 4,11), fatigue (OR 16,48), polyurie, lithiase urinaire. Risques rares graves : nécrose hépatique fulminante, dyscrasies hématologiques. Suivi biologique : Na+, K+, Cl−, bicarbonates, eGFR/créatinine, bilan hépatique, NFS, antécédents de calculs ; HbA1c/lipides selon comorbidités. Interactions : salicylates fortes doses, diurétiques, bicarbonate, topiramate.",
  "safety_en": "FDA/DailyMed contraindications: depressed serum Na+ or K+, marked renal or hepatic disease/dysfunction, cirrhosis (hepatic encephalopathy risk), suprarenal failure, hyperchloremic acidosis, long-term chronic non-congestive angle-closure glaucoma, and sulfonamide hypersensitivity. Common AEs (IIHTT): paresthesia (OR 9.82), dysgeusia, nausea (OR 2.99), vomiting/diarrhea (OR 4.11), fatigue (OR 16.48), polyuria, and nephrolithiasis. Rare severe risks: fulminant hepatic necrosis and blood dyscrasias. Lab monitoring: Na+, K+, Cl−, bicarbonate/CO2, creatinine/eGFR, LFTs, CBC, and stone history (HbA1c/lipids per comorbidities). Key interactions: high-dose salicylates, loop/thiazide diuretics, bicarbonate, and topiramate.",
  "human_evidence_fr": "Aucun essai humain sur la longévité, la durée de vie en bonne santé ou la calcification vasculaire. ADVOR (NEJM 2022, n=519) : décongestion à 3 j de 42,2 % vs 30,5 % (RR 1,46 ; IC95 % 1,17–1,82 ; P<0,001), mais décès/réhospitalisation à 3 mois neutres (29,7 % vs 27,8 % ; HR 1,07 ; IC95 % 0,78–1,48). IIHTT (JAMA 2014, n=165) : amélioration du champ visuel (PMD) de +1,43 vs +0,71 dB (effet +0,71 dB ; IC95 % 0–1,43 ; P=0,050). Méta-analyse apnées (Chest 2020, 28 études, médiane 6 j) : baisse d'IAH (DMS −0,7 ; ~−37,7 %). DIABOLO BPCO (JAMA 2016, n=380) : ventilation −16 h (IC95 % −36,5 à 4,0 ; P=0,17), mortalité neutre. Mal des montagnes (24 ECR) : NNT 2,1–6,5. Signal anti-âge : souris kl/kl uniquement (durée de vie ×3, calcifications réduites).",
  "human_evidence_en": "Zero human trials evaluate longevity, healthspan, or vascular calcification prevention. ADVOR (NEJM 2022, n=519): day-3 decongestion 42.2% vs 30.5% (RR 1.46; 95% CI 1.17–1.82; P<0.001), yet 3-month death/HF rehospitalization was neutral (29.7% vs 27.8%; HR 1.07; 95% CI 0.78–1.48). IIHTT (JAMA 2014, n=165): visual field PMD improved +1.43 vs +0.71 dB (difference +0.71 dB; 95% CI 0–1.43; P=0.050). Sleep apnea meta-analysis (Chest 2020, 28 studies, median 6 d): AHI SMD −0.7 (~37.7% reduction). DIABOLO COPD (JAMA 2016, n=380): ventilation −16.0 h (95% CI −36.5 to 4.0; P=0.17), mortality unchanged. AMS (24 RCTs): NNT 2.1–6.5. Aging signal is strictly preclinical (kl/kl mice: 3× lifespan, calcification clearance).",
  "pk_liver_fr": "Bonne absorption orale (pic 1–4 h en libération immédiate), forte liaison aux protéines plasmatiques (~70–90 %) et affinité élevée pour l'anhydrase carbonique érythrocytaire. Demi-vie plasmatique de 4–8 h, avec effets pharmacodynamiques prolongés. Métabolisme hépatique négligeable : élimination rénale quasi exclusive sous forme inchangée (~90 %, plage 70–100 %, dans les urines en 24 h). En cas d'insuffisance rénale (ClCr <50 mL/min), la littérature recommande de ne pas rapprocher les prises à moins de toutes les 12 h ; chez le sujet âgé, risque accru d'acidose métabolique sévère. Contre-indiqué en maladie hépatique marquée ou cirrhose (encéphalopathie).",
  "pk_liver_en": "Well absorbed orally (peak 1–4 h for IR tablets), high plasma protein binding (~70–90%), and strong binding to carbonic anhydrase-rich erythrocytes. Plasma half-life is 4–8 h, though pharmacodynamic effects persist longer. Negligible hepatic metabolism: cleared primarily unchanged via the kidneys (~90%, range 70–100%, excreted in urine within 24 h). When creatinine clearance is <50 mL/min, clinical reviews advise dosing no more frequently than every 12 h; elderly patients face heightened risk of severe metabolic acidosis. Strictly contraindicated in marked liver disease or cirrhosis due to hepatic encephalopathy risk.",
  "pmids": [
    "36027559",
    "24756514",
    "26587993",
    "32768459",
    "26836730",
    "22724610",
    "26307633",
    "29626002"
  ],
  "refs": [
    {
      "label": "ADVOR Trial — NEJM 2022 (PMID 36027559)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36027559/"
    },
    {
      "label": "IIHTT Trial — JAMA 2014 (PMID 24756514)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24756514/"
    },
    {
      "label": "Sleep Apnea Meta-Analysis — Chest 2020 (PMID 32768459)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32768459/"
    },
    {
      "label": "DIABOLO COPD Trial — JAMA 2016 (PMID 26836730)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26836730/"
    },
    {
      "label": "Klotho Aging Mouse Study — J Mol Med 2016 (PMID 26307633)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26307633/"
    },
    {
      "label": "Acetazolamide Monograph — NCBI StatPearls (NBK532282)",
      "url": "https://www.ncbi.nlm.nih.gov/books/NBK532282/"
    }
  ]
}
```