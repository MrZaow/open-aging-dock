<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_niceritrol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Evidence Overview

**Verdict: `NEUTRAL` (Severity: 1/4 — Mild/Benign, Low Direct Evidence Base)**

A targeted NCBI PubMed audit identified **zero direct human clinical trials** evaluating **Vitamin D3 (cholecalciferol, OTC)** combined with **niceritrol (pentaerythritol tetranicotinate, Rx nicotinic acid prodrug)**. Among 53 PubMed records containing `niceritrol[Title/Abstract]`, only one citation (`PMID 10344361`) cross-referenced vitamin D—and it tested **nicotinamide** (a related B3 derivative, not niceritrol) in **rats**.

No clinical, pharmacokinetic, or adverse pharmacodynamic interaction is established for standard nutritional vitamin D3 plus niceritrol in adults with normal kidney function. Equally, controlled human evidence does **not** establish synergy between the two agents.

## Pharmacokinetic Assessment

- **Prodrug conversion:** Niceritrol is hydrolyzed to nicotinic acid. In healthy controls (`n = 4`), plasma nicotinic acid rose from `9.8 ± 1.4` to `192.7 ± 23.1 ng/mL` at 2 h post-dose (`PMID 10441992`). In chronic hemodialysis patients taking `750 mg/day`, serum nicotinic acid rose from `25.5 ± 1.3` to `549.8 ± 102.2 ng/mL` at 4 weeks (`PMID 9513376`) and reached `500–1,000 ng/mL` on non-dialysis days, falling to `25–80%` of pre-dialysis levels after 4 h of hemodialysis (`PMID 10441992`).
- **Metabolic & transport pathways:** Published clinical data show no evidence of CYP450, UGT, P-gp, or gut chelation interactions between niceritrol (or nicotinic acid) and cholecalciferol.

## Pharmacodynamic & CKD/Mineral Context

The sole plausible mechanistic overlap involves **intestinal phosphate transport**, mainly relevant in **chronic kidney disease (CKD) or dialysis**:

- **Niceritrol / niacin class (phosphate-lowering):** In 10 hemodialysis patients given niceritrol `750 mg/day`, mean serum phosphate decreased from `6.2 ± 0.4` to `5.1 ± 0.4 mg/dL` (week 1) and `4.5 ± 0.3 mg/dL` (week 2, `p < 0.001`) with unchanged serum calcium (`PMID 9513376`). Rat studies linked niceritrol (`100–500 mg/kg`) to higher fecal phosphate excretion (`PMID 10193807`). A meta-analysis of 12 preclinical/clinical trials confirmed serum phosphorus lowering at 4 wk (`SMD 0.68`; 95% CI `0.40–0.97`) and 8 wk (`SMD 1.05`; 95% CI `0.68–1.42`), plus lower Ca×P product, with nicotinic acid and related compounds in dialysis (`PMID 29561409`).
- **Vitamin D axis (phosphate-absorbing):** Active `1,25(OH)2D3` regulates intestinal active phosphate uptake via `NaPi-IIb` (`SLC34A2`) (`PMID 29978897`). In the lone cross-referenced rodent study, nicotinamide reduced jejunal Na+-dependent phosphate transport Vmax and lowered intestinal **VDR mRNA to 80% of control** (`PMID 10344361`); extrapolation from nicotinamide in rats to oral cholecalciferol plus niceritrol in humans remains unproven.
- **Indirect human co-administration & intrinsic Rx risks:** An uncontrolled open-label study (`n = 45`) combined statin, niacin, omega-3, and vitamin D3 (`25(OH)D ≥ 50 ng/mL`) over 18 months without reported antagonism, but confounding precludes inferring synergy or niceritrol-specific outcomes (`PMID 19092644`). Intrinsic niacin/niceritrol adverse effects—flushing, rare hepatotoxicity (mainly unregulated slow-release forms), mild glycemic shifts (`PMID 7052096`; `PMID 17368274`), uric acid, and small platelet/phosphorus changes (`PMID 17368274`)—remain independent of vitamin D3.

## Clinical Guidance (Physician/Pharmacist Discussion Only)

Because niceritrol is a **prescription medication**, any decision to start, change, or stop OTC vitamin D3 alongside it must be discussed with the **prescribing physician or pharmacist** (no personal dosing advice is offered here):

- **Adults without CKD:** No interaction-specific restriction is established; disclose vitamin D3 use so routine niceritrol safety monitoring (liver enzymes, glycemia, uric acid, platelets as clinically indicated) stays current.
- **CKD, dialysis, or hyperphosphatemia:** Ask the nephrology team or pharmacist whether coordinated monitoring of **serum phosphate, calcium, PTH, and 25(OH)D** is warranted, especially if high-dose vitamin D3 or an active vitamin D analogue is considered.

## Limitations

Direct human trials of `Vitamin D3 + Niceritrol` are absent. Evidence relies on small older hemodialysis cohorts (`n = 10–17`), class extrapolation from nicotinic acid/nicotinamide, and rodent mechanistic data.

```json
{
  "id": "vitamin_d3_plus_niceritrol",
  "pair_a": "Vitamin D3",
  "pair_b": "Niceritrol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Nicéritrol",
  "name_en": "Vitamin D3 + Niceritrol",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; recoupement théorique sur le phosphate intestinal en insuffisance rénale chronique",
  "subtitle_en": "No direct clinical interaction established; theoretical intestinal phosphate overlap in chronic kidney disease",
  "verdict_fr": "Aucune interaction pharmacocinétique ou clinique directe n'est établie chez l'humain entre la vitamine D3 (cholécalciférol) et le nicéritrol (prodrogue de l'acide nicotinique sur ordonnance). L'association est jugée neutre dans la population générale sur la base des données disponibles, très limitées (zéro essai clinique direct). Une simple vigilance théorique existe toutefois chez les patients en insuffisance rénale chronique ou dialysés, où les deux composés influencent en sens opposé le transport intestinal du phosphate. Tout ajout ou ajustement de vitamine D3 sous nicéritrol relève d'une discussion avec le médecin ou le pharmacien.",
  "verdict_en": "No direct pharmacokinetic or clinical interaction is established in humans between vitamin D3 (cholecalciferol) and niceritrol (a prescription nicotinic acid prodrug). Based on the limited published literature (zero direct clinical trials), the combination is classified as neutral for the general population. A theoretical, context-specific consideration remains in chronic kidney disease (CKD) or dialysis patients, where niacin derivatives and active vitamin D exert opposing physiological effects on intestinal phosphate transport. Any vitamin D3 supplementation alongside niceritrol should be discussed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Le nicéritrol (tétranicotinate de pentaérythritol) est hydrolysé en acide nicotinique (25,5 à 549,8 ng/mL à 4 sem. à 750 mg/j chez des dialysés, PMID 9513376 ; 9,8 à 192,7 ng/mL à 2 h chez le sujet sain, PMID 10441992). Aucune interférence directe via les CYP, l'UGT, la P-gp ou une chélation digestive avec la vitamine D3 n'est documentée chez l'humain. Le seul axe pharmacodynamique théorique concerne le phosphate intestinal : la 1,25(OH)2D3 régule le cotransporteur NaPi-IIb (SLC34A2) (PMID 29978897), alors que le nicéritrol accroît l'excrétion fécale de phosphate chez le rat (PMID 10193807). Chez le rat traité par nicotinamide (métabolite apparenté, non le nicéritrol), l'ARNm du VDR jéjunal a baissé à 80 % du témoin (PMID 10344361).",
  "mechanism_en": "Niceritrol (pentaerythritol tetranicotinate) is hydrolyzed to nicotinic acid in vivo (25.5 to 549.8 ng/mL at 4 wk with 750 mg/day in dialysis patients, PMID 9513376; 9.8 to 192.7 ng/mL at 2 h in healthy controls, PMID 10441992). No published clinical evidence shows CYP, UGT, P-gp, or gut chelation interference with vitamin D3. The only plausible pharmacodynamic overlap involves intestinal phosphate transport: 1,25(OH)2D3 regulates the NaPi-IIb (SLC34A2) cotransporter (PMID 29978897), whereas niceritrol increases fecal phosphate excretion in rats (PMID 10193807). In rats given the related metabolite nicotinamide (not niceritrol), jejunal VDR mRNA fell to 80% of control levels alongside lower Na+-dependent phosphate uptake (PMID 10344361).",
  "clinical_evidence_fr": "Aucun essai contrôlé n'a testé directement vitamine D3 + nicéritrol ; sur 53 références PubMed sur le nicéritrol, la seule citant la vitamine D étudie le nicotinamide chez le rat (PMID 10344361). Chez 10 hémodialysés, le nicéritrol (750 mg/j) a abaissé la phosphorémie de 6,2 à 4,5 mg/dL en 2 semaines sans changer la calcémie (PMID 9513376). Une méta-analyse de 12 études en dialyse confirme la baisse du phosphore (4 et 8 sem.) et du produit Ca×P sous dérivés nicotiniques (PMID 29561409). Une étude ouverte non contrôlée (n = 45) a co-administré niacine, statine, oméga-3 et vitamine D3 (25(OH)D ≥ 50 ng/mL) sans antagonisme rapporté, mais sans bras isolé ni nicéritrol (PMID 19092644). Les risques de classe de la niacine (flush, foie, glycémie, acide urique, plaquettes) persistent indépendamment (PMID 17368274).",
  "clinical_evidence_en": "No controlled trial has tested vitamin D3 plus niceritrol directly; among 53 PubMed citations on niceritrol, the sole record referencing vitamin D studied nicotinamide in rats (PMID 10344361). In 10 hemodialysis patients, niceritrol (750 mg/day) lowered serum phosphate from 6.2 to 4.5 mg/dL in 2 weeks with unchanged calcium (PMID 9513376). A meta-analysis of 12 trials in dialysis confirmed reduced phosphorus (4 and 8 wk) and Ca×P product with nicotinic acid derivatives (PMID 29561409). An open-label uncontrolled study (n = 45) co-administered niacin, statin, omega-3, and vitamin D3 (25(OH)D ≥ 50 ng/mL) without reported antagonism, though confounding precludes causal or niceritrol-specific claims (PMID 19092644). Class niacin risks (flushing, hepatic, glycemic, uric acid, platelets) persist independently (PMID 17368274).",
  "guidance_fr": "Discussion médicale ou pharmaceutique indispensable : le nicéritrol étant un médicament de prescription, toute initiation, modification ou arrêt de la vitamine D3 en parallèle doit être validé par le médecin traitant ou le pharmacien (aucun conseil posologique personnel ici). Chez un patient sans insuffisance rénale, aucune précaution d'interaction spécifique n'est démontrée, mais il convient d'informer le prescripteur de tout complément pris en automédication afin de suivre la tolérance habituelle du nicéritrol (bilan hépatique, glycémie, acide urique, plaquettes selon le suivi prescrit). En cas d'insuffisance rénale chronique, de dialyse ou d'hyperphosphatémie, l'équipe médicale (néphrologue/pharmacien) évaluera l'intérêt d'un suivi conjoint de la phosphorémie, de la calcémie, de la PTH et de la 25(OH)D, notamment si une dose élevée de vitamine D3 ou un analogue actif est envisagé.",
  "guidance_en": "Physician or pharmacist discussion required: because niceritrol is a prescription medication, initiating, changing, or stopping vitamin D3 alongside it should be reviewed with the prescribing clinician or pharmacist (no personal dosing advice is provided here). In patients without kidney disease, no specific interaction precaution is established, though sharing all over-the-counter supplements helps the care team maintain routine niceritrol monitoring (liver enzymes, glycemia, uric acid, and platelets as clinically indicated). In patients with chronic kidney disease, dialysis, or hyperphosphatemia, the nephrology team or pharmacist can decide whether coordinated monitoring of serum phosphate, calcium, PTH, and 25(OH)D is warranted—especially if high-dose cholecalciferol or an active vitamin D analogue is considered alongside prescription niacin derivatives.",
  "pmids": [
    "9513376",
    "10193807",
    "10344361",
    "10441992",
    "29561409",
    "29978897",
    "17368274",
    "19092644"
  ],
  "refs": [
    {
      "label": "Shimoda et al., Nihon Jinzo Gakkai Shi 1998 — Niceritrol & phosphate in HD (PMID 9513376)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/9513376/"
    },
    {
      "label": "Kuboyama et al., Nephrol Dial Transplant 1999 — Niceritrol fecal phosphate, rats (PMID 10193807)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10193807/"
    },
    {
      "label": "Katai et al., Nephrol Dial Transplant 1999 — Nicotinamide, Na/Pi & VDR mRNA (PMID 10344361)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10344361/"
    },
    {
      "label": "Liu et al., Medicine 2018 — Nicotinic acid compounds & phosphate meta-analysis (PMID 29561409)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29561409/"
    },
    {
      "label": "Hernando & Wagner, Compr Physiol 2018 — Intestinal phosphate & 1,25(OH)2D3 (PMID 29978897)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/29978897/"
    },
    {
      "label": "Guyton & Bays, Am J Cardiol 2007 — Niacin therapy safety considerations (PMID 17368274)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/17368274/"
    }
  ]
}
```