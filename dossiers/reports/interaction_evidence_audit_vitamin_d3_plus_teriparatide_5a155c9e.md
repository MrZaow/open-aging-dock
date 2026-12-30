<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_teriparatide | type=interaction_evidence_audit | verdict=SYNERGY | by=@MrZaow (gemini-pro) -->

## Verdict: SYNERGY (Severity 2/4 — Complementary Cotherapy Requiring Monitoring)

**Vitamin D3 (cholecalciferol)** and **teriparatide** (recombinant human PTH 1-34, injectable Rx osteoanabolic) have **no adverse CYP450, UGT, or P-gp interaction**. Supplemental vitamin D (with calcium if dietary intake is inadequate) is **routine, label-aligned cotherapy** in **FDA Forteo prescribing information (NDA 021318)**, the **EMA Forsteo EPAR**, and pivotal osteoporosis trials. Severity **2/4** reflects a clinically meaningful metabolic interplay requiring calcemic/vitamin D monitoring—not a contraindication.

## Pharmacokinetic & Metabolic Mechanism

- **No classic CYP/transporter interaction:** Teriparatide is a 34-amino-acid peptide cleared via hepatic and renal proteolysis, sparing CYP450, UGT, and P-gp pathways.
- **Accelerated vitamin D activation:** Teriparatide stimulates renal 1-alpha-hydroxylase (CYP27B1), driving conversion of **25(OH)D** to active **1,25(OH)2D (calcitriol)**. This increases intestinal calcium absorption to support bone mineralization while depleting circulating 25(OH)D stores.
- **Calcemic convergence:** Teriparatide induces mild, transient post-dose serum calcium rises (peaking 4–6 h post-injection, resolving within ~16–24 h). Excess vitamin D3, active analogs (calcitriol, alfacalcidol), or high calcium loads can additively elevate serum and urinary calcium.

## Human Clinical Evidence Synthesis

- **Vitamin D metabolite shifts (PMID 22426307):** In Fracture Prevention Trial substudies (*Bone* 2012; N=336 women, N=287 men receiving 400–1,200 IU/day vitamin D + 1,000 mg calcium), median **1,25(OH)2D rose +27% at month 1 and +19% at month 12** in women (vs -3% and -2% placebo, P<0.0001), while median **25(OH)D fell -19%** at month 12 in women (vs 0% placebo, P<0.0001) and **-11%** in men (vs +1% placebo, P=0.003).
- **VERO trial confirmation (PMID 30659410):** In this 2-year RCT (*Arch Osteoporos* 2019; background 400–800 IU/day vitamin D + 500–1,000 mg calcium), mean 25(OH)D fell **~23% by month 6** with teriparatide (31.9 to 24.5 ng/mL) vs remaining stable with risedronate (31.5 to 32.2 ng/mL, P<0.001); insufficiency rose from 16.8% to 26.7% vs 17.9% to 5.6% (P<0.001).
- **Baseline 25(OH)D vs efficacy (PMID 17911178 & PMID 30659410):** In Dawson-Hughes et al. (*J Clin Endocrinol Metab* 2007; N=1,620, post-hoc after >=1 month of calcium/vitamin D pretreatment, excluding abnormal intact PTH and 25(OH)D <=10 ng/mL), fracture risk reductions, BMD gains, P1NP rises, and post-dose calcium >=2.76 mmol/L did not differ significantly between baseline insufficiency (>10 to <=30 ng/mL) and sufficiency (>30 ng/mL; all interaction P>0.10). VERO similarly found no baseline 25(OH)D-by-treatment fracture interaction (P>0.1). Standard repletion maintains homeostasis, whereas supraphysiologic vitamin D3 has not been proven to further lower fracture risk.
- **Trial cotherapy benchmarks (PMID 11346808 & PMID 20484446):** Neer et al. (*N Engl J Med* 2001; N=1,637; calcium/vitamin D regimen detailed in PMID 17911178) established teriparatide 20 mcg/day fracture efficacy; a 12-month RCT (*Am J Clin Nutr* 2010; N=211) combining teriparatide with 1,000 IU/day cholecalciferol and calcium confirmed lumbar spine (+7.2%) and total hip (+2.1%) BMD gains.
- **Hypercalcemia safety (PMID 38613637, PMID 35711860, PMID 23226658):** Transient hypercalcemia affects up to ~11% of patients (*Osteoporos Int* 2024). Rare delayed (>24 h) or severe hypercalcemia (>3.0 mmol/L) is reported (*Osteoporos Int* 2024; *J Community Hosp Intern Med Perspect* 2022), plus milk-alkali hypercalcemic encephalopathy involving excess calcium carbonate, dairy, cholecalciferol, and teriparatide (*Indian J Endocrinol Metab* 2012).

## Clinical Framing (Physician/Pharmacist Discussion Only)

Because teriparatide is a prescription osteoanabolic drug, **supplementation choices, doses, and monitoring must be guided by the prescribing physician or pharmacist**. Discuss baseline and follow-up **25(OH)D** (given expected declines on therapy), **serum calcium**, renal function, and urolithiasis history; avoid unmonitored high-dose vitamin D3, excessive calcium loads, or active vitamin D analogs unless prescribed; and promptly report hypercalcemia symptoms (nausea, constipation, polyuria, polydipsia, confusion).

```json
{
  "id": "vitamin_d3_plus_teriparatide",
  "pair_a": "Vitamin D3",
  "pair_b": "Teriparatide",
  "interaction_type": "SYNERGY",
  "severity": 2,
  "name_fr": "Vitamine D3 + Tériparatide",
  "name_en": "Vitamin D3 + Teriparatide",
  "subtitle_fr": "Co-thérapie osseuse standard compensant la baisse de 25(OH)D sous tériparatide ; suivi calcémique et vitaminique requis.",
  "subtitle_en": "Standard bone-health cotherapy offsetting teriparatide-linked 25(OH)D decline; calcium and 25(OH)D monitoring needed.",
  "verdict_fr": "Synergie complémentaire (sévérité 2/4 — suivi requis) : aux apports standards étudiés en essai clinique, la vitamine D3 (cholécalciférol) est une co-thérapie habituelle et recommandée par la FDA et l'EMA lorsque l'apport alimentaire est insuffisant. Le tériparatide accélérant la baisse de la 25(OH)D circulante, un statut adéquat soutient l'homéostasie phospho-calcique, sans preuve qu'une supplémentation excessive améliore davantage la protection fracturaire. Toute dose et tout suivi biologique relèvent du médecin prescripteur ou du pharmacien.",
  "verdict_en": "Complementary synergy (severity 2/4 — monitoring required): at standard amounts used in clinical trials, vitamin D3 (cholecalciferol) is routine cotherapy aligned with FDA and EMA labeling when dietary intake is inadequate. Because teriparatide accelerates declines in circulating 25(OH)D, adequate repletion supports calcium-mineral homeostasis, though evidence does not show supraphysiologic dosing further improves fracture reduction. Dosing and lab monitoring require physician or pharmacist oversight.",
  "mechanism_fr": "Aucune interaction pharmacocinétique classique (CYP450, UGT, P-gp) n'est attendue : le tériparatide (peptide PTH 1-34) est dégradé par protéolyse hépatique et rénale. L'interaction est endocrine et métabolique : en activant la 1-alpha-hydroxylase rénale (CYP27B1), le tériparatide stimule la conversion de la 25(OH)D en 1,25(OH)2D active (calcitriol), augmentant l'absorption intestinale du calcium pour la minéralisation osseuse tout en abaissant le stock sérique de 25(OH)D. En parallèle, le tériparatide induit de brèves hausses post-dose de la calcémie (pic 4–6 h), pouvant s'additionner en cas d'excès de vitamine D3, d'analogues actifs ou de calcium.",
  "mechanism_en": "No classic CYP450, UGT, or P-gp pharmacokinetic interaction occurs: teriparatide (PTH 1-34 peptide) is cleared via hepatic and renal proteolysis. Instead, the interplay is endocrine-metabolic: by stimulating renal 1-alpha-hydroxylase (CYP27B1), teriparatide increases conversion of 25(OH)D to active 1,25(OH)2D (calcitriol), enhancing intestinal calcium absorption for bone mineralization while depleting circulating 25(OH)D. Teriparatide also causes transient post-dose serum calcium rises (peaking 4–6 h), which can compound excess vitamin D3, active analogs, or high calcium loads.",
  "clinical_evidence_fr": "Les essais pivots (Fracture Prevention Trial, VERO ; PMID 11346808, 17911178, 30659410) associaient systématiquement calcium et vitamine D (400–1 200 UI/j) au tériparatide. Une sous-étude randomisée (PMID 22426307) montre une hausse de la 1,25(OH)2D (+27 % à M1, +19 % à M12 chez la femme, P<0,0001) et une baisse de la 25(OH)D (-19 % femme, -11 % homme ; -23 % à M6 dans VERO, PMID 30659410). Les sous-groupes >10–30 vs >30 ng/mL (PMID 17911178, N=1 620 ; VERO) ne différaient pas significativement sur les fractures après supplémentation initiale. L'hypercalcémie transitoire touche jusqu'à 11 % des patients, avec de rares cas retardés ou liés à un excès calcium/vitamine D (PMID 38613637, 35711860, 23226658).",
  "clinical_evidence_en": "Pivotal RCTs (Fracture Prevention Trial, VERO; PMID 11346808, 17911178, 30659410) routinely paired background calcium and vitamin D (400–1,200 IU/day) with teriparatide. A randomized substudy (PMID 22426307) showed median 1,25(OH)2D rising +27% at M1 and +19% at M12 in women (P<0.0001), while 25(OH)D fell -19% in women and -11% in men (~-23% at M6 in VERO, PMID 30659410). Baseline subgroups (>10–30 vs >30 ng/mL; PMID 17911178, N=1,620; VERO) did not differ significantly on fractures after initial repletion (P>0.1). Transient hypercalcemia affects up to 11% of patients, with rare delayed or milk-alkali reports tied to excess calcium/vitamin D loads (PMID 38613637, 35711860, 23226658).",
  "guidance_fr": "Approche strictement réservée à une discussion avec le médecin prescripteur ou le pharmacien : ne modifiez pas de vous-même votre supplémentation en vitamine D3 ni en calcium sous tériparatide. Discutez d'un dosage initial puis de suivi de la 25(OH)D (en raison de la baisse attendue sous traitement), de la calcémie, de la fonction rénale et du risque lithiasique (antécédent de calculs rénaux). Évitez toute prise non supervisée de fortes doses de vitamine D3, d'analogues actifs (calcitriol, alfacalcidol) ou d'apports calciques excessifs. Signalez rapidement tout signe d'hypercalcémie (nausées, constipation, soif intense, polyurie, confusion).",
  "guidance_en": "Strictly for discussion with the prescribing physician or pharmacist: do not independently alter vitamin D3 or calcium supplementation while receiving teriparatide. Discuss baseline and follow-up monitoring of serum 25(OH)D (given expected declines on therapy), serum calcium, renal function, and kidney-stone history. Avoid unmonitored high-dose vitamin D3, active vitamin D analogs (calcitriol, alfacalcidol), or excessive calcium intake unless specifically directed by the clinician. Promptly report potential hypercalcemia symptoms (nausea, constipation, excessive thirst, frequent urination, confusion).",
  "pmids": [
    "22426307",
    "30659410",
    "17911178",
    "11346808",
    "20484446",
    "38613637",
    "35711860",
    "23226658"
  ],
  "refs": [
    {
      "label": "FDA Prescribing Information — Forteo (teriparatide), NDA 021318",
      "url": "https://www.accessdata.fda.gov/drugsatfda_docs/label/2020/021318s053lbl.pdf"
    },
    {
      "label": "EMA EPAR & Product Information — Forsteo (teriparatide)",
      "url": "https://www.ema.europa.eu/en/medicines/human/EPAR/forsteo"
    },
    {
      "label": "Cosman et al. (2012), Bone — Vitamin D metabolites during teriparatide",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22426307/"
    },
    {
      "label": "Minisola et al. (2019), Arch Osteoporos — VERO trial 25(OH)D",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30659410/"
    },
    {
      "label": "Dawson-Hughes et al. (2007), JCEM — Baseline 25(OH)D & teriparatide",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17911178/"
    },
    {
      "label": "McCarroll et al. (2024), Osteoporos Int — Delayed hypercalcaemia",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38613637/"
    }
  ]
}
```