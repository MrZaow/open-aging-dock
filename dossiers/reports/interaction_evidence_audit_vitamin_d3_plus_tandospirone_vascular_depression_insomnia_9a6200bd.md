<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_tandospirone_vascular_depression_insomnia | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Tandospirone (Vascular Depression & Insomnia)

### Executive Verdict
**Classification:** `CAUTION` | **Severity:** `2 / 4` (mild-to-moderate, mechanistic/precautionary)

No direct human clinical trials, pharmacokinetic (PK) interaction studies, or case reports evaluate cholecalciferol (Vitamin D3) co-administered specifically with tandospirone citrate. No severe pharmacodynamic hazard (e.g., serotonin syndrome, major bleeding, QT prolongation) or absolute contraindication is established. However, a **plausible CYP3A4-mediated PK signal** and **polypharmacy typical of older adults with vascular depression (VaDep)** support precautionary clinician review rather than a `NEUTRAL` or `SYNERGY` rating.

---

### 1. Pharmacokinetic (PK) Assessment — CYP3A4 / First-Pass Axis
- **Tandospirone clearance:** Tandospirone is a prescription azapirone 5-HT1A partial agonist. In human liver microsomes, **CYP3A4** is the primary enzyme catalyzing tandospirone metabolism (forming M2 and 1-PP; markedly inhibited by ketoconazole), with a minor contribution from CYP2D6 (Natsui et al., 2007, PMID 18348473).
- **VDR-mediated CYP3A4 induction:** Active vitamin D (1α,25(OH)2D3 / calcitriol) activates the nuclear vitamin D receptor (VDR). In 2D and 3D human hepatocyte cultures, 1α,25(OH)2D3 selectively induces hepatic **CYP3A4** expression and midazolam 1'-hydroxylation activity, with minimal effects on other phase I/II enzymes or transporters (Pavek et al., 2022, PMID 35184385).
- **Azapirone class-level signal (preclinical):** In rats pretreated with calcitriol, intestinal (not hepatic) CYP3A expression and activity increased, significantly altering the oral PK of **buspirone**—a structurally related CYP3A-substrate azapirone—and its 6'-hydroxy metabolite, while intravenous PK was unchanged (Maeng et al., 2019, PMID 30537097). This illustrates oral azapirone sensitivity to first-pass intestinal CYP3A modulation.
- **Human CYP3A4 substrate precedent:** In 16 older patients on atorvastatin, oral cholecalciferol (800 IU/day × 6 weeks) significantly lowered plasma concentrations of atorvastatin and its active metabolites (P < 0.001), alongside lower LDL and total cholesterol (Schwartz, 2009, PMID 18754003). Whether routine cholecalciferol repletion meaningfully alters human **tandospirone** exposure remains **untested**.

---

### 2. Pharmacodynamic (PD) & Clinical Evidence
- **Tandospirone in VaDep & insomnia:** In a double-blind RCT (N = 123; mean age 70.6 ± 6.4 years), adding tandospirone citrate (10 mg TID) to escitalopram (10 mg QD) significantly improved PSQI, AIS, and polysomnographic sleep macrostructure over 12 weeks vs. escitalopram alone, with comparable adverse events (P = 0.842; Chen et al., 2025, PMID 40382735). A 2026 systematic review of 8 RCTs in older adults with VaDep noted faster early symptom improvement with tandospirone augmentation in 3 of 4 trials, but graded overall certainty **low to very low** (small samples, heterogeneity, short follow-up; Flôr-Rodrigues et al., 2026, PMID 42570918).
- **Vitamin D3 in late-life depression:** In the landmark **VITAL-DEP** RCT (N = 18,353 adults ≥50 years without baseline depression; 2,000 IU/day cholecalciferol vs. placebo, median 5.3 years), Vitamin D3 did **not** reduce incident or recurrent depression (HR 0.97, 95% CI 0.87–1.09, P = 0.62) or meaningfully alter PHQ-8 mood scores (mean difference 0.01, 95% CI −0.04 to 0.05; Okereke et al., 2020, PMID 32749491).
- **Why not `SYNERGY`?** No combination RCT tests Vitamin D3 with tandospirone, and large-scale primary prevention evidence for Vitamin D3 mood benefit is null; additive antidepressant or hypnotic synergy is **unproven**.

---

### 3. Safety Ceiling & Monitoring (Physician/Pharmacist Discussion Only)
- **EFSA regulatory ceiling (reference only, not personal dosing):** EFSA NDA Panel (2023, PMID 37560437) set an adult tolerable upper intake level (UL) of **100 µg/day (4,000 IU/day)** vitamin D equivalents based on persistent hypercalciuria (LOAEL 250 µg/day; uncertainty factor 2.5).
- **Clinical framing:** Older VaDep patients commonly take concurrent CYP3A4 substrates (e.g., statins, calcium-channel blockers), SSRIs, or thiazide diuretics (hypercalcemia context with vitamin D/calcium). Patients should discuss Vitamin D3 (or active analogs such as calcitriol) with their **prescribing physician or pharmacist** before initiating or changing doses, never adjust tandospirone independently, and report recurrent anxiety, insomnia, or dizziness. Any 25(OH)D or serum calcium testing is strictly clinician-directed.

```json
{
  "id": "vitamin_d3_plus_tandospirone_vascular_depression_insomnia",
  "pair_a": "Vitamin D3",
  "pair_b": "Tandospirone (Vascular Depression & Insomnia)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Tandospirone (dépression vasculaire et insomnie)",
  "name_en": "Vitamin D3 + Tandospirone (Vascular Depression & Insomnia)",
  "subtitle_fr": "Signal pharmacocinétique CYP3A4 théorique ; aucun essai direct chez l'humain",
  "subtitle_en": "Theoretical CYP3A4 pharmacokinetic signal; no direct human combination trial",
  "verdict_fr": "Prudence modérée (gravité 2/4) : aucun essai clinique humain n'a évalué l'association directe vitamine D3 + tandospirone dans la dépression vasculaire ou l'insomnie, et aucune toxicité grave ni contre-indication n'est établie. Toutefois, la tandospirone étant principalement métabolisée par le CYP3A4 et la vitamine D active induisant le CYP3A4 via le récepteur VDR (avec des signaux pharmacocinétiques sur la buspirone chez le rat et l'atorvastatine chez l'humain), une baisse d'exposition orale reste plausible en cas de forte supplémentation ou de polymédication. En l'absence de preuve de synergie clinique directe (essai VITAL-DEP neutre), tout ajout doit être discuté avec le médecin prescripteur ou le pharmacien.",
  "verdict_en": "Moderate caution (severity 2/4): no direct human clinical trial has evaluated Vitamin D3 combined with tandospirone for vascular depression or insomnia, and no severe toxicity or contraindication is established. However, because tandospirone is primarily metabolized by CYP3A4 and active vitamin D induces CYP3A4 via VDR (with PK signals for oral buspirone in rats and atorvastatin in humans), altered oral exposure remains biologically plausible, particularly with high-dose supplementation or polypharmacy. Direct therapeutic synergy is unproven (VITAL-DEP was null for depression prevention). Discuss any supplementation with the prescribing physician or pharmacist.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la tandospirone est un agoniste partiel 5-HT1A subissant un métabolisme de premier passage principalement médié par le CYP3A4 (avec une contribution mineure du CYP2D6 ; PMID 18348473). Le métabolite actif de la vitamine D3, le calcitriol (1α,25(OH)2D3), active le récepteur nucléaire VDR et induit sélectivement l'expression et l'activité hépatique du CYP3A4 dans des modèles d'hépatocytes humains 2D/3D (PMID 35184385). Chez le rat, le calcitriol induit le CYP3A intestinal et modifie la pharmacocinétique orale de la buspirone, une azapirone apparentée (PMID 30537097). Chez l'humain, le cholécalciférol (800 UI/j) abaisse les concentrations d'atorvastatine, substrat du CYP3A4 (PMID 18754003). Aucune interaction pharmacodynamique dangereuse (syndrome sérotoninergique, saignement) n'est documentée pour cette paire isolée.",
  "mechanism_en": "Pharmacokinetically, tandospirone is an azapirone 5-HT1A partial agonist cleared primarily by CYP3A4, with a minor CYP2D6 contribution in human liver microsomes (PMID 18348473). The active vitamin D3 metabolite 1α,25(OH)2D3 activates the nuclear vitamin D receptor (VDR) and selectively induces hepatic CYP3A4 expression and activity in 2D/3D human hepatocytes (PMID 35184385). In rats, calcitriol upregulates intestinal CYP3A and alters oral pharmacokinetics of buspirone, a structurally related azapirone, without changing intravenous exposure (PMID 30537097). In humans, cholecalciferol (800 IU/day) reduced concentrations of the CYP3A4 substrate atorvastatin (PMID 18754003). No major pharmacodynamic hazard (e.g., serotonin syndrome or bleeding) is documented for this pair alone.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé ni rapport de cas ne teste directement la vitamine D3 avec la tandospirone. Pour la tandospirone seule en adjuvant dans la dépression vasculaire avec insomnie chronique, un essai randomisé en double aveugle (n = 123 ; âge moyen 70,6 ans) a montré que tandospirone + escitalopram améliorait la qualité du sommeil (PSQI, AIS, polysomnographie) sur 12 semaines sans excès d'effets indésirables (p = 0,842 ; PMID 40382735). Une revue systématique de 8 essais (PMID 42570918) juge toutefois la certitude globale faible à très faible. Concernant la vitamine D3, le grand essai randomisé VITAL-DEP (n = 18 353 ; ≥ 50 ans ; 2 000 UI/j sur 5,3 ans) n'a retrouvé aucune réduction de la dépression incidente ou récurrente (HR 0,97 ; IC 95 % 0,87–1,09 ; p = 0,62 ; PMID 32749491).",
  "clinical_evidence_en": "No randomized controlled trial or case report directly tests Vitamin D3 co-administered with tandospirone. For tandospirone alone as add-on therapy in vascular depression with chronic insomnia, a double-blind RCT (N = 123; mean age 70.6 years) found tandospirone plus escitalopram improved PSQI, AIS, and polysomnographic sleep measures over 12 weeks without excess adverse events (P = 0.842; PMID 40382735). However, a 2026 systematic review of 8 RCTs rated overall evidence certainty for vascular depression treatments as low to very low (PMID 42570918). For Vitamin D3, the landmark VITAL-DEP RCT (N = 18,353; aged ≥50 years; 2,000 IU/day for median 5.3 years) showed no reduction in depression incidence or recurrence (HR 0.97, 95% CI 0.87–1.09, P = 0.62; PMID 32749491).",
  "guidance_fr": "Discussion préalable avec le médecin prescripteur ou le pharmacien uniquement (aucun conseil posologique individuel). Avant d'associer de la vitamine D3 (ou des analogues actifs comme le calcitriol) à la tandospirone, vérifiez l'ensemble du traitement en cours, car les patients âgés souffrant de dépression vasculaire prennent souvent des substrats du CYP3A4 (statines, inhibiteurs calciques), des ISRS ou des diurétiques thiazidiques. À titre de repère réglementaire, l'EFSA (2023 ; PMID 37560437) fixe la limite supérieure tolérable chez l'adulte à 100 µg/j (4 000 UI/j) d'équivalents vitamine D (risque d'hypercalciurie). Ne modifiez jamais la tandospirone sans avis médical et signalez toute récidive d'anxiété, d'insomnie ou de vertiges ; le suivi biologique éventuel (25(OH)D, calcémie) relève du clinicien.",
  "guidance_en": "Physician or pharmacist discussion only (no personal dosing advice). Before adding Vitamin D3 (or active analogs such as calcitriol) to prescribed tandospirone, review the full medication list with your doctor or pharmacist, as older adults with vascular depression often take concurrent CYP3A4 substrates (e.g., statins, calcium-channel blockers), SSRIs, or thiazide diuretics. As a regulatory safety reference (not a dosing recommendation), EFSA (2023; PMID 37560437) sets the adult tolerable upper intake level at 100 µg/day (4,000 IU/day) vitamin D equivalents based on persistent hypercalciuria risk. Never adjust prescription tandospirone independently; report any recurrent anxiety, insomnia, or dizziness, and leave any 25(OH)D or calcium monitoring to the clinician.",
  "pmids": [
    "40382735",
    "42570918",
    "18348473",
    "30537097",
    "35184385",
    "18754003",
    "32749491",
    "37560437"
  ],
  "refs": [
    {
      "label": "Chen et al. 2025 — Escitalopram + Tandospirone in VaDep & Chronic Insomnia (CNS Drugs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40382735/"
    },
    {
      "label": "Flôr-Rodrigues et al. 2026 — Treatments for Vascular Depression (Int Psychogeriatr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42570918/"
    },
    {
      "label": "Natsui et al. 2007 — CYP3A4 Metabolism of Tandospirone (Eur J Drug Metab Pharmacokinet)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18348473/"
    },
    {
      "label": "Maeng et al. 2019 — Calcitriol, Intestinal CYP3A & Oral Buspirone PK (Drug Dev Res)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30537097/"
    },
    {
      "label": "Schwartz 2009 — Vitamin D & Atorvastatin CYP3A4 Interaction (Clin Pharmacol Ther)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "EFSA NDA Panel 2023 — Vitamin D Tolerable Upper Intake Level (EFSA J)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37560437/"
    }
  ]
}
```