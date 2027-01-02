<!-- task_key=generics_evidence_audit:elcatonin | type=generics_evidence_audit | verdict=TIER_4 | by=@MrZaow (gemini-pro) -->

## Clinical Audit: Elcatonin (Off-Patent Rx Generic — Doctor-Discussion Only)

**Verdict: TIER_4 (Unfavorable for longevity / Off-label aging use not supported)**
*Evidence summary for physician discussion only — no personal dosing or self-medication advice.*

### 1. Molecule & Regulatory Status
Elcatonin (`[Asu1,7]-eel calcitonin`, INN/JP19, KEGG `D03287`) is a synthetic carba-analogue of eel calcitonin replacing the disulfide bridge with a stable carba bond for enzymatic stability. It is an **off-patent injectable generic polypeptide** approved in Japan (PMDA; originator *Elcitonin*) for osteoporotic pain, Paget's disease, and hypercalcemia. It is **not FDA-approved** and lacks central **EMA authorization**.

In 2012, the **EMA** cited a small long-term malignancy excess (+0.7% to +2.4% vs placebo, highest intranasally), revoked osteoporosis indications, withdrew nasal sprays, and limited injectables to short-term Paget's disease (<=3 months), acute immobilization bone loss (2-4 weeks), and malignancy-related hypercalcemia. The **FDA** added malignancy-related Limitations of Use to calcitonin-salmon labels. Conversely, **Wells et al. (2016, PMID 26438308)** judged causality unlikely due to low biological plausibility, though a weak association could not be excluded.

### 2. Landmark Human Clinical Trials
**Zero human RCTs** evaluate elcatonin for aging, healthspan, all-cause mortality, CVD, frailty, or sarcopenia. Published RCTs cover only postmenopausal osteoporosis and acute vertebral fracture pain:

- **Sugimoto & Shiraki (2019, PMID 29986611)** — Double-blind RCT (n=869; 433 EL vs 436 placebo; 144 wk; **observed regimen:** 20 units IM weekly). **Primary endpoint failed:** no significant reduction in new vertebral or non-vertebral fractures. Lumbar BMD rose significantly vs placebo from week 24; known ADRs were significantly more frequent than placebo, with no new safety signals.
- **Chen et al. (2019, PMID 31041475)** — Network meta-analysis (16 RCTs, n=2,754 postmenopausal women). Fracture rates and BMD matched non-elcatonin comparators. Pain scores favored combination therapy (WMD -18.93; 95% CI -23.97 to -13.89) and monotherapy (WMD -13.72; 95% CI -19.51 to -7.94), while **monotherapy raised complications vs placebo** (Peto OR 8.413; 95% CI 2.031-34.859).
- **Endo et al. (2017, PMID 27465912)** — RCT (n=228 Japanese women, mean age 77.3; 6 wk; 20 units IM weekly vs oral NSAID). Favored elcatonin at weeks 4 and 6 on JQ22 (-4.8/-8.3), RDQ (-1.3/-2.6), and VAS (-11.3/-11.5).
- **Tanaka et al. (2017, PMID 27830386)** — Open-label RCT (n=107, 6 mo) vs NSAID + active VD3: improved QOL (>=2 wk), VAS/ADL (>=1 mo), TRACP-5b (>=3 mo), and BMD.
- **Tanaka et al. (2017, PMID 28108224)** — Open-label RCT (n=51, 6 mo): weekly 20 U IM vs minodronic acid 1 mg/d vs combo; elcatonin eased acute pain faster, bisphosphonate suppressed resorption better, combo matched both with greater BMD gains.

### 3. Pharmacokinetics & Clearance
After a single 20 IU IM dose in healthy volunteers (n=5; Takeyama et al., 1995/1996, PMIDs 7550129, 8832504), plasma elcatonin peaked near ~30 pg/mL at ~30 min with a parallel vasoactive intestinal peptide surge (~17 pg/mL) mirroring facial/hand flushing that resolved over ~45 min. Detailed human terminal half-life and hepatic-impairment PK remain sparse in indexed RCTs. As a polypeptide, clearance is mainly peripheral and **renal (glomerular/tubular proteolysis)** with negligible hepatic CYP450 involvement; caution applies in severe CKD.

### 4. Safety, Contraindications & Lab Monitoring
- **Contraindications (PMDA/class):** hypersensitivity to calcitonins/excipients; uncorrected hypocalcemia; late pregnancy (40-unit label) and pregnancy/lactation.
- **Major risks:** **shock/anaphylaxis**, **hypocalcemic tetany** (amplified with bisphosphonates/denosumab), VIP-mediated flushing/nausea, tachyphylaxis, and calcitonin-class malignancy uncertainty.
- **Lab monitoring:** baseline/periodic serum calcium (corrected/ionized), eGFR/creatinine, electrolytes (Mg/P/K in hypercalcemia), 25-OH vitamin D, and optional TRACP-5b/ALP. Routine HbA1c, lipids, and LFTs have no drug-specific mandate beyond baseline risk.

### 5. Bottom Line
Despite a narrow PMDA-approved acute pain/hypercalcemia niche in Japan, **elcatonin is Tier 4 for longevity**: zero aging/mortality trials, failed 3-year fracture prevention, higher monotherapy complications, parenteral anaphylaxis/hypocalcemia risks, and no FDA/EMA approval.

```json
{
  "id": "elcatonin",
  "tier": 4,
  "category": "muscle",
  "rx": true,
  "name_fr": "Elcatonine",
  "name_en": "Elcatonin",
  "subtitle_fr": "Analogue synthétique de calcitonine d'anguille (IM/IV, générique Japon)",
  "subtitle_en": "Synthetic eel calcitonin carba-analogue (IM/IV, JP generic)",
  "verdict_fr": "Défavorable longévité (Tier 4) — Aucun essai vieillissement, échec fractures à 3 ans, restrictions EMA et risques anaphylaxie/hypocalcémie.",
  "verdict_en": "Unfavorable for longevity (Tier 4) — Zero aging trials, failed 3-year fracture endpoint, EMA class restrictions, anaphylaxis/hypocalcemia risks.",
  "profile_fr": "L'elcatonine ([Asu1,7]-calcitonine d'anguille, KEGG D03287) est un polypeptide injectable hors brevet approuvé au Japon (PMDA, ex. Elcitonin) pour les douleurs ostéoporotiques, la maladie de Paget et l'hypercalcémie. Sa liaison carba remplace le pont disulfure natif pour stabiliser la molécule. Non approuvée par la FDA ni autorisée de façon centralisée par l'EMA, elle appartient à la classe des calcitonines restreinte par l'EMA en 2012 (retrait de l'ostéoporose) en raison d'un faible signal néoplasique observé à long terme. Classée ici en santé musculo-squelettique (os/mobilité).",
  "profile_en": "Elcatonin ([Asu1,7]-eel calcitonin, KEGG D03287) is an off-patent injectable polypeptide approved in Japan (PMDA, e.g., Elcitonin) for osteoporotic pain, Paget's disease of bone, and hypercalcemia. A stable carba bond replaces the native disulfide bridge to resist enzymatic degradation. It is not US FDA-approved and lacks central EMA authorization. In 2012, the EMA restricted calcitonins (revoking osteoporosis indications) over a small long-term malignancy signal. Grouped under musculoskeletal aging (bone/mobility).",
  "dose_form_fr": "Documenté pour discussion médicale uniquement (aucun conseil posologique personnel). Commercialisée au Japon en ampoules injectables (10, 20 et 40 unités, IM/IV/SC selon l'indication locale ; aucune forme orale approuvée). Schémas observés dans les essais cliniques d'ostéoporose et de fractures vertébrales aiguës : 20 unités IM une fois par semaine pendant 6 semaines (Endo 2017), 6 mois (Tanaka 2017) ou 144 semaines (Sugimoto 2019). Traitement strictement parentéral sous supervision médicale.",
  "dose_form_en": "Documented for physician discussion only (no personal dosing advice). Marketed in Japan as injectable ampoules (10, 20, and 40 units IM/IV/SC per local labeling; no approved oral form). Regimens observed in published osteoporosis and acute vertebral fracture RCTs: 20 units IM once weekly for 6 weeks (Endo 2017), 6 months (Tanaka 2017), or 144 weeks (Sugimoto 2019). Strictly parenteral therapy requiring medical supervision.",
  "safety_fr": "Discussion médicale indispensable. Contre-indications (notice PMDA / classe) : hypersensibilité aux calcitonines ou excipients, hypocalcémie non corrigée, fin de grossesse (forme 40 U) et grossesse/allaitement (données insuffisantes). Risques majeurs : choc/anaphylaxie (terrain allergique à vérifier), tétanie hypocalcémique (majorée avec bisphosphonates type pamidronate ou dénosumab), bouffées vasomotrices/nausées, tachyphylaxie et incertitude oncologique de classe (EMA 2012). Suivi biologique : calcémie (corrigée/ionisée), DFG/créatinine, électrolytes, 25-OH vitamine D et marqueurs osseux (TRACP-5b/PAL) selon l'indication.",
  "safety_en": "Physician supervision required. Contraindications (PMDA label / class): hypersensitivity to calcitonins or excipients, uncorrected baseline hypocalcemia, late pregnancy (40-unit label), and pregnancy/lactation (insufficient data). Key risks: polypeptide shock/anaphylaxis (screen allergy history), hypocalcemic tetany (amplified with bisphosphonates such as pamidronate or denosumab), flushing/nausea, tachyphylaxis, and unresolved class malignancy signal (EMA 2012). Suggested labs: serum calcium (corrected/ionized), eGFR/creatinine, electrolytes, 25-OH vitamin D, and optional bone markers (TRACP-5b/ALP).",
  "human_evidence_fr": "Aucun essai humain sur la longévité, la mortalité toutes causes, le risque cardiovasculaire ou la sarcopénie. L'ECR de référence en double aveugle sur 3 ans (Sugimoto 2019, PMID 29986611, n=869, 20 U IM/sem.) montre une hausse de la DMO lombaire mais ÉCHOUE à réduire les fractures vertébrales (critère principal) ou non vertébrales, avec plus d'effets indésirables qu'avec placebo. La méta-analyse en réseau (Chen 2019, PMID 31041475, 16 ECR, n=2 754) confirme un bénéfice antalgique (DMP -18,93 en association ; -13,72 en monothérapie), mais un surrisque de complications en monothérapie (POR 8,41). Les ECR ouverts (Endo 2017 ; Tanaka 2017) soutiennent surtout l'antalgie aiguë à court terme.",
  "human_evidence_en": "Zero human trials on longevity, all-cause mortality, cardiovascular events, or sarcopenia. The landmark 3-year double-blind RCT (Sugimoto 2019, PMID 29986611, n=869, 20 U IM/wk) raised lumbar BMD but FAILED to reduce new vertebral (primary endpoint) or non-vertebral fractures, with more ADRs than placebo. Network meta-analysis (Chen 2019, PMID 31041475, 16 RCTs, n=2,754) showed pain reduction (combination WMD -18.93; monotherapy WMD -13.72) alongside higher monotherapy complications vs placebo (Peto OR 8.41). Open-label RCTs (Endo 2017; Tanaka 2017) mainly support short-term acute fracture analgesia.",
  "pk_liver_fr": "Après une dose unique de 20 UI IM chez le volontaire sain (n=5, Takeyama 1995/1996, PMID 7550129, 8832504), le pic plasmatique (~30 pg/mL) survient vers 30 min, parallèlement à une élévation du peptide intestinal vasoactif (VIP, ~17 pg/mL) corrélée aux bouffées vasomotrices du visage/mains (résolution ~45 min). Les paramètres humains modernes de demi-vie terminale ou de volume de distribution restent peu documentés dans les essais indexés. Étant un polypeptide, l'élimination repose sur la protéolyse périphérique et rénale (filtration glomérulaire/tubulaire) ; le métabolisme hépatique CYP450 est négligeable. Prudence en insuffisance rénale sévère.",
  "pk_liver_en": "After a single 20 IU IM injection in healthy volunteers (n=5, Takeyama 1995/1996, PMIDs 7550129, 8832504), plasma elcatonin peaked near ~30 pg/mL at ~30 min alongside a parallel surge in vasoactive intestinal peptide (VIP, ~17 pg/mL) correlating with facial/hand flushing (resolving ~45 min). Precise human terminal half-life and distribution data remain sparse in indexed RCTs. As a polypeptide, clearance occurs mainly via peripheral and renal glomerular/tubular proteolysis with negligible hepatic CYP450 metabolism; use caution in severe renal impairment.",
  "pmids": [
    "31041475",
    "29986611",
    "27465912",
    "27830386",
    "28108224",
    "26438308",
    "8832504",
    "7550129"
  ],
  "refs": [
    {
      "label": "Chen et al. (2019) — Osteoporos Int (NMA, 16 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31041475/"
    },
    {
      "label": "Sugimoto et al. (2019) — Curr Med Res Opin (3-yr RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29986611/"
    },
    {
      "label": "Endo et al. (2017) — J Bone Miner Metab (RCT vs NSAID)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27465912/"
    },
    {
      "label": "Tanaka et al. (2017) — J Bone Miner Metab (6-mo RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27830386/"
    },
    {
      "label": "Wells et al. (2016) — Osteoporos Int (Calcitonin cancer review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26438308/"
    },
    {
      "label": "KEGG Drug D03287 — Elcatonin (JP19/INN)",
      "url": "https://www.kegg.jp/entry/D03287"
    }
  ]
}
```