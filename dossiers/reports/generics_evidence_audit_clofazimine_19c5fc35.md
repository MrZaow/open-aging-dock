<!-- task_key=generics_evidence_audit:clofazimine | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clofazimine — Translational Longevity & Clinical Evidence Audit

**Verdict:** `TIER_4` (Not supported for longevity; unfavorable benefit-risk profile)
**Status:** Prescription-only (`rx: true`), doctor-discussion summary ONLY — never personal dosing or self-medication advice. **Category:** `inflammation`.

## 1. Preclinical Rationale vs Human Reality
Clofazimine (formerly **Lamprene**, FDA NDA 019500) is an off-patent lipophilic riminophenazine dye approved only in multidrug therapy for **lepromatous leprosy**, and repurposed in specialized **MDR/pre-XDR tuberculosis** and **NTM** protocols. Exploratory geroscience interest rests strictly on two preclinical pathways:
- **Kv1.3 blockade:** Inhibits effector-memory T-cell Kv1.3 channels, disrupting Ca2+ oscillations and NFAT/IL-2 transcription; blocked human T-cell skin-graft rejection in mice (*Ren et al., PLoS One 2008*, PMID `19104661`).
- **PPARγ / mitochondrial biogenesis:** Lowered huntingtin polyQ proteotoxicity in cell, zebrafish, and *C. elegans* models (*Li et al., EBioMedicine 2024*, PMID `38701619`).

**Zero human RCTs** evaluate clofazimine for aging, senescence, healthspan, frailty, or lifespan.

## 2. Human Clinical Trials (Non-Longevity Indications)
### Autoimmune & Inflammatory Trials
- **Cutaneous SLE (PMID `16200586`, 2005):** DB-RCT (`n=33`; observed regimen 100 mg/day vs chloroquine 250 mg/day × 6 mo). Remission 75% (12/16) vs 82.4% (14/17), NS in ITT; 5 severe lupus-flare dropouts vs 1 (`p=0.15`).
- **Crohn's monotherapy (PMID `2007362`, 1991):** RCT (`n=49`; 100 mg/day + steroids vs placebo + steroids). Remission 16/25 vs 12/24 (NS); 8-mo maintenance 12 vs 6 (NS).
- **Crohn's 2-yr combo (PMID `17570206`, 2007):** DB-RCT (`n=213`; clarithromycin 750 mg/d + rifabutin 450 mg/d + clofazimine 50 mg/d vs placebo). Wk-16 remission 66% vs 50% (`p=0.02`), but **no sustained benefit** at wk 52 (39% vs 56% relapse, `p=0.054`), wk 104 (26% vs 43%, `p=0.14`), or yr 3 (59% vs 50%, `p=0.54`).
- **Type 2 lepra reaction (PMID `26094723`, 2015):** DB-RCT (`n=20`; 100 mg TID × 12 wk + prednisolone taper vs pentoxifylline). Slow cutaneous improvement; no intergroup difference.

### Mycobacterial Trials & Meta-Analyses
- **MDR-TB RCT (PMID `25605283`, 2015):** `n=105` (100 mg/d × 21 mo vs control). Success 73.6% vs 53.8% (`p=0.035`); **94.3% skin discoloration** and **47.2% ichthyosis** in clofazimine arm only.
- **DR-TB meta-analysis (PMID `35792202`, 2023):** 8 studies (`n=3,219`). Completion RR 1.185 (`p=0.003`), RCT cure RR 1.251 (`p=0.023`); **no significant RCT reduction in all-cause mortality**.
- **endTB-Q Phase 3 (PMID `40683298`, 2025, NCT03896685):** Pre-XDR-TB (`n=324`; BDLC w/ 100 mg/d CFZ vs SOC). **Overall non-inferiority not shown** (wk 73 mITT 87% vs 89%; PP 88% vs 93%); grade ≥3 AEs 68% vs 73%.
- **Clo-Fast Phase 2c (PMID `40915311`, 2026, NCT04311502):** DS-TB (`n=104`; 3-mo regimen w/ 2-wk 300 mg/d loading + rifapentine vs 6-mo SOC). **Stopped early:** grade ≥3 AEs **45% (26/58) vs 16% (5/31)** (`p=0.002`); wk-65 unfavorable outcome **52% vs 27%** (`p=0.049`).

## 3. Pharmacokinetics, Liver & Access
- **Accumulation:** Massive adipose/macrophage sequestration yields an FDA-labeled half-life **≥70 days**. PopPK (`1,570` samples, `n=139`, PMID `32747933`): CL `11.5 L/h`, peripheral volume **`10,500 L`**, lower early exposure in women (higher body fat fraction).
- **Liver:** Per LiverTox (`NBK548537`), intrinsic monotherapy hepatotoxicity is low; ALT elevations/rare DILI occur mainly in multidrug TB therapy (pediatric PK PMID `39932891` also showed +0.02 ms QTc per 1 µg/L).
- **Access/Off-Label:** Both 50 mg and 100 mg Lamprene capsules are listed discontinued on Drugs@FDA NDA 019500; US access is restricted to the National Hansen's Disease Program (leprosy) or expanded-access IND (TB/NTM). Off-label for autoimmunity; unsupported for longevity.

## 4. Safety, Contraindications & Monitoring
- **Contraindications:** Hypersensitivity to clofazimine or excipients (including soybean/peanut-related oils in soft-gel capsules).
- **Major Harms:** Concentration-dependent **QTcF prolongation / torsades de pointes** (stop if QTcF ≥500 ms or arrhythmia), **crystal-storing enteropathy** (obstruction/fatal GI bleeding), and persistent **skin/ocular/fluid discoloration**.
- **Specialist Monitoring (when medically indicated):** Baseline/serial 12-lead ECG (QTcF), `K+`/`Mg2+`/`Ca2+`, AST/ALT/bilirubin, eGFR, albumin/GI assessment, and contextual `HbA1c`/lipids.

## 5. Verdict
Zero human longevity RCTs, inconclusive autoimmune data, non-inferiority missed in endTB-Q, early toxicity stop in Clo-Fast, ≥70-day tissue retention, QTcF/TdP risk, and crystal enteropathy make clofazimine definitively **`TIER_4`**.

```json
{
  "id": "clofazimine",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Clofazimine",
  "name_en": "Clofazimine",
  "subtitle_fr": "Antibiotique riminophénazine (lèpre / TB-MR) — aucun essai humain en longévité",
  "subtitle_en": "Riminophenazine antimycobacterial (leprosy / MDR-TB) — zero human longevity trials",
  "verdict_fr": "Niveau 4 — Déconseillé en longévité (balance bénéfice-risque défavorable)",
  "verdict_en": "Tier 4 — Not supported for longevity (unfavorable benefit-risk profile)",
  "profile_fr": "La clofazimine (anciennement Lamprene) est un colorant lipophile riminophénazine approuvé uniquement dans la lèpre lépromateuse en polychimiothérapie, et utilisé en protocoles spécialisés pour la tuberculose multirésistante (TB-MR/pré-XDR) et certaines mycobactéries non tuberculeuses. Son intérêt exploratoire en géroscience repose uniquement sur des données précliniques : blocage sélectif du canal potassique Kv1.3 des lymphocytes T mémoires effecteurs (modèles in vitro et murin, PMID 19104661) et activation de PPARγ stimulant la biogenèse mitochondriale dans des modèles cellulaires, poisson-zèbre et C. elegans de toxicité polyQ (PMID 38701619). Aucun essai clinique humain sur le vieillissement, la sénescence, la santé métabolique ou la longévité n'a été publié. Usage strictement sur prescription (résumé médical, non destiné à l'automédication).",
  "profile_en": "Clofazimine (formerly Lamprene) is a lipophilic riminophenazine dye approved exclusively for multidrug treatment of lepromatous leprosy, and used in specialized protocols for multidrug-resistant tuberculosis (MDR/pre-XDR-TB) and select nontuberculous mycobacterial infections. Its exploratory geroscience rationale rests solely on preclinical studies: selective inhibition of the human Kv1.3 potassium channel in effector memory T cells (in vitro and mouse skin-graft models, PMID 19104661) and PPARγ-mediated mitochondrial biogenesis reducing polyQ proteotoxicity in cell, zebrafish, and worm models (PMID 38701619). No human trials evaluating aging, cellular senescence, healthspan, or lifespan exist. Strictly prescription-only (doctor-discussion summary only, never self-medication guidance).",
  "dose_form_fr": "Les capsules molles Lamprene 50 mg et 100 mg sont toutes deux listées comme arrêtées en pharmacie de détail standard aux États-Unis (FDA NDA 019500) ; l'accès passe par le National Hansen's Disease Program (lèpre) ou des protocoles IND/accès compassionnel (TB/NTM). Aucune posologie de longévité n'existe. Schémas observés dans les essais (à titre purement informatif pour discussion médicale) : 50 mg/j (trithérapie Crohn, PMID 17570206), 100 mg/j (lupus cutané, PMID 16200586 ; TB-MR/pré-XDR, PMID 25605283 et 40683298) ou charge 300 mg/j pendant 2 semaines (Clo-Fast, toxicité élevée, PMID 40915311). Absorption accrue par les graisses ; hors AMM en anti-âge.",
  "dose_form_en": "Oral 50 mg and 100 mg Lamprene soft-gelatin capsules are both listed as discontinued from routine US retail markets (FDA NDA 019500); specialty access runs via the National Hansen's Disease Program (leprosy) or expanded-access IND (TB/NTM). No longevity dosing exists. Observed clinical trial regimens (strictly for physician discussion, never self-medication): 50 mg/day (Crohn's combination, PMID 17570206), 100 mg/day (cutaneous SLE, PMID 16200586; MDR/pre-XDR-TB, PMID 25605283 and 40683298), or 300 mg/day loading for 2 weeks (Clo-Fast, excess toxicity, PMID 40915311). Absorption rises with fatty meals; unsupported off-label for aging.",
  "safety_fr": "Contre-indications (notice FDA) : hypersensibilité au principe actif ou aux excipients (ex. huiles de soja/arachide dans certaines capsules). Risques majeurs : allongement du QTcF et torsades de pointes (arrêt recommandé si QTcF ≥500 ms), majorés avec bédaquiline, fluoroquinolones ou délamanide ; entéropathie cristalline grave (douleurs, malabsorption, occlusion ou hémorragie digestive parfois fatale) ; pigmentation cutanée rouge-brun/noire (94,3 %, ichtyose 47,2 % dans PMID 25605283), oculaire et des fluides persistant des mois/années. Suivi spécialisé requis : ECG 12 dérivations répétés (QTcF), K+/Mg2+/Ca2+, ASAT/ALAT/bilirubine, DFGe, albumine/bilan digestif, et bilan métabolique (HbA1c, lipides) selon contexte clinique.",
  "safety_en": "Contraindications (FDA label): hypersensitivity to clofazimine or excipients (including soybean/peanut-related oils in soft-gel capsules). Major risks: concentration-dependent QTcF prolongation and torsades de pointes (stop if QTcF ≥500 ms or significant arrhythmia), amplified by bedaquiline, fluoroquinolones, or delamanid; severe crystal-storing enteropathy (abdominal pain, malabsorption, bowel obstruction, or fatal GI bleeding); near-universal skin discoloration (94.3%, ichthyosis 47.2% in PMID 25605283) plus conjunctival/fluid pigmentation lasting months to years. Required specialist monitoring: baseline and serial 12-lead ECG (QTcF), K+/Mg2+/Ca2+, AST/ALT/bilirubin, eGFR, albumin/GI assessment, and HbA1c/lipids per context.",
  "human_evidence_fr": "Aucun essai humain en longévité. Données auto-immunes limitées et mitigées : lupus cutané (DB-RCT, n=33, PMID 16200586) avec 75 % vs 82,4 % de rémission vs chloroquine (NS ; 5 arrêts pour poussée sévère vs 1) ; Crohn seul (n=49, PMID 2007362) inefficace en induction ; Crohn en trithérapie 2 ans (n=213, PMID 17570206) sans bénéfice durable à 12-36 mois ; réaction lépreuse T2R (n=20, PMID 26094723) d'action lente. En TB résistante (hors longévité), méta-analyse (n=3 219, PMID 35792202) : plus de guérisons sans baisse de mortalité en RCT. Phase 3 pré-XDR (endTB-Q, n=324, PMID 40683298) : non-infériorité non démontrée (EI ≥3 : 68 %). Phase 2c TB sensible (Clo-Fast, n=104, PMID 40915311) arrêtée tôt : EI ≥3 à 45 % vs 16 % (p=0,002) et issues défavorables 52 % vs 27 %.",
  "human_evidence_en": "Zero human longevity RCTs. Autoimmune trials are small and inconclusive: cutaneous SLE (DB-RCT, n=33, PMID 16200586) showed 75% vs 82.4% remission vs chloroquine (NS; 5 severe lupus-flare dropouts vs 1); Crohn's monotherapy (n=49, PMID 2007362) failed induction; 2-year Crohn's combination (n=213, PMID 17570206) lacked sustained benefit at 12–36 months; type 2 lepra reaction (n=20, PMID 26094723) acted slowly. In DR-TB (non-longevity), a meta-analysis (8 studies, n=3,219, PMID 35792202) found higher cure without lower RCT all-cause mortality. In pre-XDR-TB phase 3 (endTB-Q, n=324, PMID 40683298), non-inferiority was not shown (grade ≥3 AEs 68%). In DS-TB phase 2c (Clo-Fast, n=104, PMID 40915311), stopped early: grade ≥3 AEs 45% vs 16% (p=0.002), unfavorable week-65 outcomes 52% vs 27%.",
  "pk_liver_fr": "Pharmacocinétique extrême excluant un usage préventif : forte lipophilie et séquestration massive dans le tissu adipeux et les macrophages (foie, rate, intestin grêle, peau) sous forme de cristaux intracellulaires. Demi-vie terminale ≥70 jours après prises répétées (notice FDA), avec persistance tissulaire très longue après arrêt. Modélisation PopPK (1 570 dosages, n=139 patients TB, PMID 32747933) : clairance 11,5 L/h et volume périphérique apparent de 10 500 L (exposition précoce plus faible chez la femme, liée à la masse grasse). Élimination surtout biliaire/fécale inchangée. Hépatotoxicité intrinsèque faible en monothérapie (LiverTox NBK548537), mais transaminases parfois élevées et risque hépatique nettement accru en polychimiothérapie TB.",
  "pk_liver_en": "Extreme pharmacokinetics preclude preventive use: high lipophilicity drives massive sequestration in adipose tissue and macrophages (liver, spleen, small intestine, skin) as intracellular crystals. FDA labeling estimates an elimination half-life of at least 70 days after repeated dosing, with prolonged tissue persistence after cessation. PopPK modeling (1,570 samples, n=139 TB patients, PMID 32747933) described a 3-compartment model with 11.5 L/h clearance and a 10,500 L peripheral volume (lower early plasma exposure in women due to higher body fat fraction). Cleared mainly unchanged via bile and feces. Per LiverTox (NBK548537), intrinsic monotherapy hepatotoxicity is low, though transient transaminase elevations occur and liver injury risk rises substantially inside multidrug TB regimens.",
  "pmids": [
    "40915311",
    "40683298",
    "35792202",
    "25605283",
    "16200586",
    "17570206",
    "32747933",
    "38701619"
  ],
  "refs": [
    {
      "label": "FDA Drugs@FDA — Lamprene (NDA 019500)",
      "url": "https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?event=overview.process&varApplNo=019500"
    },
    {
      "label": "Clo-Fast Phase 2c RCT (Lancet Infect Dis 2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40915311/"
    },
    {
      "label": "endTB-Q Phase 3 RCT (Lancet Respir Med 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40683298/"
    },
    {
      "label": "Wang et al. DR-TB Meta-analysis (2023)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35792202/"
    },
    {
      "label": "Bezerra et al. Cutaneous SLE RCT (2005)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16200586/"
    },
    {
      "label": "Abdelwahab et al. Clofazimine PopPK (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32747933/"
    }
  ]
}
```