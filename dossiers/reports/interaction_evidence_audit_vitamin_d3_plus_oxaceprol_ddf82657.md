<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_oxaceprol | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

# Evidence Audit: Vitamin D3 + Oxaceprol (OTC x Rx)

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no documented interaction; no direct combination trial)

## 1. Executive Summary
A targeted NCBI PubMed audit identified **0 direct human trials, observational cohorts, or case reports** evaluating co-administration of vitamin D3 (cholecalciferol, OTC) and oxaceprol (N-acetyl-L-hydroxyproline, Rx; PubChem CID 65784). Because pharmacokinetic pathways appear orthogonal and pharmacodynamic toxicity profiles do not overlap, this pair is classified as **NEUTRAL (severity 1)**—neither contraindicated nor proven synergistic. Because oxaceprol is prescription-only, co-use decisions belong strictly to a **physician or pharmacist discussion**.

## 2. Direct Combination Literature
PubMed queries covering `oxaceprol`, `N-acetyl-L-hydroxyproline`, `acetylhydroxyproline`, `AHP 200`, `AHP-200`, and `jonctum` combined with `vitamin D`, `cholecalciferol`, `calcifediol`, or `calcitriol` returned **0 hits**. Similarly, a systematic review of human drug–vitamin D interactions (Robien et al., *Nutr Clin Pract* 2013; **PMID 23307906**, 109 reports) does not implicate oxaceprol, highlighting instead atorvastatin–vitamin D bidirectional effects and hypercalcemia risk when thiazide diuretics are co-administered with calcium and vitamin D in older adults, impaired renal function, or hyperparathyroidism.

## 3. Pharmacokinetic Evaluation
- **Vitamin D3 (cholecalciferol):** Fat-soluble secosteroid processed via hepatic **CYP2R1** (25-hydroxylation), renal 1α-hydroxylation (**CYP27B1**), and **CYP24A1** inactivation (Christakos et al., *Physiol Rev* 2016; **PMID 26681795**), with **CYP3A4** flagged as a priority area for drug–vitamin D interaction studies (**PMID 23307906**).
- **Oxaceprol:** Hydrophilic N-acetylated L-hydroxyproline derivative. No human pharmacokinetic publication was found in PubMed. In a preclinical 14C-oxaceprol study in male beagle dogs (Lachmann et al., *Arzneimittelforschung* 1990; **PMID 2334462**), oral absorption ranged from 43–79%, synovial levels matched plasma, **no metabolism occurred**, and elimination was **exclusively renal** within 72 h (t1/2 44 ± 9 min i.m., 68 ± 14 min p.o.). Animal PK cannot replace human DDI trials, but indicates no metabolic CYP pathway is expected.
- **Transporters & Chelation:** No CYP450, P-gp, UGT, or divalent-cation chelation overlap is documented.

## 4. Pharmacodynamic Evaluation & Individual Evidence
- **Oxaceprol:** Unlike conventional NSAIDs, oxaceprol does not inhibit prostaglandin synthesis in vitro; it primarily inhibits leukocyte adhesion, migration, and joint infiltration (Parnham, *Biochem Pharmacol* 1999; **PMID 10423160**). A PRISMA meta-analysis of 7 parallel-group RCTs (n = 1,087; Durg et al., *Pharmacol Rep* 2019; **PMID 30851540**) judged osteoarthritis evidence modest (small/short trials), with fewer adverse events than placebo (RR 0.76, 95% CI 0.63–0.92, p = 0.004) and numerically fewer than diclofenac (RR 0.71, p = 0.14) or ibuprofen (RR 0.73, p = 0.49). Individual double-blind RCTs showed superiority over placebo at 3 weeks (n = 167; Krüger et al., *Clin Exp Rheumatol* 2007; **PMID 17417987**) and comparable WOMAC relief and tolerability versus tramadol at 12 weeks (Mukhopadhyay et al., *Indian J Pharmacol* 2018; **PMID 30636830**).
- **Vitamin D3:** Acts via the VDR/RXR heterodimer across skeletal and pleiotropic pathways (**PMID 26681795**). A 2022 meta-analysis (Mathieu et al., *Nutrients* 2022; **PMID 35458170**, 52 references) reported significant decreases in OA pain and function scores with vitamin D while noting further studies are needed. Without a direct combination trial, **SYNERGY is unsupported**.
- **Risk Domains:** No bleeding, serotonergic, QT, hepatotoxic, GI ulceration, or direct hypercalcemia synergy is documented.

## 5. Limitations & Physician/Pharmacist Discussion Points
1. **Evidence gap:** Zero human DDI or co-administration studies exist for this exact pair.
2. **Patient context:** Osteoarthritis patients may also use thiazides, calcium, or NSAIDs, or have renal impairment—factors affecting vitamin D/calcium hypercalcemia risk (**PMID 23307906**) and renally cleared agents (preclinical **PMID 2334462**).
3. **Framing:** Discuss concurrent vitamin D3 use, any clinically appropriate lab checks (25(OH)D, calcium, renal function), and OA therapy solely with the prescribing physician or pharmacist. No personal dosing advice is given.

## 6. Live Verification
All 8 PMIDs (`30851540`, `17417987`, `30636830`, `2334462`, `10423160`, `23307906`, `26681795`, `35458170`) were verified live via NCBI `esummary.fcgi`/`efetch.fcgi`; oxaceprol (CID `65784`) was verified via PubChem.

```json
{
  "id": "vitamin_d3_plus_oxaceprol",
  "pair_a": "Vitamin D3",
  "pair_b": "Oxaceprol",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Oxacéprol",
  "name_en": "Vitamin D3 + Oxaceprol",
  "subtitle_fr": "Aucune interaction documentée ; voies pharmacocinétiques distinctes et aucune synergie clinique prouvée.",
  "subtitle_en": "No documented interaction; distinct pharmacokinetic pathways and no proven clinical synergy.",
  "verdict_fr": "Neutre (sévérité 1/4) — aucune interaction pharmacocinétique ou pharmacodynamique cliniquement démontrée n'a été identifiée entre la vitamine D3 (cholécalciférol, OTC) et l'oxacéprol (médicament sur ordonnance dans l'arthrose). L'absence d'étude clinique directe exclut toutefois de qualifier l'association de synergique. Comme l'oxacéprol relève d'une prescription médicale, toute supplémentation concomitante doit être validée avec un médecin ou un pharmacien.",
  "verdict_en": "Neutral (severity 1/4) — no clinically demonstrated pharmacokinetic or pharmacodynamic interaction has been identified between vitamin D3 (cholecalciferol, OTC) and oxaceprol (a prescription osteoarthritis agent). However, the lack of direct human combination trials precludes classifying this pairing as synergistic. Because oxaceprol is a prescription medication, concurrent supplementation should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Les profils pharmacocinétiques apparaissent distincts. La vitamine D3 est liposoluble : elle est hydroxylée par CYP2R1 en 25(OH)D, activée en calcitriol (CYP27B1) et catabolisée par CYP24A1, avec CYP3A4 impliqué dans certaines interactions (PMID 23307906, 26681795). À l'inverse, l'oxacéprol (N-acétyl-L-hydroxyproline) est un dérivé hydrophile de la L-proline : dans une étude préclinique chez le chien beagle (PMID 2334462), il n'est pas métabolisé et est éliminé sous forme inchangée par voie rénale (absorption orale 43–79 %, demi-vie 68 ± 14 min). Aucun chevauchement CYP450, P-gp, UGT ou de chélation n'est documenté. Sur le plan pharmacodynamique, l'oxacéprol réduit l'adhésion et la migration leucocytaires sans inhiber les prostaglandines (PMID 10423160), tandis que la vitamine D agit via VDR/RXR sans risque additif connu de saignement, d'effet sérotoninergique ou d'hépatotoxicité.",
  "mechanism_en": "Pharmacokinetic pathways appear distinct. Vitamin D3 is a fat-soluble secosteroid converted by CYP2R1 to 25(OH)D, activated via CYP27B1, and inactivated by CYP24A1, with CYP3A4 implicated in certain drug interactions (PMID 23307906, PMID 26681795). By contrast, oxaceprol (N-acetyl-L-hydroxyproline) is a hydrophilic L-proline derivative: in a preclinical beagle dog study (PMID 2334462), it was not metabolized and was excreted exclusively unchanged via the kidneys (43–79% oral absorption; oral elimination half-life 68 ± 14 min). No CYP450, P-gp, UGT, or chelation overlap is documented. Pharmacodynamically, oxaceprol inhibits leukocyte adhesion and migration without blocking prostaglandin synthesis (PMID 10423160), whereas vitamin D3 acts via VDR/RXR signaling, with no established additive bleeding, serotonergic, hepatic, or electrolyte toxicity.",
  "clinical_evidence_fr": "La recherche PubMed directe ne retrouve aucune étude humaine, cohorte ou notification de cas évaluant l'association vitamine D3 + oxacéprol (0 résultat). Les revues générales sur les interactions médicaments–vitamine D (PMID 23307906) ne signalent pas l'oxacéprol. Pris séparément, l'oxacéprol dispose de preuves modestes mais favorables dans l'arthrose : une méta-analyse de 7 essais randomisés (n = 1 087 ; PMID 30851540) rapporte moins d'événements indésirables que le placebo (RR 0,76 ; IC 95 % 0,63–0,92 ; p = 0,004), confirmant les données d'essais contrôlés (PMID 17417987 ; PMID 30636830). Pour la vitamine D dans l'arthrose, une méta-analyse (PMID 35458170) suggère une baisse de douleur et une amélioration fonctionnelle tout en appelant à des études supplémentaires. Aucun essai combiné ne démontre d'effet additif.",
  "clinical_evidence_en": "Direct PubMed searches return zero human trials, observational cohorts, or case reports evaluating vitamin D3 combined with oxaceprol. Systematic reviews of drug–vitamin D interactions (PMID 23307906) do not implicate oxaceprol. Individually, oxaceprol holds modest osteoarthritis evidence: a meta-analysis of 7 parallel-group RCTs (n = 1,087; PMID 30851540) noted fewer adverse events than placebo (RR 0.76, 95% CI 0.63–0.92, p = 0.004) and numerically fewer than diclofenac or ibuprofen, consistent with earlier RCTs versus placebo (n = 167; PMID 17417987) and tramadol (PMID 30636830). For vitamin D alone in osteoarthritis, a 2022 meta-analysis (PMID 35458170) reported reduced pain and improved function while concluding further studies are needed. No combination trial establishes additive or synergistic efficacy.",
  "guidance_fr": "Aucun ajustement ni contre-indication d'interaction directe n'est documenté dans la littérature publiée. Toutefois, l'oxacéprol étant un médicament sur ordonnance, toute prise ou modification de vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien — jamais sur la base de recommandations posologiques individuelles. Il convient de signaler l'ensemble des co-traitements, en particulier les diurétiques thiazidiques ou le calcium (risque d'hypercalcémie documenté avec la vitamine D chez les sujets âgés ou en cas d'insuffisance rénale ; PMID 23307906), ainsi que toute pathologie rénale pouvant affecter à la fois l'élimination de l'oxacéprol (d'après les données précliniques) et le métabolisme phosphocalcique.",
  "guidance_en": "No direct interaction-based contraindication or separation requirement is documented in the published literature. However, because oxaceprol is a prescription medication, initiating or changing vitamin D3 supplementation should be discussed exclusively with the prescribing physician or pharmacist rather than self-adjusted. Patients should disclose all co-medications, especially thiazide diuretics or calcium supplements—since vitamin D plus calcium with thiazides can cause hypercalcemia in older adults or impaired renal function (PMID 23307906)—and mention any kidney impairment, which may affect both oxaceprol clearance (based on preclinical data) and vitamin D/calcium homeostasis.",
  "pmids": [
    "30851540",
    "17417987",
    "30636830",
    "2334462",
    "10423160",
    "23307906",
    "26681795",
    "35458170"
  ],
  "refs": [
    {
      "label": "Durg et al. (2019) — Oxaceprol OA meta-analysis (PMID 30851540)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30851540/"
    },
    {
      "label": "Lachmann et al. (1990) — Oxaceprol PK/metabolism (PMID 2334462)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/2334462/"
    },
    {
      "label": "Parnham (1999) — Oxaceprol mechanism of action (PMID 10423160)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10423160/"
    },
    {
      "label": "Robien et al. (2013) — Drug-vitamin D interactions review (PMID 23307906)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Christakos et al. (2016) — Vitamin D metabolism & VDR (PMID 26681795)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26681795/"
    },
    {
      "label": "PubChem CID 65784 — Oxaceprol compound record",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Oxaceprol"
    }
  ]
}
```