<!-- task_key=generics_evidence_audit:sulfasalazine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Sulfasalazine — Translational Longevity & Clinical Audit (Rx-Only)

**Verdict: `TIER_3`** | **Category: `inflammation`** | **Prescription Status: `rx: true`**
*Doctor-discussion summary ONLY — never personal dosing or self-medication advice.*

## 1. Classification & Clinical Role
Sulfasalazine is an off-patent conventional synthetic DMARD (csDMARD) and aminosalicylate prodrug approved for ulcerative colitis (UC), rheumatoid arthritis (RA), and select juvenile idiopathic arthritis subtypes. Colonic bacterial azoreductases cleave it into locally active 5-ASA and systemically absorbed sulfapyridine. While efficacy in active RA is established, **zero human longevity, healthspan, or primary cardiovascular outcome trials (CVOTs) exist**. Dose-dependent and idiosyncratic toxicities confine use strictly to approved inflammatory diseases under physician monitoring.

## 2. Landmark Human RCTs & Meta-Analyses
- **Active RA — Cochrane Review (PMID 10796400):** Across 6 trials (*n* = 468), sulfasalazine improved tender/swollen joints (SMD -0.49), pain (-0.42), and ESR (-17.6 mm) vs placebo; ADR withdrawals increased (OR = 3.0), while placebo had 4x higher lack-of-efficacy discontinuation.
- **Triple Therapy — CSP 551 RACAT RCT (PMID 23755969, NCT00405275):** In 353 RA patients active despite methotrexate (48 weeks, double-blind), adding sulfasalazine + hydroxychloroquine was noninferior to etanercept + methotrexate (ΔDAS28 -2.1 vs -2.3, *P* = 0.26; upper 95% CI 0.41 < 0.6 margin, *P* = 0.002), without significant differences in radiographic progression or major AEs.
- **2026 RA Positioning (PMID 42720931):** *JAMA* 2026 positions sulfasalazine (or leflunomide) as a first-line option when methotrexate is contraindicated.
- **Ankylosing Spondylitis — Cochrane Update (PMID 25427435):** Insufficient benefit on back pain (MD -2.96 mm, 95% CI -6.33 to 0.41; 6 trials) with higher ADR withdrawals (RR 1.50, 95% CI 1.04-2.15; 11 trials).

## 3. Longevity, CVOT & Geroscience Gap
- **Cardiovascular Outcomes (PMID 42920274):** A 2026 *Rheumatology (Oxford)* review concludes human ASCVD evidence for sulfasalazine is **limited and observational**, with no prospective CVOT (unlike colchicine in secondary prevention).
- **Sarcopenia Repurposing (PMID 40902806):** Screening identified sulfasalazine as a PHF20-YY1 inhibitor (IC50 = 24 µM) preserving muscle in mouse atrophy models and correlating with higher total psoas index (TPI) in retrospective IBD imaging. No prospective human sarcopenia RCT exists.
- **System xc- / Ferroptosis Liability:** Systemic cystine/glutamate antiporter inhibition carries neuro/oxidative trade-offs unsuitable for healthy-aging prophylaxis.

## 4. Observed Label & Trial Regimens (Descriptive Only)
FDA/DailyMed Azulfidine labeling (500 mg immediate-release or enteric-coated EN-tabs swallowed whole after meals):
- **Adult UC (label):** 3-4 g/day divided (induction); 2 g/day divided (maintenance).
- **Adult RA (label):** Start 500 mg/day, titrate weekly to 2-3 g/day (FDA max 3 g/day; 2-4 g/day cited in PMID 42720931).
- **Off-label longevity:** None validated or recommended.

## 5. Pharmacokinetics & *NAT2* Pharmacogenetics
Parent drug absorption is <15%; sulfapyridine (~60% bioavailable) undergoes hepatic *NAT2* N-acetylation (half-life ~14.8 h in slow vs ~10.4 h in rapid acetylators; ~60% Caucasian prevalence of slow phenotype). In a 9-cohort meta-analysis (*n* = 1,077, PMID 32107440), *NAT2* slow acetylators had higher overall ADRs (OR 3.37, 95% CI 1.43-7.93), discontinuations (OR 2.89, 1.72-4.86), and dose-related ADRs (OR 5.20, 2.44-11.08), matching the 2026 IBD ADR review (PMID 43238261).

## 6. Contraindications & Mandatory Lab Monitoring
- **Contraindications:** Sulfasalazine, sulfonamide, or salicylate hypersensitivity; intestinal/urinary obstruction; porphyria; age <2 years (standard label).
- **Serious Risks:** Agranulocytosis/myelosuppression, hepatotoxicity, crystalluria/nephritis (rare early lupus-like class IV glomerulonephritis after ~21 g cumulative exposure, PMID 43121558), DRESS syndrome (4 EV and 5 RegiSCAR cases in PMID 43179555, all younger females with arthritic disease; dataset fatality 3.6-4.2%), folate depletion, reversible oligospermia.
- **Label Monitoring:** CBC with differential and LFTs at baseline, every 2 weeks (months 1-3), monthly (months 4-6), then every 3 months; periodic eGFR/renal function, urinalysis, and hydration. Serum sulfapyridine >50 µg/mL correlates with toxicity.

```json
{
  "id": "sulfasalazine",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Sulfasalazine",
  "name_en": "Sulfasalazine",
  "subtitle_fr": "Médicament Rx · csDMARD anti-inflammatoire (discussion médicale uniquement)",
  "subtitle_en": "Rx-only · Anti-inflammatory csDMARD (doctor discussion only)",
  "verdict_fr": "Tier 3 — Efficacité démontrée en polyarthrite rhumatoïde, mais aucun essai humain de longévité ni de prévention CV ; toxicité sulfapyridine/NAT2 significative. Hors-AMM non recommandé pour le vieillissement.",
  "verdict_en": "Tier 3 — Established efficacy in rheumatoid arthritis, but zero human longevity trials or CVOTs; substantial sulfapyridine/NAT2 toxicity burden. Not supported off-label for healthy aging.",
  "profile_fr": "La sulfasalazine est un promédicament générique sur ordonnance (aminosalicylate / csDMARD) approuvé dans la rectocolite hémorragique (RCH), la polyarthrite rhumatoïde (PR) et certaines arthrites juvéniles idiopathiques. Son clivage colique libère du 5-ASA (action locale anti-inflammatoire) et de la sulfapyridine (activité systémique et toxicité). En géroscience, elle est explorée pour l'inhibition du transporteur cystine/glutamate (système xc⁻/xCT), la modulation NF-κB/ferroptose et le blocage PHF20–YY1 dans la sarcopénie (PMID 40902806). Résumé réservé à la discussion médicale, sans recommandation hors-AMM.",
  "profile_en": "Sulfasalazine is an off-patent Rx prodrug (aminosalicylate/csDMARD) approved for ulcerative colitis (UC), rheumatoid arthritis (RA), and select juvenile idiopathic arthritis subtypes. Colonic bacterial cleavage yields locally active 5-ASA and systemically absorbed sulfapyridine (driving DMARD activity and most dose-related toxicity). In geroscience, exploratory interest centers on NF-κB suppression, System xc⁻ (xCT)/ferroptosis modulation, and PHF20–YY1 inhibition in sarcopenia (PMID 40902806). Strictly a doctor-discussion summary; not supported for off-label longevity use.",
  "dose_form_fr": "Comprimés oraux de 500 mg (standards ou gastrorésistants/EN-tabs), avalés entiers après les repas selon les notices officielles (FDA/DailyMed). Schémas observés dans les essais et AMM (information descriptive uniquement, aucun conseil de posologie personnelle) : dans la RCH adulte, 3–4 g/j en prises réparties en phase d'attaque puis 2 g/j en entretien ; dans la PR adulte, titration progressive à partir de 500 mg/j jusqu'à 2–3 g/j (max 3 g/j sur l'étiquette FDA ; fourchette 2–4 g/j citée dans la revue JAMA 2026, PMID 42720931). L'utilisation hors-AMM en longévité n'a aucun schéma validé.",
  "dose_form_en": "Oral 500 mg tablets (immediate-release or enteric-coated EN-tabs), swallowed whole after meals per FDA/DailyMed labeling. Observed label and trial regimens (descriptive only — NOT personal dosing advice): adult UC uses 3–4 g/day divided for induction and 2 g/day for maintenance; adult RA initiates at 500 mg/day with weekly titration to 2–3 g/day (FDA label max 3 g/day; 2–4 g/day range cited in the 2026 JAMA RA review, PMID 42720931). No dosing regimen is validated or established for healthy aging, primary cardiovascular prevention, or off-label longevity use.",
  "safety_fr": "Contre-indications (notice FDA/DailyMed) : hypersensibilité aux sulfamides, salicylés ou sulfasalazine, occlusion intestinale ou urinaire, porphyrie ; restriction pédiatrique (<2 ans). Effets majeurs : toxicité dose-dépendante de la sulfapyridine (nausées, céphalées, cytopénies), agranulocytose/myélosuppression, hépatotoxicité, cristallurie/néphrite (rares glomérulonéphrites lupiques sévères précoces), syndrome DRESS potentiellement fatal (PMID 43179555), malabsorption des folates et oligospermie réversible. Surveillance biologique recommandée : NFS/plaquettes avec formule et bilan hépatique avant initiation, toutes les 2 semaines (mois 1–3), mensuels (mois 4–6), puis tous les 3 mois ; créatinine/eGFR, bandelette urinaire et hydratation régulière ; sulfapyridinémie >50 µg/mL corrélée à la toxicité.",
  "safety_en": "Contraindications (FDA/DailyMed label): hypersensitivity to sulfasalazine, sulfonamides, or salicylates; intestinal or urinary obstruction; porphyria; pediatric restriction (<2 years). Key risks: dose-dependent sulfapyridine ADRs (GI intolerance, headache, rash), agranulocytosis/myelosuppression, hepatotoxicity, crystalluria/nephritis (including rare early lupus-like glomerulonephritis), potentially fatal DRESS syndrome (PMID 43179555), folate depletion, and reversible male oligospermia. Recommended monitoring: CBC with differential and LFTs at baseline, every 2 weeks for months 1–3, monthly for months 4–6, and every 3 months thereafter; periodic eGFR/renal function, urinalysis, and hydration; serum sulfapyridine >50 µg/mL correlates with increased toxicity.",
  "human_evidence_fr": "En PR active, la méta-analyse Cochrane (6 essais, n=468, PMID 10796400) montre un bénéfice significatif vs placebo sur les articulations douloureuses/gonflées (SMD −0,49), la douleur (−0,42) et la VS (−17,6 mm), mais plus d'arrêts pour effets indésirables (OR 3,0). Dans l'essai randomisé en double aveugle RACAT (n=353, 48 semaines, PMID 23755969), la trithérapie méthotrexate + sulfasalazine + hydroxychloroquine était non inférieure à étanercept + méthotrexate (ΔDAS28 −2,1 vs −2,3 ; p=0,002). En spondylarthrite ankylosante (Cochrane, PMID 25427435), l'effet sur la douleur rachidienne est non significatif (MD −2,96 mm) avec plus d'arrêts toxiques (RR 1,50). Aucun essai CVOT ni de longévité humaine : la revue 2026 (PMID 42920274) juge les données ASCVD limitées et observationnelles. Sarcopénie : signal préclinique et rétrospectif uniquement (PMID 40902806).",
  "human_evidence_en": "In active RA, the Cochrane meta-analysis (6 trials, n=468, PMID 10796400) showed significant improvement over placebo in tender/swollen joint scores (SMD −0.49), pain (−0.42), and ESR (−17.6 mm), alongside higher ADR withdrawals (OR 3.0). In the double-blind RACAT RCT (n=353, 48 weeks, PMID 23755969), triple therapy (methotrexate + sulfasalazine + hydroxychloroquine) was noninferior to etanercept + methotrexate (ΔDAS28 −2.1 vs −2.3; P=0.002). In ankylosing spondylitis (Cochrane, PMID 25427435), back pain relief was nonsignificant (MD −2.96 mm) with increased ADR withdrawals (RR 1.50). Zero human longevity RCTs or CVOTs exist; a 2026 review (PMID 42920274) notes ASCVD evidence is limited and observational. Sarcopenia data remain preclinical plus retrospective IBD imaging (PMID 40902806).",
  "pk_liver_fr": "Absorption systémique faible de la sulfasalazine intacte (<15 %). Les azoréductases bactériennes coliques la clivent en acide 5-aminosalicylique (5-ASA, faiblement absorbé, action muqueuse locale) et en sulfapyridine (SP, biodisponibilité ~60 %), éliminée après N-acétylation hépatique polymorphe par NAT2, hydroxylation et glucuronoconjugaison rénale. Environ 60 % des sujets caucasiens sont acétyleurs lents : demi-vie de la SP prolongée (~14,8 h vs ~10,4 h chez les rapides) et exposition systémique accrue. Une méta-analyse (9 cohortes, n=1 077, PMID 32107440) associe le statut NAT2 lent à plus d'effets indésirables globaux (OR 3,37), d'arrêts (OR 2,89) et de toxicités dose-dépendantes (OR 5,20). Prudence en insuffisance hépatique ou rénale ; le génotypage NAT2 aide parfois à anticiper l'intolérance.",
  "pk_liver_en": "Intact oral sulfasalazine has low systemic absorption (<15%). Colonic bacterial azoreductases cleave it into locally acting 5-aminosalicylic acid (5-ASA, minimally absorbed) and sulfapyridine (SP, ~60% absorbed). Hepatic clearance of SP relies on polymorphic N-acetyltransferase 2 (NAT2) N-acetylation, hydroxylation, and glucuronidation prior to renal excretion. Roughly 60% of Caucasian patients are NAT2 slow acetylators, experiencing prolonged SP half-life (~14.8 h vs ~10.4 h in rapid acetylators) and higher systemic exposure. A meta-analysis (9 cohorts, n=1,077, PMID 32107440) found slow acetylators face increased overall ADRs (OR 3.37), ADR discontinuations (OR 2.89), and dose-related ADRs (OR 5.20). Caution is warranted in hepatic or renal impairment; NAT2 genotyping may help anticipate toxicity.",
  "pmids": [
    "10796400",
    "23755969",
    "25427435",
    "42920274",
    "42720931",
    "40902806",
    "32107440",
    "43179555"
  ],
  "refs": [
    {
      "label": "DailyMed — Azulfidine (Sulfasalazine) FDA Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a5a23c68-f5bd-42dd-b72c-0641659bae46"
    },
    {
      "label": "PubMed — Cochrane RA Review (PMID 10796400)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10796400/"
    },
    {
      "label": "PubMed — RACAT RCT, NEJM 2013 (PMID 23755969)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23755969/"
    },
    {
      "label": "PubMed — RMD Cardioprotection Review 2026 (PMID 42920274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42920274/"
    },
    {
      "label": "PubMed — NAT2 ADR Meta-Analysis 2020 (PMID 32107440)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32107440/"
    },
    {
      "label": "PubMed — Sarcopenia PHF20-YY1 Study 2025 (PMID 40902806)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40902806/"
    }
  ]
}
```