<!-- task_key=generics_evidence_audit:seratrodast | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

# Seratrodast (AA-2414 / ABT-001) — Translational Evidence Audit

**Status:** Prescription-only (`rx: true`), **Tier 3 — Preclinical Repurposing Signal Only**. Doctor-discussion summary ONLY; NOT personal dosing or self-medication advice.

## 1. Regulatory & Off-Label Status
- **Approved indication:** Selective oral thromboxane A2 (TP) receptor antagonist approved in **Japan (PMDA, 1997, *Bronica*)** and select Asian markets (China, India) for adult **bronchial asthma**.
- **US / EU status:** **Not FDA- or EMA-approved.** US Phase II trials (ABT-001) did not advance to marketing approval; no dedicated interventional trials appear on ClinicalTrials.gov.
- **Longevity status:** **Strictly off-label.** Zero human trials evaluate lifespan, healthspan, epigenetic clocks, CVD events, CKD, or neurodegeneration.

## 2. Geroscience Rationale (Preclinical Only)
Seratrodast has a **trimethyl-1,4-benzoquinone** core analogous to ubiquinone (CoQ10) and vitamin K:
- **Ferroptosis inhibition (Tschuck et al., 2024, PMID 39578434):** Reduced to its hydroquinone form, it acts as a radical-trapping antioxidant selectively suppressing **ferroptosis** (not apoptosis/necroptosis) and reducing renal ischemia-reperfusion injury in mice.
- **CNS signals:** Inhibited neuronal ferroptosis (IC50 4.5 µM; GPX4/GSH up, JNK/p53 down) in mouse seizures (Hao et al., 2022, PMID 36075466); studied as a BBB-targeting ligand in nanoparticles for mouse stroke (Liu et al., 2025, PMID 40922536).
- **Translational gap:** Plasma protein binding exceeds 96%; **human CNS exposure, hydroquinone conversion, and anti-ferroptotic biomarkers remain unproven.**

## 3. Landmark Human Trials (Respiratory Only)
- **Samara et al., 1997 (PMID 9357394) — Phase II DB-RCT, 15 centers, n=183:** Mild-to-moderate asthma; **observed regimens: 80 or 120 mg/d vs placebo × 8 wk**. Linear PK; 120 mg/d yielded concentration-related FEV1 gains (0.222% and 0.470% per µg/mL, single vs multiple dose), larger with lower baseline %FEV1.
- **Hoshino et al., 1999 (PMID 10359886) — DB-RCT, biopsies, n=31:** **Observed regimen: 80 mg/d vs placebo × 4 mo**. Improved symptoms (p<0.05), PEF (p<0.01), diurnal PEF variation (p<0.01), and methacholine responsiveness (p<0.01), with lower submucosal EG2+ eosinophils and chemokines (MCP-3, RANTES, MIP-1α, eotaxin).
- **Tamaoki et al., 2000 (PMID 10893362) — Multicenter DB-RCT, n=45:** Sputum >20 g/d; **observed regimen: 40 mg/d vs placebo × 6 wk**. No FEV1/PEF gain, but reduced diurnal PEF variation (p=0.034), daytime symptoms (p=0.030), rescue β2-agonist use (p=0.032), sputum volume (p=0.005), viscosity (p=0.007), and albumin (p=0.028).
- **Fujimura et al., 1991 (PMID 1825100) — RCT, n=15:** **Observed regimens: 20 or 40 mg/d × 4 d**; 40 mg/d raised methacholine PC20 (0.43→0.93 mg/mL, p<0.01), 20 mg/d inactive.
- **Mixed/negative studies:** No effect on propranolol challenge (Fujimura 1999, PMID 10588635; n=9, 80 mg/d × 2 wk) or antigen-induced IAR/LAR (Obase 1998, PMID 9792572; n=6, 80 mg/d × 7 d). Controlled cough trial raised capsaicin threshold in chronic bronchitis (Ishiura 2003, PMID 12795341; n=16, 4 wk).

## 4. Pharmacokinetics & CYP Interactions
- **Human PK/PD (PMID 8162671, n=39 healthy men; PMID 9357394, n=183):** Linear two-compartment, weight-scaled kinetics: CL/F 8.5–10.7 mL/h/kg, central Vd 43.3–92.8 mL/kg (Vss ~280 mL/kg). Single-dose t1/2 ~20–22 h (longer steady-state t1/2 and higher AUC in older adults per label monographs). Ex vivo U-46619 platelet aggregation fell linearly with plasma level; LTB4/TXB2 unchanged.
- **Metabolism (Kumar et al., 1997, PMID 9010637):** Hepatic conversion to 5-HOS via **CYP3A and CYP2C9/10** (minor CYP2C8/2C19). Inhibits **CYP2C9** (tolbutamide IC50 60 µM) and **CYP2C19** ((S)-mephenytoin IC50 50 µM); CYP3A/2C9 inducers (rifampicin, phenytoin) alter exposure.

## 5. Safety, Contraindications & Monitoring
- **Liver risk:** AST/ALT, ALP, GGT elevations and rare hepatitis/jaundice in post-marketing reports. Preclinically, seratrodast **impaired liver regeneration** after 70% partial hepatectomy in rats (Mohamed 2020, PMID 32162076).
- **Contraindications:** Active/severe liver disease or hepatic impairment, hypersensitivity; avoid in pregnancy, lactation, and pediatrics. Caution with hepatotoxins (e.g., high-dose acetaminophen) and anticoagulants/antiplatelets (platelet inhibition, CYP2C9 warfarin risk, rare bleeding/thrombocytopenia).
- **Lab monitoring (physician-guided):** Baseline/periodic **AST, ALT, ALP, GGT, bilirubin**; **CBC/platelets** and **PT/INR** if on antithrombotics; baseline **eGFR, lipids, HbA1c** (no K+ toxicity signal).

## 6. Verdict — TIER 3
Novel preclinical ferroptosis inhibitor lacking FDA/EMA approval and human longevity RCTs; hepatic toxicity and DDI risks preclude off-label aging endorsement.

```json
{
  "id": "seratrodast",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Sératrodast",
  "name_en": "Seratrodast",
  "subtitle_fr": "Antagoniste des récepteurs TXA2 (TP) · signal préclinique anti-ferroptose",
  "subtitle_en": "TXA2 (TP) receptor antagonist · preclinical anti-ferroptosis signal",
  "verdict_fr": "Niveau 3 — Signal préclinique uniquement (ferroptose) ; essais humains limités à l'asthme, non approuvé FDA/EMA, hépatotoxicité limitante.",
  "verdict_en": "Tier 3 — Preclinical repurposing signal only (ferroptosis); human RCTs limited to asthma, not FDA/EMA-approved, hepatotoxicity risk.",
  "profile_fr": "Antagoniste sélectif oral des récepteurs du thromboxane A2 (TP), dérivé benzoquinone structurellement proche de l'ubiquinone (CoQ10) et de la vitamine K. Approuvé sur ordonnance au Japon (PMDA 1997, Bronica) et en Asie pour l'asthme bronchique, mais non approuvé par la FDA ni l'EMA. Intérêt géroscientifique récent issu d'études précliniques : réduit en hydroquinone, il agit comme antioxydant piégeur de radicaux inhibant sélectivement la ferroptose (lésion rénale d'ischémie-reperfusion chez la souris, ferroptose neuronale). Hors AMM et sans preuve humaine en longévité.",
  "profile_en": "Selective oral thromboxane A2 (TP) receptor antagonist bearing a trimethylbenzoquinone core analogous to ubiquinone (CoQ10) and vitamin K. Prescription-approved in Japan (PMDA 1997, Bronica) and select Asian markets for bronchial asthma, but not FDA- or EMA-approved. Repurposing interest stems from recent preclinical work showing its reduced hydroquinone form acts as a radical-trapping antioxidant that selectively inhibits ferroptosis (renal ischemia-reperfusion injury and neuronal models in mice). Strictly off-label with zero human longevity data.",
  "dose_form_fr": "Synthèse pour discussion médicale uniquement — AUCUN conseil de posologie personnelle. Comprimés oraux commercialisés hors UE/US à 40 mg et 80 mg. Schémas observés dans les essais cliniques sur l'asthme : 40 mg/j (6 semaines, expectorations), 80 mg/j (4 mois, biopsies bronchiques) et 80–120 mg/j (Phase II, 8 semaines). Aucune dose étudiée ni validée chez l'humain pour la longévité, la neuroprotection ou la ferroptose ; l'usage chez le sujet âgé expose à une AUC doublée dans les monographies japonaises.",
  "dose_form_en": "Doctor-discussion summary ONLY — NO personal dosing advice. Marketed outside US/EU as 40 mg and 80 mg oral tablets. Observed human asthma trial regimens include 40 mg/day (6 weeks, sputum), 80 mg/day (4 months, bronchial biopsies), and 80–120 mg/day (Phase II, 8 weeks). No human regimen has been studied or validated for longevity, neuroprotection, or ferroptosis modulation; Japanese label notes reduced clearance and higher exposure in older adults.",
  "safety_fr": "Contre-indiqué en cas de maladie hépatique active ou d'insuffisance hépatique sévère, d'hypersensibilité, et déconseillé pendant la grossesse, l'allaitement et chez l'enfant. Risques notables : élévation des transaminases (AST/ALT, PAL, gamma-GT), hépatite médicamenteuse et ictère rares ; freine la régénération hépatique après hépatectomie partielle chez le rat. Prudence avec les hépatotoxiques (paracétamol à forte dose) et les anticoagulants/antiagrégants (inhibition plaquettaire ex vivo, risque CYP2C9 avec warfarine, saignements/thrombopénie rares). Suivi médical : bilan hépatique (AST, ALT, PAL, gamma-GT, bilirubine), NFS/plaquettes, INR si antithrombotique, eGFR et HbA1c/lipides de base.",
  "safety_en": "Contraindicated in active liver disease or severe hepatic impairment and hypersensitivity; avoid in pregnancy, lactation, and pediatrics. Key risks include AST/ALT, ALP, and GGT elevations, rare drug-induced hepatitis/jaundice, and impaired liver regeneration after partial hepatectomy in rats. Use caution with hepatotoxic co-medications (e.g., high-dose acetaminophen) and anticoagulants/antiplatelets (ex vivo platelet inhibition, CYP2C9 warfarin interaction, rare bleeding/thrombocytopenia). Physician-guided labs: baseline/periodic AST, ALT, ALP, GGT, bilirubin; CBC/platelets and PT/INR if on antithrombotics; baseline eGFR, lipids, and HbA1c (no K+ toxicity signal).",
  "human_evidence_fr": "Aucune étude humaine sur le vieillissement, la mortalité, les événements cardiovasculaires ou la ferroptose. Toutes les preuves proviennent de petits essais respiratoires : Phase II multicentrique (n=183, 80–120 mg/j × 8 sem., hausse dose-dépendante du VEMS à 120 mg/j) ; essai avec biopsies bronchiques (n=31, 80 mg/j × 4 mois, baisse des éosinophiles EG2+, RANTES, MIP-1alpha, éotaxine et amélioration du DEP) ; essai sécrétions (n=45, 40 mg/j × 6 sem., volume/viscosité des expectorations réduits mais VEMS inchangé). Des essais plus petits (n=6 à 15) montrent un bénéfice sur PC20 méthacholine mais un échec sur le propranolol et la réponse allergénique.",
  "human_evidence_en": "Zero human trials exist for aging, mortality, cardiovascular prevention, neurodegeneration, or ferroptosis. All clinical data involve small respiratory studies: Phase II multicenter RCT (n=183, 80–120 mg/day × 8 wk; concentration-dependent FEV1 rise at 120 mg/day); bronchial biopsy RCT (n=31, 80 mg/day × 4 mo; lower EG2+ eosinophils, RANTES, MIP-1alpha, eotaxin, and better PEF); sputum RCT (n=45, 40 mg/day × 6 wk; reduced sputum volume/viscosity and rescue use, no FEV1 change). Smaller trials (n=6–15) showed higher methacholine PC20 but no effect on propranolol challenge or antigen-induced asthmatic reactions.",
  "pk_liver_fr": "Pharmacocinétique linéaire à deux compartiments liée au poids (n=39 volontaires sains et n=183 asthmatiques) : clairance orale 8,5–10,7 mL/h/kg, Vd central 43,3–92,8 mL/kg (Vss ~280 mL/kg chez l'homme sain). Demi-vie terminale ~20–22 h en dose unique (prolongée à l'équilibre et exposition accrue chez le sujet âgé selon la monographie). Liaison protéique >96 %, ce qui limite la démonstration d'une exposition cérébrale libre. Métabolisme hépatique en 5-méthylhydroxy-sératrodast (5-HOS) via CYP3A et CYP2C9/10 (mineur : CYP2C8/2C19). Inhibiteur CYP2C9 (IC50 60 µM) et CYP2C19 (IC50 50 µM) ; interactions avec inducteurs CYP3A/2C9 (rifampicine, phénytoïne) et sulfamides.",
  "pk_liver_en": "Linear two-compartment, weight-scaled kinetics in healthy males (n=39) and asthma patients (n=183): oral clearance 8.5–10.7 mL/h/kg and central Vd 43.3–92.8 mL/kg (Vss ~280 mL/kg in healthy men). Terminal t1/2 is ~20–22 h single-dose (prolonged at steady state with higher AUC in older adults per label monographs). Plasma protein binding >96%, leaving free human CNS exposure unproven. Hepatic metabolism to 5-methylhydroxy seratrodast (5-HOS) is driven by CYP3A and CYP2C9/10 (minor CYP2C8/2C19). Inhibits CYP2C9 (IC50 60 µM) and CYP2C19 (IC50 50 µM), creating interaction risk with warfarin, sulfonylureas, and CYP3A/2C9 inducers (rifampicin, phenytoin).",
  "pmids": [
    "9357394",
    "10359886",
    "10893362",
    "1825100",
    "8162671",
    "9010637",
    "39578434",
    "32162076"
  ],
  "refs": [
    {
      "label": "Samara 1997 — Phase II Asthma RCT & PK/PD (n=183)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9357394/"
    },
    {
      "label": "Hoshino 1999 — Bronchial Biopsy RCT (n=31, 4 mo)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10359886/"
    },
    {
      "label": "Tamaoki 2000 — Sputum Asthma RCT (n=45, 6 wk)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10893362/"
    },
    {
      "label": "Hussein 1994 — Human PK & Platelet PD (n=39)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8162671/"
    },
    {
      "label": "Kumar 1997 — Human CYP3A/CYP2C9 Metabolism",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9010637/"
    },
    {
      "label": "Tschuck 2024 — Ferroptosis Inhibition (Preclinical)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39578434/"
    }
  ]
}
```