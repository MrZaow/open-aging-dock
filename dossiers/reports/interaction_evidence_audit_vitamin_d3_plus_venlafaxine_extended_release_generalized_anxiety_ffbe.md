<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_venlafaxine_extended_release_generalized_anxiety | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Interaction Evidence Audit: Vitamin D3 + Venlafaxine Extended Release (GAD)

**Classification:** `NEUTRAL` (Severity `1/4` — compatible; no established clinically relevant interaction)  
**Scope:** OTC×Rx clinical pharmacology audit (educational synthesis; physician/pharmacist discussion only for all prescription decisions).

### 1. Direct Human Evidence Status
No randomized controlled trial (RCT) or dedicated clinical pharmacokinetic drug–drug interaction (DDI) study evaluates cholecalciferol (vitamin D3) specifically combined with venlafaxine extended release (XR) in generalized anxiety disorder (GAD). A PubMed search identified only isolated clinical co-prescription (e.g., postpartum depression and lactation-related osteoporosis managed alongside calcium, bisphosphonate, and venlafaxine, PMID 19377024), with no interaction signal reported.

### 2. Pharmacokinetic Evaluation (CYP / Transporters / Absorption)
- **Venlafaxine XR metabolism:** Hepatic clearance relies primarily on polymorphic **CYP2D6** to form the pharmacologically active metabolite *O*-desmethylvenlafaxine (ODV), with **CYP3A4** acting only as a minor secondary pathway to *N*-desmethylvenlafaxine (NDV) (PMID 16958828, n=100; PMID 8784647). Venlafaxine causes minimal or weak inhibition of CYP2D6, CYP3A4, CYP1A2, and CYP2C9, giving it a low enzyme-inhibition interaction liability (PMID 8784647). CYP2D6 poor metabolizers show higher adverse-effect rates and lower serum sodium despite broadly preserved total active moiety (PMID 16958828).
- **Vitamin D3 & VDR/CYP3A4:** Calcitriol activates the nuclear vitamin D receptor (VDR) and can induce *intestinal* CYP3A4 mRNA in vitro (PMID 17965521, LS180 cells at 100 nM). However, no human trial demonstrates that standard supplemental cholecalciferol alters venlafaxine XR plasma exposure—and because CYP3A4 is a minor route relative to CYP2D6, clinically meaningful exposure shifts are unlikely. Conversely, potent *prescription* CYP3A4 inducers (not venlafaxine) can accelerate vitamin D catabolism (PMID 28324001).
- **Absorption & chelation:** No chelation or transporter conflict is established. Effexor XR labeling recommends administration with food, which concurrently supports fat-soluble cholecalciferol absorption.

### 3. Pharmacodynamic & Clinical Evidence (GAD, Mood & Bone Safety)
- **Neurochemical plausibility:** Vitamin D hormone transcriptionally modulates tryptophan hydroxylase-2 (TPH2), linked to central serotonin synthesis (PMID 25713056, mechanistic review). At nutritional intakes, vitamin D3 is not associated with serotonin syndrome risk (unlike serotonergic Rx drugs, triptans, MAOIs, or St. John's wort).
- **GAD-specific data (limited):** In a small single-center controlled study (PMID 31478182; n=30 adults with GAD and vitamin D deficiency), adding 50,000 IU weekly vitamin D to standard of care for 3 months improved GAD-7 scores, raised serum serotonin, and lowered neopterin versus standard care alone. Limitations include very small sample size, non-venlafaxine-specific background care, absence of blinding details, and high-dose deficiency repletion rather than routine OTC use.
- **Broader systematic reviews & class proxies:** A systematic review of 20 RCTs (n=2,256; PMID 35156551) concluded B vitamins and/or vitamin D may be a well-tolerated adjunct depending on nutritional biomarkers, while explicitly noting anxiety-specific evidence remains limited. For depressive symptoms (not GAD), a 41-RCT meta-analysis (n=53,235; PMID 35816192) reported a small reduction (Hedges' g = -0.317; I² = 88.16%; **GRADE: very low certainty**). An 8-week double-blind RCT in MDD (n=42 enrolled, 40 completed; PMID 23093054) favored fluoxetine + vitamin D3 (1,500 IU/day) over fluoxetine alone from week 4—an SSRI/MDD proxy that cannot be extrapolated as proven venlafaxine XR synergy in GAD.
- **Bone, fall & electrolyte context:** Large observational UK cohort data (n=60,746 aged ≥65; PMID 21810886) linked antidepressant use—including SSRIs and venlafaxine—to higher falls, fractures, and hyponatremia (subject to confounding by indication), whereas multinational cohort data (PMID 32181493) suggested lower fracture hazard with venlafaxine than duloxetine. Correcting documented vitamin D deficiency supports skeletal health generally, though no RCT proves prevention of antidepressant-associated fractures.

### 4. Safety Thresholds & Clinical Framing
EFSA sets the adult Tolerable Upper Intake Level (UL) at **100 µg/day (4,000 IU/day)** based on persistent hypercalciuria (PMID 37560437). Exceeding the UL chronically increases hypercalciuria/hypercalcemia risk. All decisions regarding 25(OH)D testing, deficiency repletion, or venlafaxine XR management (blood pressure, sodium in older adults, bleeding risk with NSAIDs/anticoagulants, never stopping abruptly) belong solely to a physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_venlafaxine_extended_release_generalized_anxiety",
  "pair_a": "Vitamin D3",
  "pair_b": "Venlafaxine extended release (generalized anxiety disorder)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Venlafaxine LP (TAG)",
  "name_en": "Vitamin D3 + Venlafaxine XR (GAD)",
  "subtitle_fr": "Aucune interaction cliniquement établie ; données adjuvantes limitées en cas de carence dans le TAG.",
  "subtitle_en": "No established clinical interaction; limited adjunctive anxiety data if vitamin D deficient.",
  "verdict_fr": "Profil neutre et compatible (gravité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique indésirable cliniquement établie n'est décrite entre la vitamine D3 (cholécalciférol) et la venlafaxine à libération prolongée (LP) dans le trouble anxieux généralisé (TAG). Aucun essai clinique randomisé direct ne démontre toutefois de synergie spécifique pour ce duo exact ; les signaux anxiolytiques restent limités et exploratoires en cas de déficit documenté en vitamine D.",
  "verdict_en": "Neutral and compatible profile (severity 1/4): no clinically established pharmacokinetic or adverse pharmacodynamic interaction is reported between vitamin D3 (cholecalciferol) and venlafaxine extended release (XR) for generalized anxiety disorder (GAD). However, no direct randomized trial proves specific synergy for this exact pair; anxiolytic signals remain limited and exploratory primarily in documented vitamin D deficiency.",
  "mechanism_fr": "La venlafaxine est principalement métabolisée par le CYP2D6 en métabolite actif O-desméthylvenlafaxine (ODV), le CYP3A4 ne jouant qu'un rôle mineur (NDV), avec une faible inhibition enzymatique globale (PMID 16958828 ; 8784647). La vitamine D3 active le récepteur VDR (induction in vitro du CYP3A4 intestinal décrite pour le calcitriol), sans preuve humaine d'impact pertinent sur l'exposition à la venlafaxine aux apports usuels. Aucune chélation ni incompatibilité d'absorption n'est attendue (la prise alimentaire favorise même la vitamine D3 liposoluble). Sur le plan pharmacodynamique, un rôle génomique sur la synthèse sérotoninergique est hypothétique mais n'expose pas à un syndrome sérotoninergique aux doses nutritionnelles.",
  "mechanism_en": "Venlafaxine is metabolized primarily by CYP2D6 to the active metabolite O-desmethylvenlafaxine (ODV), with CYP3A4 serving only as a minor pathway (NDV), and exhibits minimal CYP inhibition overall (PMID 16958828; 8784647). Vitamin D3 activates the nuclear VDR (calcitriol induces intestinal CYP3A4 mRNA in vitro), without human evidence of clinically meaningful shifts in venlafaxine exposure at usual intakes. No chelation or absorption conflict is expected; taking venlafaxine XR with food supports fat-soluble vitamin D3 uptake. A genomic role in serotonin synthesis is biologically plausible yet does not trigger serotonin syndrome at nutritional intakes.",
  "clinical_evidence_fr": "Aucun essai randomisé direct ne teste la vitamine D3 associée spécifiquement à la venlafaxine LP dans le TAG. Une petite étude contrôlée (n=30, TAG avec déficit en vitamine D ; PMID 31478182) a rapporté une amélioration du score GAD-7 après 50 000 UI/semaine ajoutées aux soins standards pendant 3 mois, mais avec un faible effectif et un traitement de fond non spécifique. Une revue systématique (20 ECR, n=2 256 ; PMID 35156551) juge les données dans l'anxiété limitées. En contexte dépressif (non-TAG), une méta-analyse (41 ECR, n=53 235 ; PMID 35816192) note un effet modeste mais de très faible certitude GRADE (g=-0,317, I²=88 %), et un ECR avec la fluoxétine (n=40 ; PMID 23093054) n'est qu'un proxy ISRS. Des cohortes observationnelles associent aussi les antidépresseurs chez les ≥65 ans à davantage de chutes/fractures (PMID 21810886).",
  "clinical_evidence_en": "No direct RCT tests vitamin D3 specifically paired with venlafaxine XR in GAD. One small controlled study (n=30 GAD adults with vitamin D deficiency; PMID 31478182) reported improved GAD-7 scores adding 50,000 IU/week to standard care for 3 months, limited by sample size and non-specific background therapy. A systematic review (20 RCTs, n=2,256; PMID 35156551) concluded anxiety data remain limited. In depression (not GAD), a meta-analysis (41 RCTs, n=53,235; PMID 35816192) found a small effect with very low GRADE certainty (g=-0.317, I²=88%), and a fluoxetine RCT (n=40; PMID 23093054) offers only an SSRI proxy. Observational data also link antidepressants in older adults to higher fall/fracture risk (PMID 21810886).",
  "guidance_fr": "Information éducative uniquement : toute décision concernant la venlafaxine LP ou une supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien. Avant de débuter un complément, évoquer l'intérêt d'un dosage sanguin de 25(OH)D (en particulier en cas de facteurs de risque osseux, d'âge avancé ou de faible exposition solaire) et signaler tous les traitements associés (diurétiques thiazidiques, AINS, anticoagulants, autres agents sérotoninergiques). À titre de repère réglementaire, l'EFSA fixe la limite supérieure de sécurité adulte à 100 µg/jour (4 000 UI/jour) pour prévenir l'hypercalciurie (PMID 37560437). Ne jamais modifier ni interrompre la venlafaxine LP sans avis médical (risque de syndrome de sevrage).",
  "guidance_en": "Educational context only: discuss any vitamin D3 supplementation and all venlafaxine XR management decisions with the prescribing physician or pharmacist. Before adding a supplement, ask whether checking serum 25(OH)D status is appropriate (especially with low sun exposure, older age, or bone-health risk factors) and review all concurrent medications (e.g., thiazide diuretics, NSAIDs, anticoagulants, or other serotonergic agents). As a regulatory reference, EFSA sets the adult Tolerable Upper Intake Level at 100 µg/day (4,000 IU/day) to prevent persistent hypercalciuria (PMID 37560437). Never alter or stop venlafaxine XR abruptly without medical supervision due to discontinuation syndrome risk.",
  "pmids": [
    "31478182",
    "35156551",
    "35816192",
    "23093054",
    "16958828",
    "8784647",
    "21810886",
    "37560437"
  ],
  "refs": [
    {
      "label": "DailyMed — Effexor XR (venlafaxine HCl extended-release) US Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=c848a5d8-ba94-4c84-80e3-0bf35fb8e32e"
    },
    {
      "label": "EFSA NDA Panel (2023) — Vitamin D tolerable upper intake level (100 ug/day), PMID 37560437",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    },
    {
      "label": "Eid et al. (2019) — Vitamin D3 in vitamin D-deficient GAD (n=30), Metab Brain Dis, PMID 31478182",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31478182/"
    },
    {
      "label": "Borges-Vieira & Cardoso (2023) — B-vitamins and vitamin D systematic review (20 RCTs), PMID 35156551",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35156551/"
    },
    {
      "label": "Mikola et al. (2023) — Vitamin D for depressive symptoms meta-analysis (41 RCTs), PMID 35816192",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35816192/"
    },
    {
      "label": "Shams et al. (2006) — Venlafaxine CYP2D6/CYP3A4 pharmacokinetics (n=100), PMID 16958828",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16958828/"
    }
  ]
}
```