<!-- task_key=generics_evidence_audit:minocycline | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Minocycline — Clinical Evidence Audit

> **Doctor-discussion summary ONLY (`rx: true`).** Minocycline is a prescription-only tetracycline antibiotic approved for acne and selected bacterial infections. It is **strictly off-label** for longevity, neurodegeneration, stroke, or psychiatry. No personal dosing or self-medication advice is provided.

## Verdict: TIER_4 — Unfavorable for Chronic Longevity Repurposing

Minocycline extends lifespan and reduces protein aggregation in *C. elegans* via cytoplasmic ribosomal translation attenuation (*eLife* 2018, PMID `30479271`). However, **zero human longevity RCTs exist**, chronic neurodegeneration trials failed or caused harm, and prolonged antibiotic exposure carries high idiosyncratic hepatic, autoimmune, DRESS, pigmentation, and antimicrobial-resistance risks. The sole landmark positive Phase III RCT—**EMPHASIS** (*Lancet* 2026, PMID `41628627`)—tested a **5-day acute stroke regimen**, not chronic geroprotection.

## Landmark Human RCTs & Meta-Analyses

| Trial / Domain | Observed Regimen (Descriptive Only) | Primary Result | PMID |
| :--- | :--- | :--- | :--- |
| **Mild AD — MADE** (*JAMA Neurol* 2020, n=544, England/Scotland) | 200 or 400 mg/d vs placebo, 24 mo | **Null.** sMMSE diff +0.1 pt (95% CI −1.1 to 1.2; P=0.90); BADLS −0.53 (P=0.57). 400 mg completion: 28.8% vs 61.9% & 63.7% (P<0.001). | `31738372` |
| **ALS Phase III** (*Lancet Neurol* 2007, n=412) | Escalating to 400 mg/d vs placebo, 9 mo | **Harmful.** Faster ALSFRS-R decline (−1.30 vs −1.04/mo; P=0.005); mortality HR 1.32 (95% CI 0.83–2.10; P=0.23). | `17980667` |
| **CIS / MS** (*N Engl J Med* 2017, n=142) | 100 mg PO BID vs placebo, up to 24 mo | **Transient.** 6-mo conversion lower (33.4% vs 61.0%; adj diff 18.5 pp, P=0.01), **lost at 24 mo** (P=0.06); more rash, dizziness, tooth staining. | `28564557` |
| **Early PD — NET-PD FS-1** (*Neurology* 2006, n=200) | 200 mg/d vs creatine 10 g/d vs placebo | **Futility screen.** P=0.66 vs DATATOP threshold. By 18 mo (PMID `18520981`), 62% vs 60% needed PD therapy; 23% vs 6% stopped early. | `16481597` |
| **Acute Stroke — EMPHASIS** (*Lancet* 2026, n=1,724, China, ≤72 h) | 200 mg load, then 100 mg q12h × 4 d | **Positive (5-d acute).** 90-d mRS 0–1: 52.6% vs 47.4% (aRR 1.11, 95% CI 1.03–1.20; P=0.0061); cOR 1.19 (P=0.018); SAEs 4.6% vs 5.9% (P=0.24). | `41628627` |
| **Neuro/Psych Review** (*IJMS* 2023, 32 RCTs) | Adjunctive trials | **Mixed.** Schizophrenia (10 RCTs) favored adjunctive use; other disorders limited/mixed. | `36982324` |

Additional verified studies: Huntington's futility trial (DOMINO, *Mov Disord* 2010, n=114, 200 mg/d × 18 mo; PMID `20721920`) suggested futility under multiple imputation (P=0.07); depression meta-analysis (*Front Psychiatry* 2023, 5 RCTs, n=374; PMID `37342175`) reported SMD −0.59 (P=0.003) with higher dizziness; MIRA RA RCT (*Ann Intern Med* 1995, n=219, 200 mg/d × 48 wk; PMID `7993000`) improved joint counts but is superseded by modern DMARDs.

## PK, Safety, Contraindications & Monitoring

- **PK (FDA label):** Oral absorption ~90–100% (food/dairy delays Tmax ~1 h); protein binding ~70–75%; CSF penetration. Half-life ~15 h (11–22 h) healthy, 11–16 h hepatic dysfunction, **18–69 h severe CKD**; renal and biliary/fecal clearance.
- **Hepatotoxicity:** DILIN/MEPS data (*Drug Saf* 2025, PMID `39317916`) estimate **~1 DILI case per 1,000–2,400 new prescriptions**, far exceeding doxycycline (~1:40,000–170,000) or statins (~1:10,000–50,000).
- **Major risks:** Autoimmune hepatitis, drug-induced lupus, serum sickness-like reaction, DRESS/SJS (potentially fatal), persistent hyperpigmentation (skin, scars, nails, sclera, teeth, thyroid, bone), vestibular dizziness, pseudotumor cerebri, dysbiosis, *C. difficile*, and antimicrobial resistance.
- **Contraindications / Avoid:** Tetracycline hypersensitivity, pregnancy, children <8 yr, concomitant oral retinoids (isotretinoin—intracranial hypertension risk), prior drug-induced autoimmunity.
- **Lab monitoring (Rx use):** Baseline/periodic **CBC** (eosinophils if rash/fever), **LFTs** (AST/ALT, ALP, bilirubin; stop immediately if DILI suspected), **renal panel** (eGFR/creatinine, BUN), and **ANA** if autoimmune symptoms emerge. HbA1c, K+, and lipids are not primary labeled toxicity targets.

## Clinical Takeaway

Chronic off-label minocycline **should not be repurposed for longevity or dementia prevention** (**TIER_4**). Future evaluation belongs in **short-term acute stroke care** (confirming EMPHASIS across populations/severities), not healthy-aging prophylaxis.

```json
{
  "id": "minocycline",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Minocycline",
  "name_en": "Minocycline",
  "subtitle_fr": "Antibiotique tétracycline lipophile • Neuro-inflammation & échec géroprotecteur chronique",
  "subtitle_en": "Lipophilic tetracycline antibiotic • Neuroinflammation & failed chronic geroprotection",
  "verdict_fr": "Tier 4 — Défavorable pour la longévité (échecs chroniques, risque ALS/DILI/auto-immun élevé)",
  "verdict_en": "Tier 4 — Unfavorable for longevity (chronic failures, ALS harm & high DILI/autoimmune risk)",
  "profile_fr": "Tétracycline semi-synthétique de 2e génération sur ordonnance (indications : acné et infections bactériennes ciblées ; usage strictement hors AMM pour le vieillissement, la neuroprotection ou la psychiatrie). Sa forte lipophilie facilite le passage hémato-encéphalique et a motivé son repositionnement pour ses effets anti-inflammatoires, anti-apoptotiques et d'atténuation de la traduction ribosomique chez C. elegans (eLife 2018, PMID 30479271). Toutefois, aucun essai humain n'a évalué la longévité ni la durée de vie en bonne santé. Synthèse académique réservée au dialogue médecin-patient, sans aucun conseil de posologie ou d'automédication.",
  "profile_en": "Second-generation Rx tetracycline antibiotic approved for acne and selected bacterial infections; strictly off-label for aging, neurodegeneration, stroke, or psychiatry. High lipophilicity supports CNS penetration, driving repurposing interest for anti-inflammatory, anti-apoptotic, and cytoplasmic translation-attenuation effects seen in C. elegans (eLife 2018, PMID 30479271). However, zero human trials test lifespan, healthspan, or aging biomarkers. Academic doctor-discussion summary only—not personal dosing or self-medication advice.",
  "dose_form_fr": "Formulations Rx orales (gélules/comprimés à libération immédiate ou prolongée ; IV en milieu hospitalier). Aucune posologie n'est validée pour la longévité. Schémas observés uniquement dans les essais publiés (descriptif, non prescriptif) : 200 ou 400 mg/j × 24 mois dans MADE (Alzheimer léger ; 400 mg/j mal toléré, 28,8 % d'achèvement), escalade jusqu'à 400 mg/j × 9 mois dans la SLA, 100 mg 2×/j dans le CIS/SEP, 200 mg/j dans Parkinson (FS-1) et Huntington, et schéma hospitalier de 5 j (charge 200 mg puis 100 mg/12 h × 4 j) dans EMPHASIS (AVC aigu). Toute discussion relève d'un médecin.",
  "dose_form_en": "Prescription oral formulations (immediate- or extended-release capsules/tablets; IV formulations exist for inpatient use). No regimen is approved or recommended for longevity. Observed trial regimens (descriptive only, NOT dosing advice): 200 mg/d or 400 mg/d for 24 mo in MADE (mild AD; 400 mg/d poorly tolerated, 28.8% completion), escalating up to 400 mg/d for 9 mo in ALS, 100 mg twice daily in CIS/MS, 200 mg/d in early PD (FS-1) and HD, and a 5-day acute inpatient regimen (200 mg load then 100 mg q12h × 4 d) in EMPHASIS (acute ischemic stroke). Discuss strictly with a physician.",
  "safety_fr": "Risque chronique défavorable : hépatotoxicité idiosyncrasique (DILI) estimée à ~1:1 000–2 400 nouvelles prescriptions (Drug Saf 2025, PMID 39317916), très supérieure à la doxycycline (~1:40 000–170 000) ou aux statines (~1:10 000–50 000). Risques graves propres : hépatite auto-immune, syndrome lupique, réaction de maladie sérique, DRESS/SJS parfois fatal, hyperpigmentation cumulative souvent persistante (peau, ongles, sclères, dents, thyroïde, os), vertiges vestibulaires et hypertension intracrânienne bénigne. Contre-indications : hypersensibilité aux cyclines, grossesse, enfants <8 ans ; éviter les rétinoïdes oraux (isotrétinoïne). L'usage antibiotique chronique expose à dysbiose, C. difficile et antibiorésistance. Suivi médical : NFS, bilan hépatique, DFGe/créatinine et ANA si signes auto-immuns.",
  "safety_en": "Unfavorable chronic safety profile: estimated idiosyncratic DILI risk of ~1:1,000–2,400 new prescriptions (Drug Saf 2025, PMID 39317916)—far higher than doxycycline (~1:40,000–170,000) or statins (~1:10,000–50,000). Distinctive severe risks: autoimmune hepatitis, drug-induced lupus, serum sickness-like reaction, potentially fatal DRESS/SJS, cumulative/persistent hyperpigmentation (skin, nails, sclera, teeth, thyroid, bone), vestibular dizziness, and pseudotumor cerebri. Contraindications/warnings: tetracycline hypersensitivity, pregnancy, children <8 yr, and avoid co-use with oral retinoids (e.g., isotretinoin). Chronic antibiotic use also risks dysbiosis, C. difficile, and antimicrobial resistance. Monitoring discussed for Rx use: CBC, LFTs (AST/ALT, bilirubin), renal panel (eGFR/creatinine), and ANA if autoimmune symptoms emerge.",
  "human_evidence_fr": "Aucun ECR de longévité humaine. Les essais chroniques neurodégénératifs sont négatifs ou délétères : Alzheimer léger MADE (JAMA Neurol 2020, n=544, 24 mois) sans effet cognitif (Δ sMMSE +0,1 pt ; P=0,90) ni fonctionnel (BADLS P=0,57) ; SLA phase III (Lancet Neurol 2007, n=412, 9 mois) aggravation accélérée (ALSFRS-R −1,30 vs −1,04/mois ; P=0,005 ; HR mortalité 1,32) ; CIS/SEP (NEJM 2017, n=142) positif à 6 mois mais non maintenu à 24 mois (P=0,06) ; Parkinson FS-1 (Neurology 2006, n=200) test de futilité sans phase III (23 % d'arrêt à 18 mois). À l'inverse, EMPHASIS (Lancet 2026, n=1 724) améliore le pronostic à 90 j après AVC ischémique aigu (mRS 0–1 : 52,6 % vs 47,4 % ; aRR 1,11 ; P=0,0061) sur 5 j seulement. La méta-analyse IJMS 2023 (32 ECR) note un signal adjuvant en schizophrénie, sans portée géroprotectrice.",
  "human_evidence_en": "No human longevity RCTs exist. Landmark chronic neurodegeneration trials were negative or harmful: mild AD MADE (JAMA Neurol 2020, n=544, 24 mo) showed no benefit on sMMSE (diff +0.1 pt; P=0.90) or BADLS (P=0.57); ALS phase III (Lancet Neurol 2007, n=412, 9 mo) accelerated decline (ALSFRS-R −1.30 vs −1.04/mo; P=0.005; mortality HR 1.32); CIS/MS (NEJM 2017, n=142) lowered 6-mo conversion but lost significance by 24 mo (P=0.06); early PD FS-1 (Neurology 2006, n=200) was a futility screen without phase III follow-through (23% discontinuation at 18 mo). By contrast, EMPHASIS (Lancet 2026, n=1,724) showed 90-d functional benefit in acute ischemic stroke (mRS 0–1: 52.6% vs 47.4%; aRR 1.11; P=0.0061) over 5 days only. Meta-analysis (IJMS 2023, 32 RCTs) notes adjunctive signals in schizophrenia, not healthy aging.",
  "pk_liver_fr": "Absorption orale élevée (~90–100 %), peu modifiée par les repas ou produits laitiers (Tmax retardé ~1 h). Forte lipophilie avec large diffusion tissulaire et dans le LCR ; liaison protéique ~70–75 %. Demi-vie sérique ~11–22 h (moyenne ~15 h) chez l'adulte sain, 11–16 h en insuffisance hépatique, et prolongée jusqu'à 18–69 h en insuffisance rénale sévère (risque d'accumulation). Élimination mixte rénale et biliaire/fécale. Le risque hépatique dominant est idiosyncrasique/immuno-allergique (DILI et hépatite auto-immune pouvant mener à l'insuffisance hépatique aiguë), imposant l'arrêt immédiat devant tout ictère, élévation des transaminases ou éruption fébrile.",
  "pk_liver_en": "High oral absorption (~90–100%), minimally affected in extent by food or dairy (Tmax delayed ~1 h). High lipophilicity drives broad tissue and CSF distribution; plasma protein binding is ~70–75%. Serum elimination half-life averages ~15 h (range 11–22 h) in healthy adults, 11–16 h in hepatic dysfunction, and is prolonged to 18–69 h in severe renal impairment, increasing accumulation risk. Cleared via both renal and biliary/fecal routes. Clinically, the dominant hepatic hazard is idiosyncratic/immune-mediated injury (DILI and autoimmune hepatitis, occasionally progressing to acute liver failure), requiring immediate discontinuation if jaundice, transaminase elevation, or febrile rash occurs.",
  "pmids": [
    "30479271",
    "31738372",
    "17980667",
    "28564557",
    "41628627",
    "16481597",
    "36982324",
    "39317916"
  ],
  "refs": [
    {
      "label": "EMPHASIS Acute Stroke RCT — Lancet 2026 (Lu et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41628627/"
    },
    {
      "label": "MADE Mild AD RCT — JAMA Neurol 2020 (Howard et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31738372/"
    },
    {
      "label": "ALS Phase III RCT — Lancet Neurol 2007 (Gordon et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17980667/"
    },
    {
      "label": "CIS/MS RCT — N Engl J Med 2017 (Metz et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28564557/"
    },
    {
      "label": "32-RCT Neuro/Psych Meta-Analysis — IJMS 2023 (Panizzutti et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36982324/"
    },
    {
      "label": "Prescription DILI Incidence — Drug Saf 2025 (Chen et al.)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39317916/"
    }
  ]
}
```