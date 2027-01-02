<!-- task_key=supplement_evidence_audit:sudachitin_citrus_sudachi_peel_extract | type=supplement_evidence_audit | verdict=TIER_3 | by=@MrZaow (gemini-pro) -->

## Evidence-Based Medicine Audit: Sudachitin (*Citrus sudachi* Peel Extract)

**Verdict: TIER_3 (Preliminary / Emerging Human Evidence)** — Insufficient for routine longevity or metabolic supplementation; one small, manufacturer-linked RCT suggests a modest visceral-to-subcutaneous fat ratio shift with good 12-week tolerability, but efficacy, pharmacokinetic, and regulatory gaps remain substantial.

### 1. Compound Identity & Preclinical Rationale
Sudachitin (5,7,4'-trihydroxy-6,8,3'-trimethoxyflavone) is a partially methoxylated flavone from *Citrus sudachi* peel (Tokushima Prefecture, Japan). Unlike permethoxylated citrus flavones (e.g., nobiletin), it retains three free phenolic hydroxyl groups. Preclinical studies show aging-relevant pathways:
- **Skeletal muscle mitochondrial biogenesis:** Oral sudachitin (5 mg/kg/day, 12 weeks) upregulated Sirt1/PGC-1α, energy expenditure, and glucose/lipid metabolism in high-fat-diet and db/db mice (PMID 25114710).
- **Circadian clock modulation:** *Bmal1* modulation improved diurnal metabolic homeostasis and liver physiology in high-fat-diet mice (PMID 36829302).
- **Phosphodiesterase (PDE) inhibition:** Raised intracellular cAMP in mouse pancreatic islets, roughly doubling glucose-stimulated insulin secretion and lowering post-load glycemia ~30% (PMID 39224336).

A 2024 narrative review (PMID 39392135) concludes that thorough clinical validation remains lacking.

### 2. Human Clinical Evidence (RCTs & Meta-Analyses)
No meta-analysis or multicenter RCT is indexed in PubMed. Only **one PubMed-indexed RCT** evaluated sudachitin-standardized peel extract:
- **Shikishima et al. (2021), *Food Sci Nutr* 9:4076–4084 (PMID 34401059; PMC8358332):** 12-week, CONSORT-compliant, double-blind, placebo-controlled trial in 41 Japanese adults (30–65 y, BMI 23–30 kg/m²; 38 completers; compliance 92.2% vs 95.5%).
  - **Intervention:** 1,050 mg/day purified *Citrus sudachi* peel extract powder with γ-cyclodextrin (3 capsules post-meal), delivering **4.9 mg/day sudachitin** (1.4% of extract; ~1/3 whole fruit), plus 12.5 mg/day hesperidin, 0.7% narirutin, and 0.5% naringin.
  - **Primary outcome (CT umbilical VFA):** **Non-significant** between groups (−2.45 vs +4.44 cm², p = 0.064).
  - **Secondary outcomes:** Waist circumference (−0.95 vs +0.67 cm, p = 0.061), total fat area (p = 0.176), subcutaneous fat area (p = 0.534), HbA1c, fasting glucose/insulin, overall lipids, BP, and HR were **all non-significant**. Only the **VFA/SFA ratio** reached borderline significance (−0.027 vs +0.01, p = 0.049; −0.0265 in text).
  - **Key biases:** Small sample, multi-flavonoid extract matrix, within-group Wilcoxon tests (not interaction tests) in the VFA > 100 cm² subgroup (VFA 124.1→121.0 cm², LDL-C 132.8→120.9 mg/dL, p < 0.001), possible incomplete blinding (2 early placebo dropouts), and conflict of interest (two authors affiliated with Ikeda Yakusou Co. Ltd, supplier of study and placebo capsules).
- An earlier non-PubMed pilot trial (Akaike et al., 2014, *Funct Foods Health Dis*) is cited by Shikishima et al. (2021) as illustrating inconsistent prior clinical findings.

### 3. Oral Bioavailability, First-Pass Metabolism & Pharmacokinetics
No dedicated human PK trial (measuring Cmax, Tmax, AUC, or oral bioavailability %F) exists in PubMed.
- **Short half-life (~2 h):** Shikishima et al. (2021) note they could not measure serum compliance biomarkers because sudachitin's ~2-hour half-life caused complete clearance after an 8–10 h overnight fast.
- **Exposure & BBB:** Mouse mass spectrometry confirms systemic exposure (PMID 36829302); PAMPA-BBB assays suggest blood-brain barrier permeation in vitro (PMID 29182998).
- **Metabolism:** By analogy with citrus polymethoxyflavones, enterocyte/hepatic Phase I O-demethylation and Phase II glucuronidation/sulfation are expected, though sudachitin-specific human UGT/SULT/CYP kinetics remain unpublished.

### 4. Safety, LiverTox, Regulatory Limits & Drug Interactions
- **Clinical tolerability (12 weeks):** Zero adverse events or AE-related withdrawals; ALT (27.72→26.63 IU/L), AST (21.25→20.36 IU/L, p = 0.4658), creatinine, BP (SBP p = 0.372; DBP p = 0.109), and HR (71.2→70.3 bpm, p = 0.983) were unaffected.
- **LiverTox & Regulatory status:** No NIH LiverTox entry or human DILI case reports exist. Neither **EFSA** (no UL, health claim, Novel Food, or OpenFoodTox opinion on efsa.europa.eu) nor **NIH/ODS** (no DRI/UL/monograph) sets intake limits.
- **Drug-interaction signals:** Isolated rat aorta studies show endothelium-independent vasorelaxation potentiating forskolin/SNP and tested with PDE inhibitors (IBMX, cilostamide, sildenafil; PMID 37914361). Isolated rat atria show positive chronotropic/inotropic effects (0.3–30 µM) additive with IBMX (1 µM) and milrinone (10 µM) (PMID 39647904). Despite neutral HR/BP at 4.9 mg/day in humans, theoretical caution applies with PDE inhibitors, antiarrhythmics, and narrow-index CYP3A4 substrates (class-level citrus precaution).

```json
{
  "id": "sudachitin_citrus_sudachi_peel_extract",
  "tier": 3,
  "category": "cells",
  "name_fr": "Sudachitine (Extrait d'écorce de Citrus sudachi)",
  "name_en": "Sudachitin (Citrus sudachi Peel Extract)",
  "subtitle_fr": "Flavone polyméthoxylée de Tokushima (Sirt1/PGC-1α, horloge circadienne, PDE) — un seul petit ECR humain.",
  "subtitle_en": "Tokushima polymethoxylated flavone (Sirt1/PGC-1α, circadian clock, PDE) — one small human RCT.",
  "verdict_fr": "Preuves humaines préliminaires : un petit essai clinique (n=41), signal métabolique modeste, PK et seuils absents.",
  "verdict_en": "Preliminary human evidence: one small RCT (n=41), modest metabolic signal, missing human PK and regulatory limits.",
  "profile_fr": "La sudachitine (5,7,4'-trihydroxy-6,8,3'-triméthoxyflavone) est une flavone partiellement méthoxylée présente dans l'écorce de Citrus sudachi (préfecture de Tokushima, Japon). Contrairement aux flavones perméthoxylées comme la nobilétine, elle possède trois groupements hydroxyle libres et trois groupements méthoxy. Les études précliniques décrivent une activation de Sirt1/PGC-1α stimulant la biogenèse mitochondriale musculaire, une modulation de l'horloge circadienne (Bmal1) hépatique et une inhibition des phosphodiestérases (PDE) augmentant l'AMPc. Les données humaines restent toutefois très limitées et portent sur des extraits totaux d'écorce, non sur la molécule isolée.",
  "profile_en": "Sudachitin (5,7,4'-trihydroxy-6,8,3'-trimethoxyflavone) is a partially methoxylated flavone enriched in the peel of Citrus sudachi (Tokushima Prefecture, Japan). Unlike permethoxylated flavones such as nobiletin, it carries three free phenolic hydroxyl groups alongside three methoxy groups. Preclinical studies report Sirt1/PGC-1α-driven mitochondrial biogenesis in skeletal muscle, circadian clock (Bmal1) modulation improving liver physiology, and phosphodiesterase (PDE) inhibition raising intracellular cAMP. Human data remain very limited and rely on multi-flavonoid peel extracts rather than isolated sudachitin.",
  "dose_form_fr": "Aucune posologie clinique consensuelle ni dose journalière de référence n'est établie. L'unique essai randomisé indexé sur PubMed (Shikishima et al., 2021) a utilisé 1 050 mg/jour d'extrait purifié d'écorce de Citrus sudachi stabilisé par γ-cyclodextrine (3 gélules, 30 min après repas), apportant 4,9 mg/jour de sudachitine (soit ~1/3 de fruit). Cet extrait contenait aussi 12,5 mg/jour d'hespéridine, 0,7 % de narirutine et 0,5 % de naringine, empêchant d'attribuer l'effet à la sudachitine seule. Aucune étude de relation dose-réponse humaine n'existe. Aucune limite supérieure (UL) EFSA ou NIH/ODS n'est fixée.",
  "dose_form_en": "No standardized clinical dose or reference intake exists. The sole PubMed-indexed RCT (Shikishima et al., 2021) administered 1,050 mg/day of purified Citrus sudachi peel extract formulated with γ-cyclodextrin (3 capsules daily, 30 min post-meal), providing 4.9 mg/day sudachitin (~1/3 of a whole fruit). The capsules also contained 12.5 mg/day hesperidin, 0.7% narirutin, and 0.5% naringin, preventing attribution to isolated sudachitin. No human dose-response trial exists, and neither EFSA nor NIH/ODS has established a Tolerable Upper Intake Level (UL).",
  "safety_fr": "Dans l'ECR de 12 semaines (n=21 exposés à 4,9 mg/jour), aucun effet indésirable ni arrêt pour intolérance n'a été signalé ; les marqueurs hépatiques (ALT 27,7→26,6 UI/L ; AST 21,3→20,4 UI/L, p=0,47), la créatinine, la pression artérielle et la fréquence cardiaque (71,2→70,3 bpm, p=0,98) n'ont pas varié défavorablement. La sudachitine et le sudachi n'ont aucune fiche LiverTox ni cas d'hépatotoxicité humaine documenté, et aucune opinion Novel Food ou OpenFoodTox EFSA publiée. En préclinique, l'inhibition des PDE induit une vasorelaxation aortique et des effets chronotrope/inotrope positifs additifs avec l'IBMX et la milrinone : prudence théorique avec les inhibiteurs de PDE (sildénafil, milrinone, théophylline), les antiarythmiques et les substrats du CYP3A4 (effet de classe agrumes, non quantifié pour la sudachitine).",
  "safety_en": "In the 12-week RCT (n=21 active at 4.9 mg/day), zero adverse events or AE-related withdrawals occurred; ALT (27.7→26.6 IU/L), AST (21.3→20.4 IU/L, p=0.47), creatinine, blood pressure, and heart rate (71.2→70.3 bpm, p=0.98) showed no unfavorable changes. Neither sudachitin nor Citrus sudachi appears in NIH LiverTox with documented human DILI, and no EFSA Novel Food or OpenFoodTox opinion is published. Preclinically, PDE inhibition produced rat aortic vasorelaxation and positive chronotropic/inotropic atrial effects additive with IBMX and milrinone. Theoretical caution is warranted with PDE inhibitors (e.g., sildenafil, milrinone, theophylline), antiarrhythmics, and narrow-index CYP3A4 drugs (class-level citrus precaution; sudachitin-specific IC50 data are lacking).",
  "human_evidence_fr": "Un seul ECR double aveugle contre placebo est indexé sur PubMed (Shikishima et al., 2021 ; 12 semaines, 41 adultes japonais 30–65 ans, IMC 23–30 kg/m², 38 analysés en fin d'étude, observance 92,2 % vs 95,5 %). Le critère principal (graisse viscérale ombilicale VFA par scanner) n'est pas significatif (−2,45 vs +4,44 cm², p=0,064), tout comme le tour de taille (−0,95 vs +0,67 cm, p=0,061), la glycémie, l'HbA1c et les lipides globaux. Seul le ratio VFA/SFA baisse de façon limite (−0,027 vs +0,01, p=0,049). Le sous-groupe VFA > 100 cm² repose sur des tests intragroupes Wilcoxon (non-interaction). Deux auteurs sont affiliés à Ikeda Yakusou, fournisseur des gélules. Un pilote antérieur non indexé PubMed (Akaike et al., 2014) est décrit comme incohérent dans la littérature.",
  "human_evidence_en": "Only one double-blind, placebo-controlled RCT is PubMed-indexed (Shikishima et al., 2021; 12 weeks, 41 Japanese adults aged 30–65 y, BMI 23–30 kg/m², 38 completers, compliance 92.2% vs 95.5%). The primary endpoint, CT-measured umbilical visceral fat area (VFA), missed statistical significance (−2.45 vs +4.44 cm², p=0.064), as did waist circumference (−0.95 vs +0.67 cm, p=0.061), glycemic markers (HbA1c, glucose, insulin), and overall lipids. Only the VFA/SFA ratio reached borderline significance (−0.027 vs +0.01, p=0.049). The VFA >100 cm² subgroup relied on within-group Wilcoxon tests rather than between-group interaction testing. Two authors were affiliated with capsule supplier Ikeda Yakusou Co. Ltd. An earlier non-PubMed pilot (Akaike et al., 2014) yielded inconsistent findings per subsequent literature.",
  "pk_liver_fr": "Aucune étude pharmacocinétique humaine dédiée (pas de Cmax, Tmax, AUC ni biodisponibilité orale absolue mesurées) n'est publiée sur PubMed. Shikishima et al. (2021) rapportent une demi-vie d'élimination courte d'environ 2 heures, rendant la sudachitine et ses métabolites indétectables après 8 à 10 heures de jeûne nocturne. La spectrométrie de masse confirme une exposition systémique chez la souris (Mawatari et al., 2023) et le modèle artificiel PAMPA-BBB suggère un passage potentiel de la barrière hémato-encéphalique in vitro (Végh et al., 2018). Par analogie avec les flavones polyméthoxylées d'agrumes, un premier passage entéro-hépatique (O-déméthylation phase I, glucuronidation et sulfatation phase II) est probable, mais les constantes UGT/SULT/CYP propres à la sudachitine humaine restent inconnues.",
  "pk_liver_en": "No dedicated human pharmacokinetic trial (no measured Cmax, Tmax, AUC, or absolute oral bioavailability) is indexed in PubMed. Shikishima et al. (2021) explicitly cite a short elimination half-life (~2 hours), explaining complete clearance and undetectable fasting serum sudachitin and metabolites after an 8–10 h overnight fast. Mass spectrometry confirms systemic exposure in mice (Mawatari et al., 2023), and an in vitro PAMPA-BBB assay suggests blood-brain barrier permeability (Végh et al., 2018). By class analogy with citrus polymethoxyflavones, extensive gut/liver first-pass metabolism (Phase I O-demethylation followed by Phase II glucuronidation and sulfation) is expected, though sudachitin-specific human UGT, SULT, and CYP kinetic parameters remain unpublished.",
  "pmids": [
    "34401059",
    "39392135",
    "25114710",
    "36829302",
    "39224336",
    "37914361",
    "39647904",
    "29182998"
  ],
  "refs": [
    {
      "label": "Shikishima et al. (2021) — 12-week RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34401059/"
    },
    {
      "label": "Shikishima et al. (2021) — Full text (PMC8358332)",
      "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8358332/"
    },
    {
      "label": "Goyal et al. (2024) — Therapeutic overview (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39392135/"
    },
    {
      "label": "Hatanaka et al. (2024) — PDE inhibition (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39224336/"
    },
    {
      "label": "Mawatari et al. (2023) — Circadian clock (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36829302/"
    },
    {
      "label": "Noguchi et al. (2024) — Cardiac PDE effects (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39647904/"
    }
  ]
}
```