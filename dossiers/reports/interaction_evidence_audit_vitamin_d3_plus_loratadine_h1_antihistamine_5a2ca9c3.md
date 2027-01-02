<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_loratadine_h1_antihistamine | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin D3 + Loratadine (H1 Antihistamine)

**Classification:** `SYNERGY` | **Severity:** `1` (mild, supportive adjunctive effect; no established adverse drug-drug interaction)
**Safety Framing:** Decisions regarding prescription or chronic loratadine use and vitamin D3 supplementation above routine dietary intake should be made strictly in **discussion with a physician or pharmacist**.

## 1. Pharmacokinetic Assessment (CYP / Transport / Absorption)
- **Loratadine disposition:** Human liver microsome studies show loratadine is converted to active descarboethoxyloratadine (desloratadine, DCL) primarily by **CYP3A4** (r² = 0.96 vs testosterone 6β-hydroxylation; troleandomycin inhibited DCL formation 75%) and secondarily by **CYP2D6** (residual r² = 0.81 vs dextromethorphan O-demethylation; quinidine inhibited ~20%) (PMID 8615885).
- **VDR-mediated CYP3A4 induction:** Active 1α,25(OH)2D3 activates nuclear VDR/RXRα and transactivates **CYP3A4/CYP3A5** transcription, notably in the intestine; CYP3A4 also contributes to vitamin D catabolism (PMID 31867158). In a 2-phase human PK study (baseline 25(OH)D < 30 ng/mL), up to 16 weeks of cholecalciferol repletion increased **oral midazolam** clearance in all healthy controls (n=5; median +10.5 L/h, IQR 0.62–16.7 L/h), with no change in CKD patients (n=14) (PMID 35678297).
- **Net PK risk:** **Minimal / theoretical.** Unlike strong CYP3A4 *inhibitors* (e.g., ketoconazole), modest physiological CYP3A4 induction favors conversion of parent loratadine into its **active** metabolite desloratadine rather than toxicity or established failure. No chelation, absorption conflict, P-gp toxicity, QT prolongation, serotonergic, or bleeding risks are identified.

## 2. Human Clinical & Pharmacodynamic Evidence
No direct oral cholecalciferol + loratadine RCT exists on PubMed; evidence comes from the closest active-metabolite trial and H1-antihistamine class trials:
- **Allergic rhinitis (desloratadine salt):** In an RCT of 60 AR patients (30/arm), vitamin D3 nasal drops (reported as an unusually high dose, 1.5×10⁶ IU once/week for 4 weeks — **not** an applicable clinical regimen) added to desloratadine citrate disodium (8.8 mg/day) raised 25(OH)D (47.57 vs 31.51 ng/mL, p=0.000), lowered symptom scores (2.07 vs 3.37, p=0.005), IL-4 (p=0.043), and eosinophils (p=0.003), with efficacy 97% vs 84% (PMID 33382385).
- **Allergic rhinitis (oral vitamin D + cetirizine):** In a double-blind RCT (n=80 enrolled; 68 evaluated at 8 weeks) in deficient AR (baseline 14 vs 14.67 ng/mL), vitamin D + cetirizine raised 25(OH)D to 24.08 ng/mL (p<0.001) and significantly improved symptom severity between baseline and 8 weeks (p=0.007; NS at 4 weeks, p=0.073) (PMID 31332549).
- **2025 AR meta-analysis:** Across 5 RCTs, pooled symptom change vs placebo was **non-significant** with extreme heterogeneity (SMD −2.69, 95% CI −6.20 to 0.82, I²=98%, p<0.01). Concomitant corticosteroid use (slope −9.16, p=0.005) and sex proportion (slope 0.21, p=0.026) modified effect; the subgroup **without corticosteroids** showed significant relief (SMD −0.56, 95% CI −0.90 to −0.23) (PMID 40005471).
- **Chronic urticaria (class support):** In a double-blind RCT (n=42, NCT01371877), adding 4,000 vs 600 IU/day vitamin D3 to triple therapy (cetirizine, ranitidine, montelukast) yielded a further 40% total USS reduction in the high-dose arm at week 12 (trend vs low-dose p=0.052; no adverse events) (PMID 24507460). A double-blind CSU RCT (n=80; 28,000 vs 4,200 IU/week, 12 weeks) reported greater severity reduction at week 6 (p=0.010) and better quality of life at weeks 6 (p=0.005) and 12 (p=0.007) (PMID 32828116).

## 3. Clinical Guidance (Physician/Pharmacist Discussion Only)
- Evaluate 25(OH)D status as a **supportive adjunct**, never a substitute for prescribed H1 antihistamines.
- Respect the NIH ODS adult Tolerable Upper Intake Level (4,000 IU / 100 mcg daily for ages ≥9 years) without medical supervision; do not replicate the anomalous nasal dose printed in PMID 33382385.
- Review renal or hepatic impairment, hypercalcemia risk, and co-medications (thiazide diuretics, systemic corticosteroids, strong CYP3A4 inhibitors/inducers) with a clinician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_loratadine_h1_antihistamine",
  "pair_a": "Vitamin D3",
  "pair_b": "Loratadine (H1 antihistamine)",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Loratadine (antihistaminique H1)",
  "name_en": "Vitamin D3 + Loratadine (H1 antihistamine)",
  "subtitle_fr": "Adjuvant immunomodulateur modeste en terrain allergique (surtout si carence) ; aucune contre-indication clinique établie",
  "subtitle_en": "Modest immunomodulatory adjunct in allergic conditions (especially in deficiency); no established clinical contraindication",
  "verdict_fr": "Synergie adjuvante légère (sévérité 1) : aucune interaction médicamenteuse néfaste n'est documentée entre cholécalciférol et loratadine. Plusieurs essais randomisés avec antihistaminiques H1 (desloratadine, cétirizine) suggèrent une amélioration complémentaire des symptômes allergiques, principalement en cas de carence en vitamine D, bien que les essais oraux directs vitamine D3 + loratadine fassent défaut. La réplétion en vitamine D peut induire modérément le CYP3A4 via le récepteur VDR sur le plan théorique, sans perte clinique d'efficacité connue. À aborder avec un médecin ou un pharmacien.",
  "verdict_en": "Mild adjunctive synergy (severity 1): no harmful drug-drug interaction is documented between cholecalciferol and loratadine. Several randomized trials with H1 antihistamines (desloratadine, cetirizine) suggest complementary relief of allergic symptoms, mainly in vitamin D deficiency, although direct oral vitamin D3 plus loratadine trials are lacking. Vitamin D repletion can theoretically induce CYP3A4 via VDR without known clinical loss of antihistamine efficacy. Discuss use with a physician or pharmacist.",
  "mechanism_fr": "La loratadine est métabolisée en desloratadine (métabolite actif) principalement par le CYP3A4 hépatique/intestinal et secondairement par le CYP2D6 (PMID 8615885). La vitamine D3 est convertie en 1α,25(OH)2D3, qui active le récepteur nucléaire VDR/RXRα et peut transactiver les gènes CYP3A4/CYP3A5, notamment dans l'intestin (PMID 31867158). Chez l'humain sain carencé, la supplémentation en cholécalciférol a augmenté la clairance du midazolam oral (sonde CYP3A4, PMID 35678297), mais la desloratadine restant active, l'impact clinique sur la loratadine reste théorique. Aucune chélation, interférence d'absorption ni toxicité cardiaque n'est attendue. Sur le plan pharmacodynamique, la vitamine D3 module IL-4 et les éosinophiles, complétant le blocage H1.",
  "mechanism_en": "Loratadine is converted to its active metabolite desloratadine primarily by hepatic/intestinal CYP3A4 and secondarily by CYP2D6 (PMID 8615885). Vitamin D3 forms 1α,25(OH)2D3, which activates nuclear VDR/RXRα signaling and can transactivate CYP3A4/CYP3A5 transcription, notably in the intestine (PMID 31867158). In vitamin D-suboptimal healthy adults, cholecalciferol repletion increased oral midazolam clearance (CYP3A4 probe, PMID 35678297), yet because desloratadine retains H1-blocking activity, clinical impact on loratadine appears minor and theoretical. No chelation, absorption conflict, or cardiac risk is expected. Pharmacodynamically, vitamin D3 modulates IL-4 and eosinophil inflammation, complementing H1 receptor blockade.",
  "clinical_evidence_fr": "Aucun essai oral direct vitamine D3 + loratadine n'est recensé. L'essai le plus proche (n=60, rhinite allergique) associait desloratadine citrate disodique et vitamine D3 nasale à dose inhabituellement élevée : score symptomatique réduit (2,07 vs 3,37 ; p=0,005), baisse d'IL-4 (p=0,043) et des éosinophiles (p=0,003), taux d'efficacité 97 % vs 84 % (PMID 33382385). Un essai en double aveugle avec cétirizine (n=80, carence D) rapporte une amélioration à 8 semaines vs inclusion (p=0,007 ; PMID 31332549). La méta-analyse 2025 de 5 ECR est globalement non significative (SMD −2,69 ; I²=98 %), mais significative sans corticoïdes associés (SMD −0,56 ; IC 95 % −0,90 à −0,23 ; PMID 40005471). En urticaire chronique, deux ECR (n=42 et n=80) montrent des bénéfices complémentaires de doses plus élevées sur la sévérité ou la qualité de vie (PMID 24507460, 32828116).",
  "clinical_evidence_en": "No direct oral vitamin D3 plus loratadine RCT exists. The closest RCT (n=60, allergic rhinitis) combined desloratadine citrate disodium with unusually high-dose nasal vitamin D3, reducing symptom scores (2.07 vs 3.37; p=0.005), IL-4 (p=0.043), and eosinophils (p=0.003), with efficacy 97% vs 84% (PMID 33382385). A double-blind RCT adding vitamin D to cetirizine in deficient AR (n=80) showed symptom improvement from baseline at 8 weeks (p=0.007; PMID 31332549). A 2025 meta-analysis of 5 RCTs was non-significant overall (SMD −2.69; I²=98%), but significant without concomitant corticosteroids (SMD −0.56; 95% CI −0.90 to −0.23; PMID 40005471). In chronic urticaria, two double-blind RCTs (n=42 and n=80) reported adjunctive severity or quality-of-life benefits with higher vitamin D3 add-on doses (PMID 24507460, 32828116).",
  "guidance_fr": "Association généralement compatible, mais tout traitement antihistaminique (en particulier sur ordonnance ou chronique) et toute supplémentation en vitamine D3 doivent être discutés avec un médecin ou un pharmacien. Ne jamais remplacer un antihistaminique prescrit ni reproduire les doses nasales extrêmes rapportées dans l'essai PMID 33382385. En pratique, un bilan 25(OH)D permet d'évaluer une carence réelle et de rester dans des apports sûrs (limite supérieure adulte NIH ODS : 4 000 UI/jour sans suivi médical). Évaluer les autres médicaments concomitants (diurétiques thiazidiques, corticoïdes, inducteurs ou inhibiteurs puissants du CYP3A4) et signaler une insuffisance rénale ou hépatique.",
  "guidance_en": "Co-use is generally compatible, yet any antihistamine regimen (especially prescription or chronic use) and vitamin D3 supplementation should be discussed with a physician or pharmacist. Never substitute vitamin D3 for prescribed antihistamine therapy, and do not replicate the unusually high nasal dose printed in PMID 33382385. Checking baseline 25(OH)D helps confirm deficiency while respecting safe adult limits (NIH ODS UL: 4,000 IU/day without medical supervision). Review concurrent medications (e.g., thiazide diuretics, systemic corticosteroids, strong CYP3A4 inhibitors/inducers) and disclose renal or hepatic disease before starting or adjusting supplementation.",
  "pmids": [
    "33382385",
    "40005471",
    "31332549",
    "24507460",
    "32828116",
    "8615885",
    "31867158",
    "35678297"
  ],
  "refs": [
    {
      "label": "Liu X et al. (2020) — Desloratadine + Vitamin D3 AR RCT (PMID 33382385)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33382385/"
    },
    {
      "label": "Kawada K & Sato C (2025) — Vitamin D & Allergic Rhinitis Meta-Analysis (PMID 40005471)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40005471/"
    },
    {
      "label": "Bakhshaee M et al. (2019) — Vitamin D + Cetirizine AR RCT (PMID 31332549)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31332549/"
    },
    {
      "label": "Rorie A et al. (2014) — Vitamin D3 Add-On in Chronic Urticaria RCT (PMID 24507460)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24507460/"
    },
    {
      "label": "Nabavizadeh SH et al. (2023) — Vitamin D Add-On in CSU RCT (PMID 32828116)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32828116/"
    },
    {
      "label": "Tuey SM et al. (2022) — Cholecalciferol & Oral Midazolam CYP3A4 PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    }
  ]
}
```