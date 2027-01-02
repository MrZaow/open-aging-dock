<!-- task_key=generics_evidence_audit:loratadine_h1_antihistamine | type=generics_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Loratadine (H1 Antihistamine)

**Doctor-discussion summary only — no personal dosing or self-medication advice.**  
**Verdict:** **TIER 3 (Weak / Hypothesis-Generating; Insufficient for Longevity)** | **Category:** `inflammation` | **Audit Flag:** `rx: true` *(standard oral 10 mg tablets are widely OTC for allergy, while combinations, updosing, and chronic off-label use require clinician oversight).*

### 1. Executive Summary
Loratadine is a selective second-generation H1 antagonist/inverse agonist metabolized to active desloratadine. No prospective human RCT evaluates it for aging, healthspan, mortality, CVD, neurodegeneration, or frailty. Non-allergy data are transient/combined (long COVID), null (bone pain), clinically unimportant (atopic dermatitis), or cautionary for cancer repurposing (increased Tregs in a 2026 RCT).

### 2. Human Trials & Observational Evidence
- **Long COVID — STIMULATE-ICP Phase 3 RCT (`PMID 42419335`, *Lancet Infect Dis* 2026; `ISRCTN10665760`):** Open-label 4-arm UK trial (n=778 non-hospitalised adults; mean age 46 y, 64% female). Observed regimen: **famotidine 40 mg + loratadine 10 mg/day x 12 weeks** + usual care (n=193) vs usual care (n=196). Adjusted 12-week FAS fatigue delta: **-1.48 pts** (95% CI -2.88 to -0.08; p=0.038). **Not sustained at 24 weeks**; combination precludes isolating loratadine. Ten SAEs in 8/778 (1.0%) were unrelated to drugs.
- **Treg Axis — Crossover RCT (`PMID 42977840`, *Nat Cancer* 2026; `IRCT20170608034390N14`):** Double-blind crossover trial in **40 healthy adults**. **Circulating Treg frequency (primary outcome) increased after loratadine vs placebo.** In mice, H1R blockade abolished basophil Treg suppression and accelerated early lung metastasis — challenging untested oncology repurposing.
- **Cancer Survival Cohorts (Observational):** Danish cohort (`PMID 27333030`, *EBioMedicine* 2016; 1995-2011) linked CAD loratadine vs non-CAD antihistamines to lower all-cause mortality in non-localized NSCLC/cancer (stronger with chemotherapy). Swedish cohort (`PMID 33550204`, *Transl Oncol* 2021; n=429,198, 2006-2017) linked desloratadine to survival across 10 immunogenic tumors (not 6 non-immunogenic) and loratadine in some tumors. Residual confounding cannot be excluded.
- **Pegfilgrastim Bone Pain — Phase II RCT (`PMID 26894485`, *Support Care Cancer* 2016; `NCT01311336`):** Observed regimen: **loratadine 10 mg/day x 7 days** vs placebo (n=46 randomized of 213 observed). Benefit: **77.3% vs 62.5% (p=0.35)**, null.
- **Atopic Dermatitis — Meta-Analysis (`PMID 42526949`, *BMJ* 2026; `CRD42022345643`):** 47 RCTs (n=6,230). Add-on H1 blockers gave clinically unimportant changes (oSCORAD MD -1.87, MID 8.2; itch NRS -0.89, MID 3). Cognitive impairment mean excess: **0/1,000 for loratadine** vs 16/1,000 (levocetirizine) and 17/1,000 (cetirizine).

### 3. Pharmacokinetics, Safety & Contraindications
- **PK & Interactions (FDA/DailyMed):** Rapid oral absorption, 97-99% protein bound, extensive first-pass metabolism via **CYP3A4 (primary)** and **CYP2D6 (secondary)** to desloratadine. Strong inhibitors (ketoconazole, erythromycin, cimetidine) raise exposure.
- **Organ Impairment:** Chronic alcoholic liver disease roughly doubles loratadine AUC/Cmax (t1/2 up to **24 h** loratadine, **37 h** desloratadine). CrCl <=30 mL/min raises AUC/Cmax **~73% / ~120%**; non-dialyzable. Official labeling reduces dosing frequency in severe hepatic impairment.
- **Safety & Contraindications:** Negligible hERG/QTc risk even up to **4x licensed dose** (off-label CSU updosing, `PMID 31519068`) if QT, CVD, electrolyte, age, and CYP risk factors are excluded. Contraindications/cautions: hypersensitivity (rare EM-like/AGEP reactions, `PMID 43260071`), severe hepatic/renal dysfunction, active malignancy caution (2026 Treg signal). In vitro phospholipidosis occurs only at high uM concentrations.

### 4. Lab Monitoring & Positioning
Standard allergy use requires no labs. For physician-supervised chronic, updosed, or off-label use, discuss **AST/ALT/bilirubin** (rare idiosyncratic liver injury, hepatic accumulation), **creatinine/eGFR**, **K+/Mg2+**, and **ECG/QTc** (if cardiac/CYP risk factors exist), plus **CBC/eosinophils** if drug eruption is suspected. No routine HbA1c or lipid toxicity is established. Off-label longevity use is **not supported**.

```json
{
  "id": "loratadine_h1_antihistamine",
  "tier": 3,
  "category": "inflammation",
  "rx": true,
  "name_fr": "Loratadine (antihistaminique H1)",
  "name_en": "Loratadine (H1 antihistamine)",
  "subtitle_fr": "Antagoniste H1 de 2e génération — signaux oncologiques observationnels vs hausse des Treg (RCT 2026) ; aucune preuve de longévité",
  "subtitle_en": "Second-generation H1 blocker — observational cancer signals vs 2026 RCT Treg increase; no longevity proof",
  "verdict_fr": "Preuves faibles / exploratoires (Tier 3) — usage longévité hors-AMM non étayé",
  "verdict_en": "Weak / hypothesis-generating (Tier 3) — off-label longevity use unsupported",
  "profile_fr": "Antihistaminique H1 (agoniste inverse) sélectif de 2e génération, métabolisé en desloratadine active. Bien validé en allergologie (rhinite allergique, urticaire chronique), il suscite un intérêt en géroscience pour ses propriétés de médicament cationique amphiphile (CAD) et immunomodulatrices. Aucun essai prospectif humain n'évalue toutefois la longévité, la durée de vie en bonne santé ou la mortalité globale. Note réglementaire : le comprimé 10 mg est souvent en vente libre (OTC), mais tout usage prolongé, majoré ou hors-AMM requiert un encadrement médical (fiche de discussion médecin uniquement).",
  "profile_en": "Selective second-generation H1-receptor antagonist/inverse agonist metabolized to active desloratadine. Established for allergic rhinitis and chronic urticaria, it drew repurposing attention as a cationic amphiphilic drug (CAD) with purported immunomodulatory effects. However, no prospective human trials test loratadine for aging, healthspan, or all-cause mortality. Regulatory note: standard oral 10 mg tablets are widely OTC, but chronic, updosed, or off-label repurposing requires physician supervision (doctor-discussion summary only; no self-medication).",
  "dose_form_fr": "Formes orales standardisées (comprimés/sirops), présentées ici uniquement comme protocoles d'essais et repères d'étiquetage à discuter avec un médecin — aucune posologie personnelle. Essais publiés hors allergie : 10 mg/jour associés à famotidine 40 mg/jour pendant 12 semaines (STIMULATE-ICP, COVID long) ; 10 mg/jour pendant 7 jours (NCT01311336, douleurs osseuses post-pegfilgrastim). En urticaire chronique spontanée, les recommandations EAACI envisagent hors-AMM jusqu'à 4 fois la dose autorisée sous contrôle spécialisé. Dans l'insuffisance hépatique sévère, les résumés officiels réduisent la fréquence initiale.",
  "dose_form_en": "Oral tablet/liquid formulations summarized strictly as observed trial regimens and label parameters for clinician discussion — never personal dosing advice. Non-allergy trial regimens studied include 10 mg once daily combined with famotidine 40 mg once daily for 12 weeks (STIMULATE-ICP, long COVID) and 10 mg once daily for 7 days (NCT01311336, pegfilgrastim bone pain). In chronic spontaneous urticaria, guidelines discuss off-label updosing up to 4x the licensed dose under specialist oversight. Official labeling advises reduced dosing frequency in severe hepatic impairment.",
  "safety_fr": "Tolérance favorable aux doses allergologiques (peu de sédation ; 0 trouble cognitif excédentaire pour 1 000 patients dans la méta-analyse BMJ 2026). Risque de prolongation QTc/torsades très faible, même jusqu'à 4 fois la dose autorisée, si les facteurs de risque sont exclus (QT long congénital, cardiopathie, hypokaliémie/hypomagnésémie, âge avancé, inhibiteurs CYP). Contre-indications/précautions : hypersensibilité (rares éruptions EM/AGEP rapportées, PMID 43260071), insuffisance hépatique ou rénale sévère, prudence en cas de cancer actif vu la hausse des Treg observée en 2026. Aucun suivi HbA1c/lipides requis ; bilan hépatique, eGFR, K+/Mg2+ et ECG/QTc à discuter si usage chronique, majoré ou polymédiqué.",
  "safety_en": "Well tolerated at allergy doses (minimal sedation; mean 0 excess cognitive-impairment events per 1,000 patients in the 2026 BMJ network meta-analysis). Cardiac/hERG QTc risk is negligible even up to 4x licensed dosing when risk factors are excluded (congenital long QT, CVD, hypokalemia/hypomagnesemia, older age, interacting drugs, CYP inhibitors). Contraindications/cautions: prior hypersensitivity (rare EM-like/AGEP reactions, PMID 43260071), severe hepatic or renal impairment, and caution in active malignancy given 2026 Treg data. No routine HbA1c/lipid toxicity; discuss LFTs, eGFR, K+/Mg2+, and ECG/QTc for chronic, updosed, or polypharmacy use.",
  "human_evidence_fr": "Aucun essai randomisé de longévité humaine. En hors-AMM : STIMULATE-ICP (Lancet Infect Dis 2026, n=778, ouvert) a observé avec famotidine 40 mg + loratadine 10 mg/j une faible baisse de fatigue FAS à 12 sem. (−1,48 pt ; IC95% −2,88 à −0,08 ; p=0,038), non maintenue à 24 sem., sans isoler la loratadine. Dans la douleur osseuse au pegfilgrastim (NCT01311336, n=46 randomisés), résultat nul (77,3 % vs 62,5 %, p=0,35). En dermatite atopique (BMJ 2026, 47 ECR, n=6 230), bénéfice cliniquement non significatif. En oncologie, les cohortes danoise (2016) et suédoise (n=429 198, 2021) suggèrent une survie accrue (biais de confusion possibles), mais un essai croisé 2026 (Nat Cancer, n=40 volontaires sains) montre une hausse des Treg circulants (critère principal) et une accélération métastatique chez la souris.",
  "human_evidence_en": "Zero human longevity RCTs exist. In repurposed trials: STIMULATE-ICP (Lancet Infect Dis 2026, n=778, open-label) found famotidine 40 mg + loratadine 10 mg/day lowered 12-week FAS fatigue slightly (−1.48 pts; 95% CI −2.88 to −0.08; p=0.038), not sustained at 24 weeks, without isolating loratadine. For pegfilgrastim bone pain (NCT01311336, n=46 randomized), benefit was null (77.3% vs 62.5%; p=0.35). A 2026 BMJ meta-analysis (47 RCTs, n=6,230) found clinically unimportant atopic dermatitis effects. Retrospective Danish (2016) and Swedish (n=429,198, 2021) cohorts linked use to cancer survival, but a 2026 Nat Cancer double-blind crossover RCT (n=40 healthy adults) showed increased circulating Tregs (primary endpoint) and faster murine lung metastasis.",
  "pk_liver_fr": "Absorption orale rapide, forte liaison protéique (97–99 %) et important effet de premier passage hépatique via CYP3A4 (voie principale) et CYP2D6 (voie secondaire) vers la desloratadine active. Les inhibiteurs puissants CYP3A4/CYP2D6 (kétoconazole, érythromycine, cimétidine) élèvent les concentrations plasmatiques (dérivation vers CYP2D6 sous kétoconazole). Insuffisance hépatique alcoolique chronique : AUC et Cmax de la loratadine environ doublées, demi-vie prolongée (24 h loratadine ; 37 h desloratadine). Insuffisance rénale (ClCr ≤30 mL/min) : AUC/Cmax +73 % (loratadine) et +120 % (métabolite), non dialysable. Hépatotoxicité idiosyncrasique rare ; phospholipidose observée in vitro uniquement à fortes concentrations µM.",
  "pk_liver_en": "Rapid oral absorption, 97–99% plasma protein binding, and extensive hepatic first-pass metabolism primarily via CYP3A4 and secondarily CYP2D6 to active desloratadine. Potent CYP3A4/CYP2D6 inhibitors (ketoconazole, erythromycin, cimetidine) raise systemic exposure (shunting to CYP2D6 with ketoconazole). In chronic alcoholic liver disease, loratadine AUC and Cmax roughly double, with elimination half-life reaching 24 h (loratadine) and 37 h (desloratadine). In severe renal impairment (CrCl ≤30 mL/min), AUC/Cmax rise ~73% (loratadine) and ~120% (desloratadine); hemodialysis does not meaningfully clear the drug. Idiosyncratic liver injury is rare; phospholipidosis signals appear only at high µM concentrations in vitro.",
  "pmids": [
    "42419335",
    "42526949",
    "42977840",
    "33550204",
    "27333030",
    "26894485",
    "31519068",
    "43260071"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label: Claritin (Loratadine) 10 mg",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=05391295-d227-464a-a035-4cb297b4b3b2"
    },
    {
      "label": "STIMULATE-ICP Consortium, Lancet Infect Dis 2026 (PMID 42419335)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42419335/"
    },
    {
      "label": "Torchia et al., Nat Cancer 2026 (PMID 42977840)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42977840/"
    },
    {
      "label": "Chu et al., BMJ 2026 (PMID 42526949)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42526949/"
    },
    {
      "label": "Fritz et al., Transl Oncol 2021 (PMID 33550204)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33550204/"
    },
    {
      "label": "Cataldi et al., Clin Exp Allergy 2019 (PMID 31519068)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31519068/"
    }
  ]
}
```