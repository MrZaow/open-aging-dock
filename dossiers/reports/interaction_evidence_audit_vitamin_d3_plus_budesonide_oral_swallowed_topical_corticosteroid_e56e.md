<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_budesonide_oral_swallowed_topical_corticosteroid | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

### Executive Verdict
**Classification: `CAUTION` (Severity 2/4)** — Not a contraindication. In clinical practice, assessing 25(OH)D and prescribing supervised vitamin D3 (often with calcium) is frequently beneficial during prolonged oral budesonide therapy. `CAUTION` reflects: (1) no direct human PK interaction trial for swallowed topical budesonide + vitamin D3, (2) measurable systemic steroid exposure during long-term use affecting HPA-axis and bone/vitamin D homeostasis, and (3) a theoretical, indirect VDR-mediated CYP3A4 induction signal from another CYP3A4 substrate.

### Pharmacokinetic Assessment (CYP3A4 & First-Pass Metabolism)
- **Budesonide disposition:** Oral budesonide undergoes extensive CYP3A-mediated first-pass metabolism to minimally active metabolites, yielding low bioavailability: **9–21%** for controlled-release capsules (`PMID 15355126`) and ~**14%** for oral suspension (FDA Eohilia label). Strong CYP3A4 inhibitors (e.g., ketoconazole, ritonavir, grapefruit juice) markedly increase systemic exposure.
- **Vitamin D–CYP3A4 pathway:** In vitro, VDR/RXRalpha transactivates intestinal *CYP3A4* via response elements shared with PXR (`PMID 19712670`). Clinically, in 16 atorvastatin-treated adults, vitamin D **800 IU/day for 6 weeks** raised 25(OH)D (P < 0.0001) and lowered atorvastatin and active metabolite concentrations (P < 0.001), yet LDL/total cholesterol fell further (`PMID 18754003`).
- **Clinical translation:** Whether vitamin D3 alters swallowed budesonide AUC or mucosal efficacy is **untested** in humans. Oral budesonide FDA labels do not list vitamin D as a direct contraindication or established CYP3A4 inducer.

### Pharmacodynamic & Systemic Corticosteroid-Bone Evidence
- **Swallowed topical budesonide (EoE):** The 4-year phase 3 open-label study of budesonide oral suspension (SHP621-303, n=131) reported abnormal ACTH stimulation tests in **8.4% (11/131)** and adrenal insufficiency in **2.3% (3/131)** (`PMID 39954913`), confirming non-zero systemic absorption. The EMA EPAR for budesonide orodispersible tablets (Jorveza) notes decreased blood vitamin D (~1.5% in trials) and class bone precautions. Conversely, a pediatric EoE DXA cohort (n=269) linked lower lumbar BMD z-scores (mean -0.55; <=-2.0 in 8.5%) to lifetime PPI use (-0.65) and elimination diets (-0.27), not swallowed steroids (`PMID 32740533`).
- **Oral budesonide (IBD):** In a 2-year Crohn's RCT (n=272), budesonide caused less BMD loss than prednisolone in steroid-naive patients (**-1.04% vs -3.84%**, P = 0.0084), with no significant difference in steroid-exposed/dependent groups (`PMID 15704045`). In microscopic colitis (n=50), osteoporosis prevalence matched controls, yet bone-specific ALP was lower (12 vs 16 µg/L, P < 0.005) and cumulative dose predicted osteopenia above **2500 mg**; authors recommend calcium and vitamin D supplementation (`PMID 29460653`).
- **Class effect & effect modification:** Per NIH ODS, corticosteroids can reduce intestinal calcium absorption and impair vitamin D metabolism. In CAMP (n=780, 4.3 years), baseline vitamin D modified oral corticosteroid effects on bone mineral accretion in boys (interaction **P = 0.023**), with deficits restricted to vitamin D-insufficient boys (`PMID 22608570`). GIOP guidelines (2022 ACR, `PMID 37845798`; 2024 ECTS, `PMID 39556468`) reinforce fracture-risk assessment during prolonged systemic glucocorticoid therapy.
- **Why not `SYNERGY`?** Reported steroid-sparing or QoL benefits with budesonide involve **inhaled** asthma therapy—e.g., 1000 IU/day vitamin D3 + inhaled budesonide/formoterol (n=140, 6 months) improved SGRQ scores without significant between-group FEV1 gain (`PMID 26311997`)—not swallowed oral budesonide.

### Physician/Pharmacist Discussion Points
- Do not start, adjust, or stop prescribed budesonide without consulting the treating clinician.
- Discuss **25(OH)D**, calcium, and fracture-risk monitoring during prolonged/repeated courses, high cumulative exposure, concomitant PPI use, or restrictive EoE elimination diets.
- Avoid unsupervised megadose vitamin D3 (hypercalcemia risk; theoretical CYP3A4 effect); strong CYP3A4 inhibitors remain the primary clinically established oral budesonide interaction.

```json
{
  "id": "vitamin_d3_plus_budesonide_oral_swallowed_topical_corticosteroid",
  "pair_a": "Vitamin D3",
  "pair_b": "Budesonide (oral, swallowed topical corticosteroid)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Budésonide (voie orale / corticoïde topique avalé)",
  "name_en": "Vitamin D3 + Budesonide (oral, swallowed topical corticosteroid)",
  "subtitle_fr": "Aucune contre-indication directe ; surveillance osseuse, vitamino-calcique et CYP3A4 théorique à discuter avec le médecin.",
  "subtitle_en": "No direct contraindication; bone, calcium/vitamin D status, and theoretical CYP3A4 effects warrant clinician oversight.",
  "verdict_fr": "Prudence modérée (niveau 2/4), sans contre-indication : la vitamine D3 est souvent associée au budésonide oral au long cours pour soutenir la santé osseuse. Toutefois, aucun essai clinique pharmacocinétique direct n'a évalué l'association avec le budésonide avalé. Une exposition systémique résiduelle existe malgré un fort effet de premier passage hépatique (notamment via CYP3A4), et la vitamine D pourrait théoriquement moduler le CYP3A4 intestinal. Toute supplémentation doit être coordonnée avec le médecin ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4), not a contraindication: vitamin D3 is frequently co-recommended during prolonged oral budesonide therapy to support bone health. However, no direct human pharmacokinetic trial has evaluated vitamin D3 with swallowed topical budesonide. Residual systemic corticosteroid exposure persists despite extensive CYP3A4 first-pass metabolism, and vitamin D can theoretically modulate intestinal CYP3A4. Any supplementation should be coordinated with a physician or pharmacist.",
  "mechanism_fr": "Deux axes principaux existent. Sur le plan pharmacocinétique, le budésonide est un substrat sensible du CYP3A4 avec une biodisponibilité orale faible (9–21 % pour les gélules à libération contrôlée, ~14 % pour la suspension orale Eohilia). In vitro, le récepteur VDR activé par le calcitriol transactive l'expression intestinale du CYP3A4 (PMID 19712670), et la vitamine D (800 UI/j) a réduit les concentrations d'atorvastatine, autre substrat CYP3A4 (PMID 18754003), suggérant un risque théorique non testé de clairance accrue. Sur le plan pharmacodynamique, les glucocorticoïdes réduisent l'absorption intestinale du calcium et altèrent le métabolisme de la vitamine D (NIH ODS), favorisant une perte osseuse dose- et durée-dépendante, quoique moindre qu'avec la prednisolone.",
  "mechanism_en": "Two mechanisms are relevant. Pharmacokinetically, budesonide is a sensitive CYP3A4 substrate with low oral bioavailability (9–21% for controlled-release capsules; ~14% for oral suspension) due to extensive first-pass metabolism. In vitro, vitamin D receptor (VDR) activation transactivates intestinal CYP3A4 (PMID 19712670), and vitamin D (800 IU/day) lowered systemic levels of atorvastatin, another CYP3A4 substrate (PMID 18754003), creating a theoretical, untested risk of altered budesonide clearance. Pharmacodynamically, corticosteroids reduce intestinal calcium absorption and impair vitamin D metabolism (NIH ODS), increasing bone loss risk over prolonged exposure—though typically less markedly than systemic prednisolone.",
  "clinical_evidence_fr": "Aucune étude directe n'a évalué l'interaction vitamine D3 + budésonide oral avalé. Dans l'œsophagite à éosinophiles (EoE), une étude de phase 3 sur 4 ans (n=131) sous suspension orale de budésonide a montré 8,4 % de tests au Synacthène/ACTH anormaux et 2,3 % d'insuffisances surrénaliennes (PMID 39954913), confirmant un passage systémique non nul, alors qu'une cohorte pédiatrique (n=269) associait la baisse de DMO surtout aux IPP (-0,65) et aux régimes d'éviction (-0,27) (PMID 32740533). Dans la maladie de Crohn (n=272, 2 ans), la perte osseuse était moindre qu'avec la prednisolone chez les naïfs (-1,04 % vs -3,84 %, PMID 15704045). Dans la colite microscopique (n=50), une dose cumulée >2500 mg prédisait une ostéopénie (PMID 29460653). Les bénéfices synergiques rapportés dans l'asthme concernent la voie inhalée (PMID 26311997).",
  "clinical_evidence_en": "No direct trial has tested vitamin D3 with oral/swallowed topical budesonide. In eosinophilic esophagitis (EoE), a 4-year phase 3 open-label study (n=131) of budesonide oral suspension reported abnormal ACTH stimulation tests in 8.4% and adrenal insufficiency in 2.3% (PMID 39954913), confirming measurable systemic exposure, while a pediatric EoE cohort (n=269) linked lower lumbar BMD z-scores to PPI use (-0.65) and elimination diets (-0.27) rather than swallowed steroids (PMID 32740533). In Crohn's disease (n=272, 2 years), budesonide caused less BMD loss than prednisolone in steroid-naive patients (-1.04% vs -3.84%, PMID 15704045). In microscopic colitis (n=50), cumulative budesonide >2500 mg predicted osteopenia (PMID 29460653). Synergy data derive from inhaled budesonide in asthma (PMID 26311997), not swallowed oral dosing.",
  "guidance_fr": "Ne jamais modifier ni arrêter un traitement par budésonide prescrit sans avis médical. Discuter systématiquement avec le médecin prescripteur ou le pharmacien de l'intérêt d'un dosage sérique de la 25(OH)D, d'un bilan calcique et d'une évaluation du risque osseux (en particulier en cas de traitement prolongé ou cumulatif, d'antécédents de fracture, d'utilisation associée d'IPP ou de régime d'éviction dans l'EoE). Une supplémentation encadrée en vitamine D3 (et calcium si nécessaire) est fréquemment envisagée en prévention osseuse, mais les doses élevées en automédication doivent être évitées afin de limiter les risques d'hypercalcémie ou de perturbation théorique du CYP3A4. Signaler tout signe d'excès corticoïde ou d'insuffisance surrénalienne lors des suivis prolongés.",
  "guidance_en": "Never start, adjust, or stop prescribed budesonide without medical guidance. Discuss with the prescribing physician or pharmacist whether serum 25(OH)D testing, calcium assessment, and bone health monitoring are appropriate—especially during long-term or repeated courses, high cumulative exposure, concurrent PPI therapy, or dietary elimination in EoE. Clinician-supervised vitamin D3 (with or without calcium) is commonly used to support bone health alongside corticosteroids, whereas unsupervised high-dose supplementation should be avoided to reduce hypercalcemia risk and theoretical CYP3A4 perturbation. Discuss any clinical signs of systemic corticosteroid excess or adrenal suppression during prolonged therapy.",
  "pmids": [
    "15355126",
    "15704045",
    "29460653",
    "32740533",
    "39954913",
    "18754003",
    "22608570",
    "26311997"
  ],
  "refs": [
    {
      "label": "PubMed 15355126 - Oral budesonide PK and CYP3A first-pass metabolism (2004)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15355126/"
    },
    {
      "label": "PubMed 15704045 - Budesonide vs prednisolone BMD in Crohn's disease (2005)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15704045/"
    },
    {
      "label": "PubMed 39954913 - 4-year budesonide oral suspension safety in EoE (2025)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39954913/"
    },
    {
      "label": "PubMed 32740533 - Bone mineral density in pediatric EoE (2020)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32740533/"
    },
    {
      "label": "PubMed 18754003 - Vitamin D and atorvastatin CYP3A4 interaction (2009)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "NIH ODS - Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```