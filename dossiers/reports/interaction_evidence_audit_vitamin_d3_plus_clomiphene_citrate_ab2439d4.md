<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_clomiphene_citrate | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Verdict: Conditional `SYNERGY` (Severity 1/4)

Combining **Vitamin D3 (cholecalciferol)** with **clomiphene citrate (CC)** shows **no documented adverse pharmacokinetic interaction** on FDA prescribing information (DailyMed Clomid label) and **conditional adjunctive synergy** for ovulation induction in polycystic ovary syndrome (PCOS), primarily when correcting vitamin D deficiency. Evidence certainty is **low to moderate** due to inconsistent pregnancy outcomes and co-interventions.

## 1. Pharmacokinetic Assessment (CYP2D6 / CYP3A4 / VDR)

- **Clomiphene metabolism**: (E)-clomiphene is bioactivated into potent ER-antagonist metabolites—(E)-4-hydroxyclomiphene (IC50 2.5 nM) and (E)-4-hydroxy-N-desethylclomiphene (IC50 1.4 nM)—primarily by **CYP2D6**; non-functional CYP2D6 alleles reduce active metabolite Cmax 8- to 12-fold (Mürdter et al., 2012, PMID 22108178). PBPK modeling confirms **CYP2D6 and CYP3A4** drive elimination and interactions with strong inhibitors such as paroxetine or clarithromycin (Kovar et al., 2022, PMID 36559098).
- **Vitamin D3 / VDR crosstalk**: Active 1α,25-dihydroxyvitamin D3 is inactivated partly by CYP3A4 and can induce *CYP3A4*/*CYP3A5* transcription via VDR/RXRα in human cell and preclinical models, with organ and species specificity (Qin et al., 2019, PMID 31867158). No human clinical study shows routine cholecalciferol intake alters CYP2D6 bioactivation or clomiphene exposure.
- **Absorption & electrolytes**: Vitamin D3 does not chelate clomiphene. The practical metabolic risk with high-dose vitamin D3—especially alongside calcium—is excess calcium absorption causing hypercalciuria or hypercalcemia.

## 2. Human Clinical Evidence

- **Double-blind RCT (Rasheedy et al., 2020, PMID 32363556)**: In 186 overweight subfertile PCOS women receiving CC (50 mg twice daily for 5 days over 3 cycles), vitamin D (10,000 IU twice weekly) plus calcium (1,250 mg twice daily) improved **ovulation** versus placebo plus calcium (**92.5% vs 78.5%, p = 0.007**; +14 percentage points absolute difference). Biochemical (**61.3% vs 49.5%, p = 0.105**) and clinical pregnancy (**50.5% vs 39.8%, p = 0.141**) were not significantly different. Co-administered calcium limits attribution to vitamin D3 alone.
- **Prospective comparative study (Zhuang et al., 2019, PMID 31850257)**: In 396 PCOS women with infertility, adding vitamin D to metformin plus CC (n = 204) versus metformin plus CC alone (n = 192) lowered BMI, fasting insulin, LH, and testosterone, and raised ovulation and pregnancy rates over 36 cycles (p < 0.05). Non-randomized design and metformin co-therapy limit causal certainty.
- **Prognostic cohort (Ott et al., 2012, PMID 22330149)**: Among 91 anovulatory PCOS women stimulated with 50 mg CC (57.1% follicle development; 26.4% pregnancy), baseline **25(OH)D3 deficiency** independently predicted poorer follicle development and pregnancy outcomes.
- **Meta-analysis & 2026 review**: Yang et al. (2023, PMID 37593349; 20 RCTs, n = 1,961) pooled higher ovulation (**RR 1.42; 95% CI 1.14–1.78; p = 0.002**), pregnancy (**RR 1.44; 95% CI 1.28–1.62; p < 0.00001**), and lower early miscarriage (**RR 0.44; 95% CI 0.30–0.66; p < 0.00001**) across PCOS trials regardless of ovulation-induction drug use, noting study-quality limitations. Conversely, Jaafar et al. (2026, PMID 41901143; PRISMA 2020 review, 11 studies, n = 1,063) concluded effects are modest and inconsistent, vitamin D is not standalone therapy, and evidence is insufficient for routine fertility supplementation beyond correcting deficiency.

## 3. Clinical Safety & Physician/Pharmacist Framing

- **Rx oversight**: Clomiphene citrate requires physician monitoring and is contraindicated in pregnancy, liver disease, undiagnosed abnormal uterine bleeding, non-PCOS ovarian cysts, uncontrolled thyroid/adrenal dysfunction, and organic intracranial lesions (FDA DailyMed).
- **Upper intake limits**: Both **EFSA (2023)** and **NIH ODS** set the adult tolerable upper intake level (UL) for vitamin D at **100 µg/day (4,000 IU/day)**, including pregnancy and lactation, from all sources combined (endpoint: persistent hypercalciuria). Higher intermittent regimens require medical supervision.
- **Medication review**: Patients should discuss 25(OH)D status, calcium supplements, and concurrent CYP2D6/CYP3A4 inhibitors with a physician or pharmacist.

```json
{
  "id": "vitamin_d3_plus_clomiphene_citrate",
  "pair_a": "Vitamin D3",
  "pair_b": "Clomiphene Citrate",
  "interaction_type": "SYNERGY",
  "severity": 1,
  "name_fr": "Vitamine D3 + Citrate de clomifène",
  "name_en": "Vitamin D3 + Clomiphene Citrate",
  "subtitle_fr": "Synergie adjuvante conditionnelle sur l'ovulation dans le SOPK, sans interaction pharmacocinétique établie",
  "subtitle_en": "Conditional adjunctive ovulation synergy in PCOS, with no established pharmacokinetic interaction",
  "verdict_fr": "Synergie adjuvante conditionnelle (sévérité 1/4, profil de sécurité favorable). Aucune interaction pharmacocinétique défavorable n'est documentée entre le cholécalciférol et le citrate de clomifène (notice FDA sans interaction rapportée). Chez des femmes atteintes de syndrome des ovaires polykystiques (SOPK) en induction de l'ovulation, un essai contrôlé randomisé en double aveugle montre un taux d'ovulation supérieur sous vitamine D3 (co-administrée avec du calcium), sans gain statistiquement significatif sur la grossesse clinique. Les données restent hétérogènes et ciblent la correction d'une carence. Le clomifène étant un médicament sur ordonnance, toute association doit être discutée avec un médecin ou un pharmacien.",
  "verdict_en": "Conditional adjunctive synergy (severity 1/4). No clinically adverse pharmacokinetic interaction is documented between cholecalciferol and clomiphene citrate (FDA labeling lists no documented drug interactions). In women with polycystic ovary syndrome (PCOS) undergoing ovulation induction, one double-blind randomized controlled trial showed higher ovulation rates with vitamin D3 (co-administered with calcium), though clinical pregnancy rates did not differ significantly. Overall PCOS evidence remains heterogeneous and centers on correcting deficiency rather than universal supplementation. Because clomiphene is a prescription medication, any combination must be discussed with a physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacodynamique, la vitamine D active (calcitriol) agit via le récepteur VDR exprimé dans l'ovaire, l'endomètre et l'hypophyse, modulant potentiellement la folliculogenèse, la stéroïdogenèse, l'hyperandrogénie et la sensibilité à l'insuline — des leviers complémentaires à l'antagonisme œstrogénique hypothalamique du clomifène (SERM). Sur le plan pharmacocinétique, le (E)-clomifène est bioactivé principalement par le CYP2D6 en métabolites actifs anti-œstrogéniques, avec une contribution secondaire du CYP3A4 à l'élimination. In vitro et dans des modèles précliniques, le complexe VDR/RXRα peut induire la transcription du CYP3A4/5 (surtout intestinal), mais aucun impact clinique du cholécalciférol standard sur l'exposition au clomifène ou l'activité du CYP2D6 n'a été démontré chez l'humain.",
  "mechanism_en": "Pharmacodynamically, active vitamin D (calcitriol) signals via the vitamin D receptor (VDR) expressed in ovarian, endometrial, and pituitary tissues, potentially modulating folliculogenesis, steroidogenesis, androgen excess, and insulin sensitivity—pathways complementary to clomiphene's hypothalamic estrogen-receptor antagonism as a SERM. Pharmacokinetically, (E)-clomiphene is bioactivated mainly by CYP2D6 into potent anti-estrogenic metabolites, with CYP3A4 contributing to secondary clearance. While VDR/RXRα can transcriptionally induce CYP3A4/5 in human cell and preclinical models (showing organ and species specificity), standard cholecalciferol supplementation has no clinically proven effect on CYP2D6 activity or human clomiphene exposure.",
  "clinical_evidence_fr": "Dans un ECR en double aveugle (Rasheedy 2020, PMID 32363556, n = 186, SOPK en surpoids), la vitamine D (10 000 UI 2×/semaine) ajoutée au clomifène (avec calcium 1 250 mg 2×/j dans les deux bras) a relevé l'ovulation (92,5 % vs 78,5 % ; p = 0,007), sans gain significatif sur la grossesse biochimique (61,3 % vs 49,5 % ; p = 0,105) ni clinique (50,5 % vs 39,8 % ; p = 0,141). L'étude prospective Zhuang 2019 (PMID 31850257, n = 396) a observé plus d'ovulations et de grossesses avec vitamine D + metformine + clomifène, et la cohorte Ott 2012 (PMID 22330149, n = 91) associe le déficit en 25(OH)D3 à une moindre réponse au clomifène. La méta-analyse Yang 2023 (PMID 37593349, 20 ECR) suggère plus d'ovulations (RR 1,42) et de grossesses (RR 1,44), mais la revue Jaafar 2026 (PMID 41901143) note des preuves hétérogènes, limitées à la correction d'une carence.",
  "clinical_evidence_en": "In a double-blind RCT (Rasheedy 2020, PMID 32363556, n = 186 overweight PCOS women), vitamin D (10,000 IU twice weekly) plus clomiphene (with calcium 1,250 mg twice daily in both arms) raised ovulation (92.5% vs 78.5%; p = 0.007), without significant gains in biochemical (61.3% vs 49.5%; p = 0.105) or clinical pregnancy (50.5% vs 39.8%; p = 0.141). Zhuang 2019 (PMID 31850257, n = 396) reported higher ovulation and pregnancy rates adding vitamin D to metformin and clomiphene; Ott 2012 (PMID 22330149, n = 91) linked 25(OH)D3 deficiency to poorer clomiphene response. Yang 2023 (PMID 37593349, 20 RCTs) pooled higher ovulation (RR 1.42) and pregnancy (RR 1.44), whereas Jaafar 2026 (PMID 41901143) highlights heterogeneity and insufficient evidence beyond deficiency correction.",
  "guidance_fr": "Information éducative uniquement — ne remplace pas un avis médical. Le citrate de clomifène est un traitement sur ordonnance soumis à des contre-indications strictes (grossesse confirmée, hépatopathie, saignements utérins inexpliqués, kystes ovariens non liés au SOPK, troubles thyroïdiens ou surrénaliens non contrôlés) et à un suivi médical. Avant d'associer de la vitamine D3, demandez à votre médecin ou pharmacien d'évaluer votre statut en 25(OH)D, vos apports en calcium et vos autres traitements (notamment les inhibiteurs puissants du CYP2D6 ou du CYP3A4). Pour prévenir l'hypercalciurie et l'hypercalcémie, l'EFSA (2023) et le NIH fixent la limite supérieure tolérable adulte à 100 µg/jour (4 000 UI/jour), toutes sources confondues.",
  "guidance_en": "Educational information only—not personal medical or dosing advice. Clomiphene citrate is a prescription drug with strict contraindications (pregnancy, liver disease, undiagnosed abnormal uterine bleeding, non-PCOS ovarian cysts, uncontrolled thyroid or adrenal dysfunction) requiring physician monitoring. Before combining vitamin D3 with clomiphene, discuss baseline 25(OH)D testing, concomitant calcium intake, and other medications (especially strong CYP2D6 or CYP3A4 inhibitors) with your physician or pharmacist. To prevent hypercalciuria and hypercalcemia, both EFSA (2023) and NIH ODS set the adult tolerable upper intake level for vitamin D at 100 µg/day (4,000 IU/day) from all sources combined.",
  "pmids": [
    "32363556",
    "31850257",
    "22330149",
    "37593349",
    "41901143",
    "36559098",
    "22108178",
    "31867158"
  ],
  "refs": [
    {
      "label": "Rasheedy et al. (2020) — Double-blind RCT: Vitamin D + Clomiphene in PCOS (PMID 32363556)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32363556/"
    },
    {
      "label": "Yang et al. (2023) — Meta-analysis: Vitamin D, Ovulation & Pregnancy in PCOS (PMID 37593349)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37593349/"
    },
    {
      "label": "Jaafar et al. (2026) — Systematic Review: Vitamin D & PCOS (PMID 41901143)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41901143/"
    },
    {
      "label": "Kovar et al. (2022) — PBPK Modeling of (E)-Clomiphene CYP2D6/CYP3A4 (PMID 36559098)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36559098/"
    },
    {
      "label": "FDA DailyMed — Clomid (Clomiphene Citrate) Prescribing Label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2ca373c1-4dba-4126-8616-5c533d606fe5"
    },
    {
      "label": "EFSA NDA Panel (2023) — Tolerable Upper Intake Level for Vitamin D (100 µg/day)",
      "url": "https://doi.org/10.2903/j.efsa.2023.8145"
    }
  ]
}
```