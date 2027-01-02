<!-- task_key=generics_evidence_audit:indobufen | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Indobufen — Clinical & Longevity Evidence Audit (Rx-Only)

> **Scope:** Prescription-only (`rx: true`), **doctor-discussion summary ONLY** — never personal dosing or self-medication advice. No US FDA approval or label (`openFDA`: 404). **Off-label / unapproved for longevity, healthspan, or primary CV prevention.**

## Verdict: `TIER_3` (Niche Secondary-Prevention Option; No Longevity Evidence)

Indobufen (`PubChem CID 107641`, racemic 2-[p-(1-oxo-2-isoindolinyl)phenyl]butyric acid) is a reversible platelet COX-1 inhibitor prescribed regionally—mainly China and historically parts of Europe—as an aspirin alternative. It has **zero human primary-prevention, healthspan, or longevity RCTs**, and its largest double-blind monotherapy RCT (**INSURE**) **failed non-inferiority** versus aspirin for recurrent stroke.

## Landmark Human RCTs & Meta-Analyses

- **OPTION (`PMID 36335890`, *Circulation* 2023; n=4,551, China):** Open-label, endpoint-blinded RCT in troponin-negative DES PCI comparing **indobufen 100 mg BID + clopidogrel 75 mg/d** vs **aspirin 100 mg/d + clopidogrel 75 mg/d** for 12 months. Net 1-yr primary composite: **4.47% vs 6.11%** (HR 0.73, 95% CI 0.56–0.94; Pnoninf<0.001; P=0.015), driven by lower BARC 2/3/5 bleeding (**2.97% vs 4.71%**, HR 0.63, 0.46–0.85, P=0.002; mainly BARC 2: 1.68% vs 3.49%). CV death (0.13% vs 0.17%), nonfatal MI (0.40% vs 0.44%), ischemic stroke (0.80% vs 0.83%), and stent thrombosis (0.22% vs 0.17%) were similar (all P>0.05). Limits: open-label, lower-risk Chinese cohort.
- **INSURE (`PMID 37121237`, *Lancet Neurol* 2023; n=5,438, China, NCT03871517):** Double-blind, double-dummy RCT in acute ischemic stroke (NIHSS 4–18, ages 18–80) comparing **indobufen 100 mg BID** vs **aspirin 100 mg/d** for 90 days. Recurrent stroke: **7.9% (213/2,715) vs 6.4% (175/2,723)** (HR 1.23, 95% CI 1.01–1.50; Pnoninf=0.44 vs 1.25 margin) — **failed non-inferiority** (lower CI >1.00 suggests inferiority). Moderate/severe bleeding did not differ (0.7% vs 1.0%; HR 0.63, 0.35–1.15; P=0.13); total AEs matched (24.5% vs 24.9%).
- **Why OPTION vs INSURE diverged (`PMID 43079099`, *J Thromb Thrombolysis* 2026):** Reversible partial COX-1 blockade may suffice alongside P2Y12 inhibition (clopidogrel) in elective PCI, yet appears inadequate as monotherapy in acute stroke.
- **SIFA (`PMID 9158644`, *Stroke* 1997; n=916, pre-DOAC):** Nonrheumatic AF with recent cerebral ischemia; **indobufen 100–200 mg BID** vs warfarin (INR 2.0–3.5), 12 mo. Composite: 10.6% vs 9.0% (NS); 4 major GI bleeds (0.9%) occurred only with warfarin. Superseded by DOACs.
- **Meta-analyses (2025–2026):**
  - *J Int Med Res* 2026 NMA (`PMID 42706689`; 11 trials, >55,000 PCI patients): vs aspirin+clopidogrel, indobufen+clopidogrel showed **no difference** in BARC 3/5 bleeding (OR 1.05, 0.62–1.78), MI (0.91, 0.29–2.89), stent thrombosis (1.27, 0.34–4.74), or stroke (0.96, 0.27–3.44); lower BARC 2–5 only in disconnected comparison (OR 0.62, 0.45–0.84). Single bridging trials, no closed loops.
  - *Front Pharmacol* 2026 MA (`PMID 42568442`, correction `PMID 42835357`; 12 studies, n=7,928 PCI): similar MACE (OR 0.89, 0.73–1.10) and lower bleeding (OR 0.51, 0.35–0.74, P<0.001).
  - *Vascul Pharmacol* 2025 MA+TSA (`PMID 39862902`; 5 studies, n=11,943): 1-yr composite RR 1.13 (0.99–1.29), major bleeding RR 0.73 (0.41–1.31), any bleeding RR 0.65 (0.43–0.98, I²=87%); **RCT subgroup signaled marginally higher ischemic stroke (RR 1.18, 1.00–1.39, P=0.05)**.
- **Exploratory signals:** STEMI/rodent data (`PMID 42603635`) describe AKT/AMPK activation, lower IL-1β/IL-12, higher IL-10; a 60-patient CAPD RCT (`PMID 36357159`) showed lower TNF-α/TGF-β1. Hypothesis-generating only.

## Observed Trial Regimens, PK, Monitoring & Contraindications

- **Observed regimens (not personal advice):** `100 mg BID` (OPTION, INSURE); `100–200 mg BID` (SIFA). LC-MS/MS PK work (`PMID 42524182`) notes renal reduction (moderate CKD: 100 mg QD; severe: 1/3–1/4 dose; CRRT: typically unchanged).
- **PK & clearance:** Complete oral absorption (food slightly lowers Cmax/AUC, `PMID 456404`); **t½ 7–8 h** (`PMID 456403`; **6.2 h [S] vs 8.7 h [R]**, `PMID 1596290`); **~99% protein-bound** (`PMID 12237835`); **>70% renal excretion in 48 h** as unchanged drug + glucuronide (`PMID 456403`).
- **Clinician-guided labs:** eGFR/creatinine (renal clearance; lower 1-yr eGFR in older PCI cohort, `PMID 39686662`), CBC/hemoglobin (occult bleeding), AST/ALT baseline (glucuronidation), bleeding/GI symptoms, plus CV labs (lipids, HbA1c, K+ with RAAS/NSAIDs). No dedicated human DILI signal seen in reviewed RCTs.
- **Contraindications:** Active bleeding, peptic ulcer/recent GI bleed, indobufen/NSAID hypersensitivity, unadjusted severe CKD, concurrent anticoagulants/NSAIDs.

```json
{
  "id": "indobufen",
  "tier": 3,
  "category": "cardio",
  "rx": true,
  "name_fr": "Indobufène",
  "name_en": "Indobufen",
  "subtitle_fr": "Antiagrégant COX-1 réversible sur ordonnance (alternative à l'aspirine)",
  "subtitle_en": "Rx reversible COX-1 antiplatelet (regional aspirin alternative)",
  "verdict_fr": "TIER 3 — Niche prévention secondaire CV ; aucune preuve longévité",
  "verdict_en": "TIER 3 — Niche secondary CV alternative; no longevity evidence",
  "profile_fr": "L'indobufène est un inhibiteur réversible de la cyclooxygénase-1 (COX-1) plaquettaire, prescrit principalement en Chine et historiquement dans certains pays européens comme alternative à l'aspirine en prévention secondaire athérothrombotique. Aucune autorisation FDA aux États-Unis (openFDA : aucune fiche approuvée) et aucune indication validée en longévité, prévention primaire ou santé cardiovasculaire de l'adulte sain. Synthèse strictement informative destinée au dialogue médecin-patient, jamais à l'automédication. Des signaux précliniques AKT/AMPK et anti-inflammatoires restent exploratoires.",
  "profile_en": "Indobufen is a reversible platelet cyclooxygenase-1 (COX-1) inhibitor prescribed mainly in China and historically in parts of Europe as an aspirin-sparing antiplatelet for secondary atherothrombotic prevention. It has no US FDA approval or drug label (openFDA lookup negative) and is completely off-label for longevity, healthspan, or primary prevention in healthy adults. Strictly a doctor-discussion summary, not self-medication advice. Preliminary AKT/AMPK and cytokine signals in MI models remain exploratory only.",
  "dose_form_fr": "Comprimés oraux prescrits sur ordonnance (non autorisé aux États-Unis ; disponible dans certains marchés comme la Chine). Schémas observés exclusivement dans les essais cliniques publiés — sans recommandation personnelle : 100 mg deux fois par jour avec clopidogrel 75 mg/j sur 12 mois (essai OPTION post-stent DES) ou en monothérapie sur 90 jours (INSURE post-AVC) ; 100 à 200 mg deux fois par jour dans d'anciens essais (SIFA). Une étude LC-MS/MS suggère d'adapter en cas d'insuffisance rénale (modérée : 100 mg/j ; sévère : 1/3 à 1/4 de la dose standard ; CRRT : souvent inchangé). Toute adaptation relève exclusivement d'un médecin.",
  "dose_form_en": "Prescription oral tablets (no US FDA approval; marketed regionally, notably in China). Strictly summarizing observed clinical-trial regimens—NOT personal dosing advice: 100 mg twice daily plus clopidogrel 75 mg/d for 12 months (OPTION post-DES PCI) or as monotherapy for 90 days (INSURE acute stroke); 100–200 mg twice daily in older trials (SIFA). Clinical LC-MS/MS PK work notes reduced exposure targets in CKD (moderate: 100 mg once daily; severe: 1/3–1/4 of standard dose; CRRT: generally unchanged). Any prescription or substitution requires clinician oversight.",
  "safety_fr": "Contre-indications et précautions majeures : hémorragie active, ulcère gastroduodénal évolutif ou saignement digestif récent, hypersensibilité à l'indobufène/AINS, insuffisance rénale sévère non ajustée et co-prescription risquée avec anticoagulants ou AINS. Même si les saignements mineurs (BARC 2) sont réduits dans OPTION, les hémorragies majeures (BARC 3/5) ne diffèrent pas significativement dans la méta-analyse en réseau 2026. Suivi biologique à discuter avec le médecin : eGFR/créatinine (élimination rénale >70 % ; baisse d'eGFR observée à 1 an chez des patients âgés), NFS/hémoglobine (saignement occulte), bilan hépatique de base (glucuronidation), et contexte CV global (lipides, HbA1c, K+ si IEC/ARA2). Aucun signal humain spécifique d'hépatotoxicité sévère identifié dans les essais consultés.",
  "safety_en": "Major contraindications and cautions include active bleeding, active peptic ulcer disease or recent GI hemorrhage, hypersensitivity to indobufen/NSAIDs, unadjusted severe renal impairment, and concomitant anticoagulants or NSAIDs. While minor bleeding (BARC 2) fell in OPTION, major bleeding (BARC 3/5) did not differ in the 2026 network meta-analysis. Clinician-guided monitoring to discuss: eGFR/creatinine (>70% renal excretion; lower 1-year eGFR noted in an older PCI cohort), CBC/hemoglobin for occult bleeding, baseline liver transaminases (glucuronidation), and standard CV context (lipids, HbA1c, K+ if on RAAS blockade). No dedicated human DILI signal was noted in reviewed RCTs.",
  "human_evidence_fr": "Aucun essai randomisé humain en longévité ou prévention primaire. En prévention secondaire : OPTION (Circulation 2023, n=4 551, Chine, stent DES troponine négative, ouvert) a montré un critère net à 1 an réduit avec indobufène+clopidogrel vs aspirine+clopidogrel (4,47 % vs 6,11 %, HR 0,73 [0,56–0,94], P=0,015), tiré par les saignements BARC 2/3/5 (2,97 % vs 4,71 %, HR 0,63) sans différence ischémique. À l'inverse, INSURE (Lancet Neurol 2023, n=5 438, double aveugle, AVC aigu NIHSS 4–18) a ÉCHOUÉ à la non-infériorité à 90 jours : récidive d'AVC 7,9 % vs 6,4 % (HR 1,23 [1,01–1,50], Pnoninf=0,44), sans baisse significative des hémorragies graves (0,7 % vs 1,0 %). SIFA (1997, n=916, FA pré-AOD) était comparable à la warfarine. Une méta-analyse 2025 (n=11 943) signale même un risque d'AVC ischémique marginalement accru dans le sous-groupe ECR (RR 1,18 [1,00–1,39]).",
  "human_evidence_en": "Zero human RCTs for longevity or primary prevention. In secondary prevention, OPTION (Circulation 2023, n=4,551, China, open-label, troponin-negative DES PCI) cut 1-year net events with indobufen+clopidogrel vs aspirin+clopidogrel (4.47% vs 6.11%, HR 0.73 [0.56–0.94], P=0.015), driven by less BARC 2/3/5 bleeding (2.97% vs 4.71%, HR 0.63) with similar ischemic events. Conversely, INSURE (Lancet Neurol 2023, n=5,438, double-blind, acute stroke NIHSS 4–18) FAILED 90-day non-inferiority: recurrent stroke 7.9% vs 6.4% (HR 1.23 [1.01–1.50], Pnoninf=0.44) without significant reduction in moderate/severe bleeding (0.7% vs 1.0%). SIFA (1997, n=916, pre-DOAC AF) matched warfarin. A 2025 meta-analysis (n=11,943) flagged marginally higher ischemic stroke in RCTs (RR 1.18 [1.00–1.39]); background P2Y12 blockade likely explains OPTION vs INSURE divergence.",
  "pk_liver_fr": "Absorption orale complète (légèrement ralentie/atténuée par l'alimentation sans perte majeure d'exposition). Liaison très forte aux protéines plasmatiques (~99 %, fraction libre ~0,43–0,45 % après dose unique et ~1 % à l'état d'équilibre, compétition énantiosélective sur l'albumine). Demi-vie plasmatique courte : 7 à 8 h au total (énantiosélectivité : 6,2 h pour la forme S vs 8,7 h pour la forme R), d'où la prise biquotidienne étudiée dans les essais et le caractère réversible de l'inhibition COX-1. Élimination majoritairement rénale (>70 % retrouvés dans les urines en 48 h sous forme inchangée et glucuronide), imposant la prudence en cas d'insuffisance rénale. Métabolisme par glucuronidation (hépatique) sans signal humain spécifique d'atteinte hépatique médicamenteuse sévère dans les essais revus.",
  "pk_liver_en": "Complete oral absorption (slightly reduced Cmax/AUC with food, not substantially impaired). Highly plasma protein-bound (~99%; unbound fraction ~0.43–0.45% single dose, rising toward ~1% at steady state with enantioselective HSA competition). Short plasma half-life of 7–8 h overall (6.2 h [S-enantiomer] vs 8.7 h [R-enantiomer]), explaining reversible COX-1 blockade and twice-daily trial dosing. Predominantly renal clearance (>70% recovered in urine within 48 h as unchanged drug plus glucuronide), warranting caution and clinician-guided adjustment in CKD. Cleared partly via glucuronidation; no prominent DILI or severe liver-injury signal reported in reviewed RCTs, though baseline transaminase awareness remains prudent.",
  "pmids": [
    "36335890",
    "37121237",
    "9158644",
    "42706689",
    "42568442",
    "39862902",
    "43079099",
    "456403"
  ],
  "refs": [
    {
      "label": "OPTION RCT (Circulation 2023, PMID 36335890)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36335890/"
    },
    {
      "label": "INSURE RCT (Lancet Neurol 2023, PMID 37121237)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37121237/"
    },
    {
      "label": "SIFA RCT (Stroke 1997, PMID 9158644)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9158644/"
    },
    {
      "label": "PCI Network Meta-Analysis (J Int Med Res 2026, PMID 42706689)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42706689/"
    },
    {
      "label": "Indobufen vs Aspirin MA (Vascul Pharmacol 2025, PMID 39862902)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39862902/"
    },
    {
      "label": "PubChem Compound Summary: Indobufen (CID 107641)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/107641"
    }
  ]
}
```