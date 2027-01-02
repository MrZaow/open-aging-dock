<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_suplatast_tosilate | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Executive Verdict — NEUTRAL (Severity 1/4)

A targeted audit of NCBI PubMed (including `suplatast` and `IPD-1151T` synonyms) and KEGG Drug (`D01423`) found **no direct human clinical trials, case reports, or preclinical studies** evaluating the coadministration of **Vitamin D3 (cholecalciferol)** and **Suplatast Tosilate**. No pharmacokinetic (PK) or pharmacodynamic (PD) conflict, chelation risk, or overlapping major organ toxicity is established. Accordingly, this OTC×Rx pair is classified as **NEUTRAL (severity 1/4)** — reflecting an absence of documented interaction rather than proven clinical synergy or complete exclusion of unstudied effects.

## Pharmacokinetic Evaluation (CYP, UGT, Transporters, Absorption)

- **Vitamin D3 metabolic axis:** Cholecalciferol is a fat-soluble secosteroid activated by hepatic 25-hydroxylation (primarily `CYP2R1`, minor `CYP27A1`) to `25(OH)D` and renal/extrarenal 1α-hydroxylation (`CYP27B1`) to `1α,25(OH)2D`. Inactivation is driven primarily by `CYP24A1`, with `CYP3A4` contributing to clearance (highlighted by VDDR3 gain-of-function `CYP3A4` variants; PMID `39893280`) and `CYP11A1` generating non-calcemic metabolites (PMID `30205156`).
- **Suplatast tosilate PK limitations:** Approved in Japan for allergic disorders (asthma, atopic dermatitis; KEGG `D01423`), suplatast tosilate lacks widely published human CYP/UGT/P-gp interaction profiling. The pivotal Lancet asthma trial explicitly noted that pharmacokinetic improvements were needed (PMID `11071181`).
- **Preclinical hepatic inhibition signal:** In rats, oral suplatast pretreatment (100 mg/kg) and its primary metabolite `M1` inhibited hepatic metabolic clearance of theophylline (`1,3-dimethyluric acid` and `1-methyluric acid` formation) without altering renal clearance (PMID `15930745`). In rat liver microsomes, competitive inhibition showed very high `Ki` values (`822 µM` for suplatast; `731 µM` for `M1`). This finding is animal-only, involves a pathway distinct from canonical vitamin D3 hydroxylation/catabolism, and does not establish clinically relevant human CYP inhibition.
- **Absorption / chelation:** No physicochemical chelation or divalent-cation binding conflict is expected between lipophilic cholecalciferol and the sulfonium tosylate salt suplatast tosilate.

## Pharmacodynamic & Clinical Evidence Assessment

Although both agents are studied in immune-mediated allergic conditions, **evidence does not support assumed synergy**:

- **Suplatast tosilate (Rx):** Selective Th2 cytokine inhibitor suppressing IL-4 and IL-5 synthesis, IgE levels, and eosinophilic inflammation (KEGG `D01423`). In a multicenter, double-blind RCT in steroid-dependent asthma (100 mg TID; n=85 randomized, n=77 analyzed), suplatast improved FEV1 (mean difference +0.20 L vs placebo at week 4, 95% CI 0.16–0.24, p=0.043), reduced eosinophil cationic protein and IgE, and allowed inhaled beclometasone dose halving without significant side effects (PMID `11071181`). A smaller asthma RCT (n=28) confirmed decreased blood/sputum eosinophils and airway hyperresponsiveness (PMID `12375715`). In contrast, phase III placebo-controlled trials in interstitial cystitis failed to show superiority (PMID `31144762`).
- **Vitamin D3 (OTC):** High-certainty Cochrane 2023 evidence (20 RCTs; 14 studies, n=1,778 for primary outcome) showed **no reduction** in severe asthma exacerbations requiring systemic corticosteroids (OR `1.04`, 95% CI `0.81–1.34`; I² = 0%) and no improvement in secondary asthma control measures (PMID `36744416`). In atopic dermatitis, a 2024 meta-analysis (11 RCTs, n=686) reported a modest reduction in severity scores (SMD `-0.41`, 95% CI `-0.67` to `-0.16`, I² = 58%; PMID `39683522`).
- **Safety overlap:** Serious adverse events did not increase with vitamin D in the Cochrane review (OR `0.89`, 95% CI `0.56–1.41`); rare adverse reactions potentially attributable to vitamin D occurred across treatment and control arms and included hypercalciuria, hypervitaminosis D, nephrolithiasis, GI symptoms, and mild itch (PMID `36744416`). No additive bleeding, serotonergic, electrolyte, renal, or hepatic toxicity signal links these two agents.

## Clinical Guidance (Physician/Pharmacist Discussion Only)

Because **suplatast tosilate is a prescription drug**, combining it with vitamin D3 should be reviewed strictly with a **physician or pharmacist** rather than self-managed. Clinicians should verify local prescribing status, evaluate baseline `25(OH)D` before recommending supplementation, review all concomitant prescriptions (especially narrow-therapeutic-index drugs such as theophylline given preclinical rat signals), and ensure appropriate standard-of-care control for asthma or atopic dermatitis.

```json
{
  "id": "vitamin_d3_plus_suplatast_tosilate",
  "pair_a": "Vitamin D3",
  "pair_b": "Suplatast Tosilate",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Tosilate de suplatast",
  "name_en": "Vitamin D3 + Suplatast Tosilate",
  "subtitle_fr": "Aucune interaction clinique documentée ; données pharmacocinétiques humaines limitées et absence d'essai dédié sur l'association.",
  "subtitle_en": "No documented clinical interaction; limited human pharmacokinetic data and no dedicated combination trials.",
  "verdict_fr": "Neutre (sévérité 1/4) au regard des preuves disponibles : aucune interaction pharmacocinétique ou pharmacodynamique cliniquement établie n'a été rapportée entre la vitamine D3 (cholécalciférol) et le tosilate de suplatast (médicament sur prescription, commercialisé notamment au Japon). Toutefois, aucun essai clinique humain n'a évalué directement cette association, ce qui justifie une prudence pragmatique et une validation médicale plutôt qu'une présomption d'innocuité absolue ou de synergie démontrée.",
  "verdict_en": "Neutral (severity 1/4) based on available evidence: no clinically established pharmacokinetic or pharmacodynamic interaction has been reported between vitamin D3 (cholecalciferol) and suplatast tosilate (a prescription anti-allergic agent marketed primarily in Japan). However, no dedicated human clinical trial has evaluated the combination directly, so this classification reflects an absence of documented conflict rather than proven synergy or complete absence of unstudied risk.",
  "mechanism_fr": "La vitamine D3 est une prohormone liposoluble activée par hydroxylation hépatique (CYP2R1, accessoirement CYP27A1) puis rénale (CYP27B1), et catabolisée principalement par CYP24A1 avec contribution de CYP3A4 (PMID 39893280, 30205156). Le tosilate de suplatast (IPD-1151T) est un inhibiteur sélectif des cytokines Th2 (IL-4, IL-5), réduisant les IgE et l'inflammation éosinophilique. Aucun mécanisme documenté n'indique de chélation, de conflit d'absorption, de modulation commune de CYP2R1/CYP27B1/CYP24A1 ni de toxicité organique additive. Seule une étude préclinique chez le rat a montré une inhibition compétitive du métabolisme hépatique de la théophylline par le suplatast et son métabolite M1 à concentrations élevées (Ki 822 et 731 µM ; PMID 15930745), sans transposition démontrée chez l'humain ni lien direct établi avec l'axe de la vitamine D3.",
  "mechanism_en": "Vitamin D3 is a fat-soluble prohormone activated by hepatic hydroxylation (mainly CYP2R1, minor CYP27A1) and renal CYP27B1, then catabolized primarily via CYP24A1 with CYP3A4 contributing to clearance (PMID 39893280, 30205156). Suplatast tosilate (IPD-1151T) selectively suppresses Th2 cytokines (IL-4, IL-5), IgE production, and eosinophilic inflammation. No documented mechanism suggests chelation, absorption interference, shared CYP2R1/CYP27B1/CYP24A1 modulation, or additive organ toxicity. Preclinical rat data showed competitive inhibition of hepatic theophylline metabolism by suplatast and its main metabolite M1 at high concentrations (Ki 822 and 731 µM; PMID 15930745), which is not established in humans and does not directly implicate canonical vitamin D3 pathways.",
  "clinical_evidence_fr": "Aucune étude PubMed directe n'évalue la co-administration vitamine D3 + tosilate de suplatast. Les données reposent sur chaque agent étudié séparément. Le suplatast (300 mg/j) a amélioré le VEMS (+0,20 L vs placebo à S4, p=0,043) et permis de réduire la béclométasone inhalée dans l'asthme cortico-dépendant (Lancet 2000, n=77 analysés ; PMID 11071181), tout en abaissant les éosinophiles dans l'asthme léger à modéré (PMID 12375715) ; les essais de phase III dans la cystite interstitielle étaient négatifs (PMID 31144762). Pour la vitamine D, la revue Cochrane 2023 (20 ECR) ne montre aucun effet sur les exacerbations sévères d'asthme (OR 1,04 ; IC 95 % 0,81–1,34 ; PMID 36744416), tandis qu'une méta-analyse 2024 rapporte une baisse modeste de la sévérité de la dermatite atopique (SMD -0,41 ; IC 95 % -0,67 à -0,16 ; 11 ECR, n=686 ; PMID 39683522).",
  "clinical_evidence_en": "Direct PubMed searches identify zero clinical or preclinical studies testing vitamin D3 plus suplatast tosilate coadministration. Evidence therefore relies on separate human evaluations in allergic conditions. In randomized trials (300 mg/day), suplatast improved lung function and enabled inhaled corticosteroid tapering in steroid-dependent asthma (Lancet 2000, n=77 analyzed; PMID 11071181) and lowered blood and sputum eosinophils in mild-to-moderate asthma (PMID 12375715), while phase III interstitial cystitis trials showed no benefit over placebo (PMID 31144762). For vitamin D, the 2023 Cochrane review (20 RCTs) found no reduction in severe asthma exacerbations (OR 1.04, 95% CI 0.81–1.34; PMID 36744416), whereas a 2024 meta-analysis reported modest severity improvement in atopic dermatitis (SMD -0.41, 95% CI -0.67 to -0.16; 11 RCTs, n=686; PMID 39683522).",
  "guidance_fr": "Le tosilate de suplatast étant un médicament sur prescription, toute association ou ajout de vitamine D3 doit être discuté au préalable avec un médecin ou un pharmacien — ne jamais modifier un traitement prescrit ni démarrer une supplémentation sans avis professionnel. En l'absence de données humaines d'interaction dédiées, le professionnel évaluera la pertinence d'un bilan de 25(OH)D, les effets indésirables rares potentiellement attribuables à la vitamine D (hypercalciurie, lithiase rénale, hypervitaminose D ; PMID 36744416), les co-médications (notamment celles à marge thérapeutique étroite comme la théophylline) et l'évolution clinique de la pathologie allergique. En cas de symptôme inhabituel, consulter un médecin.",
  "guidance_en": "Because suplatast tosilate is a prescription medication, adding or continuing vitamin D3 alongside it should be discussed strictly with a physician or pharmacist—never adjust prescribed therapy or initiate supplementation without professional guidance. Given the absence of dedicated human interaction studies, a clinician can assess whether baseline 25(OH)D testing is appropriate, review rare adverse reactions potentially attributable to vitamin D (hypercalciuria, kidney stones, hypervitaminosis D; PMID 36744416), screen concurrent medications (especially narrow-therapeutic-index agents such as theophylline), and monitor the underlying allergic condition. Seek medical advice if any unexpected symptoms occur.",
  "pmids": [
    "11071181",
    "12375715",
    "15930745",
    "31144762",
    "39893280",
    "30205156",
    "36744416",
    "39683522"
  ],
  "refs": [
    {
      "label": "Lancet 2000 — Suplatast tosilate in steroid-dependent asthma (RCT)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11071181/"
    },
    {
      "label": "Biol Pharm Bull 2005 — Suplatast/M1 & theophylline metabolism (rat)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15930745/"
    },
    {
      "label": "Cochrane 2023 — Vitamin D for asthma management (20 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36744416/"
    },
    {
      "label": "Nutrients 2024 — Vitamin D in atopic dermatitis (11 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39683522/"
    },
    {
      "label": "Hormones 2025 — Vitamin D metabolism (CYP2R1/CYP27B1/CYP24A1/CYP3A4)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39893280/"
    },
    {
      "label": "KEGG Drug D01423 — Suplatast tosilate (JAN/INN)",
      "url": "https://www.kegg.jp/entry/D01423"
    }
  ]
}
```