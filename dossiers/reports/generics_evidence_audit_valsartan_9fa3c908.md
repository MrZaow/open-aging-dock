<!-- task_key=generics_evidence_audit:valsartan | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Valsartan — Translational Clinical Evidence Audit (`rx: true`)

> **Doctor-Discussion Summary Only:** This audit is **not** personal dosing or self-medication advice. Valsartan is a prescription-only angiotensin II type 1 receptor blocker (ARB) approved for hypertension, heart failure (HF), and post-MI left ventricular dysfunction/HF—**not** for healthy-adult longevity.

## Verdict: `TIER_3` (Proven CV/Renal Rx; Unproven Off-Label for Longevity)

Valsartan carries robust Phase 3 RCT evidence in cardiometabolic/renal disease, yet merits **`TIER_3`** as a **normotensive longevity generic**:
- **Null CV endpoints in prediabetes:** NAVIGATOR (`20228403`) modestly lowered incident diabetes (-14% relative) but missed both coprimary CV endpoints.
- **No healthy-aging RCTs:** Zero human trials test lifespan or healthspan extension in normotensive adults.
- **Class-level observational neuroprotection:** Dementia signals stem from observational ARB cohorts (`20068258`) and preclinical reviews (`43266418`), not valsartan RCTs.
- **Hemodynamic ceiling:** Hypotension, orthostasis, AKI, and hyperkalemia constrain off-label use in normotensive older adults.

*Distinction:* Recent PubMed hits on **sacubitril/valsartan (ARNI)** involve neprilysin inhibition and must not be conflated with off-patent valsartan monotherapy.

## Landmark Human Trials (Verified PMIDs)

| Trial / Study (PMID) | Cohort & Design | Observed Trial Regimen | Key Verified Outcome |
| :--- | :--- | :--- | :--- |
| **NAVIGATOR** (`20228403`, *NEJM* 2010) | n=9,306, IGT + CVD/risk (77.5% HTN), 5.0 yr (6.5 yr vital) | Up to 160 mg/d + lifestyle vs placebo | Diabetes 33.1% vs 36.8% (HR 0.86, 95% CI 0.80–0.92; P<0.001). Extended CV HR 0.96 (P=0.43); core CV HR 0.99 (P=0.85). |
| **VALUE** (`15207952`, *Lancet* 2004) | n=15,245, HTN >=50 yr high CV risk, 4.2 yr | Valsartan- vs amlodipine-based | Cardiac composite 10.6% vs 10.4% (HR 1.04, 95% CI 0.94–1.15; P=0.49); amlodipine BP 4.0/2.1 mmHg lower at 1 mo. |
| **VALIANT** (`14610160`, *NEJM* 2003) | n=14,703, post-MI w/ HF/LVSD, 24.7 mo | Valsartan vs captopril vs both | All-cause death noninferior to captopril (HR 1.00, 97.5% CI 0.90–1.11; noninf. P=0.004). Combo raised AEs without gain. |
| **Val-HeFT** (`11759645`, *NEJM* 2001) | n=5,010, NYHA II–IV HF, add-on to standard care | 160 mg BID vs placebo | Overall death similar; combined death/morbidity -13.2% (RR 0.87, 97.5% CI 0.77–0.97; P=0.009); HF hosp. 13.8% vs 18.2% (P<0.001). |
| **MARVAL** (`12163426`, *Circulation* 2002) | n=332, T2D + microalbuminuria, 24 wk | 80 mg/d (doubled, target 135/85) vs amlodipine 5 mg/d | UAER 56% vs 92% of baseline (P<0.001); normoalbuminuria reversion 29.9% vs 14.5% (P=0.001), BP-independent. |
| **US VA Cohort** (`20068258`, *BMJ* 2010) | n=819,491, age >=65 yr w/ CVD (98% male) | ARB class vs CV comparator / lisinopril | Incident dementia HR 0.76 (95% CI 0.69–0.84) vs comparator; 0.81 vs lisinopril. Observational; residual confounding possible. |

**Retracted trials excluded:** **KYOTO HEART** (`19723695`) and **Jikei Heart** (`17467513`) are tagged *Retracted Publication* in PubMed and excluded from all conclusions.

## Safety, Contraindications, PK & Monitoring
- **Boxed Warning (FDA):** Fetal toxicity—stop immediately when pregnancy is detected.
- **Contraindications:** Aliskiren in diabetes. Avoid routine ACEi + ARB dual blockade (excess AEs without survival benefit in VALIANT; post-hoc Val-HeFT caution with ACEi + beta-blocker).
- **Key Risks:** Hypotension/falls (especially volume-depleted or normotensive elderly), hyperkalemia, AKI/creatinine rise, rare angioedema.
- **PK & Liver:** Oral bioavailability ~23%; minimal metabolism (~20% metabolites, minor CYP2C9); eliminated mainly unchanged via bile/feces (~83%) and urine (~13%). Mild-to-moderate hepatic impairment doubles AUC (`9333102`, single 160 mg oral study). LiverTox notes <2% transient aminotransferase elevations and exceedingly rare acute liver injury.
- **Supply Quality (Nitrosamines):** Following July 2018 NDMA/NDEA recalls, a US/Canada/Denmark cohort (`39289955`; 3.3M US recalled-tested exposures, mean 167 days) found short-term exposure unlikely to elevate cancer risk; longer historical exposures remain uncertain.
- **Monitoring Panel (Physician-Guided):** BP/orthostasis, eGFR/creatinine, K+, volume status, pregnancy status as applicable, baseline LFTs, plus context-driven HbA1c, UACR, and lipids.

## Off-Label Status
Approved for hypertension, HF, and post-MI LV dysfunction/HF. Diabetes prevention, dementia prevention, and healthy-aging longevity remain strictly **off-label** and unproven.

```json
{
  "id": "valsartan",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Valsartan",
  "name_en": "Valsartan",
  "subtitle_fr": "Antagoniste AT1 (ARA II) générique — prévention CV/rénale validée, longévité non prouvée",
  "subtitle_en": "Generic AT1 receptor blocker (ARB) — proven CV/renal Rx, unproven for healthy longevity",
  "verdict_fr": "Niveau 3 — Indiqué en risque CV/rénal ; exploratoire hors indication en longévité",
  "verdict_en": "Tier 3 — Proven in CV/renal indications; unproven off-label for longevity",
  "profile_fr": "Le valsartan est un antagoniste sélectif du récepteur AT1 de l'angiotensine II (ARA II), médicament générique sur ordonnance indiqué dans l'hypertension artérielle, l'insuffisance cardiaque et le post-infarctus avec dysfonction ventriculaire gauche. En géroscience, il intéresse pour la protection vasculaire, rénale et métabolique (baisse modeste du diabète incident chez les patients intolérants au glucose dans NAVIGATOR), ainsi que pour des hypothèses neuroprotectrices issues de cohortes observationnelles sur les ARA II. Contrairement au sacubitril/valsartan (ARNI), il s'agit d'un bloqueur AT1 pur, sans inhibition de la néprilysine. Aucun essai randomisé ne démontre une prolongation de la longévité chez l'adulte normotendu sain.",
  "profile_en": "Valsartan is a selective angiotensin II type 1 receptor blocker (ARB) available as an off-patent prescription generic approved for hypertension, heart failure, and post-myocardial infarction left ventricular dysfunction or heart failure. Translational aging interest focuses on vascular, renal, and metabolic protection—including a modest reduction in incident diabetes in impaired glucose tolerance (NAVIGATOR)—plus observational ARB-class associations with lower dementia incidence. Unlike sacubitril/valsartan (an ARNI combination), valsartan monotherapy provides pure AT1 blockade without neprilysin inhibition. No randomized trial establishes lifespan or healthspan extension in normotensive, healthy adults.",
  "dose_form_fr": "Médicament sur ordonnance uniquement (comprimés génériques oraux). Aucun conseil posologique personnel ni d'automédication : toute décision relève exclusivement du médecin prescripteur. À titre strictement documentaire, les schémas observés dans les essais cliniques pivots étaient : 80 mg/j (doublé selon la cible tensionnelle de 135/85 mmHg) dans MARVAL (microalbuminurie diabétique), jusqu'à 160 mg/j dans NAVIGATOR (intolérance au glucose) et 160 mg deux fois par jour dans Val-HeFT (insuffisance cardiaque chronique). Ces schémas thérapeutiques ciblent des pathologies cardiovasculaires ou rénales avérées et ne constituent pas un protocole de longévité.",
  "dose_form_en": "Prescription-only oral generic tablets. This summary provides NO personal dosing or self-medication advice; all prescribing decisions require a physician. Strictly as observed clinical trial regimens for context: MARVAL studied 80 mg/day (doubled as needed toward 135/85 mmHg) in diabetic microalbuminuria, NAVIGATOR titrated up to 160 mg/day in impaired glucose tolerance, and Val-HeFT evaluated 160 mg twice daily in chronic heart failure. These disease-specific regimens target established cardiovascular or renal pathology and are not longevity protocols.",
  "safety_fr": "Avertissement encadré FDA : toxicité fœtale (arrêt immédiat dès découverte d'une grossesse). Contre-indication : association avec l'aliskirène chez le diabétique ; éviter le double blocage du SRA (IEC + ARA II : excès d'effets indésirables sans gain de survie dans VALIANT). Risques majeurs : hypotension (notamment sujet âgé normotendu ou hypovolémique, risque de chute), hyperkaliémie, insuffisance rénale aiguë, angio-œdème rare. Surveillance biologique médicale recommandée : tension artérielle/orthostatisme, créatinine/DFGe, kaliémie (K+), bilan hépatique de référence, puis HbA1c, albuminurie (RAC) et lipides selon le contexte clinique. Historique qualité : rappels mondiaux de génériques dès 2018 pour impuretés nitrosamines (NDMA/NDEA), sans signal cancérogène net à court terme (durée moyenne 167 j, Eworuke 2024).",
  "safety_en": "FDA Boxed Warning: fetal toxicity (discontinue immediately if pregnancy is detected). Contraindicated with aliskiren in diabetes; avoid routine dual RAS blockade (ACEi + ARB increased adverse events without survival benefit in VALIANT). Key risks include hypotension (heightened fall risk in normotensive or volume-depleted older adults), hyperkalemia, acute kidney injury/worsening renal function, and rare angioedema. Physician monitoring should include blood pressure/orthostasis, eGFR/creatinine, serum potassium (K+), baseline liver panel, plus context-dependent HbA1c, UACR, and lipids. Quality note: 2018 generic recalls involved NDMA/NDEA nitrosamine impurities; a 2024 multi-country cohort (mean 167 days) found no clear short-term cancer signal, though long-term historical exposure remained uncertain.",
  "human_evidence_fr": "Preuves pivots solides dans les indications CV/rénales : VALIANT (n=14 703, post-IDM) montre une non-infériorité de mortalité face au captopril (HR 1,00 ; P=0,004). Val-HeFT (n=5 010, insuffisance cardiaque) réduit le critère combiné mortalité/morbidité de 13,2 % (RR 0,87 ; P=0,009) grâce à moins d'hospitalisations (13,8 % vs 18,2 %). VALUE (n=15 245, HTA) est neutre sur le critère cardiaque principal face à l'amlodipine (HR 1,04 ; P=0,49). MARVAL (n=332, DT2) réduit la microalbuminurie indépendamment de la PA (56 % vs 92 % ; P<0,001). En prévention métabolique, NAVIGATOR (n=9 306, IGT, 5 ans) abaisse le diabète incident de 14 % (HR 0,86 ; 33,1 % vs 36,8 %), mais échoue sur les deux critères CV (HR 0,96 et 0,99). Signal démence limité à la cohorte observationnelle VA (HR 0,76 pour la classe ARA II). Essais rétractés exclus : KYOTO HEART et Jikei Heart.",
  "human_evidence_en": "Strong Phase 3 evidence exists for approved CV/renal indications: VALIANT (n=14,703 post-MI) proved mortality noninferiority vs captopril (HR 1.00; noninf. P=0.004). Val-HeFT (n=5,010 chronic HF) lowered combined mortality/morbidity by 13.2% (RR 0.87; P=0.009), driven by fewer HF hospitalizations (13.8% vs 18.2%). VALUE (n=15,245 high-risk HTN) showed no difference vs amlodipine on the cardiac composite (HR 1.04; P=0.49). MARVAL (n=332 T2D) lowered urinary albumin excretion independent of BP (56% vs 92% of baseline; P<0.001). In NAVIGATOR (n=9,306 IGT, 5 yr), incident diabetes fell 14% (HR 0.86; 33.1% vs 36.8%), yet both CV coprimaries were null (HR 0.96, P=0.43; HR 0.99, P=0.85). Dementia benefit rests on observational VA ARB-class data (HR 0.76). Retracted trials KYOTO HEART and Jikei Heart are excluded.",
  "pk_liver_fr": "Biodisponibilité orale modérée (~23 %) ; pic plasmatique atteint en quelques heures. Biotransformation hépatique minime (~20 % sous forme de métabolites, dont une hydroxylation mineure via CYP2C9), limitant les interactions CYP450 classiques. Élimination majoritairement biliaire/fécale sous forme inchangée (~83 %) et rénale minoritaire (~13 %). L'insuffisance hépatique légère à modérée (Child-Pugh) double l'exposition systémique (AUC ×2 après dose orale unique de 160 mg, Brookman 1997), imposant prudence en cas d'atteinte hépatique ou d'obstruction biliaire. Profil hépatotoxique favorable selon LiverTox : élévations transitoires des transaminases (<2 %, comparables au placebo) et atteintes hépatiques aiguës idiosyncrasiques exceptionnellement rares.",
  "pk_liver_en": "Oral bioavailability averages ~23%. Biotransformation is minimal (~20% recovered as metabolites, primarily minor CYP2C9-mediated 4-hydroxylation), keeping classical CYP450 drug interactions low. Clearance is predominantly unchanged via biliary/fecal excretion (~83%), with minor renal excretion (~13%). In mild-to-moderate Child-Pugh liver impairment, mean systemic exposure (AUC) approximately doubles after a single 160 mg oral dose (Brookman 1997), warranting caution in hepatic dysfunction or biliary obstruction. Hepatic safety is favorable per LiverTox: mild transient aminotransferase elevations occur infrequently (<2%, similar to placebo), and clinically apparent idiosyncratic acute liver injury is exceedingly rare.",
  "pmids": [
    "20228403",
    "15207952",
    "14610160",
    "11759645",
    "12163426",
    "20068258",
    "9333102",
    "39289955"
  ],
  "refs": [
    {
      "label": "NAVIGATOR Trial (NEJM 2010) — PMID 20228403",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20228403/"
    },
    {
      "label": "VALIANT Trial (NEJM 2003) — PMID 14610160",
      "url": "https://pubmed.ncbi.nlm.nih.gov/14610160/"
    },
    {
      "label": "VALUE Trial (Lancet 2004) — PMID 15207952",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15207952/"
    },
    {
      "label": "Val-HeFT Trial (NEJM 2001) — PMID 11759645",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11759645/"
    },
    {
      "label": "FDA Diovan (Valsartan) Label — DailyMed",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213"
    },
    {
      "label": "Nitrosamine Recall Cohort (2024) — PMID 39289955",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39289955/"
    }
  ]
}
```