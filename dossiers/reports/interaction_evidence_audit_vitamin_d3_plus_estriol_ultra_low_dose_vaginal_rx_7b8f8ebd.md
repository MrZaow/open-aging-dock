<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_estriol_ultra_low_dose_vaginal_rx | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Ultra-Low-Dose Vaginal Estriol (Rx)

**Classification:** `NEUTRAL` (Severity: `1/4` — compatible; no established adverse PK/PD interaction; unconfirmed exploratory local complementarity)

### 1. Pharmacokinetics & Interaction Potential
- **Ultra-low-dose vaginal estriol (Rx):** Formulations delivering 0.03 mg per pessary or 0.005% gel (50 µg/g) produce minimal, transient systemic exposure. In postmenopausal women with vaginal atrophy (n=19, single and 21-day daily 0.03 mg pessaries; PMID `22692777`), mean plasma estriol peaked at **42.1 pg/mL** 1 h post-dose, fell below the lower limit of quantification (**<5 pg/mL**) in all subjects by 12 h, and reached only **11.9 pg/mL** on day 21 with **no accumulation**. European SmPCs (e.g., Blissel 0.005% gel) note no formal interaction studies and expect no clinically relevant systemic interactions.
- **Vitamin D3 (cholecalciferol, OTC):** Activated via hepatic CYP2R1 and renal/local CYP27B1, and catabolized mainly via CYP24A1 with minor CYP3A4 involvement. At nutritional OTC intakes within regulatory limits, vitamin D3 has no clinically meaningful CYP3A4, UGT, or P-gp inhibition/induction affecting systemic drugs or trace vaginal estriol.
- **Local formulation caveat:** Simultaneous *vaginal* insertion of unapproved or compounded vitamin D3 suppositories alongside Rx estriol gel/pessaries lacks compatibility data and may theoretically alter local absorption or cause irritation (consistent with SmPC cautions on concurrent local vaginal products).

### 2. Pharmacodynamics & Human Clinical Evidence
- **No direct RCT of the target pair:** Zero RCTs have tested ultra-low-dose vaginal estriol (0.03 mg or 50 µg) combined with oral or vaginal vitamin D3.
- **Estriol monotherapy:** In a multicenter double-blind RCT (n=108, 24 wk; PMID `39388913`), 0.005% (50 µg) estriol vaginal gel lowered recurrent urinary tract infection incidence by 26% vs placebo (32.34 vs 43.76 per 100 women-years; RR = 0.74, p < 0.001) with favorable vaginal pH changes.
- **Vitamin D monotherapy for GSM/VVA:**
  - *Oral:* A 12-week RCT of ergocalciferol (vitamin D2, 40,000 IU/wk; n=80; PMID `32967068`) showed **no significant difference vs placebo** in ITT analysis for VMI, vaginal pH, or VAS symptoms (within-group changes vs baseline only).
  - *Vaginal:* An 8-week double-blind RCT (n=44; PMID `25878698`, exact dose omitted from abstract) improved superficial cells, vaginal pH, pain, and dryness vs placebo. The 2023 EMAS position statement (PMID `36566517`) notes VVA benefit only with relatively high regimens (40,000–60,000 IU/wk oral or 1,000 IU/day [25 µg/day] vaginal suppository), emphasizing limited robustness of non-skeletal RCTs.
- **Mechanistic rationale & lone combination report:** Vitamin D stimulates vaginal epithelial proliferation and cell-to-cell junctions via the **VDR/p-RhoA/p-Ezrin** pathway (n=36 human case-control + cell-line study; PMID `28843271`). However, the sole human combination report (n=60, uncontrolled; PMID `27195052`) paired **standard-dose estriol 0.5 mg** (10–17× higher than ultra-low-dose) with **high-dose local vitamin D 12,500 IU 3×/wk** for stress urinary incontinence (>2/3 improved; ~1/3 regained continence). The authors explicitly warned this small study is not representative.
- **Skeletal independence:** Minimal systemic exposure means ultra-low-dose vaginal estriol does **not** confer bone-sparing synergy with vitamin D3. Skeletal health relies independently on adequate 25(OH)D (deficiency <20 ng/mL / <50 nmol/L; maintenance 800–2,000 IU/day with calcium 1,000–1,200 mg/day where indicated; PMID `36566517`).

### 3. Safety Limits & Physician/Pharmacist Framing
- **Rx oversight:** Discuss co-use with a **physician or pharmacist**, especially with prior hormone-sensitive cancer, severe renal impairment (potential prolonged systemic exposure per SmPC), or concurrent systemic hormone therapy (not recommended per SmPC).
- **Vitamin D UL:** EFSA (2023; PMID `37560437`) maintained the adult Tolerable Upper Intake Level (UL) at **100 µg/day (4,000 IU/day)** based on persistent hypercalciuria (LOAEL 250 µg/day, UF 2.5). Higher corrective dosing requires medical supervision and serum 25(OH)D monitoring.
- **Evidence gap:** Double-blind RCTs comparing ultra-low-dose vaginal estriol plus standardized vitamin D3 versus estriol alone are required before claiming clinical `SYNERGY`.

```json
{
  "id": "vitamin_d3_plus_estriol_ultra_low_dose_vaginal_rx",
  "pair_a": "Vitamin D3",
  "pair_b": "Estriol (Ultra-Low-Dose Vaginal, Rx)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Estriol vaginal ultra-faible dose (Rx)",
  "name_en": "Vitamin D3 + Ultra-Low-Dose Vaginal Estriol (Rx)",
  "subtitle_fr": "Aucune interaction pharmacocinétique ou indésirable établie ; complémentarité urogénitale exploratoire non confirmée par ECR",
  "subtitle_en": "No established PK or adverse interaction; exploratory urogenital complementarity remains unconfirmed by RCTs",
  "verdict_fr": "Neutre / compatible (sévérité 1/4). Aucune interaction pharmacocinétique ou pharmacodynamique indésirable cliniquement pertinente n’est établie entre la vitamine D3 orale en vente libre (dans la limite de sécurité EFSA) et l’estriol vaginal ultra-faible dose sur ordonnance (0,03 mg ou gel à 0,005 % soit 50 µg). Bien que l’expression des récepteurs VDR dans la muqueuse vaginale soutienne une hypothèse de complémentarité locale, aucun essai randomisé contrôlé n’a confirmé de synergie clinique pour cette association exacte. La prescription et le suivi de l’estriol restent exclusivement médicaux.",
  "verdict_en": "Neutral / compatible (severity 1/4). No clinically relevant adverse pharmacokinetic or pharmacodynamic interaction is established between oral OTC vitamin D3 (within the EFSA upper intake limit) and prescription ultra-low-dose vaginal estriol (0.03 mg pessary or 0.005% / 50 µg gel). Although vaginal VDR expression supports a plausible local complementarity hypothesis, no randomized controlled trial has confirmed clinical synergy for this exact combination. Estriol initiation and monitoring remain strictly under physician supervision.",
  "mechanism_fr": "L’estriol vaginal ultra-faible dose entraîne une exposition systémique minime et transitoire (pic moyen à 42,1 pg/mL à 1 h puis < 5 pg/mL à 12 h ; 11,9 pg/mL au jour 21 sans accumulation, PMID 22692777), et les RCP européens ne prévoient pas d’interaction systémique cliniquement pertinente. Le cholécalciférol (vitamine D3) est activé par CYP2R1/CYP27B1 et catabolisé par CYP24A1/CYP3A4, sans induction ni inhibition CYP/UGT/P-gp notable aux apports nutritionnels usuels. Au niveau local, la vitamine D stimule la prolifération et les jonctions épithéliales vaginales via la voie VDR/p-RhoA/p-Ezrin (PMID 28843271), mécanisme distinct des récepteurs œstrogéniques. Un risque physique théorique d’irritation ou de modification d’absorption n’existe qu’en cas d’application vaginale simultanée de produits locaux non validés.",
  "mechanism_en": "Ultra-low-dose vaginal estriol yields minimal, transient systemic exposure (mean Cmax 42.1 pg/mL at 1 h, dropping below 5 pg/mL by 12 h; 11.9 pg/mL at day 21 with no accumulation, PMID 22692777), and European SmPCs expect no clinically relevant systemic drug interactions. Cholecalciferol (vitamin D3) undergoes CYP2R1/CYP27B1 activation and CYP24A1/CYP3A4 catabolism without meaningful CYP/UGT/P-gp modulation at standard nutritional intakes. Locally, vitamin D promotes vaginal epithelial proliferation and cell-to-cell junctions via the VDR/p-RhoA/p-Ezrin pathway (PMID 28843271), distinct from estrogen receptor signaling. Theoretical alteration of local absorption or mucosal irritation applies only if unapproved topical vaginal products are co-applied simultaneously.",
  "clinical_evidence_fr": "Aucun essai randomisé contrôlé (ECR) n’a évalué l’estriol vaginal ultra-faible dose associé à la vitamine D3 orale ou locale. En monothérapie, l’estriol vaginal à 0,005 % (50 µg, n=108, 24 sem.) réduit les infections urinaires récidivantes de 26 % vs placebo (RR 0,74, p<0,001, PMID 39388913). La vitamine D orale (ergocalciférol D2 40 000 UI/sem., n=80, 12 sem.) n’a pas surpassé le placebo en ITT sur l’atrophie vulvovaginale (PMID 32967068), tandis qu’un ovule de vitamine D (n=44, 8 sem., dose non précisée dans le résumé) a amélioré l’indice de maturation et le pH (PMID 25878698). La seule étude combinée (n=60, non contrôlée) associait estriol 0,5 mg et vitamine D locale 12 500 UI 3×/sem. dans l’incontinence d’effort (>2/3 améliorées, PMID 27195052) : posologies sans rapport avec l’ultra-faible dose.",
  "clinical_evidence_en": "No randomized controlled trial (RCT) has evaluated ultra-low-dose vaginal estriol combined with oral or vaginal vitamin D3. As monotherapy, 0.005% (50 µg) estriol gel (n=108, 24 wk) reduced recurrent UTIs by 26% vs placebo (RR 0.74, p<0.001, PMID 39388913). Oral vitamin D (ergocalciferol D2 40,000 IU/wk, n=80, 12 wk) did not outperform placebo in ITT analysis for vulvovaginal atrophy (PMID 32967068), whereas daily vaginal vitamin D suppositories (n=44, 8 wk; exact dose not stated in abstract) improved superficial cells and vaginal pH vs placebo (PMID 25878698). The sole human combination study (n=60, uncontrolled) paired standard-dose estriol 0.5 mg with high-dose local vitamin D 12,500 IU 3×/wk for stress incontinence (>2/3 improved, PMID 27195052), not ultra-low-dose estriol.",
  "guidance_fr": "Discuter systématiquement avec le médecin ou le pharmacien avant toute association impliquant l’estriol vaginal (Rx), notamment en cas d’antécédent de cancer hormonodépendant, d’insuffisance rénale sévère ou de traitement hormonal systémique concomitant (combinaison non recommandée par les RCP). Pour la vitamine D3 orale, respecter la limite supérieure de sécurité EFSA de 100 µg/j (4 000 UI/j) chez l’adulte afin de prévenir l’hypercalciurie persistante (PMID 37560437), sauf protocole médical surveillé après dosage de 25(OH)D (seuil de carence < 20 ng/mL, EMAS PMID 36566517). Ne pas co-appliquer d’ovules de vitamine D3 en vente libre ou magistrale avec l’estriol sans avis médical. L’estriol ultra-faible dose n’assure pas de protection osseuse systémique.",
  "guidance_en": "Always discuss co-use with a physician or pharmacist before combining any supplement with prescription vaginal estriol, especially with a history of hormone-sensitive cancer, severe renal impairment, or concurrent systemic hormone therapy (not recommended per SmPCs). Keep total oral vitamin D3 within the EFSA adult tolerable upper intake level of 100 µg/day (4,000 IU/day) to avoid persistent hypercalciuria (PMID 37560437), unless a physician supervises higher repletion guided by serum 25(OH)D (< 20 ng/mL defines deficiency per EMAS, PMID 36566517). Avoid co-applying unapproved or compounded vaginal vitamin D3 suppositories alongside estriol gel/pessaries without medical clearance. Ultra-low-dose vaginal estriol does not provide systemic bone protection.",
  "pmids": [
    "22692777",
    "39388913",
    "27195052",
    "36566517",
    "32967068",
    "25878698",
    "28843271",
    "37560437"
  ],
  "refs": [
    {
      "label": "Buhling et al. (2012) Arzneimittelforschung — 0.03 mg vaginal estriol PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22692777/"
    },
    {
      "label": "Muiños Fernández et al. (2024) Maturitas — 0.005% estriol vaginal gel RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39388913/"
    },
    {
      "label": "Schulte-Uebbing et al. (2016) Dermatoendocrinol — Estriol 0.5 mg + local vit D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27195052/"
    },
    {
      "label": "Anagnostis et al. (2023) Maturitas — EMAS Vitamin D & menopause statement",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36566517/"
    },
    {
      "label": "Kamronrithisorn et al. (2020) Nutrients — Oral vit D2 in VVA RCT",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32967068/"
    },
    {
      "label": "EFSA NDA Panel (2023) EFSA J — Vitamin D tolerable upper intake level",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```