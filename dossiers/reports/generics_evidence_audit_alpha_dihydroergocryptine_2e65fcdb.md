<!-- task_key=generics_evidence_audit:alpha_dihydroergocryptine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Alpha-Dihydroergocryptine (`alpha_dihydroergocryptine`) — TIER_4

**Scope:** Doctor-discussion summary only (`rx: true`); NO personal dosing advice. Off-label longevity use is **not supported**.

### 1. Pharmacology & Regulatory Status
Alpha-dihydroergocryptine (α-DHEC; European brands *Almirid*, *Cripar*, *Vasobral* with caffeine) is a hydrogenated ergot D2/D1 agonist (striatal D1 Ki 35.4 nM vs pergolide 447 nM; PMID 14523624), **not FDA-approved** standalone in the US.
- **EMA 2008 (`CHMP/319054/08`):** Valve-fibrosis incidence with α-DHEC could not be quantified or excluded; CHMP mandated **contraindication in pre-existing valve disease** and high-dose long-term fibrosis warnings.
- **EMA 2013 (`EMEA/H/A-31/1325`):** Stopped prescribing **dihydroergocryptine/caffeine** for chronic elderly cognitive/neurosensorial impairment (excl. Alzheimer's/dementias) and ancillary vascular uses due to fibrosis/ergotism risks vs weak benefit.

### 2. Human Trials & Observed Regimens (Zero Longevity RCTs)
No human RCT tests mortality, healthspan, biological aging, or frailty.
- **De novo PD (PMID 10877152):** DB placebo RCT (n=123), stopped early for UPDRS gain (ITT P=0.019; PP P=0.001); GI AEs commonest.
- **Adjunct PD (PMID 9925236, 1903079, 15553103):** n=68, 3 mo (observed up to 60 mg/d vs lisuride 1.2 mg/d): UPDRS-IV improved (P<0.01; AEs 25% vs 67%). n=20, 6 mo (mean ~40 mg/d, range 15–60 mg/d): motor gain. PASS (n=294, 6 mo): ≤1% dyskinesia/psychosis/CV AEs (passive design misses late fibrosis).
- **DAT pilot (PMID 15254792):** n=25 (16 completed, 52 wk; mean 101 mg/d vs L-dopa 369 mg/d): putamen decline 7.3% vs 16.2% (**p=0.16, NS**).
- **Migraine (PMID 11279920, 11332869, 40978493):** n=135, 6 mo (10 mg BID vs flunarizine 5 mg QD): ≥50% responders 51% vs 49% (reduction 64% vs 51%). Crossover vs propranolol 40 mg BID (n=40): similar. 2025 NMA (44 trials, n=4,612): single-trial basis requiring larger RCTs.
- **Cognition (PMID 1526697, 10796534):** Dated n=52, 3-mo RCT (mild senile psycho-organic syndrome): small memory gain. Cochrane 2000 **Hydergine** review (mixed ergoloids, not α-DHEC alone; global OR 3.78, 95% CI 2.72–5.27) noted methodological limits and uncertain Alzheimer's efficacy.

### 3. PK, Hepatic Clearance & CYP3A4
- **Mass-balance (PMID 11862290):** 20 mg oral (n=6): Tmax ~3 h, low bioavailability, **82.8% fecal vs 3.0% urine**, t1/2 **4.75–23.9 h** (~25 h). BP dropped within 8 h.
- **CYP3A4 DDI (PMID 11197065, 11503008):** CYP3A4-cleared. Erythromycin (500 mg TID) × 10 mg α-DHEC: **Cmax ×9.5** (CI 6.5–13.9), **AUC ×16.5** (CI 8.7–31.5).
- **Hepatic/other (PMID 11270804, 11479396, 10965414):** Cirrhosis (n=10 vs 8) doubled Cmax (×2.04) and AUC (×2.11). L-dopa AUC −17.5%; digoxin unchanged.

### 4. Safety, Contraindications & Monitoring
- **Fibrosis/valves:** Histologically confirmed **pleuropulmonary fibrosis** at 45 mg/d × 2 yr (67M, PMID 10770528). *Prescrire* (PMID 24600729) flags valve surveillance.
- **Sleep/endocrine:** PD survey (n=2,952; PMID 12784269): sudden sleep attacks across DA agonists incl. α-DHEC (OR 2.9; 5.3% mono, 7.3% +L-dopa). Lowers prolactin (PMID 8213227).
- **Contraindications:** Pre-existing valvulopathy, fibrosis history, severe hepatic failure, pregnancy/lactation, ergot allergy, strong CYP3A4 inhibitors.
- **Monitoring:** Baseline/periodic echo; chest X-ray/PFT if dyspnea/cough; **eGFR/creatinine**, ESR/CRP; LFTs (AST/ALT, bilirubin); orthostatic BP/ECG; Epworth scale (HbA1c/lipids/K+ are routine non-specific labs).

### 5. Verdict — TIER_4
Zero longevity/mortality RCTs, obsolete indications superseded by non-ergot drugs, fibrosis risk, 16.5× CYP3A4 spikes, no FDA approval, and EMA 2008/2013 restrictions warrant **TIER_4**.

```json
{
  "id": "alpha_dihydroergocryptine",
  "tier": 4,
  "category": "brain",
  "rx": true,
  "name_fr": "Alpha-dihydroergocryptine",
  "name_en": "Alpha-Dihydroergocryptine",
  "subtitle_fr": "Agoniste dopaminergique dérivé de l'ergot — Risque fibrotique & restriction EMA",
  "subtitle_en": "Ergot-derived dopamine agonist — Fibrosis risk & EMA restrictions",
  "verdict_fr": "TIER 4 — Défavorable en longévité (risques fibrotiques/CYP3A4, zéro RCT mortalité, restreint EMA)",
  "verdict_en": "TIER 4 — Unfavorable for longevity (fibrosis/CYP3A4 risks, zero mortality RCTs, EMA-restricted)",
  "profile_fr": "Dérivé hydrogéné de l'ergot de seigle (DHEC, agoniste D2/D1, affinité D1 Ki = 35,4 nM dans le striatum humain ; PMID 14523624), historiquement commercialisé en Europe sur ordonnance (Almirid, Cripar ; et associé à la caféine dans Vasobral). Non approuvé par la FDA aux États-Unis comme principe actif isolé. Aucun essai humain ne teste un bénéfice de longévité, de mortalité ou de géroprotection. L'EMA (2013) a retiré l'association DHEC/caféine des indications cognitives et neurosensorielles chroniques du sujet âgé (hors Alzheimer/démences) en raison d'un rapport bénéfice-risque défavorable (fibrose, ergotisme).",
  "profile_en": "Hydrogenated rye ergot alkaloid (DHEC; D2/D1 dopamine agonist, human striatal D1 Ki = 35.4 nM; PMID 14523624), historically prescribed in parts of Europe (Almirid, Cripar; or combined with caffeine as Vasobral). Not FDA-approved in the United States as a standalone drug. No human trial tests longevity, mortality, or geroprotective endpoints. In 2013, the EMA stopped prescribing of DHEC/caffeine for chronic pathological cognitive and neurosensorial impairment in the elderly (excluding Alzheimer's/other dementias) due to unfavorable benefit-risk (fibrosis, ergotism).",
  "dose_form_fr": "Usage strictement sur ordonnance et à discuter avec un médecin — AUCUNE posologie personnelle. Schémas observés uniquement dans les essais publiés (comprimés/gélules oraux de mésylate d'α-DHEC) : maladie de Parkinson débutante ou associée à la L-dopa : titration lente jusqu'à 15–60 mg/j (jusqu'à ~101 mg/j en moyenne dans une étude pilote SPECT de 52 semaines ; PMID 1903079, 9925236, 15254792) ; prophylaxie de la migraine : 10 mg deux fois/j pendant 6 mois (PMID 11279920). Les RCP européens historiques mentionnent une titration progressive jusqu'à 120 mg/j max selon la tolérance (hors protocole longévité, non validé).",
  "dose_form_en": "Prescription-only, doctor-discussion context — NO personal dosing advice. Regimens strictly as observed in published trials (oral α-DHEC mesylate tablets/capsules): Parkinson's disease (adjunct/early): gradual titration across 15–60 mg/day (mean ~101 mg/day in a 52-week SPECT pilot; PMID 1903079, 9925236, 15254792); migraine prophylaxis: 10 mg twice daily for 6 months (PMID 11279920). Historical European SmPCs describe slow upward titration up to 120 mg/day maximum per response and tolerability (no validated longevity regimen exists).",
  "safety_fr": "Risque de classe majeur de fibrose (pleuropulmonaire histologiquement prouvée après 45 mg/j × 2 ans, PMID 10770528 ; fibrose rétropéritonéale et valvulopathie cardiaque potentielle). L'EMA (2008) contre-indique l'α-DHEC en cas de valvulopathie préexistante et impose des mises en garde pour les doses élevées prolongées. Autres risques : hypotension orthostatique, attaques de sommeil brutales (OR 2,9 pour les agonistes D2 ; PMID 12784269), nausées, vertiges, hallucinations, dyskinésies. Contre-indications : antécédents de fibrose, valvulopathie, insuffisance hépatique sévère, grossesse/allaitement, inhibiteurs puissants du CYP3A4. Suivi médical évoqué : échocardiographie, radiographie/EFR pulmonaire si symptômes, bilan hépatique, eGFR/créatinine, TA couché/debout, échelle d'Epworth (prolactine abaissée ; HbA1c/lipides/K+ usuels).",
  "safety_en": "Serious ergot-class fibrosis risk: histologically confirmed pleuropulmonary fibrosis after 45 mg/day for 2 years (PMID 10770528), plus potential retroperitoneal and cardiac valve fibrosis. EMA (2008) contraindicates α-DHEC in pre-existing valvulopathy and requires long-term high-dose fibrosis warnings. Other risks: orthostatic hypotension, sudden sleep attacks (DA agonist OR 2.9; PMID 12784269), nausea, dizziness, hallucinations, dyskinesias. Contraindications: fibrosis history, valvular disease, severe hepatic failure, pregnancy/lactation, strong CYP3A4 inhibitors. Clinical monitoring discussed with a physician: echocardiography, chest X-ray/PFT if symptomatic, LFTs, eGFR/creatinine, supine/standing BP, Epworth scale (prolactin suppressed; routine HbA1c/lipids/K+ in older adults).",
  "human_evidence_fr": "Aucun RCT de mortalité, de durée de vie en bonne santé ou de vieillissement biologique. Preuves humaines limitées à des indications symptomatiques ciblées : (1) Parkinson de novo (n=123, arrêt à l'analyse intermédiaire) : score UPDRS amélioré vs placebo (ITT P=0,019 ; PP P=0,001 ; PMID 10877152). (2) Parkinson sous L-dopa (n=68, 3 mois) : complications motrices UPDRS-IV réduites vs lisuride (P<0,01 ; EI 25 % vs 67 % ; PMID 9925236). (3) Migraine sans aura (n=135, 6 mois) : taux de répondeurs ≥50 % de 51 % vs 49 % pour flunarizine (PMID 11279920) ; une méta-analyse en réseau 2025 souligne des preuves reposant surtout sur des études isolées (PMID 40978493). (4) Syndrome psycho-organique sénile léger (n=52, 3 mois) : petit signal mnésique obsolète (PMID 1526697), insuffisant face au retrait EMA 2013.",
  "human_evidence_en": "Zero human RCTs on mortality, healthspan, or biological aging. Human trials are confined to targeted symptomatic indications: (1) De novo Parkinson's (n=123, stopped early at interim): UPDRS total score improved vs placebo (ITT P=0.019; PP P=0.001; PMID 10877152). (2) L-dopa-treated Parkinson's (n=68, 3 mo): superior UPDRS-IV motor complication reduction vs lisuride (P<0.01; AEs 25% vs 67%; PMID 9925236). (3) Migraine without aura (n=135, 6 mo): ≥50% responder rate 51% vs 49% for flunarizine (PMID 11279920); a 2025 network meta-analysis notes evidence relies largely on single studies (PMID 40978493). (4) Mild senile psycho-organic syndrome (n=52, 3 mo): dated small memory signal (PMID 1526697), outweighed by EMA's 2013 restriction.",
  "pk_liver_fr": "Biodisponibilité orale faible par fort effet de premier passage hépatique (Tmax ≈ 3 h, radioactivité totale 82,8 % fécale et 3,0 % urinaire ; demi-vie d'élimination 4,75–23,9 h, jusqu'à ~25 h ; baisse tensionnelle dans les 8 h ; PMID 11862290). Métabolisme oxydatif quasi exclusivement via CYP3A4 (PMID 11197065). Interaction majeure : l'érythromycine (inhibiteur CYP3A4) multiplie Cmax ×9,5 (IC95 % 6,5–13,9) et l'ASC ×16,5 (IC95 % 8,7–31,5 ; PMID 11503008). En cirrhose stable (n=10 vs n=8 témoins), Cmax et ASC0-∞ doublent (×2,04 et ×2,11 ; PMID 11270804), reflet d'une clairance présystémique réduite (non rénale). Réduction modeste de l'ASC de L-dopa (−17,5 % ; PMID 11479396) ; pas d'interaction avec la digoxine.",
  "pk_liver_en": "Low oral bioavailability from extensive hepatic first-pass metabolism (Tmax ~3 h; 82.8% fecal vs 3.0% urinary recovery; terminal elimination half-life 4.75–23.9 h, cited up to ~25 h; significant BP drop within 8 h; PMID 11862290). Oxidative clearance is mediated primarily by CYP3A4 (PMID 11197065). Major DDI: erythromycin (CYP3A4 inhibitor) increases Cmax 9.5-fold (95% CI 6.5–13.9) and AUC 16.5-fold (95% CI 8.7–31.5; PMID 11503008). In stable cirrhosis (n=10 vs n=8 controls), Cmax and AUC0-∞ roughly double (2.04× and 2.11×; PMID 11270804) due to reduced pre-systemic hepatic extraction rather than renal impairment. Mild L-dopa AUC decrease (−17.5%; PMID 11479396); no digoxin PK interaction.",
  "pmids": [
    "10877152",
    "9925236",
    "11279920",
    "1526697",
    "11862290",
    "11503008",
    "11270804",
    "10770528"
  ],
  "refs": [
    {
      "label": "Bergamasco et al. (2000) — De novo PD RCT (PubMed 10877152)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10877152/"
    },
    {
      "label": "Bussone et al. (1999) — Migraine RCT vs flunarizine (PubMed 11279920)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11279920/"
    },
    {
      "label": "de Mey et al. (2001) — CYP3A4 / erythromycin DDI (PubMed 11503008)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11503008/"
    },
    {
      "label": "Oechsner et al. (2000) — Pleural fibrosis case (PubMed 10770528)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10770528/"
    },
    {
      "label": "EMA (2008) — Ergot-derived dopamine agonists referral",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/ergot-derived-dopamine-agonists"
    },
    {
      "label": "EMA (2013) — Ergot derivatives Article 31 referral",
      "url": "https://www.ema.europa.eu/en/medicines/human/referrals/ergot-derivatives"
    }
  ]
}
```