<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_torsemide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 (Cholecalciferol) + Torsemide (OTC × Rx)

### Verdict: **NEUTRAL** (Severity: 1 / 4)

No direct human clinical interaction trials or case reports linking cholecalciferol (vitamin D3) and torsemide (torasemide) were identified in PubMed (`pubmed_pair_direct`: 0 hits). Official FDA prescribing information (DailyMed Demadex/torsemide label) lists no contraindication or pharmacokinetic interaction with vitamin D3, and standard drug-interaction compendia (Drugs.com) report no known interaction.

### 1. Pharmacokinetic Assessment
- **Torsemide (Rx):** High oral bioavailability (~80%), extensively metabolized hepatically (~80%) predominantly via **CYP2C9** with ~20% excreted unchanged renally (FDA label). PBPK-PD modeling indicates that disease states (heart failure, chronic kidney disease, hepatic dysfunction) produce much larger PK/PD shifts than CYP2C9 genetic polymorphisms alone (PMID `36559213`). A systematic critical review of 21 clinical PK studies found roughly 2-fold higher torasemide AUC in heart failure and a sharp rise in AUC0-∞ in renal failure with clearance < 30 mL/min (42.9 vs 8.091 mcg·h/mL in healthy subjects; PMID `38176856`).
- **Vitamin D3 (OTC):** Activated hepatically via **CYP2R1** to 25(OH)D and renally via **CYP27B1** to calcitriol, and catabolized by **CYP24A1** (PMID `43144422`). No clinically relevant overlap with CYP2C9-mediated torsemide clearance is established.

### 2. Pharmacodynamic & Mineral-Axis Considerations
- **Key Distinction from Thiazide Diuretics:** NIH ODS flags a **hypercalcemia** interaction for *thiazide* diuretics (which reduce urinary calcium excretion) combined with vitamin D. **Torsemide is a loop diuretic**, acting on the thick ascending limb (NKCC2) to *increase* urinary calcium excretion. A factorial RCT in 50 postmenopausal women confirmed this mechanistic divergence: the loop diuretic bumetanide acutely increased calciuria and nearly doubled mean 24-hour plasma PTH, whereas bendroflumethiazide decreased urinary calcium and raised serum calcium (PMID `11589718`).
- **Secondary Hyperparathyroidism (SHPT) & Bone Health (Class Data):** Because direct torsemide + vitamin D3 RCTs are absent, clinical inference relies on loop-diuretic class data (mostly furosemide/bumetanide). In the TUDA cohort of 4,139 older adults (≥60 y), both vitamin D deficiency (25(OH)D < 30 nmol/L; OR 4.18, 95% CI 3.05–5.73, p < 0.001) and loop diuretic use (OR 3.52, 95% CI 2.59–4.79, p < 0.001) independently predicted SHPT, which correlated with lower femoral neck and total hip BMD (PMID `38642819`). In a 1-year double-blind RCT (n = 87 osteopenic postmenopausal women) giving calcium 800 mg/day + vitamin D 10 µg/day (400 IU/day) to all participants, bumetanide still increased urinary calcium (+17%), PTH (+9%), and bone turnover (~20%), reducing total hip BMD by 2.0% and whole-body BMD by 1.4% versus placebo (PMID `16355285`). Nationwide case-control data (64,699 fracture cases; 194,111 controls) showed modest adjusted associations with any fracture (OR 1.04, 95% CI 1.01–1.07) and hip fracture (OR 1.16, 95% CI 1.10–1.23) (PMID `16336519`).
- **Clinical Support Context:** In a retrospective osteoporosis cohort receiving denosumab (n = 164), loop diuretics were linked to hypocalcemia (OR 6.410, 95% CI 1.005–40.90, p = 0.0494), whereas calcium plus vitamin D supplementation was associated with lower hypocalcemia odds across the cohort (OR 0.285, 95% CI 0.094–0.868, p = 0.0270; PMID `39334301`).
- **Magnesium Cofactor Axis:** Loop diuretics can promote renal magnesium loss (FDA label). Magnesium is an obligatory cofactor for CYP2R1, CYP27B1, CYP24A1, and vitamin D-binding protein function (PMID `43144422`), so uncorrected hypomagnesemia could theoretically blunt vitamin D3 activation and response.
- **Excess Vitamin D3 Risk:** Both NIH ODS and EFSA (2023) maintain a Tolerable Upper Intake Level (UL) of **100 µg (4,000 IU)/day** in adults. Unmonitored supraphysiological vitamin D3 carries intrinsic hypercalcemia and kidney-injury risks regardless of loop diuretic use, particularly in CKD or heart failure.

### 3. Clinical Limitations & Physician/Pharmacist Guidance
- Class extrapolation caveat: RCT and cohort mineral/bone data primarily involve bumetanide and furosemide rather than torsemide specifically.
- Standard physician-approved vitamin D3 supplementation is generally compatible with torsemide. Any decision on initiating, adjusting, or combining vitamin D3 with torsemide (especially alongside calcium supplements, thiazides, or CKD/heart failure) belongs strictly to a **physician or pharmacist**, including periodic monitoring of serum 25(OH)D, calcium, magnesium, renal function (eGFR), and PTH when clinically indicated. Do not exceed the adult UL (4,000 IU/day) without medical supervision.

```json
{
  "id": "vitamin_d3_plus_torsemide",
  "pair_a": "Vitamin D3",
  "pair_b": "Torsemide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Torsémide (Torasémide)",
  "name_en": "Vitamin D3 + Torsemide",
  "subtitle_fr": "Aucune interaction directe connue ; à distinguer des thiazidiques (surveillance calcique/magnésienne médicale)",
  "subtitle_en": "No direct interaction established; distinct from thiazides (routine mineral monitoring advised)",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : aucune interaction pharmacocinétique directe ni contre-indication n'est documentée entre la vitamine D3 et le torsémide (diurétique de l'anse) dans les essais humains, la monographie FDA ou les bases d'interactions usuelles. Contrairement aux diurétiques thiazidiques (qui retiennent le calcium), les diurétiques de l'anse favorisent plutôt la calciurie. En contexte de traitement chronique, une discussion avec le médecin ou le pharmacien reste utile pour encadrer le statut en vitamine D, calcium, magnésium et fonction rénale.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): no direct pharmacokinetic interaction or contraindication is documented between vitamin D3 and torsemide (a loop diuretic) in human trials, FDA labeling, or standard drug-interaction references. Unlike thiazide diuretics (which conserve calcium and raise hypercalcemia risk with vitamin D), loop diuretics increase urinary calcium excretion. During chronic therapy, discussing supplementation and routine monitoring of 25(OH)D, calcium, magnesium, and renal function with a physician or pharmacist remains sound clinical practice.",
  "mechanism_fr": "Sur le plan pharmacocinétique, les voies métaboliques divergent : le torsémide est éliminé à ~80 % par le foie (principalement via CYP2C9) et à ~20 % sous forme inchangée dans les urines (notice FDA), tandis que la vitamine D3 est activée par CYP2R1/CYP27B1 et catabolisée par CYP24A1. Sur le plan pharmacodynamique, le torsémide inhibe NKCC2 dans la branche ascendante de l'anse de Henlé, augmentant l'excrétion urinaire de calcium et de magnésium. Cette fuite magnésienne peut théoriquement limiter l'activation enzymatique de la vitamine D (dépendante du magnésium), et la calciurie peut stimuler la PTH à l'opposé de l'effet des thiazidiques.",
  "mechanism_en": "Pharmacokinetic overlap is minimal: torsemide is ~80% hepatically cleared (predominantly via CYP2C9) and ~20% renally excreted unchanged (FDA label), whereas vitamin D3 is hydroxylated by CYP2R1/CYP27B1 and catabolized by CYP24A1. Pharmacodynamically, torsemide inhibits NKCC2 in the thick ascending limb, increasing urinary calcium and magnesium excretion—the opposite renal calcium direction from thiazides. Because magnesium is an obligatory cofactor for CYP2R1, CYP27B1, CYP24A1, and vitamin D-binding protein, diuretic-induced hypomagnesemia could theoretically blunt vitamin D activation, while calciuria promotes PTH elevation.",
  "clinical_evidence_fr": "Aucun essai clinique humain direct n'a testé l'association vitamine D3 + torsémide. Les données proviennent de la classe des diurétiques de l'anse (surtout furosémide/bumétanide). Un essai randomisé sur 1 an (n=87) montre que même sous calcium + vitamine D (400 UI/j), le bumétanide augmente la calciurie (+17 %), la PTH (+9 %) et réduit la DMO de hanche (-2,0 %). Dans la cohorte TUDA (n=4 139), carence en vitamine D (OR 4,18) et diurétiques de l'anse (OR 3,52) prédisent indépendamment l'hyperparathyroïdie secondaire. Le risque ajusté de fracture de hanche reste modeste (OR 1,16) ; sous dénosumab (n=164), les diurétiques de l'anse majorent l'hypocalcémie (OR 6,41) tandis que calcium/vitamine D la réduisent (OR 0,285). L'ASC du torsémide augmente nettement en insuffisance cardiaque ou rénale (ClCr < 30 mL/min).",
  "clinical_evidence_en": "No direct human clinical trials evaluate vitamin D3 specifically combined with torsemide; evidence draws from loop-diuretic class studies (mainly bumetanide/furosemide). In a 1-year RCT (n=87) giving calcium plus vitamin D (400 IU/day) to all participants, bumetanide still raised urinary calcium (+17%) and PTH (+9%) and lowered total hip BMD (-2.0%). In the TUDA cohort (n=4,139), both vitamin D deficiency (OR 4.18) and loop diuretics (OR 3.52) independently predicted secondary hyperparathyroidism. Nationwide case-control data show modest adjusted hip fracture risk (OR 1.16); in a denosumab cohort (n=164), loop diuretics raised hypocalcemia odds (OR 6.41) while calcium/vitamin D reduced them (OR 0.285). Torsemide AUC rises substantially in heart failure and severe renal impairment (CrCl < 30 mL/min).",
  "guidance_fr": "Le torsémide étant un médicament sur ordonnance, toute introduction ou adaptation de vitamine D3 doit être discutée avec le médecin ou le pharmacien (aucun conseil posologique individuel). Il convient de ne pas confondre ce profil avec le risque d'hypercalcémie lié aux thiazidiques et de respecter la limite supérieure de sécurité adulte (100 µg / 4 000 UI par jour, EFSA/NIH ODS) sauf suivi médical. Selon le profil clinique (insuffisance rénale ou cardiaque, ostéopénie, calcium associé), un bilan biologique périodique (25(OH)D, calcémie, magnésémie, fonction rénale et PTH) peut être discuté avec le prescripteur.",
  "guidance_en": "Because torsemide is a prescription medication, starting, changing, or combining vitamin D3 with it should be discussed strictly with a physician or pharmacist (never as self-directed dosing). Distinguish loop diuretics from thiazides, which carry the classic vitamin D hypercalcemia warning, and avoid exceeding the adult Tolerable Upper Intake Level (100 mcg / 4,000 IU per day, NIH ODS/EFSA) without medical supervision. Depending on clinical context (chronic kidney disease, heart failure, osteopenia, or added calcium), your clinician may consider monitoring 25(OH)D, serum calcium, magnesium, renal function, and PTH.",
  "pmids": [
    "38176856",
    "36559213",
    "38642819",
    "16355285",
    "11589718",
    "16336519",
    "39334301",
    "43144422"
  ],
  "refs": [
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "EFSA (2023) — Tolerable Upper Intake Level for Vitamin D (EFSA Journal)",
      "url": "https://www.efsa.europa.eu/en/efsajournal/pub/8145"
    },
    {
      "label": "DailyMed — Demadex (torsemide) FDA Prescribing Information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aff713e8-2cb6-4e49-94a2-c55c5491c822"
    },
    {
      "label": "PubMed — Sherazi et al. (2024), Torasemide Clinical PK Systematic Review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38176856/"
    },
    {
      "label": "PubMed — Fitzpatrick et al. (2024), Loop Diuretics & SHPT (TUDA Cohort)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38642819/"
    },
    {
      "label": "PubMed — Rejnmark et al. (2006), Bumetanide + Vitamin D/Ca 1-Year RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/16355285/"
    }
  ]
}
```