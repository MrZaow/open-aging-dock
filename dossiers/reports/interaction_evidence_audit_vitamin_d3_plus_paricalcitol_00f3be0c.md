<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_paricalcitol | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Verdict: CAUTION (Severity 3/4 — Major Pharmacodynamic Risk)

Combining **vitamin D3 (cholecalciferol, OTC)** with **paricalcitol (Zemplar, Rx)** creates a clinically meaningful **pharmacodynamic risk of additive vitamin D receptor (VDR) activation**, raising risks of hypercalcemia, hypercalciuria, hyperphosphatemia, elevated Ca × P product, PTH over-suppression (adynamic bone disease), and vascular or soft-tissue calcification. It is **not** an absolute contraindication because nephrologists occasionally co-prescribe supervised low-dose nutritional cholecalciferol for documented 25(OH)D deficiency in dialysis under monthly lab monitoring. However, **unmonitored OTC or high-dose stacking must be avoided**; any combination requires physician/nephrologist or pharmacist approval.

## Pharmacological Mechanisms

- **Pharmacodynamic overlap (primary driver):** Paricalcitol (19-nor-1α,25-dihydroxyvitamin D2) activates VDR directly without hepatic 25- or renal 1α-hydroxylation (Curr Vasc Pharmacol 2014, PMID 23713876). Although less calcemic than calcitriol, it still increases intestinal calcium and phosphate absorption. Cholecalciferol raises 25(OH)D substrate for endogenous calcitriol synthesis, narrowing the mineral-safety margin.
- **Secondary cardiac hazard:** Per the FDA DailyMed Zemplar label (Sections 5.1–5.2), acute hypercalcemia may exacerbate arrhythmias or seizures and potentiate digitalis (digoxin) toxicity; chronic hypercalcemia promotes generalized vascular calcification.
- **Pharmacokinetics:** No human DDI trial shows vitamin D3 altering paricalcitol AUC or Cmax via CYP3A4 or P-gp. Paricalcitol is metabolized by mitochondrial **CYP24**, **CYP3A4**, and **UGT1A4**, with mainly hepatobiliary elimination. Cholecalciferol increases monocyte 24-hydroxylase (CYP24) in ESRD (J Am Soc Nephrol 2010, PMID 20007751), a theoretical shared catabolic route without proven clinical PK toxicity. Separately, strong **CYP3A4 inhibitors** (ketoconazole 200 mg BID × 5 days) roughly double paricalcitol AUC0-∞ (half-life **9.8 h → 17.0 h**; DailyMed), while paricalcitol does not inhibit or induce CYP2B6, CYP2C9, or CYP3A4. Bile acid sequestrants (cholestyramine) and mineral oil impair oral absorption (label spacing: 1 h before or 4–6 h after).

## Human Clinical Evidence Audit

- **Direct dual-therapy study (PMID 25262147, Int Urol Nephrol 2015):** In 90 stable hemodialysis patients, a pre hoc dual-therapy subgroup (n=34) received supervised low-dose cholecalciferol (**5,000 IU/week** study protocol) plus paricalcitol (median **10 µg/week**) for 15 weeks, with non-calcium binders only, no oral calcium, dialysate Ca 1.5 mmol/L, and monthly Ca/P/ALP monitoring. 25(OH)D rose from 18.4 ± 5.0 to 67.6 ± 17.7 nmol/L (p<0.0001), PTH dropped from 38.6 to 33.9 pmol/L (p=0.01), and Ca/P/ALP/CTX stayed stable with **0 hypercalcemia episodes**. Caveats: non-randomized subgroup, small sample, 15-week duration — not generalizable to unsupervised OTC vitamin D3.
- **Mechanistic ESRD study (PMID 20007751, JASN 2010):** In 7 hemodialysis patients assessed after cholecalciferol and paricalcitol therapies, cholecalciferol raised 25(OH)D 4-fold, monocyte VDR 3-fold, and 24-hydroxylase expression while lowering monocyte 1α-hydroxylase and circulating IL-6, IL-8, and TNF.
- **Monotherapy trials & guidelines:** **PRIMO** (JAMA 2012, NCT00497146, n=227, PMID 22337679) found oral paricalcitol 2 µg/day × 48 weeks increased hypercalcemia episodes vs placebo without LV mass benefit. **OPERA** (JASN 2014, n=60, PMID 24052631) lowered iPTH (p<0.001) and ALP (p=0.001) without LV mass change. **KDIGO 2017 CKD-MBD** (Kidney Int 2017, PMID 28646995) frames mineral-balance care around phosphate, calcium, PTH, and transplant bone management; a 2025 review (Biomedicines, PMID 40299638) highlights ongoing calcemic toxicity limitations. A meta-analysis of 4 CKD 3–4 RCTs (n=305, BMC Nephrol 2018, PMID 30253741; 1 cholecalciferol, 3 paricalcitol) showed improved FMD (SMD 0.78, I²=84%) but did not test co-administration safety.

## Clinical Guidance (Physician/Pharmacist Discussion Only)

- Per FDA Zemplar labeling, **prescription-based vitamin D and derivatives should be withheld** during paricalcitol therapy to prevent hypercalcemia.
- Never self-start OTC vitamin D3 (drops, ampoules, multivitamins) or calcium supplements while taking paricalcitol; any repletion plan requires nephrologist/physician oversight with regular serum calcium, phosphorus, and iPTH checks.
- Review strong CYP3A4 inhibitors and digitalis drugs, and seek urgent care for nausea, excessive thirst, weakness, confusion, or arrhythmias.

```json
{
  "id": "vitamin_d3_plus_paricalcitol",
  "pair_a": "Vitamin D3",
  "pair_b": "Paricalcitol",
  "interaction_type": "CAUTION",
  "severity": 3,
  "name_fr": "Vitamine D3 + Paricalcitol",
  "name_en": "Vitamin D3 + Paricalcitol",
  "subtitle_fr": "Activation additive du VDR et risque d'hypercalcémie — aucune automédication sans suivi néphrologique",
  "subtitle_en": "Additive VDR activation and hypercalcemia risk — never self-combine without nephrology supervision",
  "verdict_fr": "Prudence majeure (sévérité 3/4) : ne jamais ajouter de vitamine D3 en vente libre à un traitement par paricalcitol (Zemplar) sans validation médicale. Les deux molécules activent la voie du récepteur de la vitamine D (VDR) et exposent à un risque additif d'hypercalcémie, d'hyperphosphatémie, de sur-suppression de la PTH et de calcifications vasculaires. La notice FDA recommande de suspendre les doses sur ordonnance de vitamine D durant le paricalcitol. Une faible supplémentation nutritionnelle supervisée reste toutefois parfois associée en hémodialyse sous contrôle biologique mensuel.",
  "verdict_en": "Major caution (severity 3/4): never add over-the-counter vitamin D3 to prescription paricalcitol (Zemplar) without clinician approval. Both agents activate vitamin D receptor (VDR) signaling, creating additive risks of hypercalcemia, hyperphosphatemia, PTH over-suppression, and vascular calcification. The FDA prescribing label advises withholding prescription-based doses of vitamin D and its derivatives during paricalcitol therapy. However, tightly supervised low-dose nutritional cholecalciferol has been used alongside paricalcitol in hemodialysis under monthly laboratory monitoring.",
  "mechanism_fr": "Interaction surtout pharmacodynamique : le paricalcitol (19-nor-1α,25-dihydroxyvitamine D2) est un activateur sélectif direct du VDR ne nécessitant ni 25- ni 1α-hydroxylation. La vitamine D3 (cholécalciférol) fournit du 25(OH)D converti en calcitriol endogène. Leur cumul majore l'absorption intestinale de calcium et phosphore, le produit Ca × P, le risque d'adynamie osseuse, de calcifications tissulaires et de toxicité digitalique si hypercalcémie. Côté pharmacocinétique, aucune étude humaine ne montre d'interaction directe via CYP3A4 ou P-gp avec la D3 ; le paricalcitol est métabolisé par CYP24, CYP3A4 et UGT1A4 (élimination surtout hépatobiliaire). Un inhibiteur fort de CYP3A4 (kétoconazole) double son AUC0-∞ (t1/2 : 9,8 à 17,0 h), mais le paricalcitol n'inhibe ni n'induit CYP2B6, CYP2C9 ou CYP3A4.",
  "mechanism_en": "Primarily pharmacodynamic: paricalcitol (19-nor-1α,25-dihydroxyvitamin D2) directly activates VDR without 25- or 1α-hydroxylation, while cholecalciferol supplies 25(OH)D for conversion to endogenous calcitriol. Stacking them increases intestinal calcium and phosphate absorption, raising risks of hypercalcemia, elevated Ca × P product, adynamic bone disease, soft-tissue calcification, and potentiated digitalis toxicity. Pharmacokinetically, no human DDI trial shows vitamin D3 altering paricalcitol exposure via CYP3A4 or P-gp. Paricalcitol undergoes CYP24, CYP3A4, and UGT1A4 metabolism with mainly hepatobiliary clearance (cholecalciferol induces monocyte CYP24, a theoretical shared pathway). Strong CYP3A4 inhibition (ketoconazole) doubles paricalcitol AUC0-∞ (half-life 9.8 to 17.0 h); paricalcitol does not inhibit or induce CYP2B6, CYP2C9, or CYP3A4.",
  "clinical_evidence_fr": "Preuve directe limitée, réservée à une faible dose supervisée : en hémodialyse (n=90 ; sous-groupe dual n=34, PMID 25262147), cholécalciférol faible dose (protocole : 5 000 UI/semaine) + paricalcitol (médiane 10 µg/semaine) sur 15 semaines, avec chélateurs non calciques et suivi mensuel, a normalisé la 25(OH)D (18,4 à 67,6 nmol/L) et réduit la PTH (38,6 à 33,9 pmol/L, p=0,01) sans hypercalcémie. Limites : sous-groupe non randomisé, court suivi, sans calcium oral. Une étude mécanistique (n=7, PMID 20007751) a observé hausse de VDR/CYP24 monocytaires et baisse d'IL-6/IL-8/TNF. En monothérapie, PRIMO (n=227, PMID 22337679) a rapporté plus d'hypercalcémies sous paricalcitol vs placebo sans gain cardiaque, et OPERA (n=60, PMID 24052631) n'a pas réduit la masse VG.",
  "clinical_evidence_en": "Direct clinical data are limited to supervised low-dose protocols. In hemodialysis (n=90; dual subgroup n=34, PMID 25262147), adding cholecalciferol (study dose: 5,000 IU/week) to paricalcitol (median 10 µg/week) for 15 weeks—with non-calcium binders, no oral calcium, and monthly labs—raised 25(OH)D (18.4 to 67.6 nmol/L, p<0.0001) and lowered PTH (38.6 to 33.9 pmol/L, p=0.01) with zero hypercalcemia episodes. Caveats: non-randomized subgroup, small sample, short follow-up. A mechanistic ESRD study (n=7, PMID 20007751) found higher monocyte VDR/CYP24 and lower IL-6, IL-8, and TNF. Monotherapy trials underscore calcemic risk: PRIMO (n=227, PMID 22337679) noted more hypercalcemia with paricalcitol vs placebo without LV mass benefit, and OPERA (n=60, PMID 24052631) showed no LV mass reduction.",
  "guidance_fr": "Discussion obligatoire avec le médecin prescripteur, le néphrologue ou le pharmacien avant toute prise de vitamine D3 (y compris multivitamines, gouttes ou ampoules OTC) sous paricalcitol. Ne jamais débuter, modifier ni arrêter le paricalcitol ou la vitamine D3 de sa propre initiative. Selon la notice FDA de Zemplar, les doses de vitamine D et dérivés prescrites doivent être suspendues durant le paricalcitol afin de prévenir l'hypercalcémie ; en cas d'association décidée par le néphrologue (carence en 25(OH)D documentée), un suivi régulier de la calcémie, de la phosphorémie, de la PTH et de l'apport calcique (aliments, chélateurs) s'impose. Signaler également tout inhibiteur puissant de CYP3A4 ou digitalique, et consulter rapidement en cas de nausées, soif intense, faiblesse, confusion ou palpitations.",
  "guidance_en": "Always discuss with the prescribing physician, nephrologist, or pharmacist before taking any vitamin D3 product (including OTC drops, ampoules, or multivitamins) alongside paricalcitol. Never initiate, adjust, or stop paricalcitol or vitamin D3 on your own. Per the FDA Zemplar label, prescription-based doses of vitamin D and its derivatives should be withheld during paricalcitol treatment to prevent hypercalcemia; if a nephrologist intentionally co-prescribes nutritional vitamin D3 for documented 25(OH)D deficiency, close monitoring of serum calcium, phosphorus, PTH, and total calcium intake (diet and binders) is essential. Disclose strong CYP3A4 inhibitors and digitalis drugs, and seek prompt medical evaluation for nausea, excessive thirst, weakness, confusion, or palpitations.",
  "pmids": [
    "25262147",
    "20007751",
    "22337679",
    "24052631",
    "28646995",
    "23713876",
    "30253741",
    "40299638"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — Zemplar (paricalcitol) Capsules Label (AbbVie, Jul 2026)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1b27c026-2d60-47b4-2a9c-ded1818f21b5"
    },
    {
      "label": "FDA DailyMed — Zemplar (paricalcitol) Injection Label (AbbVie, Sep 2026)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7259652f-81bc-4ad1-bba5-d01f9fac1b80"
    },
    {
      "label": "PubMed — Dual Vitamin D Therapy in Haemodialysis (Int Urol Nephrol, 2015)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/25262147/"
    },
    {
      "label": "PubMed — PRIMO RCT: Paricalcitol in CKD (JAMA, 2012, NCT00497146)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22337679/"
    },
    {
      "label": "PubMed — KDIGO 2017 CKD-MBD Guideline Executive Summary (Kidney Int, 2017)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28646995/"
    },
    {
      "label": "PubMed — Vitamin D Metabolites and/or Analogs Review (Curr Vasc Pharmacol, 2014)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23713876/"
    }
  ]
}
```