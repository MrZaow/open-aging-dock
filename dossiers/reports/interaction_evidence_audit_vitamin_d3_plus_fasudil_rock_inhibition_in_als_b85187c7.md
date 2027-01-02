<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_fasudil_rock_inhibition_in_als | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Fasudil (ROCK Inhibition in ALS)

**Classification:** `CAUTION` (Severity **2/4** — precaution / evidence gap; no proven contraindication or clinical synergy)

### 1. Direct Human Clinical Evidence
A live NCBI PubMed search found **zero human clinical studies** (RCTs, cohorts, DDI studies, or case reports) evaluating co-administration of vitamin D3 (cholecalciferol) and fasudil in amyotrophic lateral sclerosis (ALS) or any other indication. The only PubMed record linking both agents mechanistically is a preclinical rat monocrotaline model of pulmonary arterial hypertension (`PMID 43215068`), in which vitamin D and fasudil were tested in **separate** arms rather than as a clinical ALS combination.

### 2. Pharmacokinetic (PK) Assessment
- **Fasudil clearance (non-CYP):** In human liver cytosol and S9 fractions, cytosolic **aldehyde oxidase (AO)** selectively converts fasudil to its active metabolite **hydroxyfasudil**, independent of xanthine oxidase and predominantly outside cytochrome P450 pathways (`PMID 28166443`).
- **Oral bioavailability:** In the Phase 1 `SAFE-ROCK` crossover trial (14 healthy adults), oral fasudil showed low parent drug exposure, ~**69%** absolute bioavailability of hydroxyfasudil (`AUC0-tz` 309 vs. 449 µg·h/L vs. IV), and good tolerability at 90 mg/day (`PMID 38416402`).
- **Vitamin D3 / CYP3A4 interplay:** Vitamin D modulates CYP3A4 expression via VDR signaling, and CYP3A4 provides an alternate catabolic pathway for active vitamin D (`PMID 22985909`). Because fasudil activation is primarily AO-driven, a **major CYP3A4-mediated PK interaction is unlikely**. No human study has assessed whether vitamin D3 alters AO activity or hydroxyfasudil exposure.

### 3. Pharmacodynamic (PD) & Single-Agent Evidence
- **Fasudil in ALS (investigational):** Approved in Japan (since 1995) for cerebral vasospasm after subarachnoid hemorrhage, not for ALS. In the Phase 2 `ROCK-ALS` RCT (`NCT03792490`; EudraCT `2017-003676-31`; 120 enrolled, 118 ITT), IV fasudil (30 or 60 mg/day × 20 days) met co-primary safety and tolerability endpoints with zero drug-related SAEs (`PMID 39424560`). A post-hoc `MUNIX` analysis (n=78 baseline, n=67 follow-up) showed an exploratory, dose-dependent reduction in newly affected muscles at day 90 (`PMID 42235092`). Disease-modifying efficacy remains unproven.
- **Vitamin D3 in ALS:** A meta-analysis of 13 studies (`PMID 32849187`) found slightly lower 25(OH)D levels in ALS versus controls (mean difference −6 ng/mL; confounded by reduced mobility/sun exposure) and **no consistent link** to ALSFRS-R decline or survival. A 6-month randomized trial (n=48 enrolled, 33 analyzed; 50,000, 75,000, or 100,000 IU/month cholecalciferol) showed no significant differences in ALSFRS-R or UMN scores (`PMID 31197218`). Correcting documented deficiency remains appropriate for general health.
- **Why not `SYNERGY`?** Preclinical rat PAH suppression of RhoA/TGF-β/SMAD2/3 by vitamin D (`PMID 43215068`) cannot establish human ALS clinical synergy.

### 4. Safety & Rationale for `CAUTION` (2/4)
- **Data gap:** No human co-administration or DDI trial exists with this investigational Rx agent.
- **Class safety:** Fasudil is a vasodilatory ROCK inhibitor; prescribing references and trial protocols address hypotension, hemorrhage precautions (SAH indication), and renal/hepatic monitoring.
- **Excess vitamin D3:** Unsupervised intakes above the adult tolerable upper intake level (**4,000 IU / 100 µg/day** from all sources per EFSA and NIH ODS) increase risks of hypercalcemia, hypercalciuria, and renal burden.

### 5. Clinical Framing (Physician / Pharmacist Discussion Only)
Discuss any OTC vitamin D3 supplementation with the treating neurologist, pharmacist, or clinical trial investigator before starting or adjusting doses alongside investigational fasudil. Correct documented 25(OH)D deficiency under medical supervision rather than using unmonitored megadoses, and review whether 25(OH)D, serum calcium, renal/hepatic labs, and blood pressure monitoring are warranted.

### 6. Verified Sources
- `PMID 39424560` — ROCK-ALS Phase 2 RCT (*Lancet Neurol* 2024; `NCT03792490`)
- `PMID 42235092` — ROCK-ALS MUNIX post-hoc (*Neurotherapeutics* 2026)
- `PMID 38416402` — SAFE-ROCK Phase 1 oral PK (*CNS Drugs* 2024)
- `PMID 28166443` — Aldehyde oxidase metabolism (*Xenobiotica* 2018)
- `PMID 22985909` — Vitamin D–CYP3A4 interplay (*J Steroid Biochem Mol Biol* 2013)
- `PMID 32849187` — Vitamin D in ALS meta-analysis (*Front Neurol* 2020)
- `PMID 31197218` — Cholecalciferol 6-month ALS RCT (*Eur J Clin Nutr* 2020)
- `PMID 43215068` — Preclinical rat PAH RhoA/TGF-β study (*Indian J Pharmacol* 2027)

```json
{
  "id": "vitamin_d3_plus_fasudil_rock_inhibition_in_als",
  "pair_a": "Vitamin D3",
  "pair_b": "Fasudil (ROCK Inhibition in ALS)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Fasudil (inhibition de ROCK dans la SLA)",
  "name_en": "Vitamin D3 + Fasudil (ROCK Inhibition in ALS)",
  "subtitle_fr": "Association complément / molécule expérimentale sans essai clinique direct : risque d'interaction CYP3A4 faible, mais surveillance médicale requise.",
  "subtitle_en": "OTC supplement / investigational Rx pair with no direct clinical trial: low CYP3A4 interaction plausibility, but medical oversight required.",
  "verdict_fr": "Prudence modérée (gravité 2/4) : aucune contre-indication formelle ni synergie clinique démontrée chez l'humain. Aucun essai n'évalue l'association vitamine D3 et fasudil dans la sclérose latérale amyotrophique (SLA). Bien qu'une interaction pharmacocinétique majeure via le CYP3A4 paraisse peu probable, le statut expérimental du fasudil et les risques liés à une supplémentation excessive en vitamine D3 imposent un avis préalable du neurologue ou de l'équipe d'essai clinique.",
  "verdict_en": "Moderate caution (severity 2/4): no established contraindication and no proven human clinical synergy. No clinical study has evaluated combined vitamin D3 and fasudil in amyotrophic lateral sclerosis (ALS). Although a major CYP3A4-mediated pharmacokinetic interaction appears unlikely, the investigational status of fasudil and hypercalcemia risks from excessive vitamin D3 intake require prior review by a neurologist, pharmacist, or clinical trial team.",
  "mechanism_fr": "Sur le plan pharmacocinétique, la conversion hépatique principale du fasudil en métabolite actif hydroxyfasudil est catalysée de façon sélective par l'aldéhyde oxydase (AO) cytosolique, et non par la xanthine oxydase ni majoritairement par le CYP3A4 (PMID 28166443). Or l'interaction connue entre la vitamine D et le métabolisme médicamenteux implique surtout le CYP3A4 via le récepteur VDR (PMID 22985909) ; aucune donnée humaine ne suggère d'inhibition ou d'induction de l'AO par le cholécalciférol. Par voie orale, l'hydroxyfasudil présente une biodisponibilité absolue d'environ 69 % (PMID 38416402). Sur le plan pharmacodynamique, une étude préclinique chez le rat (HTAP, bras séparés) montre que la vitamine D peut freiner la voie RhoA/TGF-β/SMAD2/3 (PMID 43215068), sans preuve d'additivité clinique dans la SLA. À fortes doses, la vitamine D3 expose à l'hypercalcémie et à une surcharge rénale.",
  "mechanism_en": "Pharmacokinetically, human hepatic conversion of fasudil to its active metabolite hydroxyfasudil is selectively catalyzed by cytosolic aldehyde oxidase (AO), rather than xanthine oxidase or predominantly CYP3A4 (PMID 28166443). Because vitamin D drug-metabolism interplay primarily involves VDR-regulated CYP3A4 pathways (PMID 22985909), a major CYP3A4-driven interaction is unlikely, and no human data show AO modulation by cholecalciferol. Orally dosed fasudil yields approximately 69% absolute bioavailability of hydroxyfasudil (PMID 38416402). Pharmacodynamically, preclinical rat pulmonary hypertension data (separate treatment arms) suggest vitamin D suppresses RhoA/TGF-β/SMAD2/3 signaling (PMID 43215068), which does not prove clinical additivity in ALS. High-dose vitamin D3 can induce hypercalcemia and renal burden alongside a vasodilatory drug needing hemodynamic and organ monitoring.",
  "clinical_evidence_fr": "Aucune étude clinique humaine directe (essai randomisé, cohorte ou cas clinique) n'a évalué l'association vitamine D3 + fasudil. Concernant le fasudil seul dans la SLA, l'essai de phase 2 ROCK-ALS (NCT03792490 ; n=120 randomisés, 118 en ITT) a montré la bonne sécurité et tolérance du fasudil IV (30 ou 60 mg/j pendant 20 jours ; aucun EIG lié au traitement, PMID 39424560), avec un signal exploratoire post-hoc sur la diffusion électrophysiologique MUNIX à J90 (PMID 42235092). Le fasudil n'est toutefois pas approuvé pour la SLA. Concernant la vitamine D3 seule dans la SLA, une méta-analyse (13 études, PMID 32849187) et un essai randomisé (n=48, 33 analysés à 6 mois ; 50 000 à 100 000 UI/mois, PMID 31197218) ne montrent pas d'efficacité démontrée sur l'ALSFRS-R ni la survie, tout en recommandant la correction des carences avérées.",
  "clinical_evidence_en": "No direct human clinical study (randomized trial, cohort, or case report) has tested vitamin D3 combined with fasudil. For fasudil alone in ALS, the phase 2 ROCK-ALS trial (NCT03792490; 120 enrolled, 118 ITT) met co-primary safety and tolerability endpoints for IV fasudil (30 or 60 mg/day for 20 days; no drug-related SAEs, PMID 39424560), and a post-hoc MUNIX analysis reported an exploratory dose-dependent reduction in newly affected muscles at day 90 (PMID 42235092); fasudil remains investigational for ALS. For vitamin D3 alone in ALS, a systematic review/meta-analysis (13 studies, PMID 32849187) and a 6-month randomized dosing trial (n=48, 33 analyzed; 50,000-100,000 IU/month, PMID 31197218) showed no proven benefit on ALSFRS-R decline or survival, while still supporting correction of documented deficiency for general health.",
  "guidance_fr": "Discussion médicale indispensable : ne jamais débuter, arrêter ni ajuster la vitamine D3 ou un inhibiteur de ROCK sans l'accord du neurologue, du pharmacien ou de l'investigateur d'essai clinique (le fasudil est un médicament expérimental soumis à prescription dans la SLA). En cas de carence documentée en 25(OH)D, évoquer avec le médecin une correction encadrée et rester sous la limite supérieure de sécurité usuelle (4 000 UI / 100 µg par jour chez l'adulte toutes sources confondues selon l'EFSA et le NIH ODS), sauf protocole médical spécifique. Signaler toute supplémentation dans un essai clinique et discuter d'un suivi biologique (25(OH)D, calcémie, fonction rénale/hépatique) et tensionnel, compte tenu de l'effet vasodilatateur potentiel du fasudil. Ne pas considérer ce duo comme une synergie démontrée contre la progression de la SLA.",
  "guidance_en": "Physician/pharmacist discussion only: do not start, stop, or adjust vitamin D3 or any ROCK inhibitor without consulting the treating neurologist, pharmacist, or clinical trial investigator (fasudil is investigational/prescription-only in ALS). If 25(OH)D deficiency is documented, discuss medically supervised correction while avoiding unsupervised megadoses above the adult tolerable upper intake level (4,000 IU / 100 µg daily from all sources per EFSA and NIH ODS) unless prescribed and monitored. Disclose all supplements if enrolled in a clinical study, and ask the care team whether monitoring 25(OH)D, serum calcium, renal/hepatic panels, and blood pressure is warranted given fasudil's vasodilatory profile. Do not treat this combination as proven disease-modifying synergy in ALS.",
  "pmids": [
    "39424560",
    "42235092",
    "38416402",
    "28166443",
    "22985909",
    "32849187",
    "31197218",
    "43215068"
  ],
  "refs": [
    {
      "label": "ROCK-ALS Phase 2 RCT (Lancet Neurology, 2024) — PMID 39424560",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39424560/"
    },
    {
      "label": "ROCK-ALS ClinicalTrials.gov Registry (NCT03792490)",
      "url": "https://clinicaltrials.gov/study/NCT03792490"
    },
    {
      "label": "SAFE-ROCK Oral Fasudil Phase 1 PK (CNS Drugs, 2024) — PMID 38416402",
      "url": "https://pubmed.ncbi.nlm.nih.gov/38416402/"
    },
    {
      "label": "Fasudil Hepatic Aldehyde Oxidase Metabolism (Xenobiotica, 2018) — PMID 28166443",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28166443/"
    },
    {
      "label": "Vitamin D in ALS Systematic Review & Meta-Analysis (2020) — PMID 32849187",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32849187/"
    },
    {
      "label": "Vitamin D and CYP3A4 Interplay Review (2013) — PMID 22985909",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    }
  ]
}
```