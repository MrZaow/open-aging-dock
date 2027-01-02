<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_pirenzepine_topical_peripheral_nerve_repair | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Executive Assessment

**Verdict:** `NEUTRAL` — **Severity:** `1/4` (no direct PK/PD interaction documented or mechanistically expected).

No direct human or preclinical study has tested **oral vitamin D3 (cholecalciferol)** with **topical 4% pirenzepine (WST-057 for peripheral nerve repair)** (zero direct PubMed hits; no vitamin D mention in `PMC12721300` / `PMID 41352124`). Neither proven clinical **synergy** nor an established **adverse interaction** can therefore be claimed. The two agents act on distinct pathways with negligible pharmacokinetic overlap.

### 1. Pharmacokinetic Evaluation (Low Interaction Potential)

- **Ultra-low systemic exposure (topical route):** In the 24-week Phase 2a RCT (`NCT04005287`, `PMID 41352124`, N = 58), mean trough plasma pirenzepine concentrations were **374.55 pg/mL** (week 2) to **168.47 pg/mL** (week 24) for 4 mL, and **270.85 pg/mL** (week 4) to **148.42 pg/mL** (week 24) for 2 mL (~0.15–0.37 ng/mL)—far below systemic IV steady-state troughs in healthy controls (**36 ng/mL**, `PMID 2917592`).
- **Clearance & CYP profile:** Systemic pirenzepine is cleared predominantly via the kidneys in linear proportion to creatinine clearance (`r = 0.97`, `PMID 2344866`). Isolated chronic liver disease does not significantly alter steady-state clearance, whereas combined hepatic-renal impairment prolongs terminal half-life from **11.1 to 19.4 h** and elevates `Cmin(ss)` from **36 to 66 ng/mL** (`PMID 2917592`). In human liver microsomes testing five GI drugs including pirenzepine (`PMID 28966237`), marked competitive CYP3A4 inhibition was reported for trimebutine, papaverine, and oxethazaine—not pirenzepine.
- **Vitamin D3 pathway:** Oral cholecalciferol undergoes hepatic/renal hydroxylation (`CYP2R1`, `CYP27B1`) and `CYP24A1` inactivation. Topical foot/ankle pirenzepine avoids GI absorption/chelation interference and shows no shared metabolic bottleneck.

### 2. Pharmacodynamic Evaluation & Separate Human Evidence

- **Topical pirenzepine (investigational M1R antagonist):** Selective `M1R` blockade removes tonic cholinergic constraint on sensory neurons, activating AMPK and overcoming diabetes-induced mitochondrial dysfunction (`PMID 28094765`). In `NCT04005287` (`PMID 41352124`), 24 weeks of topical 4% pirenzepine increased ankle intraepidermal nerve fibre density (IENFD) in mITT (**+2.32**, `p = 0.006` for 4 mL; **+1.50**, `p = 0.048` for 2 mL vs **-0.71**, `p = 0.39` placebo; pooled vs placebo `p = 0.012`). Norfolk QOL-DN improved by 10.4 points (`p < 0.001`) only in per-protocol (not mITT) analysis; Phase 2b/3 trials remain necessary.
- **Vitamin D3 (adjunctive symptomatic evidence):** A 2025 meta-analysis of 4 RCTs (`n = 320`, `PMID 41139799`) reported short-term pain reduction in painful diabetic neuropathy (`SMD = -0.85`, 95% CI `-1.07` to `-0.62`, `I² = 61.4%`). A 2026 review (`33 studies, n = 17,369`; 7 interventional studies `n = 437`, `PMID 42776121`) likewise found lower neuropathic pain (`SMD = -1.30`, 95% CI `-1.73` to `-0.86`, `p < 0.0001`) without HbA1c change. Both note small cohorts, heterogeneity, and limited long-term structural nerve data.
- **No overlapping toxicity:** No bleeding, serotonergic, QT, hepatotoxic, or calcium-phosphate clash is supported. `NCT04005287` excluded *newly initiated* (`< 3 months`) neuroactive antioxidants/vitamins (e.g., B12, ALA, ALCAR, SOD) to prevent efficacy confounding rather than a vitamin D safety interaction.

### 3. Clinical Safety & Monitoring (Physician/Pharmacist Discussion Only)

1. **Investigational status:** Topical 4% pirenzepine is **not approved** for peripheral nerve repair; use belongs strictly inside clinical trials or specialist medical oversight.
2. **Independent topical pirenzepine risks:** Application-site reactions were the most common TEAEs (`41.7%` at 4 mL, `22.6%` at 2 mL vs `8.3%` placebo; `PMID 41352124`). Systemic anticholinergic caution applies in end-stage renal disease (`CLcr 0–10 mL/min`) or severe combined hepatic-renal impairment (`PMID 2344866`, `PMID 2917592`).
3. **Independent vitamin D3 risks:** Avoid chronic unmonitored mega-doses; hypercalcemia, hypercalciuria, and soft-tissue calcification remain risks as the `4,000 IU/day` upper limit faces scrutiny (`PMID 32857334`). Review 25(OH)D/calcium monitoring and any supplementation plan with a physician or pharmacist.

*Verified live via NCBI PubMed (`esummary`/`efetch`), Europe PMC (`PMC12721300`), and ClinicalTrials.gov (`NCT04005287`).*

```json
{
  "id": "vitamin_d3_plus_pirenzepine_topical_peripheral_nerve_repair",
  "pair_a": "Vitamin D3",
  "pair_b": "Pirenzepine (Topical Peripheral Nerve Repair)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Pirenzépine topique (réparation nerveuse)",
  "name_en": "Vitamin D3 + Topical Pirenzepine (Peripheral Nerve Repair)",
  "subtitle_fr": "Aucune interaction PK/PD documentée ni attendue ; essai direct absent et pirenzépine topique encore expérimentale (Phase 2a).",
  "subtitle_en": "No documented or expected PK/PD interaction; direct combination trial lacking and topical pirenzepine remains investigational (Phase 2a).",
  "verdict_fr": "Interaction jugée neutre (gravité 1/4) sur le plan pharmacologique : aucune interaction pharmacocinétique ou pharmacodynamique directe n'est documentée entre la vitamine D3 orale et la pirenzépine topique à 4 %. L'exposition systémique de la voie topique reste très faible (148 à 375 pg/mL en vallée) et les voies d'élimination diffèrent. Aucune synergie clinique démontrée n'existe toutefois à ce jour : les deux approches n'ont jamais été évaluées ensemble dans un essai humain, et la pirenzépine topique demeure expérimentale (Phase 2a uniquement). Tout usage éventuel doit être discuté avec un médecin ou un pharmacien.",
  "verdict_en": "Classified as pharmacologically neutral (severity 1/4): no direct pharmacokinetic or pharmacodynamic interaction is documented between oral vitamin D3 and topical 4% pirenzepine. Systemic exposure from topical application is very low (trough plasma 148–375 pg/mL) and clearance pathways do not overlap meaningfully. However, no clinical synergy is established either: no human trial has tested the combination together, and topical pirenzepine remains investigational (Phase 2a only). Any potential use should be discussed strictly with a physician or pharmacist.",
  "mechanism_fr": "Voies distinctes, risque PK minime. La pirenzépine (antagoniste sélectif M1) lève un frein cholinergique sur la croissance axonale en activant l'AMPK et en corrigeant la dysfonction mitochondriale des neurones sensoriels. Par voie systémique, son élimination est surtout rénale, proportionnelle à la clairance de la créatinine (r = 0,97), sans altération en cas d'atteinte hépatique isolée ; sur microsomes hépatiques humains, elle ne figure pas parmi les inhibiteurs marqués du CYP3A4 (trimébutine, papavérine, oxéthazaïne). En topique à 4 %, ses taux résiduels (0,15 à 0,37 ng/mL) restent très inférieurs à la Cmin(ss) IV (36 ng/mL). La vitamine D3 orale suit CYP2R1/CYP27B1/CYP24A1 sans chevauchement cutané ni d'absorption.",
  "mechanism_en": "Distinct pathways with minimal PK overlap. Pirenzepine (a selective muscarinic M1 receptor antagonist) relieves tonic cholinergic constraint on sensory axon outgrowth via AMPK activation and improved mitochondrial function. Systemically, it is cleared predominantly unchanged via the kidneys in linear proportion to creatinine clearance (r = 0.97), with unchanged clearance in isolated chronic liver disease; in human liver microsomes it was not among the marked CYP3A4 inhibitors (trimebutine, papaverine, oxethazaine). Topical 4% dosing yields very low trough plasma levels (0.15–0.37 ng/mL), far below IV steady-state troughs (36 ng/mL). Oral vitamin D3 undergoes hepatic/renal hydroxylation (CYP2R1, CYP27B1) and CYP24A1 catabolism, with no shared cutaneous absorption or known PD clash.",
  "clinical_evidence_fr": "Aucune étude humaine ni préclinique n'évalue directement l'association vitamine D3 + pirenzépine topique. Données séparées uniquement : dans l'essai de Phase 2a NCT04005287 (EBioMedicine 2026 ; n = 58, neuropathie diabétique de type 2), la pirenzépine topique à 4 % pendant 24 semaines a accru l'IENFD à la cheville (+2,32 pour 4 mL, p = 0,006 ; +1,50 pour 2 mL, p = 0,048 vs -0,71 placebo, p = 0,012 groupé). Les effets systémiques égalaient le placebo, mais des réactions locales ont touché 41,7 % (4 mL), 22,6 % (2 mL) et 8,3 % (placebo). Le gain Norfolk QOL-DN n'était significatif qu'en per-protocole (non mITT). Séparément, deux méta-analyses (2025-2026) suggèrent une baisse à court terme de la douleur neuropathique sous vitamine D (SMD -0,85 à -1,30), mais sur petits échantillons hétérogènes.",
  "clinical_evidence_en": "Zero direct human or preclinical trials evaluate vitamin D3 combined with topical pirenzepine. Evidence exists separately only. In the Phase 2a RCT NCT04005287 (Sivadasan et al., EBioMedicine 2026; n = 58, type 2 diabetic peripheral neuropathy), 24 weeks of once-daily topical 4% pirenzepine significantly increased ankle intraepidermal nerve fibre density (IENFD) (+2.32 for 4 mL, p = 0.006; +1.50 for 2 mL, p = 0.048 vs -0.71 placebo, p = 0.012 pooled). Systemic adverse events mirrored placebo, while local application-site reactions occurred in 41.7% (4 mL), 22.6% (2 mL), and 8.3% (placebo). Norfolk QOL-DN improved only in per-protocol (not mITT) analysis. Separately, 2025–2026 meta-analyses report short-term neuropathic pain reductions with vitamin D (SMD -0.85 to -1.30), limited by small cohorts and heterogeneity.",
  "guidance_fr": "Discussion strictement réservée au médecin ou au pharmacien. La pirenzépine topique pour la réparation nerveuse reste un traitement expérimental (Phase 2a achevée, essais de Phase 2b/3 nécessaires) et ne doit pas être improvisée hors protocole clinique ou supervision médicale spécialisée. Si une supplémentation en vitamine D3 est envisagée en parallèle (ex. correction d'une carence documentée), le médecin peut surveiller la 25(OH)D et la calcémie afin d'éviter un surdosage chronique (hypercalcémie, hypercalciurie, au-delà des repères de sécurité usuels discutés autour de 4 000 UI/j). En cas d'insuffisance rénale sévère ou hépato-rénale combinée, un suivi clinique renforcé s'impose pour tout antimuscarinique, même à faible passage systémique. Signaler toute réaction cutanée locale ou symptôme anticholinergique (bouche sèche, troubles urinaires ou visuels).",
  "guidance_en": "Physician or pharmacist discussion only. Topical pirenzepine for peripheral nerve repair remains investigational (Phase 2a completed; Phase 2b/3 trials required) and should not be self-sourced or compounded outside a clinical trial or specialist medical oversight. Because no direct co-administration data exist, any concurrent vitamin D3 supplementation (e.g., to correct documented deficiency) should be reviewed by a clinician with attention to serum 25(OH)D and calcium to avoid chronic excess (hypercalcemia, hypercalciuria). Patients with severe renal impairment or combined hepatic-renal dysfunction warrant extra clinical caution with any antimuscarinic agent, even when systemic trough exposure is low. Report any local skin irritation at the application site or unexpected anticholinergic symptoms (dry mouth, blurred vision, urinary retention).",
  "pmids": [
    "41352124",
    "28094765",
    "28966237",
    "2344866",
    "2917592",
    "41139799",
    "42776121",
    "32857334"
  ],
  "refs": [
    {
      "label": "Sivadasan et al. (2026) — EBioMedicine Phase 2a topical pirenzepine RCT (PMID 41352124)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41352124/"
    },
    {
      "label": "Calcutt et al. (2017) — J Clin Invest M1R antagonism neuropathy mechanism (PMID 28094765)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28094765/"
    },
    {
      "label": "Iwase et al. (2017) — Biol Pharm Bull GI drugs CYP inhibition assay (PMID 28966237)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28966237/"
    },
    {
      "label": "MacGregor et al. (1990) — Eur J Clin Pharmacol pirenzepine renal PK (PMID 2344866)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2344866/"
    },
    {
      "label": "Gilbody & Gilbody (2025) — Vitamin D for painful diabetic neuropathy meta-analysis (PMID 41139799)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41139799/"
    },
    {
      "label": "ClinicalTrials.gov — NCT04005287 WST-057 (4% topical pirenzepine) Phase 2a",
      "url": "https://clinicaltrials.gov/study/NCT04005287"
    }
  ]
}
```