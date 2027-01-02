<!-- task_key=generics_evidence_audit:clinofibrate | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Clinofibrate — OpenAgingLab Translational Evidence Audit

**Verdict:** `TIER_4` (Insufficient longevity evidence; Rx-only, doctor-discussion summary ONLY — never personal dosing or self-medication advice)

## 1. Identity & Regulatory Status
- **Molecule:** Clinofibrate (`S-8527`, Lipoclin, CAS `30299-08-2`, PubChem CID `2787`, ChEMBL `CHEMBL1897738`, KEGG `D01300`).
- **Class / Target:** Clofibrate-derivative aryloxy acid fibrate (`C28H36O6`, MW 468.58 g/mol); PPAR-alpha agonist and triglyceride synthesis inhibitor.
- **Approval / Off-Label Status:** Listed in the Japanese Pharmacopoeia (`JP19`). Absent from openFDA Drugs@FDA and labeling (not US FDA-approved). ChEMBL records Max Phase 2. **0 registered studies** on ClinicalTrials.gov v2. Completely unapproved/off-label for longevity, aging, or mortality reduction.

## 2. Human Clinical Trials (PubMed Total: 37 Records, 1973–2026)
Only 17 PubMed records are tagged `humans` and 4 as clinical trials/RCTs (`PMID 2525449`, `8301936`, `23849436`, `23319135`). There are **0 meta-analyses**, **0 cardiovascular outcome trials (MACE)**, and **0 aging/mortality trials**.

- **Hyperlipidemia RCT (`PMID 2525449`, 1989, *Clin Ter*):** Double-blind placebo-controlled crossover (`n=20`, 16 wk). Observed trial regimen: 200 mg three times daily (600 mg/day) vs placebo. Changes: TC -11% (vs -1%), HDL-C +6% (vs -4%), TG -48% (vs -1%). One withdrawal for moderate diarrhea and abdominal pain.
- **CAPD Uremia Trial (`PMID 8301936`, 1993, *Kidney Int*):** Open-label 24-wk trial (`n=12` peritoneal dialysis patients). Observed stepped regimen: 200 mg/day (4 wk), 400 mg/day (4 wk), 600 mg/day (16 wk). TG fell 36%, VLDL-TG 48%, apo C-II/C-III rose 38%; TC and apo B were unchanged while LDL/HDL cholesterol rose. One transient asymptomatic CK elevation; no accumulation. Summary `PMID 10412757` noted no IDL-cholesterol reduction.
- **Diabetes Study (`PMID 2628128`, 1989, *J Int Med Res*):** 4-wk study (`n=10` diabetics, `n=6` NIDDM controls). Note: abstract prints "600 mg/kg" (apparent typo for 600 mg/day). TC/TG/HDL3-C unchanged; HDL-C and LCAT increased (`p<0.05`); atherogenic index fell in NIDDM (`p<0.01`).
- **Biliary Lipid Study (`PMID 7073798`, 1982, *Atherosclerosis*):** `n=15`, observed regimen 600 mg/day for 6–8 wk. Biliary cholesterol/phospholipid % fell and bile acids rose; lithogenic index was unchanged (unlike clofibrate 1.5 g/day in 6 patients).

## 3. Pharmacokinetics & Hepatic/Biliary Disposition
- **Dose-linearity PK (`PMID 23319135`, 2013):** Single oral doses (200, 400, 600 mg) gave elimination `t1/2` of `20.47±3.44 h`, `18.19±2.62 h`, and `21.51±4.78 h`, with linear AUC0-72 and Cmax.
- **Food-effect PK (`PMID 23849436`, 2013):** Crossover RCT (`n=12` Chinese volunteers, 400 mg single dose). Food lowered Cmax (parent 17.85→11.25; glucuronides 21.91→13.14; abstract prints "μ/ml") with no significant AUC0-∞ change (parent 342.24 vs 351.80). No AEs.
- **Elimination & Enzymes:** `<0.34%` excreted unchanged in urine (`PMID 26012250`); clearance is mainly hepatic/glucuronidation and biliary (`PMID 10412757`). Minimal CES1A1/CES2 inhibition in vitro (`PMID 20810539`), unlike fenofibrate on CES2; activates human liver 3alpha-hydroxysteroid dehydrogenase (`Kd=6 μM`, `PMID 9618412`).

## 4. Safety, Lab Monitoring & Contraindications
- **Pharmacovigilance (`PMID 40093810`, 2025):** FAERS rhabdomyolysis screening included clinofibrate, but **too few reports** prevented reliable ROR/IC estimates. Fibrate-class caution applies, especially with concurrent statins (rhabdomyolysis). Recent oncology screening (`PMID 41178567`, 2026) is preclinical and unrelated to longevity.
- **Physician-Supervised Monitoring:** Fasting lipid panel (TG, LDL-C, HDL-C, apo B), liver panel (AST, ALT, ALP, bilirubin), CK/CPK (especially with myalgia or statins), renal panel (eGFR/creatinine, K+ in CKD/polypharmacy), HbA1c/glucose, and GI/biliary symptoms.
- **Class Precautions (No US FDA Label):** Discuss avoiding in active liver disease/severe hepatic impairment, gallbladder disease, fibrate hypersensitivity, pregnancy/lactation, and exercising caution with statins or advanced CKD.

## 5. Verdict Rationale (`TIER_4`)
Clinofibrate reduces triglycerides in tiny 1982–1993 surrogate trials but has zero CVOTs, zero mortality/aging trials, zero ClinicalTrials.gov entries, no US FDA labeling, and sparse FAERS data. Evidence for longevity repurposing is insufficient (`TIER_4`).

```json
{
  "id": "clinofibrate",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Clinofibrate",
  "name_en": "Clinofibrate",
  "subtitle_fr": "Fibrate dérivé du clofibrate (JP19 / Lipoclin) — aucune preuve clinique de longévité",
  "subtitle_en": "Clofibrate-derivative fibrate (JP19 / Lipoclin) — no clinical longevity evidence",
  "verdict_fr": "Niveau 4 — Preuves insuffisantes (Rx uniquement, usage longévité non approuvé)",
  "verdict_en": "Tier 4 — Insufficient evidence (Rx-only, unapproved for longevity)",
  "profile_fr": "Le clinofibrate (S-8527, Lipoclin, CAS 30299-08-2) est un fibrate agoniste PPAR-α inscrit à la pharmacopée japonaise (JP19, KEGG D01300), mais absent des registres openFDA Drugs@FDA (non approuvé aux États-Unis) et classé en phase 2 maximale dans ChEMBL. Aucun essai n'est enregistré sur ClinicalTrials.gov v2 et seules 37 références PubMed existent (1973–2026). Hors indication pour la longévité, le vieillissement ou la mortalité : résumé strictement destiné à une discussion médicale.",
  "profile_en": "Clinofibrate (S-8527, Lipoclin, CAS 30299-08-2) is a PPAR-alpha agonist fibrate listed in the Japanese Pharmacopoeia (JP19, KEGG D01300), but absent from openFDA Drugs@FDA (not US FDA-approved) and recorded at max phase 2 in ChEMBL. Zero trials are registered on ClinicalTrials.gov v2, with only 37 PubMed records (1973–2026). Unapproved/off-label for longevity, aging, or mortality: strictly a doctor-discussion summary.",
  "dose_form_fr": "Aucun conseil posologique personnel ni d'automédication. Schémas observés uniquement dans les essais publiés (formes orales 200–400 mg) : 200 mg trois fois par jour (600 mg/j) pendant 16 semaines dans un essai croisé en double aveugle (PMID 2525449) ; titration 200 puis 400 puis 600 mg/j sur 24 semaines en dialyse péritonéale (PMID 8301936) ; 600 mg/j pendant 6 à 8 semaines sur les lipides biliaires (PMID 7073798) ; doses uniques de 200 à 600 mg en pharmacocinétique (PMID 23319135, 23849436). Note : le résumé PubMed de PMID 2628128 indique « 600 mg/kg », probable coquille pour 600 mg/j.",
  "dose_form_en": "No personal dosing or self-medication advice. Regimens strictly as observed in published trials (oral 200–400 mg formulations): 200 mg three times daily (600 mg/day) for 16 weeks in a double-blind crossover trial (PMID 2525449); stepped 200, 400, then 600 mg/day over 24 weeks in CAPD patients (PMID 8301936); 600 mg/day for 6–8 weeks in a biliary-lipid study (PMID 7073798); and single 200–600 mg doses in PK trials (PMID 23319135, 23849436). Note: the PMID 2628128 PubMed abstract prints \"600 mg/kg\", an apparent typo for 600 mg/day.",
  "safety_fr": "Pharmacovigilance limitée : dans FAERS (PMID 40093810), trop peu de signalements existaient pour calculer un ROR/IC fiable de rhabdomyolyse. Par précaution de classe, l'association fibrate + statine expose à un risque accru de rhabdomyolyse. Dans les essais : 1 arrêt pour diarrhée/douleurs abdominales (PMID 2525449) et 1 élévation transitoire asymptomatique des CPK (PMID 8301936). Aucune notice FDA officielle : précautions de classe à discuter avec le médecin (maladie hépatique active, lithiase biliaire, grossesse/allaitement, allergie aux fibrates). Suivi biologique suggéré : bilan lipidique, ASAT/ALAT/PAL/bilirubine, CPK, créatinine/DFG, K+, HbA1c.",
  "safety_en": "Pharmacovigilance is sparse: in FAERS (PMID 40093810), too few clinofibrate reports existed to compute reliable rhabdomyolysis ROR/IC metrics. Fibrate-class caution applies, notably elevated rhabdomyolysis risk when combined with statins. Observed trial events included 1 withdrawal for diarrhea/abdominal pain (PMID 2525449) and 1 transient asymptomatic CK elevation (PMID 8301936). With no US FDA label, discuss class contraindications with a physician (active liver disease, gallbladder disease, fibrate hypersensitivity, pregnancy/lactation). Discuss monitoring lipids, AST/ALT/ALP/bilirubin, CK, eGFR/creatinine, K+, and HbA1c.",
  "human_evidence_fr": "Aucune méta-analyse, aucun essai de morbi-mortalité cardiovasculaire (MACE) ni aucune étude humaine de longévité. Seuls de petits essais de marqueurs intermédiaires existent : essai croisé randomisé (n=20, 16 sem., PMID 2525449 : triglycérides -48 %, cholestérol total -11 %, HDL +6 % vs placebo) ; essai ouvert en dialyse péritonéale (n=12, 24 sem., PMID 8301936 : TG -36 %, VLDL-TG -48 %, apo C-II/C-III +38 %, sans accumulation mais sans baisse du cholestérol total ni de l'apo B) ; petite étude chez des diabétiques (n=10+6, PMID 2628128 : HDL/LCAT en hausse) ; et lipides biliaires (n=15, PMID 7073798 : indice lithogène inchangé).",
  "human_evidence_en": "Zero meta-analyses, zero major cardiovascular outcome trials (MACE), and zero human longevity or mortality trials exist. Evidence is limited to small surrogate studies: a double-blind crossover RCT (n=20, 16 wk, PMID 2525449: TG -48%, TC -11%, HDL +6% vs placebo); an open-label CAPD trial (n=12, 24 wk, PMID 8301936: TG -36%, VLDL-TG -48%, apo C-II/C-III +38%, TC/apo B unchanged, no accumulation); a diabetes study (n=10+6, PMID 2628128: higher HDL/LCAT); and a biliary-lipid study (n=15, PMID 7073798: lithogenic index unchanged).",
  "pk_liver_fr": "Élimination principalement hépatique/glucuronidation et biliaire : moins de 0,34 % de la molécule inchangée est excrétée dans les urines (PMID 26012250), ce qui explique l'absence d'accumulation rapportée sous dialyse péritonéale (PMID 8301936). Demi-vie d'élimination de 18,19 ± 2,62 h à 21,51 ± 4,78 h après doses uniques de 200 à 600 mg, avec linéarité Cmax/AUC (PMID 23319135). Chez 12 volontaires (400 mg, PMID 23849436), l'alimentation a réduit la Cmax (parent 17,85 à 11,25 ; unité imprimée « μ/ml ») sans modifier significativement l'AUC0-∞. Peu d'inhibition CES1A1/CES2 in vitro, mais activation de la 3α-hydroxystéroïde déshydrogénase hépatique humaine.",
  "pk_liver_en": "Predominantly hepatic/glucuronidation and biliary clearance: less than 0.34% of unchanged clinofibrate is excreted in human urine (PMID 26012250), consistent with no reported drug accumulation in CAPD patients (PMID 8301936). Single oral doses of 200–600 mg showed elimination half-lives of 18.19 ± 2.62 h to 21.51 ± 4.78 h with dose-linear Cmax and AUC0-72 (PMID 23319135). In 12 healthy volunteers (400 mg, PMID 23849436), food lowered Cmax (parent 17.85 to 11.25; abstract prints \"μ/ml\") with no significant AUC0-∞ change. Weak CES1A1/CES2 inhibition in vitro; activates human liver 3alpha-hydroxysteroid dehydrogenase.",
  "pmids": [
    "2525449",
    "8301936",
    "2628128",
    "7073798",
    "23849436",
    "23319135",
    "26012250",
    "40093810"
  ],
  "refs": [
    {
      "label": "PubMed 2525449 — Hyperlipidemia crossover RCT (1989)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2525449/"
    },
    {
      "label": "PubMed 8301936 — CAPD dyslipidemia trial (1993)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8301936/"
    },
    {
      "label": "PubMed 23849436 — Food-effect PK RCT (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23849436/"
    },
    {
      "label": "PubMed 23319135 — Dose-linearity PK RCT (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23319135/"
    },
    {
      "label": "PubMed 40093810 — FAERS rhabdomyolysis screening (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40093810/"
    },
    {
      "label": "PubChem CID 2787 — Clinofibrate",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/2787"
    }
  ]
}
```