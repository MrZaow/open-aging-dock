<!-- task_key=generics_evidence_audit:diazoxide | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Clinical Audit: Diazoxide (Rx-Only K-ATP Opener)

> **Doctor-discussion summary only (`rx: true`).** Not a prescription, dosing protocol, or self-medication advice.

### 1. Mechanism & Rationale
Diazoxide opens ATP-sensitive potassium channels: **SUR1/Kir6.2** (beta cells, hypothalamic orexigenic neurons) and mitochondrial **mitoKATP**. Aging-biology hypotheses focus on hyperinsulinemia suppression and ischemic preconditioning (Shafiei et al., 2026, PMID 43037234). **Zero human lifespan, mortality, or healthy-aging RCTs exist.**

### 2. Regulatory & Off-Label Status
- **FDA 1973 (Proglycem, NDA 017453):** Oral IR approved for symptomatic hyperinsulinemic hypoglycemia.
- **FDA Mar 26, 2025 (Vykat XR, NDA 216665):** Extended-release diazoxide choline (DCCR) approved for hyperphagia in Prader-Willi syndrome (PWS, age ≥4 yr).
- **EMA (EU):** *Viokat* (DCCR) MAA **voluntarily withdrawn Apr 6, 2026** after CHMP feedback on data sufficiency.
- **Off-label:** Obesity, cardioprotection, and longevity are unapproved off-label uses.

### 3. Human Trials & Observed Regimens
*(Observed trial regimens only — never personal dosing guidance.)*
- **DESTINY PWS Phase 3 (Miller 2023; PMID 36639249):** 13 wk, 2:1 RCT (n=127, once-daily DCCR). **Missed primary HQ-CT** (LSmean -5.94 vs -4.27, P=0.198). Severe subgroup (P=0.012), CGI-I (P=0.029), fat mass (P=0.023), and pre-COVID analysis (P=0.037) favored DCCR; TEAEs 83.3% vs 73.8%.
- **PWS OLE (Miller 2024; PMID 37919617):** 52 wk, n=125 uncontrolled. HQ-CT -9.9 (P<0.0001); insulin/leptin fell, adiponectin/lean mass rose (all P<0.004).
- **PWS Withdrawal Phase 3 (Miller 2026; PMID 41482637):** 16 wk, n=77 (DCCR 38 vs placebo 39). **Met primary endpoint:** HQ-CT +7.6 placebo vs +2.6 DCCR (P=0.0022); weight diff -1.6 kg (-3.1 to -0.1).
- **Obese Men RCT (Loves 2018; PMID 29618011):** 6 mo + diet/exercise; mean MTD **422 ± 44 mg/d (200–700 mg/d)**. Fasting insulin **-72.3% vs -23.0% (P<0.001)**, better BP/lipids, but glucose +0.6 mmol/L (P=0.04), HbA1c +0.2% (P=0.17); dose-limiting edema (n=11), hyperglycemia (n=6), nausea (n=2).
- **Obese Adults RCT (Alemzadeh 1998; PMID 9626118):** 8 wk, n=24 (Optifast), **2 mg/kg/d (max 200 mg/d, 3 doses)**. Weight loss 9.5% vs 4.6% (P<0.001), fat loss (P<0.01), no excess hyperglycemia.
- **Pediatric Hypothalamic Obesity (Brauner 2016; PMID 27603903):** n=40 (35 evaluable), **4 mg/kg/d**. No weight benefit at 2 mo (-0.9% vs -0.5%, NS); **3/18 developed diabetes** (days 10–35).
- **Cardiac Surgery Phase I (Bradshaw 2026; PMID 42079926):** Uncontrolled (n=30), *intracoronary* diazoxide in cardioplegia; stunning 2/30 (6.7%), LVEF +2.1 ± 4.9%. Acute operative use only.

### 4. Pharmacokinetics & Organ Impairment
- **Half-life:** ~24–36 h (IR adults); **~106 h** (DCCR in PWS, FDA label). Overdose requires up to 7 d (IR) or 3 wk (DCCR) monitoring.
- **Binding/Metabolism:** >90% protein-bound. **CYP3A4/CYP1A2 substrate; CYP1A2 inhibitor**; major metabolite M1.
- **Excretion:** Renal (85–92% urine, ~31% unchanged; ~2% feces).
- **Impairment:** Vykat XR **not recommended** in hepatic or renal impairment; Proglycem needs dose reduction and closer monitoring in renal dysfunction.

### 5. Safety, Contraindications & Lab Monitoring
- **Risks:** Hyperglycemia, overt diabetes, rare hyperosmolar hyperglycemic state with AKI/dehydration (PMID 39695044); antidiuretic Na+/water retention → edema/CHF (PMID 43190886); hyperuricemia; hypertrichosis; rare thrombocytopenia; **pulmonary hypertension** (2015 FDA infant warning; VigiBase signal, Montani 2023, PMID 37965230).
- **Contraindications:** Diazoxide/thiazide hypersensitivity; surgically/specifically correctable functional hypoglycemia (Proglycem).
- **Monitoring:** Fasting glucose, **HbA1c**, **eGFR/creatinine**, **Na+/K+**, **uric acid**, **lipids**, CBC/platelets, BP/weight/edema, respiratory signs.

### 6. Verdict: TIER_3
Efficacy is confined to rare hyperinsulinemic/PWS niches and short-term insulin suppression. Absent longevity RCTs, missed DESTINY PWS primary endpoint, 2026 EMA withdrawal, and serious diabetogenic, fluid-overload, and pulmonary-vascular risks make off-label healthy-aging use **unfavorable** (specialist Rx only).

```json
{
  "id": "diazoxide",
  "tier": 3,
  "category": "cells",
  "rx": true,
  "name_fr": "Diazoxide",
  "name_en": "Diazoxide",
  "subtitle_fr": "Ouvreur de canaux K-ATP (SUR1/mitoKATP) — niches métaboliques, zéro preuve longévité",
  "subtitle_en": "K-ATP channel opener (SUR1/mitoKATP) — metabolic niches, zero longevity trials",
  "verdict_fr": "Palier 3 — Preuves de niche, rapport bénéfice/risque défavorable hors AMM (longévité)",
  "verdict_en": "Tier 3 — Niche evidence, unfavorable off-label risk-benefit for longevity",
  "profile_fr": "Le diazoxide est un dérivé benzothiadiazinique ouvrant les canaux potassiques sensibles à l'ATP (K-ATP : SUR1/Kir6.2 pancréatiques/hypothalamiques et mitoKATP mitochondriaux). Il freine la sécrétion d'insuline et module les neuropeptides orexigènes, d'où son intérêt théorique en biologie du vieillissement (réduction de l'hyperinsulinémie, préconditionnement ischémique). Aucun essai clinique humain de longévité, mortalité ou vieillissement en bonne santé n'existe. Statut : Rx uniquement — AMM FDA dans l'hypoglycémie hyperinsulinémique (Proglycem, 1973) et l'hyperphagie du syndrome de Prader-Willi (Vykat XR, mars 2025) ; dossier EMA (Viokat) retiré volontairement le 6 avril 2026. Toute utilisation en obésité générale ou longévité est hors AMM.",
  "profile_en": "Diazoxide is a benzothiadiazine opener of ATP-sensitive potassium (K-ATP) channels (plasma-membrane SUR1/Kir6.2 in pancreatic beta cells/hypothalamus and mitochondrial mitoKATP). By suppressing insulin secretion and dampening orexigenic signaling, it drew theoretical aging-biology interest around hyperinsulinemia reduction and ischemic preconditioning. However, zero human lifespan, mortality, or healthy-aging trials exist. Status: Rx-only — FDA-approved for hyperinsulinemic hypoglycemia (Proglycem, 1973) and Prader-Willi syndrome (PWS) hyperphagia (Vykat XR, March 2025), whereas the EMA EU application (Viokat) was voluntarily withdrawn on April 6, 2026. General obesity, cardioprotection, and longevity uses are unapproved off-label.",
  "dose_form_fr": "Formes Rx uniquement (aucun conseil de posologie personnelle) : suspension/gélules orales à libération immédiate (Proglycem) et comprimés à libération prolongée de choline de diazoxide (DCCR, Vykat XR, États-Unis). Régimes observés en essais cliniques uniquement : dans l'obésité adulte hyperinsulinémique (Alemzadeh 1998), 2 mg/kg/j (max 200 mg/j en 3 prises) sur 8 semaines ; chez l'homme obèse non diabétique (Loves 2018), titration jusqu'à une dose maximale tolérée moyenne de 422 ± 44 mg/j (plage 200–700 mg/j) ; dans l'obésité hypothalamique pédiatrique (Brauner 2016), 4 mg/kg/j ; dans le PWS (DESTINY PWS / retrait), DCCR une fois par jour selon le poids ; en chirurgie cardiaque (Phase I), diazoxide intracoronaire ajouté à la cardioplégie.",
  "dose_form_en": "Rx-only formulations (NO personal dosing guidance): immediate-release (IR) oral suspension/capsules (Proglycem) and once-daily diazoxide choline extended-release tablets (DCCR, Vykat XR, US). Observed clinical trial regimens only: obese hyperinsulinemic adults (Alemzadeh 1998), 2 mg/kg/day (max 200 mg/day, 3 divided doses) for 8 weeks; nondiabetic obese men (Loves 2018), dose-escalated to a mean maximal tolerated dose of 422 ± 44 mg/day (range 200–700 mg/day); pediatric hypothalamic obesity (Brauner 2016), 4 mg/kg/day; PWS (DESTINY PWS/withdrawal), once-daily weight-based DCCR; cardiac surgery Phase I (Bradshaw 2026), intracoronary additive in hyperkalemic cardioplegia.",
  "safety_fr": "Profil de toxicité chronique lourd hors indication spécialisée : hyperglycémie fréquente, diabète induit (3/18 cas dans Brauner 2016) et rare état hyperosmolaire hyperglycémique sévère favorisé par déshydratation/IRA. Rétention hydrosodée importante (effet antidiurétique) provoquant œdèmes périphériques/pulmonaires et risque d'insuffisance cardiaque. Signal d'hypertension pulmonaire (alerte FDA néonatale 2015 et signal de disproportionnalité OMS VigiBase, Montani 2023). Autres effets : hyperuricémie, hypertrichose, nausées, rare thrombopénie/neutropénie. Contre-indications : hypersensibilité au diazoxide/thiazidiques, hypoglycémie fonctionnelle curable. Suivi médical requis : glycémie à jeun, HbA1c, eGFR/créatinine, Na+/K+, acide urique, NFS/plaquettes, bilan lipidique, TA, poids/œdèmes et signes respiratoires.",
  "safety_en": "Significant chronic toxicity limits off-label use: frequent hyperglycemia, overt diabetes (3/18 in Brauner 2016), and rare severe hyperosmolar hyperglycemic state precipitated by dehydration/AKI. Marked antidiuretic sodium/water retention causes peripheral or pulmonary edema and heart-failure risk. Pulmonary hypertension carries a 2015 FDA neonatal/infant warning and a WHO VigiBase disproportionality signal (Montani 2023). Additional risks: hyperuricemia, hypertrichosis, nausea, and rare thrombocytopenia/neutropenia. Contraindications: hypersensitivity to diazoxide or thiazides, and surgically/specifically correctable functional hypoglycemia. Lab/clinical monitoring: fasting glucose, HbA1c, eGFR/creatinine, Na+/K+, uric acid, CBC/platelets, lipids, BP, edema/weight, and respiratory status.",
  "human_evidence_fr": "Zéro RCT de longévité humaine. Dans le PWS, l'essai de phase 3 DESTINY PWS (n=127, 13 sem., PMID 36639249) a manqué son critère principal d'hyperphagie HQ-CT (p=0,198), malgré des signaux positifs en sous-groupe sévère (p=0,012) et sur la masse grasse (p=0,023). L'extension ouverte à 52 sem. (n=125, PMID 37919617) et surtout l'essai randomisé de retrait à 16 sem. (n=77, PMID 41482637) ont confirmé la supériorité du DCCR (HQ-CT +7,6 placebo vs +2,6 DCCR, p=0,0022 ; poids -1,6 kg). Dans l'obésité adulte (Loves 2018, 6 mois), l'insuline à jeun baisse de 72,3 % mais avec œdèmes (n=11), hyperglycémies (n=6) et glycémie +0,6 mmol/L (p=0,04) ; Alemzadeh 1998 (n=24, 8 sem.) montre une perte de poids supérieure (9,5 % vs 4,6 %). En pédiatrie hypothalamique (Brauner 2016), aucun bénéfice pondéral (p NS) et 3 diabètes. Phase I cardioplégie (n=30, 2026) : faisabilité aiguë non contrôlée.",
  "human_evidence_en": "Zero human longevity RCTs exist. In PWS, Phase 3 DESTINY PWS (n=127, 13 wk, PMID 36639249) missed its primary HQ-CT endpoint (P=0.198), though severe hyperphagia (P=0.012) and fat mass (P=0.023) improved. The 52-week open-label extension (n=125, PMID 37919617) and 16-week randomized withdrawal RCT (n=77, PMID 41482637) demonstrated superiority over placebo (HQ-CT +7.6 vs +2.6, P=0.0022; weight difference -1.6 kg). In nondiabetic obese men (Loves 2018, 6 mo), fasting insulin fell 72.3% with BP/lipid gains, but dose-limiting edema (n=11), hyperglycemia (n=6), and glucose rise (+0.6 mmol/L, P=0.04) occurred; Alemzadeh 1998 (n=24, 8 wk) showed extra weight loss (9.5% vs 4.6%). Brauner 2016 (pediatric hypothalamic obesity) showed no weight benefit and 3/18 diabetes cases. A 2026 Phase I cardioplegia trial (n=30) tested uncontrolled acute surgical feasibility only.",
  "pk_liver_fr": "Demi-vie d'élimination prolongée : environ 24–36 h (forme IR adulte, plus courte chez le nourrisson) et ~106 h pour le DCCR chez les patients PWS (notice FDA Vykat XR), imposant une surveillance prolongée en cas de surdosage (jusqu'à 7 jours IR ; jusqu'à 3 semaines DCCR). Liaison protéique plasmatique >90 %. Métabolisme : substrat CYP3A4 et CYP1A2, et inhibiteur CYP1A2 (risque d'interactions avec inhibiteurs/inducteurs puissants CYP3A4/CYP1A2) ; métabolite circulant principal M1. Élimination quasi exclusivement rénale (85–92 % retrouvés dans les urines, ~31 % sous forme inchangée ; ~2 % fécale). Insuffisance hépatique ou rénale : Vykat XR non étudié/non recommandé ; pour Proglycem, réduction posologique et surveillance accrue en cas d'insuffisance rénale.",
  "pk_liver_en": "Long elimination half-life: ~24–36 h for IR diazoxide in adults (shorter in infants) and ~106 h for DCCR in PWS patients (FDA Vykat XR label), requiring prolonged overdose surveillance (up to 7 days IR; up to 3 weeks DCCR). Plasma protein binding >90%. Metabolism: substrate of CYP3A4 and CYP1A2, and inhibitor of CYP1A2 (interactions with strong CYP3A4/CYP1A2 inhibitors or dual inducers); primary circulating metabolite is M1. Excretion is almost exclusively renal (85–92% urinary recovery, ~31% unchanged; ~2% fecal). Hepatic or renal impairment: Vykat XR is not recommended (unstudied in hepatic impairment); Proglycem warrants dose reduction and close glucose/electrolyte monitoring in renal dysfunction.",
  "pmids": [
    "36639249",
    "41482637",
    "37919617",
    "29618011",
    "9626118",
    "27603903",
    "42079926",
    "37965230"
  ],
  "refs": [
    {
      "label": "FDA Label — Vykat XR (Diazoxide Choline, 2025)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/216665s000lbl.pdf"
    },
    {
      "label": "FDA Label — Proglycem (Diazoxide Oral, 2024)",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2024/017453s024lbl.pdf"
    },
    {
      "label": "Miller et al. 2023 — DESTINY PWS Phase 3 RCT (PMID 36639249)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36639249/"
    },
    {
      "label": "Miller et al. 2026 — PWS Randomized Withdrawal (PMID 41482637)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41482637/"
    },
    {
      "label": "Loves et al. 2018 — Nondiabetic Obese Men RCT (PMID 29618011)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29618011/"
    },
    {
      "label": "Montani et al. 2023 — Pulmonary Hypertension & VigiBase (PMID 37965230)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37965230/"
    }
  ]
}
```