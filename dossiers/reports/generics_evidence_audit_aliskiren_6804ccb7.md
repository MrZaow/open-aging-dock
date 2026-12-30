<!-- task_key=generics_evidence_audit:aliskiren | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Evidence Audit — Aliskiren (`generics_evidence_audit`)

> **Doctor-Discussion Summary Only (`rx: true`)**: Reviews published human trials and regulatory labeling for physician consultation. Not personal dosing, prescribing, or self-medication advice.

## 1. Executive Verdict — **TIER_4** (Do Not Repurpose for Longevity)
Aliskiren is an off-patent, prescription-only oral direct renin inhibitor (generic aliskiren hemifumarate; formerly Tekturna/Rasilez), approved by the FDA and EMA solely for **essential hypertension** (adults; US pediatric patients >=6 yr, >=50 kg). No human RCT demonstrates lifespan extension, healthspan gain, frailty reduction, or anti-aging efficacy. Unlike guideline first-line ACE inhibitors or ARBs, aliskiren failed hard cardiorenal/CV endpoints in landmark trials and raised hyperkalemia, hypotension, and renal impairment risk when added to other RAAS blockers.

## 2. Landmark Human RCTs & Meta-Analyses (Observed Trial Regimens)
- **ALTITUDE (*N Engl J Med* 2012; PMID `23121378`; n=8,561)**: T2D with CKD/CVD; observed regimen 300 mg/day oral vs placebo + ACEi/ARB. **Halted prematurely** (median 32.9 mo). Primary cardiorenal composite: 18.3% vs 17.1% (HR 1.08, 95% CI 0.98–1.20, P=0.12). K+ >=6 mmol/L: 11.2% vs 7.2%; hypotension: 12.1% vs 8.3% (both P<0.001).
- **ATMOSPHERE (*N Engl J Med* 2016; PMID `27043774`; n=7,016)**: HFrEF randomized to enalapril (5–10 mg BID), aliskiren (300 mg/day), or both (median 36.6 mo). Dual therapy vs enalapril: 32.9% vs 34.6% (HR 0.93, 95% CI 0.85–1.03), with more hypotension (13.8% vs 11.0%, P=0.005), elevated creatinine (4.1% vs 2.7%, P=0.009), and hyperkalemia (17.1% vs 12.5%, P<0.001). Monotherapy vs enalapril: 33.8% vs 34.6% (HR 0.99, 95% CI 0.90–1.10); **noninferiority not met**.
- **ASTRONAUT (*JAMA* 2013; PMID `23478743`; n=1,615 efficacy cohort)**: Acute HF hospitalization; observed regimen 150 mg titrated to 300 mg/day vs placebo (median 11.3 mo). CV death/HF readmission null at 6 mo (HR 0.92, P=0.41) and 12 mo (HR 0.93, P=0.36); excess hyperkalemia, hypotension, and renal failure.
- **AQUARIUS (*JAMA* 2013; PMID `23999933`; n=613, 458 IVUS)**: Prehypertension + CAD; observed regimen 300 mg/day vs placebo for 104 wk. Percent atheroma volume unchanged (-0.33% vs +0.11%; diff -0.43%, 95% CI -0.92% to 0.05%, P=0.08); total atheroma volume P=0.18.
- **Bjerre et al. (*J Hum Hypertens* 2019; PMID `30631130`; 37 RCTs, n=35,916)**: No reduction in total mortality or CV death; **not recommended as first-line** hypertension therapy. In diabetes add-on, total mortality WRR 1.06 (0.88–1.28) and CV death WRR 1.09 (0.94–1.24).
- **Zheng et al. (*Diab Vasc Dis Res* 2017; PMID `28844155`; 7 studies, n=13,395)**: Mortality RR 1.05 (0.90–1.24, P=0.53); CV death/HF hosp RR 1.07 (0.81–1.40, P=0.64); **hyperkalemia RR 1.32 (1.14–1.53, P=0.0003)**; **renal impairment RR 1.15 (1.02–1.30, P=0.03)**.
- **Liu et al. (*Oncotarget* 2017; PMID `29152151`; 6 HF RCTs, n=9,845)**: All-cause mortality RR 1.02 (0.91–1.14); CV mortality RR 1.02 (0.88–1.17).
- **Surrogate Trials (Unconfirmed on Hard Outcomes)**: **AVOID** (2008; PMID `18525041`, n=599) lowered UACR by 20% (+losartan, 6 mo); **ALLAY** (2009; PMID `19153265`, n=465) matched losartan for LV mass index (-4.9 vs -4.8 g/m2; combination NS, P=0.52).

## 3. Pharmacokinetics, Hepatic Clearance & Interactions
Bioavailability is ~2.5–2.6%, Tmax 1–3 h, protein binding 47–51%, and accumulation half-life ~24 h (steady state 7–8 days; PMID `18611061`). High-fat meals reduce AUC by 71% and Cmax by 85%. Elimination is predominantly biliary/fecal as unchanged drug (~0.6% of total oral dose, ~25% of absorbed dose in urine). Minor CYP3A4 metabolism; no CYP or P-gp inhibition/induction. Mild–severe **hepatic impairment** showed no meaningful single-dose PK shift (AUC ratio 1.12, 90% CI 0.85–1.48; PMID `17244770`). **P-gp efflux** drives major drug spikes: **cyclosporine** (AUC 4–5x, Cmax 2.5x, t1/2 25->45 h; PMID `21406600`) and **itraconazole** (AUC 6.5x, Cmax 5.8x; PMID `20400651`).

## 4. Contraindications, Monitoring & Off-Label Status
- **FDA Boxed Warning**: Fetal toxicity — discontinue immediately if pregnancy is detected.
- **Contraindications**: Concomitant ACEi/ARB in **diabetes**; hypersensitivity to components; pediatric patients <2 yr.
- **Warnings / Avoid**: Dual RAAS blockade (especially CrCl <60 mL/min); **cyclosporine, itraconazole**, NSAIDs/COX-2 inhibitors; rare fatal head/neck angioedema or anaphylaxis (stop permanently if occurring); oral furosemide exposure reduced (AUC -17%, Cmax -27%).
- **Lab Monitoring**: Serum **K+**, **creatinine/eGFR**, **BUN**, BP/orthostasis, volume status, plus baseline **HbA1c** (diabetes exclusion) and **lipids**.
- **Off-Label Status**: Not approved and not supported for anti-aging, primary CV prevention, atherosclerosis regression, CKD, or heart failure.

```json
{
  "id": "aliskiren",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Aliskirène",
  "name_en": "Aliskiren",
  "subtitle_fr": "Inhibiteur direct de la rénine — hors brevet, essais négatifs et risque de double blocage",
  "subtitle_en": "Direct renin inhibitor — off-patent, neutral-to-harmful hard-outcome trials",
  "verdict_fr": "Niveau 4 (déconseillé en longévité). Aucun essai humain sur la longévité ; essais pivots neutres ou arrêtés pour risque accru d'hyperkaliémie, d'hypotension et d'atteinte rénale. Réservé à l'hypertension essentielle en discussion médicale.",
  "verdict_en": "Tier 4 (not recommended for longevity). Zero human lifespan/healthspan RCTs; landmark trials were neutral or halted early with excess hyperkalemia, hypotension, and renal harm. Off-patent Rx option only for essential hypertension under physician care.",
  "profile_fr": "L'aliskirène est un inhibiteur direct de la rénine (IDR) oral hors brevet, autorisé (FDA/EMA) uniquement contre l'hypertension essentielle chez l'adulte (et chez l'enfant ≥6 ans et ≥50 kg aux États-Unis). Contrairement aux IEC ou ARA II de première ligne, il n'apporte aucune preuve de gain de survie, de régression athéromateuse ou de protection cardiorénale en prévention. Résumé destiné exclusivement à la discussion médicale (aucun usage en automédication).",
  "profile_en": "Aliskiren is an off-patent oral direct renin inhibitor (DRI) approved by the FDA and EMA solely for essential hypertension (adults; US pediatric patients ≥6 years weighing ≥50 kg). Unlike guideline first-line ACE inhibitors or ARBs, it lacks proven survival, anti-atherosclerotic, or cardiorenal outcome benefit in landmark trials. This entry is a physician-discussion summary only, not personal medical or prescribing advice.",
  "dose_form_fr": "Forme étudiée : comprimés pelliculés oraux d'hémifumarate d'aliskirène (Rx). Régimes observés dans les essais cliniques pivots (ALTITUDE, ATMOSPHERE, ASTRONAUT, AQUARIUS) : 150 mg à 300 mg par jour, seuls ou ajoutés au traitement standard, avec une routine constante par rapport aux repas (un repas riche en graisses réduit fortement l'absorption). Ces schémas décrivent les protocoles publiés uniquement — aucune recommandation posologique personnelle.",
  "dose_form_en": "Form studied: oral film-coated aliskiren hemifumarate tablets (Rx-only). Observed trial regimens across landmark RCTs (ALTITUDE, ATMOSPHERE, ASTRONAUT, AQUARIUS) evaluated 150 mg to 300 mg once daily, alone or added to standard therapy, with a consistent meal pattern on FDA labeling (high-fat meals markedly lower absorption). These figures strictly describe published trial protocols and are not personal dosing instructions.",
  "safety_fr": "Contre-indications absolues : association à un IEC ou un ARA II chez le patient diabétique (risque accru d'hyperkaliémie, hypotension et insuffisance rénale), hypersensibilité aux composants, enfant <2 ans. Avertissement encadré FDA : toxicité fœtale (arrêt immédiat si grossesse). Mises en garde : rares angiœdèmes tête/cou ou anaphylaxie ; éviter le double blocage SRAA (surtout ClCr <60 mL/min), ciclosporine, itraconazole et AINS. Suivi biologique : K+, créatinine/DFG, urée, TA, HbA1c (statut diabétique) et lipides.",
  "safety_en": "Strict contraindications: concomitant ACEi or ARB in patients with diabetes (excess hyperkalemia, hypotension, renal failure), hypersensitivity to components, and children <2 years. FDA Boxed Warning: fetal toxicity (discontinue in pregnancy). Warnings: rare fatal head/neck angioedema or anaphylaxis; avoid dual RAAS blockade (especially CrCl <60 mL/min), cyclosporine, itraconazole, and NSAIDs. Lab monitoring: serum K+, creatinine/eGFR, BUN, BP/volume status, baseline HbA1c (diabetes screening), and lipids.",
  "human_evidence_fr": "Preuves humaines défavorables au repositionnement : ALTITUDE (n=8 561, DT2, PMID 23121378) a été stoppé prématurément (critère cardiorénal HR 1,08, P=0,12 ; hyperkaliémie ≥6 mmol/L : 11,2 % vs 7,2 %, P<0,001). ATMOSPHERE (n=7 016, ICFEr, PMID 27043774) n'a pas démontré la non-infériorité vs énalapril (HR 0,99) et la bithérapie a augmenté les effets indésirables. AQUARIUS (n=613, IVUS, PMID 23999933) n'a pas ralenti l'athérosclérose (P=0,08). Méta-analyses : mortalité neutre sur 35 916 patients (PMID 30631130) ; chez le diabétique (n=13 395, PMID 28844155), hyperkaliémie RR 1,32 et atteinte rénale RR 1,15.",
  "human_evidence_en": "Hard-outcome human evidence argues against repurposing: ALTITUDE (n=8,561, T2D, PMID 23121378) stopped early (cardiorenal HR 1.08, P=0.12; K+ ≥6 mmol/L 11.2% vs 7.2%, P<0.001). ATMOSPHERE (n=7,016, HFrEF, PMID 27043774) missed noninferiority vs enalapril (HR 0.99), while dual therapy raised hypotension, creatinine, and K+. AQUARIUS (n=613, IVUS, PMID 23999933) showed no slowing of coronary atherosclerosis (P=0.08). Meta-analyses confirm null mortality across 35,916 patients (PMID 30631130) and excess hyperkalemia (RR 1.32) and renal impairment (RR 1.15) in diabetes (PMID 28844155).",
  "pk_liver_fr": "Biodisponibilité orale très faible (~2,5–2,6 %), Tmax 1–3 h, liaison protéique 47–51 %, demi-vie d'accumulation ~24 h (équilibre à 7–8 jours ; PMID 18611061). Un repas riche en graisses réduit l'ASC de 71 % et la Cmax de 85 %. Élimination surtout biliaire/fécale sous forme inchangée (~0,6 % de la dose totale dans les urines ; ~25 % de la fraction absorbée). Métabolisme CYP3A4 minime ; sans inhibition ni induction des CYP ou de la P-gp. Aucun ajustement initial en insuffisance hépatique (PMID 18611061). Fortes interactions P-gp (itraconazole ASC ×6,5, Cmax ×5,8 ; PMID 20400651).",
  "pk_liver_en": "Very low oral bioavailability (~2.5–2.6%), Tmax 1–3 h, plasma protein binding 47–51%, and accumulation half-life ~24 h (steady state 7–8 days; PMID 18611061). High-fat meals reduce AUC by 71% and Cmax by 85%. Elimination is predominantly biliary/fecal as unchanged drug (~0.6% of total oral dose in urine; ~25% of absorbed dose). CYP3A4 metabolism is minimal; no CYP or P-gp inhibition/induction. No initial dose adjustment is required for hepatic impairment (PMID 18611061). Potent P-gp inhibitors spike exposure sharply (e.g., itraconazole AUC 6.5x, Cmax 5.8x; PMID 20400651).",
  "pmids": [
    "23121378",
    "27043774",
    "23478743",
    "23999933",
    "30631130",
    "28844155",
    "18611061",
    "20400651"
  ],
  "refs": [
    {
      "label": "ALTITUDE Trial (NEJM 2012, PMID 23121378)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23121378/"
    },
    {
      "label": "ATMOSPHERE Trial (NEJM 2016, PMID 27043774)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27043774/"
    },
    {
      "label": "AQUARIUS Trial (JAMA 2013, PMID 23999933)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23999933/"
    },
    {
      "label": "Bjerre et al. Meta-Analysis (2019, PMID 30631130)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30631130/"
    },
    {
      "label": "Zheng et al. Diabetes Meta-Analysis (2017, PMID 28844155)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28844155/"
    },
    {
      "label": "FDA DailyMed — Tekturna (aliskiren)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=3dd61fa5-1620-4ebf-bbdb-ede29b92fce2"
    }
  ]
}
```