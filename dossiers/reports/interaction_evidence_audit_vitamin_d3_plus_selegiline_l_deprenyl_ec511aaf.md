<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_selegiline_l_deprenyl | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Interaction Audit: Vitamin D3 + Selegiline (L-deprenyl)

### Verdict: NEUTRAL (Severity 1/4)
Available human evidence identifies **no direct pharmacokinetic (PK) or pharmacodynamic (PD) adverse interaction** between over-the-counter vitamin D3 (cholecalciferol) and prescription selegiline (L-deprenyl), whether formulated as conventional oral tablets, orally disintegrating tablets (ODT), or transdermal patches.

### 1. Pharmacokinetic Evaluation (CYP Pathways & Formulation Timing)
- **Selegiline clearance:** Human liver-derived *in vitro* systems (EUROCYP; PMID 12920164) show that selegiline is a high-clearance drug metabolized by multiple parallel cytochrome P450 enzymes, led by **CYP2B6** with contributions from **CYP1A2, CYP2C8, and CYP2C19**—a redundancy that lowers overall drug–drug interaction liability.
- **Why theoretical VDR–CYP3A4 induction is unlikely to matter:** Active 1,25-dihydroxyvitamin D3 activates the vitamin D receptor (VDR–RXRα), which can transcriptionally upregulate **CYP3A4/CYP3A5** with organ and species specificity (PMID 31867158) and reduce exposure to sensitive CYP3A4 substrates such as atorvastatin (PMID 23307906). However, in a randomized placebo-controlled crossover trial in 12 healthy volunteers (PMID 11372588), even the potent CYP3A4 inhibitor **itraconazole** (200 mg/day) produced no clinically meaningful change in selegiline, desmethylselegiline (~10% AUC increase, *P* < 0.05), or L-methamphetamine pharmacokinetics.
- **Absorption & food timing:** No chelation or chemical binding occurs between fat-soluble cholecalciferol and selegiline. Per a PRISMA systematic review of 81 studies (PMID 34784871), conventional selegiline tablets can be taken with or without food, whereas **ODT selegiline** should be taken on an empty stomach—so oil-based vitamin D3 capsules taken with meals may simply be discussed for separation from ODT administration.

### 2. Pharmacodynamic & Clinical Evidence
- **Direct co-administration data:** No human RCT directly tests vitamin D3 combined with selegiline for interaction or additive efficacy. The sole direct PubMed hit linking both terms (PMID 21403017) analyzed stored serum samples from the *placebo* arm (n = 157) of the DATATOP cohort (early untreated Parkinson's disease), documenting a **69.4%** baseline prevalence of vitamin D insufficiency (25(OH)D < 30 ng/mL; 51.6% at end point).
- **Parkinson's disease RCTs are mixed:** A 12-month double-blind RCT (n = 114, 1,200 IU/day; PMID 23485413) reported stabilization of modified Hoehn & Yahr stage versus placebo (*P* = 0.005), modified by *VDR* FokI TT/CT genotype, without triggering hypercalcemia. By contrast, a 12-week RCT (n = 60, 2,000 IU/day; PMID 42499083) normalized serum 25(OH)D without significant between-group benefit on MDS-UPDRS, Hoehn & Yahr, cognition, or PDQ-39. Thus, vitamin D3 cannot be classified as a proven clinical `SYNERGY` with selegiline.
- **Adverse-event profile:** Vitamin D3 carries no serotonin syndrome, sympathomimetic, or tyramine pressor mechanism overlapping selegiline's MAO-B inhibition. Documented vitamin D safety considerations concern **hypercalcemia** when high doses are co-administered with calcium and thiazide diuretics (PMID 23307906).

### 3. Physician / Pharmacist Discussion Framing
Selegiline is a prescription MAO inhibitor carrying major contraindications with serotonergic drugs, certain opioids (e.g., meperidine), sympathomimetics, and dietary tyramine when MAO-B selectivity is exceeded at higher doses (PMID 34784871). Any decision to add, continue, or adjust vitamin D3 alongside selegiline—especially when considering **25(OH)D and serum calcium monitoring**, renal status, concurrent thiazides or calcium, or formulation timing—should be reviewed directly with the prescribing **physician or pharmacist**. As a general regulatory benchmark only, EFSA sets the adult Tolerable Upper Intake Level (UL) for vitamin D at **100 µg (4,000 IU)/day** from all sources.

```json
{
  "id": "vitamin_d3_plus_selegiline_l_deprenyl",
  "pair_a": "Vitamin D3",
  "pair_b": "Selegiline (L-deprenyl)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Sélégiline (L-déprényl)",
  "name_en": "Vitamin D3 + Selegiline (L-deprenyl)",
  "subtitle_fr": "Aucune interaction directe établie ; voie CYP3A4 mineure face à CYP2B6/1A2/2C8/2C19 et essais cliniques mixtes dans Parkinson.",
  "subtitle_en": "No established direct interaction; minor CYP3A4 role versus parallel CYP2B6/1A2/2C8/2C19 pathways and mixed Parkinson's RCTs.",
  "verdict_fr": "Association jugée neutre (sévérité 1/4) : aucune interaction pharmacocinétique ou pharmacodynamique indésirable directe n'est établie chez l'humain entre la vitamine D3 et la sélégiline. Aucun essai clinique ne teste directement leur synergie thérapeutique ; la correction d'un déficit en vitamine D relève d'un avis médical ou pharmaceutique.",
  "verdict_en": "Classified as neutral (severity 1/4): no direct adverse pharmacokinetic or pharmacodynamic interaction is established in humans between vitamin D3 and selegiline. No clinical trial directly evaluates combined therapeutic synergy; correcting vitamin D insufficiency remains a physician- or pharmacist-guided decision.",
  "mechanism_fr": "La sélégiline est métabolisée en parallèle par plusieurs cytochromes, principalement CYP2B6 ainsi que CYP1A2, CYP2C8 et CYP2C19, ce qui réduit son potentiel d'interaction métabolique. Bien que le calcitriol (1,25-(OH)2D3) active le récepteur VDR–RXRα et puisse induire CYP3A4/CYP3A5 de façon tissu-dépendante, l'itraconazole (inhibiteur puissant de CYP3A4) ne modifie pas significativement la pharmacocinétique de la sélégiline chez l'humain. Aucune chélation ni synergie sérotoninergique ou hypertensive n'est documentée entre les deux molécules.",
  "mechanism_en": "Selegiline undergoes parallel hepatic metabolism led by CYP2B6 alongside CYP1A2, CYP2C8, and CYP2C19, limiting metabolic drug–drug interaction liability. Although active 1,25-(OH)2D3 activates VDR–RXRα and can induce CYP3A4/CYP3A5 in a tissue-specific manner, potent CYP3A4 inhibition with itraconazole did not meaningfully alter human selegiline pharmacokinetics. No chelation, serotonergic, sympathomimetic, or tyramine-like pharmacodynamic overlap is documented between these two agents.",
  "clinical_evidence_fr": "Aucun essai contrôlé randomisé humain n'évalue directement la co-administration vitamine D3 + sélégiline. La revue systématique PRISMA (81 études) sur Parkinson ne rapporte aucune interaction néfaste entre vitamine D et sélégiline. Dans la cohorte DATATOP (bras placebo, n = 157), 69,4 % des patients atteints d'un Parkinson précoce présentaient une insuffisance en vitamine D (< 30 ng/mL). Les essais cliniques de vitamine D3 seule restent partagés : stabilisation du stade Hoehn et Yahr sur 12 mois (n = 114, 1 200 UI/j, p = 0,005, sous-groupes VDR FokI TT/CT) contre absence de gain moteur ou cognitif à 12 semaines (n = 60, 2 000 UI/j).",
  "clinical_evidence_en": "No human randomized controlled trial directly tests co-administered vitamin D3 and selegiline. A PRISMA systematic review (81 studies) of Parkinson's therapies reports no adverse vitamin D–selegiline interaction. In early untreated Parkinson's disease (DATATOP placebo arm, n = 157), 69.4% had vitamin D insufficiency (< 30 ng/mL). Trials of vitamin D3 alone are mixed: 12-month supplementation (n = 114, 1,200 IU/d) stabilized Hoehn & Yahr stage vs placebo (P = 0.005, FokI TT/CT subgroups), whereas a 12-week trial (n = 60, 2,000 IU/d) corrected deficiency without short-term MDS-UPDRS or cognitive gains.",
  "guidance_fr": "La sélégiline étant un IMAO sur ordonnance, toute supplémentation en vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (sans auto-ajustement). La forme orodispersible de sélégiline se prenant à jeun (contrairement aux comprimés classiques), l'espacement avec une capsule huileuse de vitamine D3 prise au repas peut être validé avec le pharmacien. Signalez tout apport calcique ou diurétique thiazidique (risque d'hypercalcémie). Repère réglementaire général EFSA : limite supérieure tolérable adulte de 100 µg (4 000 UI)/j toutes sources confondues.",
  "guidance_en": "Because selegiline is a prescription MAO inhibitor, any decision to start or adjust vitamin D3 must be discussed with the prescribing physician or pharmacist rather than self-directed. Orally disintegrating selegiline should be taken on an empty stomach (unlike standard tablets), so ask your pharmacist about separating it from meal-timed oil-based vitamin D3. Flag concurrent calcium supplements or thiazide diuretics (hypercalcemia risk) and consider discussing 25(OH)D and calcium monitoring. As a general EFSA benchmark only, the adult UL is 100 µg (4,000 IU)/day from all sources.",
  "pmids": [
    "21403017",
    "34784871",
    "11372588",
    "12920164",
    "31867158",
    "23307906",
    "23485413",
    "42499083"
  ],
  "refs": [
    {
      "label": "NIH ODS — Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    },
    {
      "label": "PubMed 34784871 — PD Drugs, Food & Supplements Systematic Review (2022)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34784871/"
    },
    {
      "label": "PubMed 11372588 — Selegiline & Itraconazole CYP3A4 Study (2001)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11372588/"
    },
    {
      "label": "PubMed 23307906 — Drug-Vitamin D Interactions Systematic Review (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "PubMed 23485413 — Vitamin D3 in Parkinson Disease RCT (2013)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23485413/"
    },
    {
      "label": "PubMed 42499083 — Vitamin D3 in Parkinson Disease RCT (2026)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42499083/"
    }
  ]
}
```