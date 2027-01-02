<!-- task_key=generics_evidence_audit:sivelestat | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Sivelestat (ONO-5046) — Translational Longevity & Clinical Audit

> **Doctor-discussion summary only (`rx: true`).** No personal dosing or self-medication advice. Prescription-only acute-care IV infusion where approved (Japan, South Korea; widely used in China); **not FDA- or EMA-approved**.

## 1. Verdict — `TIER_3` (`inflammation`)
Sivelestat is a selective, reversible, competitive **neutrophil elastase (NE)** inhibitor targeting alveolar-capillary injury, NETs, and elastin degradation. A 2026 *PNAS* preclinical/translational study showed reduced elastin fragments and joint degeneration in naturally aging mice, dogs, and human osteoarthritis explants (PMID `42418481`). However, **zero human RCTs evaluate sivelestat for longevity, healthspan, frailty, or chronic outpatient aging**. All human RCTs test short-term **continuous IV infusion in hospitalized ICU/perioperative patients**, with divergent mortality outcomes across regions and phenotypes. Verdict: **`TIER_3`** (exploratory acute-care biology; unsupported for longevity repurposing today).

## 2. Landmark Human Clinical Evidence
- **STRIVE RCT (Zeiher 2004, *Crit Care Med*, `15286546`):** Double-blind, placebo-controlled trial across 105 centers (US, CA, BE, ES, AU, NZ; n=492 ventilated ALI, low tidal volume). Halted early by DSMB for a negative long-term mortality trend. No benefit on 28-d deaths (64 vs 64), VFD (11.4 vs 11.9 d, p=0.536), PaO2/FiO2, or AEs/SAEs. KM 180-d survival curves: p=0.102; **180-d all-cause mortality was higher with sivelestat (p=0.006)**.
- **Meta-Analyses (Iwata 2010, *Intern Med*, `21088343`; Pu 2017, *BMC Pulm Med*, `29162066`):** Eight trials incl. Japanese literature (Iwata) and six RCTs/n=804 (Pu) showed **no 28–30-d mortality reduction** (RR 0.95 [0.72–1.26]; RR 0.94 [0.71–1.23]) and no ventilation-day reduction, with only short-term oxygenation signals.
- **Japan PMDA Phase IV (Aikawa 2011, *Pulm Pharmacol Ther*, `21540122`):** Open-label propensity-weighted cohort (n=404 vs 177): adjusted VFD 15.7 vs 12.1 d (p=0.0022); 180-d survival 71.8% vs 56.3% (residual confounding possible).
- **CV Surgery RCT (Pan 2026, *JAMA Netw Open*, `41811317`):** Single-center Chinese RCT (NCT06276569; 424 randomized, 382 completed, mean age 62.9 yr). Cut ARDS (**16.8% vs 31.2%, p<0.001**), 90-d mortality (**1.1% vs 5.2%, p=0.02**), NE, and IL-6; AEs matched placebo. Needs multicenter replication.
- **Pulmonary ARDS RCT (Huang 2027, *Clin Exp Pharmacol Physiol*, `43251762`):** 19-center Chinese double-blind RCT (ChiCTR2300068314; n=146; 69 vs 77), halted early for efficacy. Day-8 PaO2/FiO2 gain **53% vs 30%** (unadj. MD 0.23, p=0.037; adj. MD 0.24 [0.04–0.44], p=0.019); new invasive ventilation within 8 d fell (**10.0% vs 25.4%**, p=0.038).
- **Sepsis-ARDS Meta-Analysis (Haibier 2026, *Front Med*, `43011073`):** 10 studies/n=943 mortality data (CRD420261541158). Pooled mortality **OR 0.55** (0.36–0.84; I²=0%); RCT subgroup **OR 0.37** (0.16–0.86; I²=0%). Authors note sparse co-intervention reporting and confounding risk.
- **Preclinical Aging Bridge (Yi 2026, *PNAS*, `42418481`):** Reduced elastin fragments and joint degeneration in aging mice, dogs (1-yr systemic safety), and human OA explants—hypothesis-generating only.

## 3. Observed Trial Regimens (Hospital IV Only — Not Prescribing Advice)
- **STRIVE (`15286546`):** 0.16 mg/kg/h continuous IV for ventilation duration + 24 h (max 14 d).
- **Japan Phase IV & 2026–2027 RCTs (`21540122`, `41811317`, `43251762`):** 0.2 mg/kg/h continuous IV up to 7–14 d (or ICU discharge/death).
- **No oral chronic outpatient longevity regimen exists.**

## 4. PK, Hepatic Clearance & Lab Monitoring
In severe pneumonia (Zhang 2025, *Fundam Clin Pharmacol*, `39923809`, n=15, 300–500 mg/24 h IV), a one-compartment model yielded **Vd 20.88 L** and **CL 1.79 L/h**. **Total bilirubin (TBIL)** altered clearance, supporting reduced-dose modeling when TBIL is elevated (target Cmin,ss 8–12 mg/L). In healthy adults (Li 2024, *Eur J Pharm Sci*, `38336251`, n=128), Cmax/AUC rose dose-dependently; steady state occurred ~48 h in repeated 2-h IV infusions without obvious accumulation. Clinical discussion monitoring: **AST, ALT, ALP, total bilirubin**, **CBC/platelets**, **eGFR/creatinine**, **K+**, PaO2/FiO2, IL-6/CRP/NE, plus HbA1c/lipids as baseline metabolic context.

## 5. Contraindications & Off-Label Status
Known hypersensitivity to sivelestat or excipients; pediatric labeling does **not** recommend use (`42724158`). **Off-label/unapproved** for longevity worldwide; **not FDA- or EMA-approved**. Caution is warranted given STRIVE's 180-d mortality signal and absent chronic human safety data.

```json
{
  "id": "sivelestat",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Sivelestat (ONO-5046)",
  "name_en": "Sivelestat (ONO-5046)",
  "subtitle_fr": "Inhibiteur sélectif de l'élastase neutrophile (perfusion IV hospitalière uniquement)",
  "subtitle_en": "Selective neutrophil elastase inhibitor (hospital IV infusion only)",
  "verdict_fr": "Niveau 3 — Preuves aiguës mitigées en réanimation, zéro essai humain en longévité et voie IV uniquement. Non recommandé hors AMM.",
  "verdict_en": "Tier 3 — Mixed acute-ICU evidence, zero human longevity trials, and IV-only delivery. Not supported for off-label longevity use.",
  "profile_fr": "Petite molécule inhibitrice sélective, réversible et compétitive de l'élastase neutrophile (NE). Cible la dégradation de l'élastine, les pièges extracellulaires des neutrophiles (NET) et la cascade inflammatoire alvéolo-capillaire. Approuvé en soins aigus au Japon et en Corée du Sud (utilisé en Chine) pour le SDRA/ALI lié au SIRS ; non approuvé par la FDA ni l'EMA. Une étude translationnelle de 2026 (PNAS) suggère un intérêt potentiel sur la dégradation de l'élastine et l'arthrose chez l'animal âgé, mais aucun essai humain ne porte sur la longévité, la fragilité ou l'inflammation chronique ambulatoire.",
  "profile_en": "Small-molecule selective, reversible, competitive inhibitor of neutrophil elastase (NE). Targets elastin degradation, neutrophil extracellular traps (NETs), and alveolar-capillary inflammatory injury. Approved for acute inpatient ALI/ARDS with SIRS in Japan and South Korea (and clinically used in China), but unapproved by the FDA and EMA. A 2026 PNAS translational study linked NE inhibition to reduced elastin fragments and joint degeneration in naturally aging mice, dogs, and human explants, yet zero human trials evaluate longevity, frailty, or chronic outpatient inflammaging.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement (aucun conseil de posologie personnelle). Uniquement en perfusion IV continue hospitalière (pas de forme orale chronique validée). Régimes observés dans les essais cliniques : 0,16 mg/kg/h IV continu jusqu'à 14 jours (STRIVE, PMID 15286546) et 0,2 mg/kg/h IV continu pendant 7 à 14 jours ou jusqu'à sortie de réanimation dans les essais japonais et chinois 2026–2027 (PMIDs 41811317, 43251762). Aucun schéma chronique de longévité n'a été étudié chez l'humain.",
  "dose_form_en": "Doctor-discussion summary only (no personal dosing advice). Available strictly as a continuous intravenous (IV) hospital infusion, with no approved oral outpatient longevity formulation. Regimens observed in published trials include 0.16 mg/kg/h continuous IV for up to 14 days (STRIVE, PMID 15286546) and 0.2 mg/kg/h continuous IV for up to 7–14 days or ICU discharge in Japanese and 2026–2027 Chinese RCTs (PMIDs 41811317, 43251762). No chronic longevity or outpatient regimen has been studied in humans.",
  "safety_fr": "Événements indésirables globaux comparables au placebo dans STRIVE et Pan 2026, mais l'essai STRIVE (n=492) a été arrêté précocement avec une mortalité toutes causes à 180 jours plus élevée (p=0,006 ; courbes de survie p=0,102). Contre-indications/précautions : hypersensibilité connue au principe actif ou aux excipients, usage pédiatrique non recommandé par l'étiquetage, absence de données chroniques humaines. Statut hors AMM mondial pour la longévité ; non approuvé FDA/EMA. Surveillance discutée avec le médecin en contexte aigu : bilan hépatique (ASAT, ALAT, PAL, bilirubine totale), NFS/plaquettes, eGFR/créatinine, électrolytes (K+), PaO2/FiO2 et marqueurs inflammatoires (IL-6, CRP, NE) ; HbA1c/lipides en bilan métabolique global éventuel.",
  "safety_en": "Overall adverse-event rates matched placebo in STRIVE and Pan 2026, yet STRIVE (n=492) stopped early over a long-term mortality trend, showing higher 180-day all-cause mortality vs. placebo (p=0.006; KM curves p=0.102). Contraindications/precautions: known hypersensitivity to sivelestat or excipients, pediatric use not recommended per labeling, and zero chronic outpatient human safety data. Off-label worldwide for longevity; not FDA- or EMA-approved. Trial/clinical lab monitoring includes liver panel (AST, ALT, ALP, total bilirubin), CBC/platelets, eGFR/creatinine, electrolytes (K+), oxygenation (PaO2/FiO2), and inflammatory markers (IL-6, CRP, NE); HbA1c/lipids only as baseline metabolic context.",
  "human_evidence_fr": "Preuves humaines divergentes en SDRA/ALI, nulles en longévité. STRIVE (2004, n=492, PMID 15286546) : arrêt précoce, aucun effet sur les jours sans ventilation (11,4 vs 11,9 j, p=0,536) ni la mortalité à 28 j (64 vs 64), hausse à 180 j (p=0,006). Méta-analyses Iwata 2010 (PMID 21088343) et Pu 2017 (6 ECR, n=804, PMID 29162066) : aucune baisse de mortalité à 28–30 j (RR 0,95 et 0,94). À l'inverse, Pan 2026 (JAMA Netw Open, n=382 post-chirurgie CV, PMID 41811317) : SDRA réduit (16,8 % vs 31,2 %, p<0,001) et mortalité à 90 j (1,1 % vs 5,2 %, p=0,02). Huang 2027 (19 centres, n=146, PMID 43251762) : PaO2/FiO2 J8 +53 % vs +30 % (p=0,037 brut ; 0,019 ajusté), moins de ventilation invasive (10,0 % vs 25,4 %). Haibier 2026 (sepsis-SDRA, n=943, PMID 43011073) : OR mortalité 0,55 (IC95 % 0,36–0,84), biais confondants possibles.",
  "human_evidence_en": "Human evidence is divergent in acute ARDS/ALI and absent for longevity. Multinational STRIVE (2004, n=492, PMID 15286546) halted early with no benefit on ventilator-free days (11.4 vs. 11.9 d, p=0.536) or 28-day deaths (64 vs. 64), and higher 180-day mortality (p=0.006). Meta-analyses by Iwata 2010 (PMID 21088343) and Pu 2017 (6 RCTs, n=804, PMID 29162066) showed no 28–30-day mortality reduction (RR 0.95; RR 0.94). Conversely, Pan 2026 (JAMA Netw Open, CV surgery, n=382, PMID 41811317) cut ARDS (16.8% vs. 31.2%, p<0.001) and 90-day mortality (1.1% vs. 5.2%, p=0.02). Huang 2027 (19 centers, n=146, PMID 43251762) improved Day-8 PaO2/FiO2 (53% vs. 30%, p=0.037 unadj., 0.019 adj.) and cut new invasive ventilation (10.0% vs. 25.4%). Haibier 2026 (sepsis-ARDS, n=943, PMID 43011073) found mortality OR 0.55 (0.36–0.84), with confounding caveats.",
  "pk_liver_fr": "Pharmacocinétique humaine de population (Zhang 2025, pneumonie sévère, n=15, 300–500 mg/24 h IV, PMID 39923809) : modèle monocompartimental, volume apparent de distribution de 20,88 L et clairance apparente (CL) de 1,79 L/h. La bilirubine totale (TBIL) est une covariable clé modulant la clairance, justifiant une réduction posologique modélisée en cas d'élévation de la TBIL (plage cible simulée Cmin,ss 8–12 mg/L). Chez le volontaire sain (Li 2024, n=128), Cmax et AUC augmentent selon la dose, avec état d'équilibre atteint vers 48 h en perfusions répétées sans accumulation marquée. Aucun essai PK chronique oral ni donnée d'insuffisance hépatique sévère au long cours n'est disponible.",
  "pk_liver_en": "In human population PK (Zhang 2025, severe pneumonia, n=15, 300–500 mg/24 h IV, PMID 39923809), sivelestat followed a one-compartment model with apparent volume of distribution 20.88 L and apparent clearance (CL) 1.79 L/h. Total bilirubin (TBIL) significantly influenced clearance, supporting reduced-dose modeling when TBIL is elevated (simulated target Cmin,ss 8–12 mg/L). In healthy volunteers (Li 2024, n=128), Cmax and AUC rose dose-dependently, reaching steady state around 48 h under repeated IV infusions without obvious accumulation. No chronic oral PK or long-term hepatic-impairment trial data exist.",
  "pmids": [
    "15286546",
    "21088343",
    "29162066",
    "39923809",
    "41811317",
    "42418481",
    "43011073",
    "43251762"
  ],
  "refs": [
    {
      "label": "Zeiher et al., Crit Care Med 2004 (STRIVE, PMID 15286546)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15286546/"
    },
    {
      "label": "Pu et al., BMC Pulm Med 2017 (Meta-analysis, PMID 29162066)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29162066/"
    },
    {
      "label": "Zhang et al., Fundam Clin Pharmacol 2025 (PopPK, PMID 39923809)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39923809/"
    },
    {
      "label": "Pan et al., JAMA Netw Open 2026 (CV Surgery RCT, PMID 41811317)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41811317/"
    },
    {
      "label": "Haibier et al., Front Med 2026 (Sepsis-ARDS, PMID 43011073)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43011073/"
    },
    {
      "label": "Huang et al., Clin Exp Pharmacol Physiol 2027 (PMID 43251762)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/43251762/"
    }
  ]
}
```