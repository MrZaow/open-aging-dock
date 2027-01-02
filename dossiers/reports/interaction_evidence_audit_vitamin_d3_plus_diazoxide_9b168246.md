<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_diazoxide | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Verdict: NEUTRAL (Severity 1/4)

No direct, clinically established pharmacokinetic or adverse pharmacodynamic interaction is documented between **vitamin D3 (cholecalciferol)** and **diazoxide** (immediate-release oral suspension, *PROGLYCEM*, or extended-release diazoxide choline, *VYKAT XR*). Standard physician/pharmacist oversight still applies because diazoxide is a specialist prescription agent affecting glucose homeostasis, uric acid, and fluid balance.

### Pharmacokinetic Assessment

- **Diazoxide disposition:** Live verification of the FDA DailyMed *PROGLYCEM* SPL (`setid=b16c7832-2fd9-49af-b923-1dc0d91fd6e2`) confirms >90% serum protein binding, renal excretion, an IV plasma half-life of 28 ± 8.3 hours (limited oral data: 24 and 36 hours in two adults), and **zero mentions** of vitamin D, calcium, or CYP interactions. Population pharmacokinetics in 22 children with hyperinsulinemic hypoglycemia show body-weight-dependent clearance, with one patient developing hyperglycemia while serum concentrations exceeded 100 μg/mL over 4 months (PMID 28715810). The newer *VYKAT XR* label (`setid=0e745e85-9512-e360-e063-6394a90aebf1`) highlights high serum protein binding plus **CYP1A2** and **CYP3A4** drug-interaction pathways (strong CYP1A2 inhibitors, sensitive CYP1A2 substrates, dual strong CYP3A4/moderate CYP1A2 inducers), with **zero mentions** of hypercalcemia (only a generic "vitamins" reminder in the Medication Guide and dibasic calcium phosphate as an inactive excipient).
- **Vitamin D3 disposition:** Cholecalciferol circulates predominantly bound to vitamin D-binding protein (DBP), undergoes activation via hepatic 25-hydroxylation (CYP2R1/CYP27A1) and renal 1α-hydroxylation (CYP27B1), and is catabolized mainly via CYP24A1. No clinically significant CYP1A2, CYP3A4, or albumin-displacement interaction with diazoxide has been established.

### Pharmacodynamic & Human Evidence

- **Direct human data (scarce):** A small pilot study evaluated oral diazoxide (100 mg three times daily for 10 days) in 8 obese women with PCOS and 9 matched controls (PMID 23303986). Neither group exhibited a statistically significant within-group change in vitamin D parameters, although a borderline differential shift in serum 25(OH)D occurred between groups (*P* for interaction = 0.045) as initially lower PCOS levels converged with controls. No trials report toxicity, hypercalcemia, or loss of diazoxide efficacy with cholecalciferol.
- **Preclinical signaling note:** In isolated rat pancreatic islets, active **1α,25-(OH)2D3** (calcitriol—not OTC cholecalciferol) acutely stimulated 45Ca2+ influx and insulin secretion, an effect attenuated by diazoxide via opposing K-ATP/Ca2+ beta-cell signaling; oral 25(OH)D3 did not affect dexamethasone-induced insulin resistance in vivo (PMID 34606907). These animal islet findings do not establish a clinically relevant human interaction with standard vitamin D3 supplements.

### Key Indirect Nuance: Thiazide Co-Prescription

Although diazoxide is structurally a **benzothiadiazine**, it is **nondiuretic** and does not share the classic thiazide-induced renal calcium retention mechanism. Crucially, however, in congenital hyperinsulinism diazoxide is frequently co-prescribed with a **thiazide diuretic** (e.g., chlorothiazide) to counteract fluid overload—and *PROGLYCEM* labeling notes that benzothiazide diuretics potentiate diazoxide's hyperglycemic and hyperuricemic effects. When a **thiazide diuretic** is part of the regimen, adding high-dose vitamin D3 (and/or calcium) carries the well-documented **thiazide–vitamin D hypercalcemia risk** (PMID 34774245, PMID 36282253).

### Physician / Pharmacist Discussion Framing

- **No self-adjustment:** Patients prescribed diazoxide should discuss any vitamin D3 supplement—especially high-dose regimens—with their prescribing physician or pharmacist and never alter prescription diazoxide independently.
- **Check concomitant diuretics:** Confirm whether a thiazide diuretic (such as chlorothiazide or hydrochlorothiazide) or calcium supplement is co-prescribed, as hypercalcemia vigilance is driven by the thiazide component rather than diazoxide itself.
- **Monitoring:** Any decision to measure 25(OH)D, serum calcium, fasting glucose, uric acid, or renal function belongs strictly to the treating clinician.

### Verification Status

All 5 PMIDs (`23303986`, `34606907`, `34774245`, `36282253`, `28715810`) were verified live via NCBI PubMed `esummary.fcgi` and `efetch.fcgi`; both FDA DailyMed SPL labels (`PROGLYCEM`, `VYKAT XR`) returned HTTP 200 and were inspected directly.

```json
{
  "id": "vitamin_d3_plus_diazoxide",
  "pair_a": "Vitamin D3",
  "pair_b": "Diazoxide",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Diazoxide",
  "name_en": "Vitamin D3 + Diazoxide",
  "subtitle_fr": "Aucune interaction directe établie ; vigilance indirecte uniquement si un diurétique thiazidique est co-prescrit",
  "subtitle_en": "No established direct interaction; indirect caution applies only when a thiazide diuretic is co-prescribed",
  "verdict_fr": "Aucune interaction pharmacocinétique ou clinique directe établie entre la vitamine D3 (cholécalciférol) et le diazoxide (Proglycem, Vykat XR). Les résumés FDA DailyMed ne mentionnent ni interaction avec la vitamine D ni risque d'hypercalcémie propre au diazoxide. Toutefois, le diazoxide étant un traitement sur ordonnance à marge étroite (glycémie, rétention hydrosodée), toute supplémentation doit être validée avec le médecin ou le pharmacien, surtout en cas de diurétique thiazidique associé.",
  "verdict_en": "No direct pharmacokinetic or clinically established interaction exists between vitamin D3 (cholecalciferol) and diazoxide (Proglycem, Vykat XR). Neither FDA DailyMed label flags vitamin D interactions or diazoxide-induced hypercalcemia. However, because diazoxide is a specialist prescription drug affecting glycemia and fluid balance, any vitamin D3 supplementation—especially high-dose—should be reviewed with the prescribing physician or pharmacist, notably if a thiazide diuretic is co-prescribed.",
  "mechanism_fr": "Le diazoxide est une benzothiadiazine non diurétique qui ouvre les canaux potassiques ATP-dépendants (K-ATP) des cellules bêta pancréatiques, inhibant la sécrétion d'insuline. Il est lié à plus de 90 % aux protéines sériques (risque de déplacement d'autres médicaments très liés) et, pour la forme choline LP (Vykat XR), implique principalement CYP1A2 et secondairement CYP3A4. La vitamine D3 circule surtout liée à la protéine DBP et est activée par CYP2R1/CYP27B1 puis catabolisée par CYP24A1 : pas de chevauchement majeur démontré. Contrairement aux thiazidiques, le diazoxide ne freine pas directement l'excrétion rénale du calcium.",
  "mechanism_en": "Diazoxide is a nondiuretic benzothiadiazine that opens pancreatic beta-cell ATP-sensitive potassium (K-ATP) channels, inhibiting insulin secretion. It is >90% bound to serum proteins (raising displacement concerns mainly for narrow-index protein-bound drugs), and extended-release diazoxide choline (Vykat XR) labeling highlights CYP1A2 (major) and CYP3A4 (minor) interactions. Vitamin D3 circulates mainly on vitamin D-binding protein and relies on CYP2R1/CYP27B1 activation and CYP24A1 catabolism, with no demonstrated major shared clearance pathway. Unlike thiazide diuretics, diazoxide does not directly cause renal calcium retention.",
  "clinical_evidence_fr": "Les données humaines directes sont très limitées et ne montrent pas d'interaction délétère. Dans une étude pilote (PMID 23303986 : 8 femmes obèses avec SOPK et 9 témoins, diazoxide 100 mg × 3/j pendant 10 jours), aucun changement significatif de la 25(OH)D n'a été observé dans chaque groupe pris séparément, avec une légère différence intergroupe (p d'interaction = 0,045). Une étude préclinique sur îlots de rat (PMID 34606907) montre que le calcitriol actif (1,25-(OH)2D3, distinct du cholécalciférol) stimule l'influx calcique et la sécrétion d'insuline, effet atténué par le diazoxide, sans traduction clinique humaine démontrée.",
  "clinical_evidence_en": "Direct human clinical evidence is sparse and shows no harmful interaction. In a small pilot study (PMID 23303986: 8 obese women with PCOS and 9 matched controls given oral diazoxide 100 mg three times daily for 10 days), serum 25(OH)D showed no significant within-group change, with a borderline between-group interaction (P = 0.045) as levels converged. In a preclinical rat/islet model (PMID 34606907), active 1,25-(OH)2D3 (calcitriol, not cholecalciferol) acutely stimulated islet Ca2+ influx and insulin release—attenuated by diazoxide—while oral 25(OH)D3 did not alter insulin resistance; human relevance remains unestablished.",
  "guidance_fr": "Discuter de toute supplémentation en vitamine D3 avec le médecin prescripteur (endocrinologue/pédiatre) ou le pharmacien avant de la débuter ou de modifier la dose ; ne jamais ajuster le diazoxide de sa propre initiative. Vérifier la liste complète des traitements associés : dans l'hyperinsulinisme, un diurétique thiazidique (ex. chlorothiazide) est souvent co-prescrit pour limiter la rétention hydrosodée, et l'association thiazidique + vitamine D3 à forte dose expose à un risque connu d'hypercalcémie (PMID 34774245, 36282253). Un suivi biologique (25(OH)D, calcémie, glycémie, fonction rénale) relève du prescripteur.",
  "guidance_en": "Discuss any vitamin D3 supplementation with the prescribing physician (endocrinologist or pediatrician) or pharmacist before starting or changing intake, and never self-adjust prescription diazoxide. Review all concomitant medications: in hyperinsulinemic hypoglycemia, a thiazide diuretic (e.g., chlorothiazide) is frequently co-prescribed to mitigate fluid retention, and thiazides combined with high-dose vitamin D3 carry a recognized risk of hypercalcemia (PMID 34774245, 36282253). Monitoring of 25(OH)D, serum calcium, glucose, and renal function should be guided solely by the treating clinician.",
  "pmids": [
    "23303986",
    "34606907",
    "34774245",
    "36282253",
    "28715810"
  ],
  "refs": [
    {
      "label": "FDA DailyMed — PROGLYCEM (diazoxide) oral suspension label",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b16c7832-2fd9-49af-b923-1dc0d91fd6e2"
    },
    {
      "label": "FDA DailyMed — VYKAT XR (diazoxide choline) prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=0e745e85-9512-e360-e063-6394a90aebf1"
    },
    {
      "label": "PubMed 23303986 — Diazoxide & vitamin D pilot study in PCOS (2012)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23303986/"
    },
    {
      "label": "PubMed 34606907 — 1,25-(OH)2D3, Ca2+ influx & diazoxide in islets (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34606907/"
    },
    {
      "label": "PubMed 34774245 — Drug-Related Hypercalcemia review (2021)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34774245/"
    },
    {
      "label": "PubMed 36282253 — Hypercalcemia: A Review, JAMA (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36282253/"
    }
  ]
}
```