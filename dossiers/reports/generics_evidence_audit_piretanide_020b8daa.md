<!-- task_key=generics_evidence_audit:piretanide | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

# Generics Evidence Audit — Piretanide (Doctor-Discussion Summary Only)

> **Scope:** Piretanide (`ATC C03CA03`, PubChem CID 4849) is a prescription-only loop diuretic. Summary strictly for physician discussion — **no personal dosing or self-medication advice**.

## 1. Verdict: `TIER_4` (Unsupported for Geroprotection)

Piretanide inhibits the Na+/K+/2Cl- cotransporter (NKCC2) in the thick ascending limb of the loop of Henle, producing rapid, short-lived natriuresis (5–7× furosemide potency by weight; PMID 3891305). There are **no human RCTs or validated mechanistic data** supporting piretanide for aging, healthspan, or primary all-cause mortality reduction.

## 2. Regulatory & Off-Label Status

- **US FDA:** Not approved.
- **France (ANSM/BDPM):** `EURELIX 6 mg` gastro-resistant capsule (CIS `62715965`, hypertension) was **discontinued on 30 January 2026**.
- **Other markets:** Historically/regionally approved (e.g., Germany as Arelix) for hypertension or edema.
- **Longevity:** Unapproved, unsupported off-label hypothesis worldwide.

## 3. Landmark Human Trials & Meta-Analyses

- **CHF Meta-Analysis (PMID 42115365, 2026, *Eur J Clin Pharmacol*):** 23 RCTs (n = 4,902) comparing alternative loop diuretics (torsemide, azosemide, piretanide) vs furosemide found **no mortality reduction** (RR `1.00`, 95% CI `0.89–1.12`, I² = 0%, p = 0.95), no hospitalization drop (RR `0.99`, 95% CI `0.84–1.17`, I² = 53.46%, p = 0.92), and unchanged weight (MD `0.00 kg`, `-1.19 to 1.20`). Pooled **SAEs were higher** (RR `1.32`, 95% CI `1.03–1.68`, I² = 0%), though based on limited trials with inconsistent definitions and not isolated to piretanide.
- **Primary Hypertension — Cochrane (PMID 26000442, 2015):** 9 double-blind placebo RCTs (≥3 wk; 5 loop diuretics incl. piretanide 3–6 mg; n = 460; mean 8.8 wk; baseline 162/103 mmHg): BP changed `-7.9/-4.4 mmHg` (95% CI `-10.4 to -5.4` / `-5.9 to -2.8`). Graded **low-quality evidence** (high bias/publication bias risk), with **no CV morbidity/mortality outcomes**.
- **Eurevie Study (PMID 9366100, 1997):** 6-mo double-blind HTN RCT (1,105 washout; 899 randomized; 800 completed): slow-release piretanide 6 mg vs HCT 25 mg vs altizide 15 mg + spironolactone 25 mg (ALT-SP). At 1 mo, QoL was unchanged and serum K+ was stable on piretanide vs `-0.26 mM` (HCT) and `-0.1 mM` (ALT-SP). Creatinine rose with ALT-SP vs piretanide. No significant glucose/lipid shift on piretanide, though HCT had more responders and ALT-SP lowered BP more. No hard CV endpoints.
- **16-Week HTN RCT vs HCT (PMID 6373442, 1984):** 93 entered, 61 completed; piretanide 6 mg BID vs HCT 25 or 50 mg BID. Supine DBP fell 18%, 18.8%, and 20% (DBP <95 mmHg: 83%, 62%, 89%; NS). Polyuria was more common on piretanide; **uric acid rose significantly in all arms**.
- **Short-Term CHF RCTs:** Sherman et al. (PMID 3533372, 1986; 28 d; n = 20 up to 24 mg/d vs n = 18 placebo) noted 3-h diuresis, 6-h natriuresis, and NYHA improvement, but **BUN rose in 9 patients and 2 stopped for progressive azotemia**. Haerer et al. (PMID 2285635, 1990; 3 mg BID, 3 wk; n = 46 vs n = 14 placebo) reduced heart volume (`1012±263`→`936±233 mL`, p<0.001); in the invasive subgroup (n = 26), acute IV 6 mg lowered PCWP (`20.2±5.3`→`11.9±5.0 mmHg`, p<0.001), and exercise capacity rose (`135±161`→`249±268 W·min`, p<0.05).

## 4. Observed Trial Regimens & PK

- **Trial regimens (not personal advice):** 3–12 mg/d oral in HTN (standard or slow-release); 3 mg BID to 24 mg/d oral or 6 mg IV in CHF; 12–24 mg/d in hepatic edema (~50% response; PMID 3891305).
- **PK (PMID 3449067, n = 10 healthy men, 6 mg IV/IM):** 3-compartment model; IV terminal t1/2 `1.29 ± 0.40 h`, total Cl `219 ± 36 mL/min`, Vdss `12.4 ± 2.1 L`, renal unchanged excretion `34.4 ± 6.9%`, IM bioavailability `0.88 ± 0.17`.

## 5. Contraindications, Risks & Lab Monitoring

- **Contraindications:** Sulfonamide hypersensitivity, anuria, severe hypokalemia/hyponatremia, profound volume depletion, hepatic coma/encephalopathy; pregnancy/lactation restrictions per local SmPC.
- **Risks:** Progressive/prerenal azotemia, polyuria, orthostatic hypotension, hyperuricemia/gout, electrolyte depletion (less K+ loss than HCT in short trials but still possible), ototoxicity (high dose/rapid IV), interactions (aminoglycosides, NSAIDs, OAT inhibitors).
- **Monitoring to discuss:** eGFR/creatinine, BUN, K+, Na+, Mg2+, Ca2+, uric acid, fasting glucose/HbA1c, and lipids.

```json
{
  "id": "piretanide",
  "tier": 4,
  "category": "cardio",
  "rx": true,
  "name_fr": "Pirétanide",
  "name_en": "Piretanide",
  "subtitle_fr": "Diurétique de l’anse (NKCC2) — aucune preuve de longévité",
  "subtitle_en": "Loop diuretic (NKCC2) — no longevity evidence",
  "verdict_fr": "Tier 4 — Non étayé en géroprotection ; usage Rx strictement limité à l’HTA ou aux œdèmes selon la réglementation locale",
  "verdict_en": "Tier 4 — Unsupported for geroprotection; Rx use restricted to labeled hypertension or edema where authorized",
  "profile_fr": "Dérivé sulfamoylbenzoïque (ATC C03CA03 ; PubChem CID 4849) inhibant le cotransporteur Na+/K+/2Cl- (NKCC2) de la branche ascendante large de l’anse de Henle. Sa puissance pondérale est environ 5 à 7 fois supérieure au furosémide (6 à 9 mg ≈ 40 mg de furosémide) et un dixième du bumétanide (PMID 3891305). Non approuvé par la FDA américaine ; en France, Eurelix 6 mg (CIS 62715965, Sanofi) a fait l’objet d’un arrêt de commercialisation le 30 janvier 2026. Aucune autorisation ni justification mécanistique en vieillissement ou longévité.",
  "profile_en": "Sulfamoylbenzoic acid loop diuretic (ATC C03CA03; PubChem CID 4849) inhibiting the Na+/K+/2Cl- cotransporter (NKCC2) in the thick ascending limb of the loop of Henle. Weight-for-weight potency is roughly 5–7× furosemide (6–9 mg ≈ 40 mg furosemide) and one-tenth bumetanide (PMID 3891305). Not approved by the US FDA; in France, Eurelix 6 mg (CIS 62715965) was discontinued from marketing on 30 January 2026. No regulatory approval or validated geroprotective mechanism for aging or longevity.",
  "dose_form_fr": "Résumé pour discussion médicale uniquement — aucune posologie personnelle ni automédication. Formes historiques étudiées : comprimés standards et gélules gastro-résistantes ou à libération prolongée de 6 mg (ex. Eurelix 6 mg, arrêté en France en 2026 ; Arelix en Allemagne). Schémas observés dans les essais cliniques publiés : 3 à 12 mg/j dans l’HTA essentielle (PMID 26000442, 9366100, 6373442, 3891305), 3 mg deux fois par jour à 24 mg/j per os ou 6 mg IV dans l’insuffisance cardiaque (PMID 3533372, 2285635) et 12 à 24 mg/j dans l’œdème cirrhotique (succès ~50 %, PMID 3891305). Tout usage hors indication (longévité) reste non validé.",
  "dose_form_en": "Doctor-discussion summary only — no personal dosing or self-medication advice. Formulations studied include conventional tablets and 6 mg slow-release or gastro-resistant capsules (e.g., Eurelix 6 mg, discontinued in France in Jan 2026; Arelix in Germany). Regimens observed in published clinical trials: 3–12 mg/day in essential hypertension (PMID 26000442, 9366100, 6373442, 3891305), 3 mg twice daily up to 24 mg/day oral or 6 mg IV in heart failure (PMID 3533372, 2285635), and 12–24 mg/day in hepatic edema (~50% response, PMID 3891305). Any off-label longevity use is unsupported.",
  "safety_fr": "Contre-indications de classe : hypersensibilité aux sulfamides, anurie, hypokaliémie ou hyponatrémie sévère, déplétion volémique profonde, encéphalopathie/coma hépatique ; prudence ou restriction en grossesse/allaitement selon le RCP local. Risques : azotémie progressive/prérénale (2 arrêts sur 20 dans PMID 3533372), polyurie, hypotension orthostatique, hyperuricémie/goutte (PMID 6373442), hypokaliémie et hypomagnésémie (moins marquées qu’avec l’HCT à court terme mais possibles), ototoxicité à forte dose/IV rapide, interactions (aminosides, AINS, inhibiteurs OAT). Surveillance biologique à discuter avec le médecin : DFGe/créatinine, urée, K+, Na+, Mg2+, Ca2+, acide urique, glycémie à jeun/HbA1c et bilan lipidique.",
  "safety_en": "Class contraindications: sulfonamide hypersensitivity, anuria, severe hypokalemia or hyponatremia, profound volume depletion, hepatic coma/encephalopathy; pregnancy and lactation restrictions per local SmPC. Risks: progressive/prerenal azotemia (2/20 discontinuations in PMID 3533372), polyuria, orthostatic hypotension, hyperuricemia/gout (PMID 6373442), electrolyte wasting (less K+ drop than HCT in short trials but still possible), ototoxicity at high doses or rapid IV use, and drug interactions (aminoglycosides, NSAIDs, OAT inhibitors). Lab monitoring to discuss with a physician: eGFR/creatinine, BUN, K+, Na+, Mg2+, Ca2+, uric acid, fasting glucose/HbA1c, and lipids.",
  "human_evidence_fr": "Aucun ECR humain de longévité, de sénescence ou de mortalité toutes causes en population générale. HTA — Revue Cochrane (PMID 26000442, 9 ECR vs placebo, n=460, 8,8 sem., incluant pirétanide 3–6 mg) : baisse PA -7,9/-4,4 mmHg (IC 95% -10,4 à -5,4 / -5,9 à -2,8), preuve de faible qualité et aucune donnée de morbimortalité. Eurevie (PMID 9366100, n=899 randomisés, 6 mois) : K+ stable à 1 mois vs -0,26 mM (HCT) et sans effet significatif sur glycémie ou lipides, mais taux de répondeurs inférieur à l’HCT. Insuffisance cardiaque — méta-analyse 2026 (PMID 42115365, 23 ECR, n=4 902) : diurétiques alternatifs (dont pirétanide) vs furosémide sans baisse de mortalité (RR 1,00 ; 0,89–1,12) ni d’hospitalisations (RR 0,99 ; 0,84–1,17), mais EIG groupés accrus (RR 1,32 ; 1,03–1,68, prudence). Petits ECR hémodynamiques : PMID 3533372 (n=38), 2285635 (n=46+14).",
  "human_evidence_en": "Zero human RCTs evaluating longevity, senescence, or all-cause mortality in healthy aging adults. Hypertension — Cochrane review (PMID 26000442, 9 placebo RCTs, n=460, mean 8.8 wk, incl. piretanide 3–6 mg): BP fell -7.9/-4.4 mmHg (95% CI -10.4 to -5.4 / -5.9 to -2.8), low-quality evidence with no morbidity/mortality data. Eurevie (PMID 9366100, n=899 randomized, 6 mo): unchanged 1-mo K+ vs -0.26 mM (HCT) and no significant glucose/lipid shift, yet lower responder rate than HCT. Heart failure — 2026 meta-analysis (PMID 42115365, 23 RCTs, n=4,902): alternative loop diuretics (incl. piretanide) vs furosemide did not reduce mortality (RR 1.00; 0.89–1.12) or hospitalizations (RR 0.99; 0.84–1.17), with higher pooled SAEs (RR 1.32; 1.03–1.68; interpret cautiously). Short hemodynamic RCTs: PMID 3533372 (n=38), 2285635 (n=46+14).",
  "pk_liver_fr": "Pharmacocinétique humaine (10 volontaires sains, 6 mg IV/IM, modèle à trois compartiments, PMID 3449067) : demi-vie d’élimination terminale courte de 1,29 ± 0,40 h après IV, clairance totale de 219 ± 36 mL/min, volume de distribution à l’équilibre de 12,4 ± 2,1 L, excrétion rénale sous forme inchangée de 34,4 ± 6,9 % et biodisponibilité IM de 0,88 ± 0,17. L’élimination majoritairement non rénale (hépatobiliaire/métabolique) complète la sécrétion tubulaire active ; une insuffisance rénale ou hépatique sévère impose une prudence particulière (efficacité tubulaire réduite et risque de décompensation/encéphalopathie hépatique). Effet diurétique rapide et bref (diurèse ~3 h, natriurèse jusqu’à ~6 h, PMID 3533372).",
  "pk_liver_en": "Human pharmacokinetics (10 healthy male volunteers, single 6 mg IV/IM doses, 3-compartment model, PMID 3449067): short IV terminal elimination half-life of 1.29 ± 0.40 h, total plasma clearance 219 ± 36 mL/min, steady-state volume of distribution 12.4 ± 2.1 L, unchanged renal excretion 34.4 ± 6.9%, and IM bioavailability 0.88 ± 0.17. Non-renal (hepatic/metabolic) elimination accounts for the remainder alongside active renal tubular secretion; caution is required in severe renal or hepatic impairment due to blunted tubular response and risk of hepatic encephalopathy. Diuretic action is rapid and short-lived (diuresis ~3 h, natriuresis up to ~6 h; PMID 3533372).",
  "pmids": [
    "42115365",
    "26000442",
    "9366100",
    "3533372",
    "2285635",
    "6373442",
    "3891305",
    "3449067"
  ],
  "refs": [
    {
      "label": "Taleghani et al., 2026 — CHF loop diuretic meta-analysis (Eur J Clin Pharmacol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42115365/"
    },
    {
      "label": "Musini et al., 2015 — Loop diuretics for primary HTN (Cochrane)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26000442/"
    },
    {
      "label": "Charansonney et al., 1997 — Eurevie Study (Therapie)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9366100/"
    },
    {
      "label": "Clissold & Brogden, 1985 — Piretanide review (Drugs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3891305/"
    },
    {
      "label": "ANSM / BDPM France — Eurelix 6 mg (CIS 62715965, discontinued Jan 2026)",
      "url": "https://base-donnees-publique.medicaments.gouv.fr/medicament/62715965/extrait"
    },
    {
      "label": "PubChem — Piretanide (CID 4849)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/4849"
    }
  ]
}
```