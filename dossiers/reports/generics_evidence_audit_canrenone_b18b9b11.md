<!-- task_key=generics_evidence_audit:canrenone | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Clinical Evidence Audit: Canrenone (`canrenone`)

**Verdict: TIER_3** *(Rx-only — Doctor-discussion summary ONLY; never personal dosing or self-medication advice.)*

## 1. Pharmacology & Regulatory Status
Canrenone is a steroidal mineralocorticoid receptor antagonist (MRA) and the major active, non-sulfur metabolite of spironolactone (also formed from potassium canrenoate). It blocks aldosterone receptors in kidney, heart, and vasculature, driving natriuresis, potassium retention, and antifibrotic signaling. Bypassing sulfur-bearing intermediates may lower gynecomastia relative to spironolactone, though endocrine effects remain possible (PMID 10790593).

Off-patent and nationally licensed in select EU countries (e.g., Italy: *Luvion*; IV/oral potassium canrenoate in select EU markets, with *Soludactone* discontinuation/supply shifts in France). **Not FDA-approved** in the US; longevity use is strictly **off-label**.

## 2. Human Clinical Trials & Meta-Analyses
No RCT has evaluated canrenone for healthy aging, lifespan, or geroscience outcomes. Evidence comes solely from disease-specific cardiovascular/cardiometabolic trials:

- **AREA IN-CHF (Boccanelli 2009; PMID 19147459):** Double-blind RCT, NYHA II HFrEF (LVEF ≤45%; n=467 randomized, 382 evaluable; 12 mo). **Primary endpoint (LVEDV) neutral** (−18% both arms). Secondary gains: LVEF 40%→45% vs 40%→43% (P=0.04), BNP −37% vs −8% (P<0.0001; n=331), left atrial size −4% vs +0.2% (P=0.02), cardiac death/hospitalization 8% vs 15% (P=0.02). Authors called for a larger outcomes trial. Post-hoc MetS analysis (PMID 21939839) noted better diastolic function.
- **HFrEF Network Meta-Analyses:** In **RESEARCH** (Frankenstein 2020; PMID 31364027; 14 RCTs, n=12,213), all-cause mortality improved for spironolactone (HR 0.69; 0.62–0.77) and eplerenone (HR 0.82; 0.75–0.91), while **canrenone was inconclusive** (HR 0.50; 0.17–1.45). Pamporis 2024 (PMID 38692445; 32 RCTs, n=15,685) ranked canrenone first on point estimates but noted scarce direct evidence.
- **HTN & T2D RCTs:** **ESCAPE-IT** (Derosa 2017; PMID 27860389; open-label, n=175, 3 mo, add-on to ACEi/ARB+HCTZ) lowered BP dose-dependently (−20.26/−10.58 vs −23.68/−12.38 mmHg), with slight creatinine rise (+0.02/+0.05 mg/dL) and unchanged eGFR. In hypertensive T2D (Derosa 2018; PMID 30197501; double-blind, n=182, 12 mo), canrenone matched HCTZ for BP while improving FPG, PPG, and HOMA-IR, remaining neutral on HbA1c, lipids, uric acid, and K+, and preserving eGFR vs HCTZ.
- **Recent Mixed/Negative Data:** Pilot IV potassium canrenoate RCT in paroxysmal AF (<48 h; Dąbrowski 2025; PMID 40734383; n=52; NCT03536806) showed **no benefit** at 2 h (16.0% vs 11.5%, P=0.477). MRA cardiometabolic meta-analysis including canrenone (Dias 2026; PMID 41702409; 26 RCTs, 17 pooled) found mild weight loss (−1.27 kg; −2.54 to −0.01), **trend toward higher HbA1c** (+0.13; −0.01 to 0.27), CRP trend (−0.99; −2.22 to 0.24), and **no liver benefit** vs placebo.

## 3. Observed Trial Regimens *(Non-Prescriptive)*
Protocol exposures only: oral canrenone up to 50 mg/day (AREA IN-CHF); 50 mg/day titrated to 100 mg/day (ESCAPE-IT; Derosa 2018); single 200 mg IV potassium canrenoate bolus (AF pilot).

## 4. Safety, PK/Liver & Monitoring
- **Kidney Injury (2025 MA):** Mitsuboshi 2025 (PMID 39578707; 33 RCTs, n=27,492) showed no AKI rise overall (RR 1.13; 0.88–1.46, moderate certainty) but higher composite kidney injury (RR 1.52; 1.24–1.87, low certainty), driven by **canrenone (RR 5.39; 2.17–13.37)** and spironolactone (RR 1.78; 1.48–2.14), unlike eplerenone/finerenone.
- **Contraindications:** Hyperkalemia, anuria, AKI/severe renal impairment, Addison's disease, hypersensitivity, unmonitored K+ supplements or K+-sparing diuretics. Caution with ACEi/ARB, NSAIDs, and volume depletion.
- **PK, Liver & Genotoxicity:** Terminal t1/2 ~15–23 h in multi-sample PK (3.7–4.9 h initial IV phase; food increases absorption from spironolactone; PMIDs 6369882, 6519151, 6653638). Renal excretion of unchanged drug is <1 mg/24 h (predominant hepatic clearance; adrenal CYP11B1/CYP11B2 hydroxylation, PMID 31362063). START registry (n=8,215 elderly AF; PMID 41476074) linked canrenone observationally to elevated LFTs. Potassium canrenoate forms mutagenic epoxy-canrenone metabolites in rat liver S9 (PMID 3355365) and carries a hepatocarcinogen structural alert (PMID 12464349).
- **Lab Monitoring:** Serial serum K+, creatinine/eGFR, Na+, BP, and LFTs; HbA1c, glucose, and lipids where metabolically indicated.

## 5. Rationale for TIER_3
Insufficient for preventive longevity: no healthy-aging RCTs, inconclusive HFrEF mortality CI, negative AF pilot, highest MRA kidney-injury RR (low certainty), non-FDA status, and K+ canrenoate rodent genotoxicity alerts. Discuss guideline-backed MRAs (eplerenone, spironolactone, finerenone) with a physician when indicated.

```json
{
  "id": "canrenone",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Canrénone (canrénoate de potassium)",
  "name_en": "Canrenone (Potassium Canrenoate)",
  "subtitle_fr": "Antagoniste des récepteurs minéralocorticoïdes (ARM) stéroïdien • Rx uniquement",
  "subtitle_en": "Steroidal mineralocorticoid receptor antagonist (MRA) • Rx-only",
  "verdict_fr": "Preuves insuffisantes pour la longévité : signaux cardiovasculaires secondaires limités, aucune étude de vieillissement sain, signal rénal (RR 5,39) et disponibilité restreinte (non approuvé FDA).",
  "verdict_en": "Insufficient longevity evidence: limited secondary cardiovascular signals, no healthy-aging trials, elevated kidney-injury signal (RR 5.39), and restricted availability (not FDA-approved).",
  "profile_fr": "Métabolite actif principal sans soufre de la spironolactone (aussi administré via son prodrogue hydrosoluble, le canrénoate de potassium). Cet ARM bloque la liaison de l'aldostérone au niveau rénal, cardiaque et vasculaire, réduisant la rétention sodée et la fibrose expérimentale. Bien qu'il évite certains métabolites soufrés associés à la gynécomastie, les effets endocriniens restent possibles. Médicament hors brevet autorisé à l'échelle nationale dans quelques pays européens (ex. Italie : Luvion), mais non approuvé par la FDA et strictement hors AMM pour toute démarche de longévité.",
  "profile_en": "Primary active, non-sulfur-containing metabolite of spironolactone (also delivered via its water-soluble prodrug, potassium canrenoate). This steroidal MRA blocks aldosterone signaling in renal, cardiac, and vascular tissues, promoting natriuresis, potassium retention, and antifibrotic effects. By bypassing sulfur-bearing spironolactone intermediates, endocrine side effects such as gynecomastia may be lower, though not eliminated. Off-patent and nationally approved in select EU countries (e.g., Italy: Luvion), it is not FDA-approved and strictly off-label for any longevity indication.",
  "dose_form_fr": "Résumé destiné uniquement à la discussion médicale — aucun conseil de posologie personnelle ni d'automédication. Formulations sur ordonnance observées : comprimés oraux de canrénone (ex. Italie) et canrénoate de potassium IV/oral dans certains marchés européens (arrêts commerciaux/tensions pour Soludactone en France). Schémas strictement observés en essais cliniques : canrénone oral jusqu'à 50 mg/j dans AREA IN-CHF (IC légère), 50 mg/j avec titration à 100 mg/j si nécessaire dans l'HTA/DT2 (ESCAPE-IT ; Derosa 2018), et bolus unique de 200 mg IV dans l'essai pilote négatif de FA paroxystique.",
  "dose_form_en": "Doctor-discussion summary only — never personal dosing or self-medication advice. Prescription forms include oral canrenone tablets (nationally licensed in e.g. Italy) and IV/oral potassium canrenoate prodrug in select European markets (not FDA-approved in the US; commercial discontinuation shifts noted for Soludactone in France). Strictly observed clinical trial regimens: oral canrenone up to 50 mg/day in AREA IN-CHF (mild HF), 50 mg/day titrated to 100 mg/day as needed in hypertension/T2D trials (ESCAPE-IT; Derosa 2018), and a single 200 mg IV bolus in the negative paroxysmal AF pilot trial.",
  "safety_fr": "Contre-indications majeures : hyperkaliémie, anurie, insuffisance rénale aiguë ou sévère (DFGe bas), maladie d'Addison, hypersensibilité et association non surveillée aux suppléments de potassium ou autres épargneurs potassiques. Prudence avec IEC/ARA2, AINS et déshydratation. Une méta-analyse 2025 (33 ECR) rapporte un risque accru d'atteinte rénale composite spécifiquement pour la canrénone (RR 5,39 ; IC95 % 2,17-13,37 ; certitude faible), sans hausse d'IRA globale. Surveillance biologique indispensable par un médecin : K+, créatinine/DFGe, Na+, pression artérielle, bilan hépatique (ASAT/ALAT), ainsi que HbA1c, glycémie et lipides selon le profil.",
  "safety_en": "Major contraindications: hyperkalemia, anuria, acute kidney injury or severe renal impairment (low eGFR), Addison's disease, hypersensitivity, and unmonitored potassium supplements or other potassium-sparing diuretics. Use caution with ACEi/ARB, NSAIDs, and volume depletion. A 2025 meta-analysis of 33 RCTs noted increased composite kidney injury specifically for canrenone (RR 5.39; 95% CI 2.17-13.37; low certainty), despite no overall AKI increase. Mandatory physician lab monitoring: baseline and serial serum K+, creatinine/eGFR, Na+, blood pressure, and LFTs, plus HbA1c, fasting glucose, and lipids where cardiometabolic risk exists.",
  "human_evidence_fr": "Aucun essai de longévité chez l'adulte sain. Dans AREA IN-CHF (IC NYHA II, n=382 évaluables, 12 mois), le critère primaire (VTDVG : -18 % vs -18 %) était neutre, malgré des gains secondaires sur la FEVG (45 % vs 43 %, P=0,04), le BNP (-37 % vs -8 %, P<0,0001) et le critère composite décès/hospitalisation (8 % vs 15 %, P=0,02). La méta-analyse en réseau RESEARCH (14 ECR, n=12 213) reste non concluante sur la mortalité de la canrénone (HR 0,50 ; 0,17-1,45), et Pamporis 2024 souligne la rareté des preuves. Dans l'HTA/DT2 (n=182, 12 mois), neutralité glycémique et lipidique face à l'HCTZ. Essai pilote FA paroxystique 2025 négatif (P=0,477). Méta-analyse ARM 2026 : tendance à une hausse d'HbA1c (+0,13) sans bénéfice hépatique.",
  "human_evidence_en": "No longevity trials in healthy aging adults. In AREA IN-CHF (NYHA II HFrEF, n=382 evaluable, 12 mo), the primary endpoint (LVEDV: -18% both arms) was neutral, though secondary endpoints improved LVEF (45% vs 43%, P=0.04), BNP (-37% vs -8%, P<0.0001), and composite cardiac death/hospitalization (8% vs 15%, P=0.02). The RESEARCH NMA (14 RCTs, n=12,213) was inconclusive for canrenone all-cause mortality (HR 0.50; 0.17-1.45), and Pamporis 2024 noted scarce evidence. In hypertensive T2D (n=182, 12 mo), canrenone was metabolically neutral versus HCTZ. A 2025 IV paroxysmal AF RCT was negative (P=0.477). A 2026 MRA meta-analysis found a trend toward higher HbA1c (+0.13) and no liver benefit.",
  "pk_liver_fr": "Demi-vie terminale d'environ 15 à 23 h dans les études pharmacocinétiques multi-prélèvements (phase initiale 3,7-4,9 h après IV), avec absorption accrue par les repas lorsqu'elle dérive de la spironolactone. L'excrétion rénale sous forme inchangée est minime (<1 mg/24 h), indiquant une clairance surtout hépatique/métabolique, complétée par une hydroxylation surrénalienne via CYP11B1/CYP11B2. Dans le registre italien START (n=8 215 patients âgés en FA), la canrénone était associée de façon observationnelle à une élévation des enzymes hépatiques. En préclinique, le canrénoate de potassium forme chez le rat des métabolites époxydes mutagènes liés à un risque hépatotumorogène.",
  "pk_liver_en": "Terminal elimination half-life is approximately 15-23 h in multi-sample PK studies (shorter 3.7-4.9 h initial phase after IV administration); food enhances systemic canrenone exposure when derived from oral spironolactone. Minimal renal excretion of unchanged drug (<1 mg/24 h) indicates predominantly hepatic/biotransformation clearance, plus human adrenal CYP11B1/CYP11B2 hydroxylation. In the observational Italian START registry (n=8,215 elderly AF patients), canrenone correlated with elevated liver enzymes. Preclinically, potassium canrenoate yields mutagenic epoxy-canrenone metabolites in rat liver S9, reflecting rodent hepatocarcinogenicity alerts.",
  "pmids": [
    "19147459",
    "30197501",
    "27860389",
    "31364027",
    "38692445",
    "39578707",
    "40734383",
    "41702409"
  ],
  "refs": [
    {
      "label": "Boccanelli et al., 2009 — AREA IN-CHF RCT (Eur J Heart Fail)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/19147459/"
    },
    {
      "label": "Derosa et al., 2018 — Canrenone vs HCTZ in T2D RCT (Drug Des Devel Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30197501/"
    },
    {
      "label": "Frankenstein et al., 2020 — RESEARCH NMA (Heart Fail Rev)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31364027/"
    },
    {
      "label": "Pamporis et al., 2024 — HFrEF MRAs NMA (Curr Probl Cardiol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38692445/"
    },
    {
      "label": "Mitsuboshi et al., 2025 — MRAs & Kidney Harm Meta-Analysis (Pharmacotherapy)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39578707/"
    },
    {
      "label": "Dias et al., 2026 — MRAs Cardiometabolic Meta-Analysis (Expert Rev Cardiovasc Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41702409/"
    }
  ]
}
```