<!-- task_key=generics_evidence_audit:actarit | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Actarit (MS-932 / Orcl) — Evidence Audit

> **Rx-Only Notice:** Doctor-discussion summary only — NOT personal dosing, prescribing, or self-medication advice. Actarit lacks FDA/EMA approval and is **not supported** for longevity.

## 1. Regulatory & Corpus Snapshot
- **Identity:** Actarit (4-acetylaminophenylacetic acid, JAN/INN, CAS 18699-02-0, C10H11NO3, MW 193.20; **Orcl®**, KEGG `D01395`), csDMARD (`DG01985`).
- **Status:** Approved in **Japan** (`D01395<JP>`) for RA. **Not FDA-approved** (openFDA `drugsfda` HTTP 404); ChEMBL `CHEMBL1885632`: `max_phase: 2.0`, `first_approval: None`. Unapproved worldwide for aging.
- **Database Audit:** Broad PubMed: **36 records** (32 Title/Abstract), **0 meta-analyses/systematic reviews**, **0 human/animal longevity or mortality trials**. ClinicalTrials.gov: **0 actarit trials** (fuzzy hit `NCT03660059` = ASP015K/peficitinib). Pre-fetched `32289062` (2018) is a generic RA nanomedicine review, excluded from core evidence.

## 2. Human Clinical Studies (RA Only; No Aging Trials)
All indexed human trials are small, early-2000s Japanese RA studies:
- **PMID 10949718** (Nakamura et al., 2000, *Clin Exp Rheumatol* 18(4):445-50): PubMed-tagged RCT, though abstract describes **n = 37** RA patients stratified into early (I-II) vs advanced (III-IV) over **24 wk** (no placebo stated). Group I improved (stiffness, joints, grip, pain, mHAQ, ESR, CRP, Lansbury; NO fell wk 8); Group II did not improve in stiffness, pain, ESR, or CRP (NO fell wk 20).
- **PMID 24383899** (Nagaoka et al., 2002, *Mod Rheumatol* 12(2):118-27): Open-label, single-arm **n = 20** elderly RA; observed regimen **300 mg/d, 48 wk**. ACR20 70% (14/20), ACR50 35% (7/20), no ADRs reported. High bias risk (uncontrolled).
- **PMID 24383564** (Aso et al., 2000, *Mod Rheumatol* 10(2):103-9): Open-label add-on (**n = 34** enrolled, 32 completed); **300 mg/d + MTX 2.5-10 mg/wk, 24 wk** in MTX-refractory RA. Reported: 16 (50.0%) conventional JRA, 9 (31.0%) ACR criteria; no severe ADRs.
- **PMID 11505513** (Sakurai et al., 2001, *Ryumachi* 41(3):635-45): Gold-resistant RA add-on; global improvement 30.8% (12/39); ADRs **6/75 (8.0%)**, none serious.
- **Context:** No bone-marker change (NTX/DPD/BAP) at 6 mo (n = 14, `17164995`); maintenance "escape phenomenon" with rising CRP/ESR (`15738628`); oral **100 mg** tablet bioequivalence assay (`21969744`).

## 3. Mechanisms & Pharmacokinetics
- **Mechanisms:** Suppresses TNF-alpha, IL-1beta, MMP-1, CD44, ICAM-1, and VLA-4 in human RA synovial cells at 10^-5–10^-6 M (`9918236`). Animal models: Peyer's patch CD4+ T-cell IgA suppression (`8586490`), CIA (`8135880`), EAE (`9716259`), no PGE2/COX inhibition (`2168705`). **First validated direct target:** carbonic anhydrase II (**CAII**, `IC50 = 422 nM`, `33227945`); ROR-gamma predicted in silico only.
- **PK Gap & ADME:** Detailed human ADME (exact t1/2, CYP, renal clearance) is **sparsely indexed in English PubMed**; consult the official PMDA label. Across 4 animal species (`14C-actarit`, `2222556`): `Tmax 0.4-1.3 h`, `72-100%` bioavailability, **short t1/2 (`1.24-2.58 h`)**, **predominant urinary excretion** (biliary 1.42% in rats), highest levels in **kidney and GI tract**. Repeated rat dosing (`2222557`): no accumulation or hepatic enzyme induction, but **placental transfer** (slower fetal clearance) and **milk excretion**. Formulations cite plasma fluctuations (`32104464`) and oral nephrotoxicity/GI concerns (`18054182`).

## 4. Safety, DDIs, Monitoring & Contraindications
- **Hazards:** Photosensitivity case (`9145282`) and in vitro radical phototoxicity under UV >= 300 nm (`18540480`); nephrotoxicity/GI rationale (`18054182`); polypharmacy reports of ARF (mainly mizoribine, `15291254`) and emphysematous cystitis with prednisolone + cyclosporine (`33717783`).
- **KEGG DDIs (`D01395`):** Flagged (mechanisms unclassified in export): **tacrolimus, voclosporin, leflunomide, tocilizumab, warfarin potassium, cholestyramine**.
- **Monitoring (RA only):** Baseline/periodic **eGFR, creatinine, urinalysis, AST/ALT, CBC, electrolytes/K+/bicarbonate** (CAII + renal clearance), **CRP/ESR**, and **INR** (warfarin). **Lipids/HbA1c:** no specific drug signal or longevity benefit.
- **Contraindications/Precautions (verify PMDA label):** Hypersensitivity, severe renal impairment, pregnancy/lactation, photosensitivity/UV, nephrotoxic or immunosuppressive polypharmacy.

## 5. Verdict — TIER_4
Zero longevity evidence (human or animal), 0 meta-analyses, no FDA/EU approval, outdated small RA trials with escape phenomenon, short renal-cleared kinetics, photosensitivity, CAII inhibition (422 nM), and major DDIs preclude longevity repurposing.

```json
{
  "id": "actarit",
  "tier": 4,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Actarit",
  "name_en": "Actarit",
  "subtitle_fr": "DMARD japonais (Orcl) sans preuve en longévité ni approbation FDA/UE",
  "subtitle_en": "Japan-only RA DMARD (Orcl) with zero longevity evidence or FDA/EU approval",
  "verdict_fr": "TIER 4 — Non soutenu pour la longévité. Zéro essai gérontologique, aucune approbation FDA/UE, petits essais PR anciens et signaux rénaux/phototoxiques.",
  "verdict_en": "TIER 4 — Unsupported for longevity. Zero geroscience trials, no FDA/EU approval, small legacy RA studies, and renal/phototoxicity concerns.",
  "profile_fr": "L'actarit (MS-932, 4-acétylaminophénylacétique, spécialité japonaise Orcl) est un DMARD synthétique conventionnel et immunomodulateur approuvé au Japon contre la polyarthrite rhumatoïde (PR), non approuvé par la FDA ni par l'EMA. Sur cellules synoviales humaines PR (10^-5–10^-6 M), il réduit TNF-α, IL-1β, MMP-1 et les molécules d'adhésion CD44/ICAM-1/VLA-4 (PMID 9918236). En 2020, l'anhydrase carbonique II (CAII) a été validée comme première cible moléculaire directe (IC50 = 422 nM, PMID 33227945). Aucune donnée sur la longévité, la sénescence ou la mortalité n'existe.",
  "profile_en": "Actarit (MS-932, 4-acetylaminophenylacetic acid, Japanese brand Orcl) is a conventional synthetic DMARD and immunomodulator approved in Japan for rheumatoid arthritis (RA), but unapproved by the US FDA or EU EMA. In human RA primary synovial cells (10^-5–10^-6 M), it suppresses TNF-alpha, IL-1beta, MMP-1, and adhesion molecules CD44, ICAM-1, and VLA-4 (PMID 9918236). Carbonic anhydrase II (CAII) was validated in 2020 as its first direct molecular target (IC50 = 422 nM, PMID 33227945). No data exist for lifespan, senescence, or mortality.",
  "dose_form_fr": "Comprimés oraux de 100 mg (prescription uniquement au Japon pour la PR ; hors AMM partout pour la longévité). Aucun conseil de posologie personnelle ni d'automédication. Les schémas rapportés uniquement dans les essais PR publiés utilisaient typiquement 300 mg/j par voie orale sur 24 semaines en association au méthotrexate (PMID 24383564) ou 48 semaines chez le sujet âgé (PMID 24383899). Toute utilisation relève exclusivement d'un rhumatologue dans un pays où le médicament est autorisé.",
  "dose_form_en": "Oral 100 mg tablets (Rx-only in Japan for RA; unapproved/off-label worldwide for longevity). No personal dosing or self-medication advice. Strictly as observed trial regimens in published RA studies, protocols evaluated 300 mg/day orally for 24 weeks added to methotrexate (PMID 24383564) or 48 weeks in elderly RA (PMID 24383899). Clinical use belongs solely under a rheumatologist in jurisdictions where the drug is legally approved.",
  "safety_fr": "Risques documentés : phototoxicité/photosensibilisation radicalaire sous UV ≥ 300 nm (PMID 18540480), exposition rénale et digestive élevée (PMID 2222556), et inhibition hors cible de la CAII (IC50 = 422 nM, PMID 33227945). Interactions listées par KEGG D01395 (mécanismes à vérifier sur notice PMDA) : tacrolimus, voclosporine, léflunomide, tocilizumab, warfarine et cholestyramine. Précautions : insuffisance rénale sévère, grossesse/allaitement, hypersensibilité, exposition UV. Suivi médical prudent en PR : DFGe/créatinine, bandelette urinaire, bilan hépatique (ASAT/ALAT), NFS, ionogramme/K+/bicarbonates, CRP/VS et INR si warfarine. Lipides/HbA1c : aucun bénéfice ni signal spécifique démontré.",
  "safety_en": "Documented hazards: UV >= 300 nm radical-mediated photosensitization/phototoxicity (PMID 18540480), high renal and GI exposure (PMID 2222556), and off-target CAII inhibition (IC50 = 422 nM, PMID 33227945). KEGG D01395 flags interactions (verify mechanisms on PMDA label) with tacrolimus, voclosporin, leflunomide, tocilizumab, warfarin, and cholestyramine. Precautions: severe renal impairment, pregnancy/lactation, hypersensitivity, heavy UV exposure. Prudent RA monitoring: eGFR/creatinine, urinalysis, AST/ALT, CBC, electrolytes/K+/bicarbonate, CRP/ESR, and INR with warfarin. Lipids/HbA1c: no specific benefit or drug signal documented.",
  "human_evidence_fr": "Sur 36 références PubMed : 0 méta-analyse, 0 essai sur la longévité/santé globale et 0 étude enregistrée sur ClinicalTrials.gov. Les études humaines publiées sont d'anciens petits essais japonais dans la PR. PMID 10949718 (n = 37, 24 sem., classé RCT par PubMed mais décrit comme stratifié par sévérité sans placebo dans le résumé) montre un bénéfice uniquement aux stades I–II avec baisse du NO sérique à S8. PMID 24383899 (n = 20, ouvert, 48 sem., 300 mg/j) rapporte 70 % d'ACR20 et 35 % d'ACR50 sans groupe contrôle. En ajout au MTX (n = 34 inclus, 32 ayant terminé, PMID 24383564) : 50,0 % d'amélioration conventionnelle et 31,0 % ACR. En ajout aux sels d'or : 30,8 % (12/39) améliorés, 8,0 % (6/75) d'effets indésirables non graves (PMID 11505513).",
  "human_evidence_en": "Across 36 PubMed records: 0 meta-analyses, 0 longevity/healthspan trials, and 0 ClinicalTrials.gov entries. Published human studies are small legacy Japanese RA trials. PMID 10949718 (n = 37, 24 wk; PubMed-tagged RCT, though abstract describes severity stratification without placebo) showed benefit only in stages I–II alongside lower serum NO at week 8. PMID 24383899 (n = 20, open-label, 48 wk, 300 mg/d) reported 70% ACR20 and 35% ACR50 with no control arm. Add-on to MTX (n = 34 enrolled, 32 completed, PMID 24383564) reported 50.0% conventional and 31.0% ACR improvement. Gold-agent add-on showed 30.8% (12/39) global improvement with 8.0% (6/75) non-serious ADRs (PMID 11505513).",
  "pk_liver_fr": "Les données ADME humaines complètes (demi-vie exacte, CYP, clairance rénale) sont très peu indexées dans PubMed en anglais : consulter la notice officielle PMDA japonaise. Chez l'animal (souris, rat, chien, singe, 14C-actarit, PMID 2222556), l'absorption orale est rapide (Tmax 0,4–1,3 h), la biodisponibilité élevée (72–100 %) et la demi-vie d'élimination courte (1,24–2,58 h). L'excrétion est quasi exclusivement urinaire (bilaire 1,42 % chez le rat), avec concentrations tissulaires maximales dans le rein et le tube digestif. Ces caractéristiques imposent une vigilance rénale stricte et expliquent l'exposition plasmatique fluctuante des comprimés classiques.",
  "pk_liver_en": "Detailed human ADME parameters (exact half-life, CYP pathways, renal clearance) are sparsely indexed in English PubMed literature; consult the official Japanese PMDA label. Across four animal species (mouse, rat, dog, monkey; 14C-actarit, PMID 2222556), oral absorption is rapid (Tmax 0.4–1.3 h), systemic bioavailability is high (72–100%), and elimination half-life is short (1.24–2.58 h). Excretion is almost entirely urinary (biliary excretion only 1.42% in rats), with highest tissue concentrations in kidney and GI tract. This renal elimination profile warrants renal vigilance and drives plasma fluctuations with standard tablets.",
  "pmids": [
    "10949718",
    "24383899",
    "24383564",
    "11505513",
    "33227945",
    "9918236",
    "2222556",
    "18540480"
  ],
  "refs": [
    {
      "label": "PubMed 10949718 — Nakamura et al. (2000), Clin Exp Rheumatol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10949718/"
    },
    {
      "label": "PubMed 24383899 — Nagaoka et al. (2002), Mod Rheumatol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24383899/"
    },
    {
      "label": "PubMed 24383564 — Aso et al. (2000), Mod Rheumatol",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24383564/"
    },
    {
      "label": "PubMed 33227945 — Ghislat et al. (2020), Biomolecules (CAII)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33227945/"
    },
    {
      "label": "PubMed 2222556 — Sugihara et al. (1990), Preclinical ADME",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2222556/"
    },
    {
      "label": "KEGG Drug D01395 — Actarit (JAN/INN, Orcl, DDI)",
      "url": "https://www.genome.jp/entry/D01395"
    }
  ]
}
```