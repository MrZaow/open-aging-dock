<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_vitamin_k2 | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

# Clinical Pharmacology Audit: Vitamin D3 + Vitamin K2

## Verdict: SYNERGY (Severity 2/4 — Benign in general adults; major conditional VKA caveat)

Vitamin D3 (cholecalciferol) and vitamin K2 (menaquinones, principally MK-4 and MK-7) show a well-characterized **pharmacodynamic synergy** in calcium homeostasis and vitamin K-dependent protein (VKDP) activation, without clinically meaningful negative pharmacokinetic interaction at nutritional intakes. However, randomized trial results on hard skeletal and cardiovascular endpoints remain **modest and heterogeneous**, and vitamin K2 carries a **major conditional prescription interaction** with vitamin K antagonist (VKA) anticoagulants.

## 1. Pharmacokinetic & Pharmacodynamic Mechanisms

- **Pharmacokinetics (PK):** Both are lipophilic vitamins co-absorbed via bile-salt micelles with dietary fat. No direct antagonistic CYP3A4, P-gp, or UGT interaction impairs co-administration at supplemental intakes. Within K2 homologs, contemporary reviews highlight favorable MK-7 exposure relative to MK-4 (Hasan 2026, PMID 43048924).
- **Pharmacodynamics (PD):** Vitamin D3 upregulates transcription of VKDPs—notably **osteocalcin (OC)** in bone and **matrix Gla-protein (MGP)** in arterial walls. Vitamin K2 is the obligate cofactor for γ-glutamyl carboxylase (recycled via VKORC1), converting inactive undercarboxylated forms (`ucOC`, `dp-ucMGP`) into active calcium-binding proteins supporting bone mineralization and inhibiting ectopic vascular calcification (PMID 43048924, 32219282, 41100911).
- **VKA antagonism:** Because VKAs (warfarin, acenocoumarol, phenprocoumon, fluindione) inhibit VKORC1, supplemental MK-7 directly counteracts anticoagulation. In healthy volunteers stabilized on acenocoumarol (Theuwissen et al., 2013, PMID 23530987), **10 µg/day MK-7** caused clinically relevant INR reduction in ≥40% of subjects (20 µg/day: ≥60%; 45 µg/day reduced mean INR and ucFII by ~40%).

## 2. Human Clinical Evidence Synthesis

### Skeletal Health & Bone Mineral Density (BMD)
- **Meta-analysis (Kuang et al., *Food Funct* 2020, PMID 32219282; 8 RCTs, n = 971):** Vitamin K + vitamin D significantly improved total BMD (pooled effect size **0.316**, 95% CI 0.031–0.601) and lowered `ucOC` (**−0.945**, 95% CI −1.113 to −0.778), with subgroup analyses favoring vitamin K2 / doses < 500 µg/day.
- **Factorial RCT (Ushiroyama et al., *Maturitas* 2002, PMID 11886767; n = 172 postmenopausal women, 24 mo):** Combined K2 + D3 raised vertebral BMD **+4.92 ± 7.89%** vs **+0.135 ± 5.44%** with K2 alone.
- **Null moderator study (Chou et al., *JBMR Plus* 2026, PMID 42524357; VITAL ancillary, n = 771):** Higher *baseline* vitamin K status did not prevent 2-year bone loss or modify supplemental D3 (2,000 IU/d) effects on aBMD, TBS, or vBMD (observational K status, not randomized K2 intervention).

### Cardiovascular & Vascular Calcification
- **AVADEC primary RCT (Diederichsen et al., *Circulation* 2022, PMID 35465686; n = 365 men, AVC > 300 AU, 24 mo):** **720 µg MK-7 + 25 µg D3/day** vs placebo did **not** slow aortic valve calcification (Δ275 vs Δ292 AU; mean diff 17 AU, 95% CI −86 to 53; P = 0.64) or alter valve area/velocity.
- **AVADEC CAD secondary analysis (Hasific et al., *JACC Adv* 2023, PMID 38938724; n = 304 men without ischemic heart disease):** Overall CAC progression was non-significant (Δ203 vs Δ254 AU, P = 0.089), though the **CAC ≥ 400 AU subgroup** showed slower progression (Δ288 vs Δ380 AU, P = 0.047) and fewer composite safety events (1.9% vs 6.7%, P = 0.048)—exploratory findings requiring confirmation.
- **AVADEC substudy (Hasific et al., *Atherosclerosis* 2025, PMID 41100911; n = 388):** Confirmed robust target engagement (`dp-ucMGP` intergroup diff **−255.31 pmol/L**, 95% CI −289.56 to −221.05) without significant changes in epicardial adipose tissue or systemic inflammation (hs-CRP, IL-6, TNF-α).

## 3. Safety Thresholds & Clinical Guidance

- **General adults (no anticoagulants):** Generally well tolerated. Per NIH ODS and EFSA, the adult vitamin D Tolerable Upper Intake Level (UL) from all sources is **100 µg/day (4,000 IU/day)** (safety ceiling, not a target). No UL is established for vitamin K in the general population (FNB/NIH ODS).
- **Prescription medications & comorbidities:** Patients on **VKAs** must **never** start, stop, or change vitamin K2 supplements without direct physician/pharmacist oversight and INR monitoring. Discuss suitability with a clinician in hypercalcemia, kidney disease, nephrolithiasis, or polypharmacy.

```json
{
  "id": "vitamin_d3_plus_vitamin_k2",
  "pair_a": "Vitamin D3",
  "pair_b": "Vitamin K2",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Vitamine K2 (MK-7 / MK-4)",
  "name_en": "Vitamin D3 + Vitamin K2 (MK-7 / MK-4)",
  "subtitle_fr": "Synergie pharmacodynamique sur la carboxylation de l’ostéocalcine et de la MGP ; prudence majeure sous AVK.",
  "subtitle_en": "Pharmacodynamic synergy activating osteocalcin and MGP; major caution with vitamin K antagonists (VKAs).",
  "verdict_fr": "Synergie biologique documentée et association généralement bien tolérée chez l’adulte sans anticoagulant : la vitamine D3 stimule la synthèse de protéines dépendantes de la vitamine K (ostéocalcine, MGP), activées par la vitamine K2. Une méta-analyse d’ECR montre un gain modeste de DMO, mais les preuves cardiovasculaires restent mixtes (critère principal d’AVADEC négatif). Prudence majeure chez tout patient sous antivitamine K (AVK), où de très faibles doses de MK-7 déséquilibrent l’INR : avis médical ou pharmaceutique indispensable.",
  "verdict_en": "Mechanistically sound pharmacodynamic synergy that is generally well tolerated in adults not taking anticoagulants: vitamin D3 upregulates vitamin K-dependent proteins (osteocalcin, MGP) that vitamin K2 activates via gamma-carboxylation. An RCT meta-analysis indicates modest BMD benefits, though cardiovascular outcomes remain mixed (AVADEC primary endpoint was null). Major conditional caution applies to patients on vitamin K antagonist (VKA) anticoagulants, where even low-dose MK-7 alters INR—physician or pharmacist review is essential.",
  "mechanism_fr": "Sur le plan pharmacocinétique, les vitamines D3 (cholécalciférol) et K2 (ménaquinones MK-4/MK-7) sont toutes deux liposolubles et co-absorbées via les micelles intestinales avec les lipides alimentaires, sans antagonisme CYP3A4 ou P-gp établi aux apports nutritionnels. Sur le plan pharmacodynamique, la D3 induit la transcription de l’ostéocalcine (tissu osseux) et de la protéine matricielle Gla (MGP, paroi artérielle), tandis que la K2 agit comme cofacteur indispensable de la γ-glutamyl carboxylase (recyclée par VKORC1) pour convertir leurs formes inactives (ucOC, dp-ucMGP) en protéines actives fixant le calcium. En parallèle, cette activation de VKORC1 antagonise directement les antivitamines K.",
  "mechanism_en": "Pharmacokinetically, both vitamin D3 (cholecalciferol) and vitamin K2 (menaquinones MK-4/MK-7) are fat-soluble vitamins co-absorbed via bile-salt micelles with dietary lipids, with no established CYP3A4 or P-gp antagonism at nutritional intakes. Pharmacodynamically, vitamin D3 upregulates transcription of osteocalcin (bone) and matrix Gla-protein (MGP, arterial wall), whereas vitamin K2 is the obligate cofactor for gamma-glutamyl carboxylase (recycled by VKORC1), converting inactive undercarboxylated forms (ucOC, dp-ucMGP) into active calcium-binding proteins. Notably, this same VKORC1 pathway causes direct antagonism of vitamin K antagonist (VKA) anticoagulants.",
  "clinical_evidence_fr": "La méta-analyse de Kuang et al. (2020, 8 ECR, n = 971 ; PMID 32219282) rapporte une hausse significative de la DMO totale (effet poolé 0,316 ; IC 95 % 0,031–0,601) et une baisse marquée de l’ucOC (−0,945). Dans l’essai factoriel d’Ushiroyama (2002, n = 172, 24 mois ; PMID 11886767), K2+D3 a augmenté la DMO vertébrale (+4,92 %) contre +0,135 % sous K2 seule. À l’inverse, l’étude ancillaire de VITAL (2026, n = 771 ; PMID 42524357) ne montre aucun effet modérateur du statut initial en vitamine K sur la DMO sous D3. Côté cardiovasculaire, AVADEC (2022, n = 365 ; 720 µg MK-7 + 25 µg D3/j ; PMID 35465686) n’a pas ralenti la calcification valvulaire aortique (P = 0,64), malgré une baisse nette de la dp-ucMGP (2025 ; PMID 41100911) et un ralentissement exploratoire des calcifications coronaires ≥400 UA (P = 0,047 ; PMID 38938724).",
  "clinical_evidence_en": "A meta-analysis by Kuang et al. (2020, 8 RCTs, n = 971; PMID 32219282) found improved total BMD (pooled effect 0.316; 95% CI 0.031–0.601) and lower ucOC (−0.945). In a 24-month factorial RCT (Ushiroyama 2002, n = 172; PMID 11886767), K2+D3 raised vertebral BMD (+4.92%) versus +0.135% with K2 alone. Conversely, the VITAL ancillary analysis (2026, n = 771; PMID 42524357) found baseline vitamin K status did not modify 2-year BMD outcomes under D3. For cardiovascular endpoints, AVADEC (2022, n = 365; 720 µg MK-7 + 25 µg D3/d; PMID 35465686) showed no slowing of aortic valve calcification (P = 0.64), despite marked dp-ucMGP lowering (2025; PMID 41100911) and an exploratory attenuation of CAC progression in the CAC ≥400 AU subgroup (P = 0.047; PMID 38938724).",
  "guidance_fr": "Chez l’adulte sans traitement anticoagulant, l’association D3+K2 est bien tolérée, mais tout projet de supplémentation (choix de forme et pertinence biologique) doit s’envisager avec un médecin ou un pharmacien. Pour rappel, la limite supérieure de sécurité (UL) pour la vitamine D chez l’adulte est fixée à 100 µg/j (4 000 UI/j, toutes sources confondues ; NIH ODS et EFSA), seuil de sécurité et non cible. Aucune UL n’est établie pour la vitamine K dans la population générale. En revanche, sous antivitamine K (warfarine, acénocoumarol, fluindione, phenprocoumone), même 10 µg/j de MK-7 peuvent abaisser significativement l’INR (PMID 23530987) : ne jamais introduire, arrêter ou modifier la K2 sans avis médical/pharmaceutique et suivi de l’INR. Prudence aussi en cas d’hypercalcémie, de maladie rénale chronique ou de polymédication.",
  "guidance_en": "In adults not taking anticoagulants, D3+K2 co-supplementation is generally well tolerated; discuss individual suitability, testing, and formulation with a physician or pharmacist rather than self-dosing. For reference, the adult Tolerable Upper Intake Level (UL) for vitamin D from all sources is 100 µg/day (4,000 IU/day per NIH ODS and EFSA)—a safety ceiling, not a daily target—while no UL is established for vitamin K in the general population. However, for patients taking prescription vitamin K antagonists (warfarin, acenocoumarol, phenprocoumon, fluindione), even 10 µg/day of MK-7 can clinically lower INR (PMID 23530987): never start, stop, or alter vitamin K2 without physician/pharmacist oversight and INR monitoring. Discuss with a clinician if you have hypercalcemia, renal disease, kidney stones, or take prescription medications.",
  "pmids": [
    "32219282",
    "35465686",
    "38938724",
    "41100911",
    "23530987",
    "42524357",
    "43048924",
    "11886767"
  ],
  "refs": [
    {
      "label": "Kuang X et al. Food Funct 2020 — Vitamin K + D & BMD Meta-Analysis (PMID 32219282)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32219282/"
    },
    {
      "label": "Diederichsen ACP et al. Circulation 2022 — AVADEC Main RCT (PMID 35465686)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35465686/"
    },
    {
      "label": "Hasific S et al. JACC Adv 2023 — AVADEC CAD/CAC Subgroup (PMID 38938724)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38938724/"
    },
    {
      "label": "Hasific S et al. Atherosclerosis 2025 — AVADEC dp-ucMGP/EAT Substudy (PMID 41100911)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41100911/"
    },
    {
      "label": "Theuwissen E et al. J Thromb Haemost 2013 — Low-Dose MK-7 & VKA INR (PMID 23530987)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23530987/"
    },
    {
      "label": "Chou SH et al. JBMR Plus 2026 — VITAL Vitamin K & D BMD Analysis (PMID 42524357)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42524357/"
    }
  ]
}
```