<!-- task_key=interaction_evidence_audit:potassium_plus_perindopril | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Potassium + Perindopril

**Classification:** CAUTION | **Severity:** 3 / 4 (Major pharmacodynamic risk; avoid unsupervised supplementation)

### 1. Mechanism (PK vs. PD)
- **Pharmacokinetics (PK):** No clinically relevant CYP450, P-gp, UGT, or oral absorption/chelation interaction is expected. Per FDA prescribing information (DailyMed Section 12.3), oral perindopril erbumine peaks in ~1 h (~75% bioavailability) and is extensively metabolized (4–12% excreted unchanged in urine) to active perindoprilat (peak 3–7 h; ~25% bioavailability). Food lowers conversion to perindoprilat (~43%, ~20% lower plasma ACE inhibition curve), generally considered clinically insignificant. Elemental potassium is absorbed via the GI tract and cleared primarily renally without CYP competition.
- **Pharmacodynamics (PD):** Major **additive hyperkalemia risk**. Perindopril inhibits ACE, reducing angiotensin II and adrenal aldosterone release, which blunts distal tubular potassium excretion. Exogenous concentrated potassium—OTC supplements, high-potassium electrolyte blends, or KCl salt substitutes—adds systemic K+ load against reduced renal clearance, risking hyperkalemia and serious cardiac arrhythmias.

### 2. Human Clinical Evidence Synthesis
No human RCT has specifically evaluated oral potassium supplements combined with perindopril alone. Evidence rests on regulatory labeling, RAAS-inhibitor cohort data, salt-substitute analyses, and case reports:
- **Regulatory labeling (FDA DailyMed, Sections 5.6 & 7.2):** Warns of hyperkalemia with perindopril plus potassium supplements, potassium-sparing diuretics, or potassium-containing salt substitutes, advising frequent serum K+ monitoring when co-administration is indicated. This is a warning/monitoring interaction, **not** an absolute contraindication when clinician-directed repletion is required for documented hypokalemia.
- **Cohort data (SCREAM, PMID 28724651):** Among 69,426 new ACE-I/ARB users over 1 year, K+ >5.0 and >5.5 mmol/L occurred in 5.6% and 1.7%. Compared with 20,186 matched new beta-blocker users, excess risk emerged specifically at eGFR <60 mL/min/1.73 m², alongside baseline K+, sex, diabetes, heart failure, and concomitant potassium-raising drugs.
- **Severe case reports (salt substitutes):** Ray et al. (PMID 10516744) reported two hypertensive patients on ACE inhibitors with severe hyperkalemia from KCl salt substitutes ('Lo Salt') that normalized after stopping the substitute. Ayach et al. (PMID 25859350) described life-threatening hyperkalemia with heavy chronic salt-substitute intake and ACE inhibition despite normal baseline renal function (older age, diabetes, beta-blockade). Kusunoki et al. (PMID 40718189) documented K+ of 7.5 mEq/L in an 88-year-old CKD patient with acute kidney injury after consuming potassium-enriched salt.
- **Controlled salt-substitute nuance (SSaSS, PMID 41183166):** A 2025 *Circulation* post hoc analysis found no overall excess hyperkalemia risk with a 75% NaCl / 25% KCl substitute versus regular salt among baseline RAAS-blocker users—underscoring that risk scales with K+ dose/formulation, renal reserve, acute illness, and comorbidities.
- **Modern consensus (PMID 38425037; PMID 35461743):** Recent nephrology reviews differentiate concentrated non-plant K+ sources (supplements, additives, salt substitutes) from whole plant foods and discourage reflexive cessation of indicated RAAS inhibitors when review, monitoring, K+ binders, or SGLT2 inhibitors can preserve cardiorenal benefit.

### 3. Safety Framing & Clinical Guidance
- **Physician/pharmacist discussion only:** Consult a physician or pharmacist before starting any OTC potassium supplement, electrolyte powder, or KCl salt substitute while taking perindopril. No personal dosing advice replaces clinician-directed lab monitoring.
- **Higher-risk profiles:** CKD (eGFR <60 mL/min/1.73 m²), AKI or dehydration, diabetes, heart failure, older age, metabolic acidosis, or concurrent NSAIDs, potassium-sparing diuretics, ARBs, heparin, trimethoprim, or calcineurin inhibitors.
- **Preserve prescribed therapy:** Never stop or adjust perindopril unilaterally; discuss serum K+/creatinine checks and dietary potassium sources with the prescribing clinician.

```json
{
  "id": "potassium_plus_perindopril",
  "pair_a": "Potassium",
  "pair_b": "Perindopril",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Potassium + Périndopril",
  "name_en": "Potassium + Perindopril",
  "subtitle_fr": "Risque d’hyperkaliémie additive (suppléments OTC ou sels au KCl) avec cet IEC ; avis médical ou pharmaceutique requis.",
  "subtitle_en": "Additive hyperkalemia risk from OTC potassium supplements or KCl salt substitutes with this ACE inhibitor; consult a clinician.",
  "verdict_fr": "Association à manier avec grande prudence (sévérité 3/4, déconseillée sans indication médicale). Le périndopril, inhibiteur de l’enzyme de conversion (IEC), diminue la sécrétion d’aldostérone et freine l’élimination rénale du potassium. L’ajout non supervisé de compléments en potassium, de poudres d’électrolytes ou de sels de substitution au chlorure de potassium (KCl) peut provoquer une hyperkaliémie et des troubles du rythme cardiaque graves. Ce n’est pas une contre-indication absolue en cas d’hypokaliémie documentée suivie par un médecin, mais l’automédication est à éviter.",
  "verdict_en": "Use with substantial caution (severity 3/4; generally not recommended without medical indication). Perindopril is an ACE inhibitor that lowers aldosterone secretion and impairs renal potassium excretion. Unsupervised OTC potassium supplements, electrolyte blends, or potassium chloride (KCl) salt substitutes can precipitate hyperkalemia and serious cardiac arrhythmias. While not an absolute contraindication when treating documented hypokalemia under close clinical supervision, self-directed supplementation should be avoided.",
  "mechanism_fr": "Interaction purement pharmacodynamique (aucune interaction pharmacocinétique attendue via les CYP, la P-gp, l’UGT ou l’absorption digestive). Le périndopril est une prodrogue hydrolysée en périndoprilate (pic en 3 à 7 h ; 4 à 12 % excrétés inchangés dans les urines selon la notice FDA). En inhibant l’enzyme de conversion de l’angiotensine, il réduit l’angiotensine II puis l’aldostérone surrénalienne, ce qui diminue l’excrétion tubulaire distale de potassium. Un apport exogène concentré en K+ surcharge alors une clairance rénale émoussée, favorisant l’hyperkaliémie.",
  "mechanism_en": "Purely pharmacodynamic interaction (no expected pharmacokinetic CYP, P-gp, UGT, or GI absorption/chelation interaction). Perindopril is a prodrug hydrolyzed mainly to active perindoprilat (peak 3–7 h; 4–12% excreted unchanged in urine per FDA labeling). Inhibiting ACE reduces angiotensin II and adrenal aldosterone secretion, blunting distal nephron potassium excretion. Exogenous concentrated potassium loads then overwhelm impaired renal clearance, driving serum potassium elevation and arrhythmia risk.",
  "clinical_evidence_fr": "Aucun essai randomisé humain n’a testé spécifiquement les suppléments oraux de potassium avec le périndopril seul ; les preuves reposent sur la notice FDA (DailyMed), les données de classe IEC/ARA II et des cas cliniques. Dans la cohorte SCREAM (69 426 initiations d’IEC/ARA II), une kaliémie >5,0 et >5,5 mmol/L est survenue chez 5,6 % et 1,7 % à 1 an, avec un risque accru face aux bêtabloquants lorsque le DFGe est <60 mL/min/1,73 m². Des cas graves d’hyperkaliémie sont rapportés avec les sels au KCl associés aux IEC (et jusqu’à 7,5 mEq/L en cas de MRC avec insuffisance rénale aiguë), tandis qu’une analyse post hoc de SSaSS (sel 75 % NaCl / 25 % KCl) n’a pas retrouvé de hausse globale du risque sous bloqueur du SRAA.",
  "clinical_evidence_en": "No human RCT specifically tested oral potassium supplements with perindopril alone; evidence integrates FDA labeling (DailyMed), RAAS-blocker class data, and clinical case reports. In the SCREAM cohort (69,426 new ACE-I/ARB users), K+ >5.0 and >5.5 mmol/L occurred in 5.6% and 1.7% within 1 year, exceeding beta-blocker risk specifically at eGFR <60 mL/min/1.73 m². Severe hyperkalemia cases link KCl salt substitutes plus ACE inhibitors (even with normal baseline renal function) and CKD/AKI (up to 7.5 mEq/L), whereas a post hoc SSaSS analysis (75% NaCl / 25% KCl) found no overall excess hyperkalemia risk among RAAS-blocker users.",
  "guidance_fr": "Échanger avec votre médecin ou pharmacien avant de prendre tout complément de potassium, poudre d’électrolytes enrichie ou sel de substitution au KCl sous périndopril. Cette prudence est majeure en cas de maladie rénale chronique, diabète, insuffisance cardiaque, âge avancé, déshydratation ou coprescription (AINS, diurétiques épargneurs de potassium, héparine, triméthoprime). Si une supplémentation est médicalement justifiée, elle relève exclusivement d’un suivi biologique de la kaliémie et de la créatinine. Ne jamais arrêter ni modifier le périndopril sans avis médical, afin de préserver son bénéfice cardiorénal lorsqu’il est indiqué.",
  "guidance_en": "Discuss any OTC potassium supplement, electrolyte powder, or KCl salt substitute with your physician or pharmacist before combining it with perindopril. Caution is especially important with chronic kidney disease, diabetes, heart failure, advanced age, dehydration, or concurrent NSAIDs, potassium-sparing diuretics, heparin, or trimethoprim. If potassium repletion is clinically indicated, only a clinician should decide and arrange periodic serum potassium and creatinine monitoring. Never stop or adjust prescribed perindopril on your own; modern consensus reviews advise preserving indicated RAAS blockade rather than reflexive discontinuation.",
  "pmids": [
    "28724651",
    "41183166",
    "38425037",
    "35461743",
    "10516744",
    "25859350",
    "40718189"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Perindopril Erbumine Prescribing Information (Sections 5.6, 7.2, 12.3)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef"
    },
    {
      "label": "PubMed 28724651 — SCREAM Project: Hyperkalemia After RAAS Blockade (J Am Heart Assoc 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28724651/"
    },
    {
      "label": "PubMed 41183166 — SSaSS Post Hoc: K+-Enriched Salt Substitute & RAAS Blockade (Circulation 2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41183166/"
    },
    {
      "label": "PubMed 38425037 — Palmer & Clegg: Hyperkalemia Treatment Standard (Nephrol Dial Transplant 2024)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38425037/"
    },
    {
      "label": "PubMed 10516744 — Ray et al.: Salt Substitutes & ACE Inhibitors (J Hum Hypertens 1999)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10516744/"
    },
    {
      "label": "PubMed 25859350 — Ayach et al.: Life-Threatening Hyperkalemia Case (Clin Kidney J 2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25859350/"
    }
  ]
}
```