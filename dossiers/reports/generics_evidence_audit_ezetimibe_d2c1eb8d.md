<!-- task_key=generics_evidence_audit:ezetimibe | type=generics_evidence_audit | verdict=TIER_2 | by=@MrZaow (gemini-pro) -->

## 1. Verdict: **TIER_2** (High-Risk Cardioprotection; Off-Label for Longevity)

> **Safety Notice:** For **physician discussion only**. Ezetimibe is Rx-only; longevity/anti-aging use is **off-label**. Never initiate or adjust treatment without a licensed physician.

Ezetimibe selectively inhibits intestinal **NPC1L1**, blocking cholesterol absorption. Human loss-of-function genetics validate the target (**PMID 25390462**, *NEJM* 2014): heterozygous *NPC1L1* carriers (~1/650) had −12 mg/dL LDL-C and lower CHD odds (OR 0.47 [0.25–0.87], *P* = 0.008). Rated **TIER_2** (not TIER_1) because **pure RCT meta-analyses show modest non-fatal MACE reduction with neutral all-cause/CV mortality**, little or no benefit in low-risk adults, and **no healthy-aging RCTs**.

## 2. Landmark RCTs & Meta-Analyses

| Study (PMID) | Design / N | Trial Regimen | Key Outcomes |
| :--- | :--- | :--- | :--- |
| **IMPROVE-IT** (`26039521`, NEJM 2015) | 18,144 ACS, DB, 6 y | Simva 40 + eze 10 vs simva 40 | 7-y MACE 32.7% vs 34.7% (ARR 2.0 pp, NNT≈50; HR 0.936 [0.89–0.99], *P*=0.016); LDL-C 53.7 vs 69.5 mg/dL. |
| **SHARP** (`21663949`, Lancet 2011) | 9,270 CKD, DB, 4.9 y | Simva 20 + eze 10 vs placebo | Atherosclerotic events 11.3% vs 13.4% (RR 0.83 [0.74–0.94]); stroke RR 0.75; myopathy +2/10,000/y. |
| **EWTOPIA 75** (`31434507`, Circ 2019) | 3,411 ≥75 y, OL, 4.1 y | Eze 10 mg/d vs diet/usual care | Composite HR 0.66 [0.50–0.86] (*P*=0.002); **stroke/mortality/AEs NS**. Caution: OL, early stop. |
| **RACING** (`35863366`, Lancet 2022) | 3,780 ASCVD, OL, 3 y | Rosuva 10 + eze 10 vs rosuva 20 | 3-y MACE 9.1% vs 9.9% (non-inf.); LDL-C<70: 72% vs 58%; intolerance stops: 4.8% vs 8.2%. |
| **Cochrane** (`30480766`, 2018) | 26 RCTs (23,499) | Eze add-on vs LLT | MACE RR 0.94; MI 0.88, stroke 0.83; **all-cause RR 0.98 [0.91–1.05]** (high cert.); **CV mort. 1.00**. |
| **Khan** (`35508321`, BMJ 2022) | 14 RCTs (83,660) | Eze + statin vs statin | MI RR 0.87, stroke 0.82; **all-cause 0.99 [0.92–1.06]**; little/no gain at low/mod. CV risk. |
| **Banach** (`40126455`, Mayo 2025) | 11 RCTs + 3 cohorts | Combo LLT vs statin | MACE OR 0.82, all-cause OR 0.81 [0.67–0.97] (cohorts pooled!); CV mort. NS (OR 0.86). |

**LEASH** (`43198492`, *JACC Adv* 2026; n=224, 12 wk) confirmed faster wk 4/8 LDL-C goal attainment with initial rosuvastatin/ezetimibe 20/10 mg vs stepwise rosuvastatin 20 mg (wk 12 similar: 52.7% vs 54.5%).

## 3. Hard Endpoints vs. Aging Biomarkers

- **CV Morbidity:** Replicated non-fatal MI and stroke reduction at high/very-high CV risk, CKD (with statin), and selected ≥75 y adults.
- **Mortality:** Neutral in pure RCT meta-analyses (`30480766`, `35508321`); Banach 2025 pools 3 cohorts and shows NS CV death.
- **Cancer:** Early SEAS signal (101 vs 65) refuted by Peto (`18765432`, *NEJM* 2008; SHARP+IMPROVE-IT RR 0.96 [0.82–1.12], *P*=0.61), final SHARP (`21663949`: 9.4% vs 9.5%), and Cochrane.
- **Other Aging Domains:** No clear RCT diabetes excess vs statins (note mild *NPC1L1* genetic glycemic signal). **Frailty, cognition, epigenetic clocks, and QoL lack RCT data.**

## 4. PK, Interactions & Monitoring

- **PK:** Rapid absorption; **UGT1A1/1A3/2B15** glucuronidation (minimal CYP450) forms active **ezetimibe-glucuronide** (80–90%). Half-life ≈22 h; enterohepatic recycling; ~78% fecal, ~11% urinary excretion.
- **Impairment:** Hepatic AUC ×1.7 (mild), ×3–4 (mod–severe: **not recommended**). Severe CKD (CrCl ≤30 mL/min): AUC ×1.5 (no monotherapy change).
- **DDIs:** **Cyclosporine** (raises exposure of both); **bile acid sequestrants** (AUC −55–80%; label separates ≥2 h before / ≥4 h after); **fibrates** (cholelithiasis risk with fenofibrate; others not recommended).
- **Monitoring:** **LDL-C/ApoB**, **ALT/AST**, **CK** (if statin/myalgia), **eGFR/creatinine**, **HbA1c/glucose**, biliary symptoms, **cyclosporine levels** if co-prescribed.

```json
{
  "id": "ezetimibe",
  "tier": 2,
  "category": "cardio",
  "rx": true,
  "name_fr": "Ézétimibe",
  "name_en": "Ezetimibe",
  "subtitle_fr": "Inhibiteur sélectif NPC1L1 (Rx) : baisse des MACE à haut risque CV, mortalité neutre dans les ECR",
  "subtitle_en": "Selective NPC1L1 inhibitor (Rx): MACE reduction at high CV risk, neutral mortality in pure RCTs",
  "verdict_fr": "Classement TIER_2 : niveau de preuve solide mais ciblé. En prévention secondaire ou à très haut risque cardiovasculaire (et chez les patients ≥75 ans hypercholestérolémiques en prévention primaire dans EWTOPIA 75), l’ajout d’ézétimibe réduit modestement les infarctus non fatals, les AVC et les MACE. En revanche, les méta-analyses d’ECR purs montrent un effet neutre sur la mortalité toutes causes et cardiovasculaire, et un bénéfice absolu faible ou nul chez l’adulte à risque faible ou modéré. Aucun essai ne valide un effet de longévité ou d’extension de la vie en bonne santé chez l’adulte sain. Usage strictement sur prescription, à discuter avec un médecin.",
  "verdict_en": "Rated TIER_2: strong yet indication-specific evidence. In secondary prevention, very high cardiovascular risk, CKD (with statin), and hypercholesterolemic adults aged ≥75 y (EWTOPIA 75), ezetimibe modestly reduces non-fatal myocardial infarction, stroke, and composite MACE. However, pure RCT meta-analyses show neutral effects on all-cause and cardiovascular mortality, with minimal or no absolute benefit in low-to-moderate risk adults. No randomized trial demonstrates lifespan or healthspan extension in healthy normolipidemic individuals. Prescription-only (Rx); longevity/anti-aging use is strictly off-label and for physician discussion only.",
  "profile_fr": "Molécule générique hors brevet inhibant sélectivement le transporteur intestinal NPC1L1 (Niemann-Pick C1-Like 1) sur la bordure en brosse de l’intestin grêle. En bloquant l’absorption intestinale du cholestérol alimentaire et biliaire, elle diminue le flux hépatique de cholestérol et augmente l’expression des récepteurs LDL. Les variants génétiques humains inactivant NPC1L1 (Stitziel, NEJM 2014) reproduisent un abaissement à vie modéré du LDL-C (-12 mg/dL) associé à une baisse de 53 % du risque coronarien (OR 0,47), validant la cible biologique. En pratique clinique, l’ézétimibe est surtout utilisé en association avec une statine ou en cas d’intolérance aux statines. Son mécanisme est ciblé sur la charge athérogène (LDL-C/ApoB) et ne constitue pas un géroprotecteur pléiotrope démontré.",
  "profile_en": "Off-patent generic selectively inhibiting the intestinal NPC1L1 (Niemann-Pick C1-Like 1) transporter at the small-intestinal brush border. By blocking absorption of dietary and biliary cholesterol, it reduces hepatic cholesterol delivery and upregulates hepatic LDL receptors. Human loss-of-function variants in NPC1L1 (Stitziel, NEJM 2014) mimic lifelong partial inhibition (-12 mg/dL LDL-C) and confer a 53% lower odds of coronary heart disease (OR 0.47), genetically validating the target. Clinically, ezetimibe is primarily used as an add-on to statin therapy or in statin-intolerant patients. Its mechanism targets lifetime atherogenic lipoprotein burden (LDL-C/ApoB) rather than broad geroprotective pathways.",
  "dose_form_fr": "Protocoles étudiés dans les essais cliniques (résumé informatif à discuter avec un médecin, sans recommandation posologique personnelle) : la forme orale de référence évaluée dans les grands ECR est un comprimé de 10 mg une fois par jour, avec ou sans nourriture. Dans IMPROVE-IT, 10 mg/j étaient associés à simvastatine 40 mg/j ; dans SHARP, à simvastatine 20 mg/j ; dans RACING, à rosuvastatine 10 mg/j (versus rosuvastatine 20 mg/j seule) ; dans LEASH (2026), à rosuvastatine 20 mg/j ; et dans EWTOPIA 75, 10 mg/j étaient évalués en monothérapie chez des patients ≥75 ans. Toute prescription relève exclusivement d’un médecin. Ne jamais s’automédiquer ni modifier un traitement hypolipémiant sans avis médical.",
  "dose_form_en": "Regimens studied in published clinical trials (for physician discussion only — never personal dosing advice or self-medication): the standard oral regimen evaluated across landmark RCTs is 10 mg once daily, with or without food. IMPROVE-IT evaluated 10 mg/day added to simvastatin 40 mg/day; SHARP used 10 mg/day plus simvastatin 20 mg/day; RACING tested 10 mg/day plus rosuvastatin 10 mg/day versus rosuvastatin 20 mg/day alone; LEASH (2026) evaluated initial rosuvastatin/ezetimibe 20/10 mg/day; and EWTOPIA 75 tested 10 mg/day monotherapy in adults aged ≥75 y. Indication, choice of statin partner, and regimen decisions belong strictly to a licensed physician.",
  "safety_fr": "Médicament Rx uniquement ; usage « longévité/anti-âge » hors AMM (off-label). Profil globalement favorable en monothérapie, comparable au placebo dans les ECR (Cochrane 2018 : pas d’excès net de cancer, lithiase biliaire ni d’hépatopathie). Contre-indications/précautions : hypersensibilité, insuffisance hépatique modérée à sévère (Child-Pugh B/C, non recommandé), association statine contre-indiquée si transaminases persistantes >3× LSN, grossesse/allaitement. Risques rares : myopathie/rhabdomyolyse (surtout avec statine, excès de 2/10 000/an dans SHARP), cytolyse hépatique, lithiase biliaire (fénofibrate). Surveillance biologique à discuter : bilan lipidique (LDL-C/ApoB), ALAT/ASAT, créatine kinase (CK) si symptômes musculaires/statine, DFGe/créatinine, HbA1c/glycémie et symptômes biliaires ; ciclosporinémie si co-prescrite.",
  "safety_en": "Prescription-only (Rx); longevity/aging prevention is strictly off-label. Monotherapy tolerability is generally placebo-like; pooled RCTs (Cochrane 2018) show no clear excess of cancer, gallbladder disease, or hepatopathy. Key contraindications/precautions: hypersensitivity, moderate-to-severe hepatic impairment (Child-Pugh B/C, not recommended), active liver disease or persistent ALT/AST >3× ULN when combined with a statin, and pregnancy/lactation. Rare risks: myopathy/rhabdomyolysis (mainly with statins; +2/10,000/y in SHARP), elevated transaminases, and cholelithiasis (especially with fenofibrate). Recommended monitoring to discuss with a physician: lipid panel (LDL-C/ApoB), ALT/AST, CK if statin/myalgia, eGFR/creatinine, HbA1c/fasting glucose, biliary symptoms, and cyclosporine trough levels if co-prescribed.",
  "human_evidence_fr": "IMPROVE-IT (18 144 post-SCA, médiane 6 ans) : simvastatine+ézétimibe réduit le critère composite à 7 ans (32,7 % vs 34,7 %, Δ 2,0 pts, HR 0,936 [0,89–0,99], p=0,016, NNT≈50), sans gain de mortalité globale. SHARP (9 270 MRC) : simvastatine+ézétimibe vs placebo baisse les événements athéroscléreux majeurs de 17 % (RR 0,83 [0,74–0,94]) et les AVC non hémorragiques (RR 0,75). RACING (3 780 MCV, 3 ans) : rosuvastatine 10+ézétimibe 10 non inférieur à rosuvastatine 20 (9,1 % vs 9,9 %), avec moins d’arrêts pour intolérance (4,8 % vs 8,2 %). EWTOPIA 75 (≥75 ans, ouvert) : HR 0,66 [0,50–0,86], mais limites méthodologiques. Cochrane 2018 (26 ECR) : MACE RR 0,94, mortalité globale RR 0,98 [0,91–1,05] (certitude élevée). Khan BMJ 2022 : bénéfice faible/nul à risque faible. Banach 2025 (+cohortes) suggère OR mortalité 0,81, à nuancer. Aucune donnée ECR sur fragilité, cognition ou qualité de vie.",
  "human_evidence_en": "IMPROVE-IT (n=18,144 post-ACS, median 6 y): simvastatin+ezetimibe lowered 7-y primary MACE (32.7% vs 34.7%, ARR 2.0 pp, HR 0.936 [0.89–0.99], P=0.016; NNT≈50), without mortality gain. SHARP (n=9,270 CKD, median 4.9 y): simvastatin+ezetimibe vs placebo cut major atherosclerotic events by 17% (RR 0.83 [0.74–0.94]) and non-hemorrhagic stroke (RR 0.75). RACING (n=3,780 ASCVD, 3 y): rosuvastatin 10+ezetimibe 10 was non-inferior to rosuvastatin 20 (9.1% vs 9.9%) with fewer intolerance discontinuations (4.8% vs 8.2%). EWTOPIA 75 (≥75 y, open-label) reported HR 0.66 [0.50–0.86] but warrants caution due to early termination/open design. Cochrane 2018 (26 RCTs): MACE RR 0.94, all-cause mortality RR 0.98 [0.91–1.05] (high certainty). Khan BMJ 2022 found little/no benefit at low CV risk. Banach 2025 (RCTs+cohorts) reported mortality OR 0.81, CV mortality NS. No RCT data on frailty, cognition, or QoL.",
  "pk_liver_fr": "Absorption orale rapide, suivie d’une glucuronoconjugaison intestinale et hépatique intense par UGT1A1, UGT1A3 et UGT2B15 (sans passage significatif par les CYP450), formant l’ézétimibe-glucuronide actif (80–90 % de la fraction plasmatique totale). Demi-vie d’élimination ≈22 h avec cycle entéro-hépatique marqué (pics plasmatiques multiples). Élimination majoritairement fécale (~78 %) et minoritairement urinaire (~11 %). Insuffisance hépatique : ASC ×1,7 (légère) et ×3–4 (modérée à sévère : non recommandé). Insuffisance rénale sévère (ClCr ≤30 mL/min) : ASC ×1,5 sans ajustement posologique requis en monothérapie. Interactions majeures : ciclosporine (hausse importante des expositions mutuelles), séquestrants des acides biliaires (baisse d’ASC 55–80 % ; espacer ≥2 h avant ou ≥4 h après), fibrates (risque lithiasique).",
  "pk_liver_en": "Rapidly absorbed orally, undergoing extensive intestinal and hepatic phase-II glucuronidation via UGT1A1, UGT1A3, and UGT2B15 (bypassing major CYP450 enzymes) to form pharmacologically active ezetimibe-glucuronide (80–90% of circulating total drug). Terminal half-life is ~22 h with pronounced enterohepatic recycling (multiple plasma peaks). Excreted predominantly via feces (~78%) and minimally in urine (~11%). Hepatic impairment raises total AUC ~1.7-fold (mild) and ~3–4-fold (moderate-to-severe: not recommended). Severe renal impairment (CrCl ≤30 mL/min) raises AUC ~1.5-fold without required monotherapy adjustment. Major DDIs: cyclosporine (markedly elevated exposure to both drugs), bile acid sequestrants (AUC down 55–80%; separate ≥2 h before or ≥4 h after), and fibrates (cholelithiasis risk).",
  "pmids": [
    "26039521",
    "21663949",
    "31434507",
    "35863366",
    "30480766",
    "35508321",
    "40126455",
    "25390462"
  ],
  "refs": [
    {
      "label": "IMPROVE-IT Trial — Cannon CP et al., N Engl J Med 2015 (PMID 26039521)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26039521/"
    },
    {
      "label": "Cochrane Review — Zhan S et al., Cochrane Database Syst Rev 2018 (PMID 30480766)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30480766/"
    },
    {
      "label": "RACING Trial — Kim BK et al., Lancet 2022 (PMID 35863366)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35863366/"
    },
    {
      "label": "EWTOPIA 75 Trial — Ouchi Y et al., Circulation 2019 (PMID 31434507)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31434507/"
    },
    {
      "label": "SHARP Trial — Baigent C et al., Lancet 2011 (PMID 21663949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21663949/"
    },
    {
      "label": "FDA/DailyMed Ezetimibe (Zetia) Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=25151e29-798c-4467-bc0c-15a0c30953a7"
    }
  ]
}
```