<!-- task_key=interaction_evidence_audit:folate_plus_vitamin_b12 | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Classification: SYNERGY (Severity 2/4 — Safe at Physiological Doses, Context-Dependent Caveats)

Folate (vitamin B9) and vitamin B12 (cobalamin) are interdependent water-soluble cofactors in **one-carbon metabolism**. Their pairing shows **obligate pharmacodynamic synergy** without direct pharmacokinetic conflict, while carrying context-specific cautions for **excess folic acid monotherapy** and **high-dose B-vitamin regimens in impaired renal function**.

### 1. Pharmacokinetics & Mechanism
- **No Direct PK Interaction:** Folate is absorbed in the proximal small intestine; vitamin B12 requires intrinsic factor-mediated uptake in the terminal ileum. No direct CYP, P-gp, UGT, or chelation conflict is established.
- **Methionine Synthase Coupling ("Folate Trap"):** Vitamin B12 is the obligate cofactor for methionine synthase, transferring the methyl group from 5-MTHF to homocysteine to regenerate methionine and tetrahydrofolate (THF). Without B12, folate is trapped as 5-MTHF, impairing DNA synthesis and causing megaloblastic anemia.
- **Excess Folate & Masking Debate:** High-dose synthetic folic acid alone can correct megaloblastic anemia in occult B12 deficiency while neurological injury progresses. Miller et al. 2024 (PMID:38987872) notes lower cognitive scores and higher Hcy/MMA with high folate plus low B12, proposing an untested holotranscobalamin-depletion hypothesis. Conversely, Berry 2019 (PMID:31187858) argues 1940s–1950s case reports (5–20 mg/d folic acid) do not prove folic acid directly *accelerates* neuropathy—though delayed B12 diagnosis remains relevant.

### 2. Human Clinical Evidence Summary
- **Homocysteine & CVD:** B-vitamin trials lower plasma homocysteine by **~25–27%** (Clarke 2010, PMID:20937919; NORVIT, PMID:16531614). However, Clarke 2010 (8 RCTs, n=37,485) found **no significant benefit** for major vascular events (RR 1.01, 95% CI 0.97–1.05), stroke (RR 0.96, 0.87–1.06), cancer (RR 1.05, 0.98–1.13), or all-cause mortality (RR 1.02, 0.97–1.08). HOPE-2 (PMID:16531613) and NORVIT (PMID:16531614) were likewise null on primary cardiovascular composites.
- **Stroke Subgroups:** Zhao et al. 2017 (22 RCTs, n=82,723; PMID:28404799) showed an **11% stroke reduction** overall (RR 0.89, 0.84–0.96), driven by **unfortified regions** (RR 0.85, 0.77–0.94), folic acid **<=0.8 mg/d** (RR 0.78, 0.69–0.88), and **low baseline B12 (<384 pg/mL)** (RR 0.78, 0.68–0.89).
- **Cognition & Brain Atrophy:** In mild cognitive impairment (VITACOG, PMID:20838622), 24 months of folic acid (0.8 mg/d) + B12 (0.5 mg/d) + B6 (20 mg/d) slowed whole-brain atrophy (0.76%/y vs 1.08%/y, P=0.001; 53% slower if baseline Hcy >13 µmol/L). Yet Cochrane 2018 (5 RCTs, n=879; PMID:30383288) found no reliable cognitive benefit over 6–24 months.
- **High-Folate / Low-B12 Observation:** In NHANES 1999–2002 older adults (n=1,459; Morris 2007, PMID:17209196), serum folate >59 nmol/L with low B12 correlated with anemia (OR 3.1, 1.5–6.6) and cognitive impairment (OR 2.6, 1.1–6.1), whereas with normal B12 it correlated with lower odds of cognitive impairment (OR 0.4, 0.2–0.9).
- **High-Dose Safety Signals:**
  - **Diabetic Nephropathy / CKD:** In DIVINe (n=238; House 2010, PMID:20424250), high-dose B vitamins (2.5 mg folic acid, 25 mg B6, 1 mg B12/d) lowered Hcy yet **worsened GFR loss** (−16.5 vs −10.7 mL/min/1.73 m², P=0.02) and **raised vascular events** (HR 2.0, 1.0–4.0, P=0.04). Spence et al. 2017 (PMID:28816120; VISP/VITATOPS) links **high-dose cyanocobalamin** to harm/null benefit in impaired renal function (RR 1.04, 0.84–1.27 vs RR 0.78, 0.67–0.90; interaction P=0.03).
  - **Cancer Signal Nuance:** Unlike Clarke 2010's null result (RR 1.05, 0.98–1.13), B-PROOF (n=2,919; 400 µg folic acid + 500 µg B12/d; PMID:25411293) reported more exploratory incident cancers (63 vs 42; HR 1.56, 1.04–2.31), warranting caution against unnecessary prolonged high-dose therapy.

### 3. Clinical Guidance & Safety Framing
- **Public Reference Limits:** Adult UL for **synthetic folic acid** is **1,000 µg/day** (NIH ODS and EFSA, including pregnancy/lactation). **Vitamin B12** has **no established UL**; EFSA adult AI is **4 µg/day**.
- **Medical Discussion:** Balanced physiological co-use helps avoid the masking risk of high-dose folic acid monotherapy. Older adults, patients with malabsorption, anemia, diabetic nephropathy/CKD, or concurrent prescription medications should discuss lab testing (e.g., B12/MMA/creatinine) and any high-dose or therapeutic regimen with a **physician or pharmacist**.

```json
{
  "id": "folate_plus_vitamin_b12",
  "pair_a": "Folate",
  "pair_b": "Vitamin B12",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Folate (Vitamine B9) + Vitamine B12",
  "name_en": "Folate (Vitamin B9) + Vitamin B12",
  "subtitle_fr": "Synergie métabolique du cycle carbone-un et de l'homocystéine, avec vigilance aux fortes doses et dans la néphropathie diabétique",
  "subtitle_en": "Essential one-carbon and homocysteine-lowering synergy, with caveats for excess folic acid and diabetic nephropathy",
  "verdict_fr": "Synergie biochimique établie (sévérité 2/4 : association physiologique sûre avec nuances cliniques). La vitamine B12 est indispensable pour que le folate quitte sa forme méthylée et assure la synthèse de l'ADN et l'abaissement de l'homocystéine. À doses physiologiques équilibrées, leur co-administration limite aussi le risque qu'un excès d'acide folique seul masque une carence en B12. En revanche, les bénéfices cardiovasculaires ou cognitifs globaux restent limités, et de fortes doses de vitamines B posent un risque dans la néphropathie diabétique.",
  "verdict_en": "Established biochemical synergy (severity 2/4: generally safe physiological pairing with clinical caveats). Vitamin B12 is required to recycle folate from its methylated form for DNA synthesis and homocysteine lowering. Balanced co-administration also reduces the risk that excess folic acid alone masks the hematologic signs of B12 deficiency. However, broad cardiovascular and cognitive trial benefits remain inconsistent, and high-dose B-vitamin regimens raise renal and vascular safety concerns in diabetic nephropathy.",
  "mechanism_fr": "Aucune interaction pharmacocinétique directe significative (CYP, P-gp, UGT ou chélation) n'est documentée : le folate est absorbé dans l'intestin grêle proximal et la vitamine B12 dans l'iléon terminal via le facteur intrinsèque. La synergie est pharmacodynamique et obligatoire : la B12 est le cofacteur de la méthionine synthase, qui transfère le groupe méthyle du 5-MTHF à l'homocystéine pour régénérer la méthionine et le tétrahydrofolate (THF). Sans B12, le folate reste piégé (« piège des folates »), perturbant l'hématopoïèse. À l'inverse, un apport excessif en acide folique sans B12 suffisante peut corriger l'anémie mégaloblastique sans traiter l'atteinte neurologique, et une hypothèse non testée évoque une déplétion en holotranscobalamine.",
  "mechanism_en": "No direct CYP, P-gp, UGT, or chelation pharmacokinetic interaction is established: folate is absorbed in the proximal small intestine, whereas vitamin B12 requires intrinsic factor for terminal ileal uptake. Their synergy is obligate and pharmacodynamic: B12 is the cofactor for methionine synthase, transferring the methyl group from 5-MTHF to homocysteine to regenerate methionine and tetrahydrofolate (THF). Without B12, folate becomes trapped ('folate trap'), impairing DNA synthesis. Conversely, excess folic acid with low B12 can resolve megaloblastic anemia while leaving neurologic injury untreated; an untested hypothesis also proposes holotranscobalamin depletion.",
  "clinical_evidence_fr": "Les essais confirment ~25 % de baisse de l'homocystéine, mais Clarke 2010 (8 essais, n=37 485) ne trouve aucun gain sur les événements vasculaires (RR 1,01 ; IC 95 % 0,97–1,05), les AVC (RR 0,96), les cancers (RR 1,05) ou la mortalité. Sans enrichissement alimentaire, Zhao 2017 (n=82 723) observe moins d'AVC (RR 0,85 ; 0,77–0,94), surtout à ≤0,8 mg/j et si la B12 initiale est basse. VITACOG (2010) ralentit l'atrophie cérébrale dans le trouble cognitif léger, mais Cochrane 2018 (n=879) ne confirme pas d'effet cognitif probant. Dans la néphropathie diabétique, DIVINe (2010, fortes doses) aggrave le déclin du DFG (p=0,02) et les événements vasculaires (HR 2,0 ; p=0,04). L'observationnel lie folate élevé + B12 basse à l'anémie et aux troubles cognitifs (Morris 2007 ; Miller 2024), sans causalité historique démontrée (Berry 2019).",
  "clinical_evidence_en": "Large trials confirm ~25% homocysteine lowering, yet Clarke 2010 (8 RCTs, n=37,485) found no effect on major vascular events (RR 1.01, 95% CI 0.97–1.05), stroke (RR 0.96), cancer (RR 1.05), or mortality. Without food fortification, Zhao 2017 (n=82,723) reported lower stroke risk (RR 0.85, 0.77–0.94), strongest at <=0.8 mg/d folic acid and low baseline B12. VITACOG (2010) slowed brain atrophy in mild cognitive impairment, whereas Cochrane 2018 (n=879) found no reliable cognitive gain over 6–24 months. In diabetic nephropathy, high-dose B vitamins in DIVINe (2010) accelerated GFR loss (P=0.02) and raised vascular events (HR 2.0, P=0.04). Observational studies link high folate plus low B12 to anemia and poorer cognition (Morris 2007; Miller 2024), though causality for neuropathy acceleration remains debated (Berry 2019).",
  "guidance_fr": "Références publiques : limite supérieure (UL) adulte pour l'acide folique synthétique fixée à 1 000 µg/j (NIH ODS et EFSA, grossesse et allaitement inclus) ; apport adéquat (AI) adulte EFSA pour la B12 à 4 µg/j (sans UL établie). Éviter une supplémentation prolongée et fortement dosée en acide folique seul sans évaluer le statut en B12, surtout chez les seniors, en cas de malabsorption, d'anémie ou d'apports animaux faibles. En cas de néphropathie diabétique ou d'insuffisance rénale, éviter les associations à fortes doses (notamment la cyanocobalamine) sans suivi médical. Tout schéma thérapeutique ou toute interaction avec un médicament sur ordonnance doit être discuté avec un médecin ou un pharmacien.",
  "guidance_en": "Public reference values: adult tolerable upper intake level (UL) for synthetic folic acid is 1,000 mcg/day (NIH ODS and EFSA, including pregnancy/lactation); EFSA adult adequate intake (AI) for vitamin B12 is 4 mcg/day (no established UL). Avoid sustained high-dose folic acid alone without assessing B12 status, especially in older adults, malabsorption, anemia, or low animal-food intake. In diabetic nephropathy or impaired renal function, avoid high-dose B-vitamin regimens (particularly cyanocobalamin) without medical supervision. Discuss any therapeutic dosing, lab monitoring, or concurrent prescription medications with a physician or pharmacist.",
  "pmids": [
    "20937919",
    "28404799",
    "20838622",
    "30383288",
    "38987872",
    "31187858",
    "17209196",
    "20424250"
  ],
  "refs": [
    {
      "label": "Clarke et al. (2010) — Arch Intern Med, Hcy-lowering meta-analysis (n=37,485)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20937919/"
    },
    {
      "label": "Zhao et al. (2017) — Neurology, folic acid and stroke meta-analysis (n=82,723)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28404799/"
    },
    {
      "label": "Miller et al. (2024) — Food Nutr Bull, excess folic acid and B12 deficiency",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38987872/"
    },
    {
      "label": "House et al. (2010) — JAMA, DIVINe RCT in diabetic nephropathy",
      "url": "https://pubmed.ncbi.nlm.nih.gov/20424250/"
    },
    {
      "label": "NIH ODS — Folate Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/Folate-HealthProfessional/"
    },
    {
      "label": "NIH ODS — Vitamin B12 Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminB12-HealthProfessional/"
    }
  ]
}
```