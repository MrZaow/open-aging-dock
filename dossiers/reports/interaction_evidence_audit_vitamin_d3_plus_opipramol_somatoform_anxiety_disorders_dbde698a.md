<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_opipramol_somatoform_anxiety_disorders | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + Opipramol (Somatoform & Anxiety Disorders)

**Classification:** `NEUTRAL` | **Severity:** `1/4` (No direct clinical interaction documented)

### 1. Executive Assessment
No human clinical trial, pharmacokinetic drug-drug interaction (DDI) study, or case report evaluates concomitant OTC vitamin D3 (cholecalciferol) and prescription opipramol (0 direct PubMed pair hits). Available evidence shows divergent primary metabolic pathways, no overlapping high-risk toxicity, and no established additive or synergistic benefit for anxiety or somatoform disorders beyond correcting documented deficiency. Because opipramol is a prescription psychotropic, discuss any supplementation decision with a physician or pharmacist.

### 2. Pharmacokinetic (PK) Evaluation
- **Opipramol clearance:** Despite a tricyclic structure, opipramol undergoes extensive hepatic metabolism **primarily via CYP2D6** (`PMID:28320023`). Hepatic impairment and CYP2D6-modulating polypharmacy warrant clinician review.
- **Vitamin D3 metabolism & CYP/VDR signaling:** Cholecalciferol is activated via CYP2R1/CYP27A1 and CYP27B1 to 1,25-dihydroxyvitamin D3 (calcitriol) and inactivated by enzymes including CYP24A1 and **CYP3A4** (`PMID:31867158`). Active calcitriol can induce **CYP3A4/CYP3A5** transcription via VDR/RXRα binding to vitamin D response elements, with marked species and organ specificity (predominantly intestinal in rodent in vivo models) (`PMID:31867158`).
- **Net DDI relevance:** Standard OTC vitamin D3 is not established as a clinically meaningful **CYP2D6** inhibitor or inducer, and no luminal chelation or absorption interference mechanism links fat-soluble cholecalciferol with opipramol. Clinically significant PK alteration of opipramol is therefore not expected at physiological intakes, though direct human DDI studies are lacking.

### 3. Pharmacodynamic (PD) & Clinical Evidence
- **Opipramol monotherapy:** Unlike classic tricyclics, opipramol lacks serotonin and noradrenaline reuptake inhibition; it binds sigma-1/sigma-2 receptors with high affinity and antagonizes D2, 5-HT2, and H1 receptors (`PMID:11199949`, `PMID:28320023`). Two placebo-controlled trials support 200 mg/day in ICD-10 **somatoform disorders** (n = 200, 6 weeks; improved HAMA somatic subscore, `PMID:10793324`) and **generalized anxiety disorder (GAD)** (n = 307, 28 days; 63% global improvement vs 64% alprazolam and 47% placebo, `PMID:11199949`). Mild vigilance disturbance and anticholinergic effects predominate (`PMID:28320023`).
- **Vitamin D3 in anxiety/somatoform disorders:**
  - *Preliminary deficiency signal:* In vitamin D-deficient GAD patients (n = 30, 3 months), standard care plus 50,000 IU/week vitamin D lowered GAD-7 scores, raised serum serotonin, and lowered neopterin vs standard care alone (`PMID:31478182`). Small sample size and no reported placebo control limit generalizability.
  - *Null anxiety meta-analysis:* Across 31 RCTs (n = 24,189), vitamin D3 modestly reduced depressive symptoms (SMD -0.32 per 1,000 IU/day; GRADE moderate) but showed **no significant effect on anxiety symptoms** (`PMID:39552387`).
  - *Guidelines:* WFSBP/CANMAT (2022) gave vitamin D weak adjunctive support (`+`) in unipolar depression, but found **insufficient Grade A evidence for any nutraceutical except NAC (`+`, OCD-related disorders) in anxiety-related disorders** (`PMID:35311615`). No RCT evaluates vitamin D3 adjunctively in somatoform disorders.
- **Toxicity screen:** No additive sedation, serotonergic toxicity, anticholinergic burden, bleeding, renal injury, or QTc prolongation is documented at physiological vitamin D3 intakes.

### 4. Safety Framing & Clinician Discussion Points
- **No personal dosing advice:** All co-use, testing, and medication decisions require physician or pharmacist input.
- **Upper intake limit:** Chronic excess vitamin D3 risks hypercalcemia and hypercalciuria. The established EFSA adult Tolerable Upper Intake Level (UL) cited by the EFSA NDA Panel is **100 µg/day (4,000 IU/day)** (`PMID:38868108`).
- **Review topics:** Serum 25(OH)D testing to identify genuine deficiency, hepatic function and CYP2D6 comedications (`PMID:28320023`), and maintaining prescribed opipramol without abrupt changes.

```json
{
  "id": "vitamin_d3_plus_opipramol_somatoform_anxiety_disorders",
  "pair_a": "Vitamin D3",
  "pair_b": "Opipramol (Somatoform & Anxiety Disorders)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Opipramol",
  "name_en": "Vitamin D3 + Opipramol",
  "subtitle_fr": "Aucune interaction clinique directe documentée ; bénéfice anxiolytique non établi — avis médical recommandé",
  "subtitle_en": "No direct clinical interaction documented; anxiety synergy unestablished — discuss with a physician or pharmacist",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune étude clinique, pharmacocinétique ou déclaration de cas ne documente d'interaction directe entre la vitamine D3 (cholécalciférol) en vente libre et l'opipramol sur ordonnance. Leurs voies métaboliques principales divergent (CYP2D6 pour l'opipramol vs CYP2R1/CYP27B1/CYP24A1/CYP3A4 pour la vitamine D3) et aucun effet indésirable additif (sédation, risque anticholinergique, allongement du QTc ou toxicité sérotoninergique) n'est attendu aux apports physiologiques. Toutefois, une synergie thérapeutique sur l'anxiété ou les troubles somatoformes n'est pas démontrée par les méta-analyses récentes. Toute supplémentation associée à un traitement sur ordonnance doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4). No human clinical study, pharmacokinetic interaction trial, or case report documents a direct interaction between OTC vitamin D3 (cholecalciferol) and prescription opipramol. Their primary metabolic pathways diverge (CYP2D6 for opipramol versus CYP2R1/CYP27B1/CYP24A1/CYP3A4 for vitamin D3), and no additive adverse effects (sedation, anticholinergic burden, QTc prolongation, or serotonergic toxicity) are expected at physiological intakes. However, therapeutic synergy for anxiety or somatoform disorders is not supported by recent meta-analyses or international guidelines. Any supplementation alongside a prescription psychotropic should be discussed with a physician or pharmacist.",
  "mechanism_fr": "L'opipramol est un composé tricyclique atypique sans inhibition de la recapture de la sérotonine ni de la noradrénaline ; il agit comme ligand des récepteurs sigma-1/sigma-2 et antagoniste D2, 5-HT2 et H1. Il subit un métabolisme hépatique important principalement médié par le CYP2D6. La vitamine D3 est un sécostéroïde liposoluble activé par le CYP2R1/CYP27A1 puis le CYP27B1, et inactivé notamment par le CYP24A1 et le CYP3A4. Le calcitriol (1,25-OH2-D3) peut induire la transcription des gènes CYP3A4/CYP3A5 via le récepteur VDR (surtout au niveau intestinal dans des modèles expérimentaux), mais aucune inhibition ou induction cliniquement significative du CYP2D6 n'est démontrée pour la vitamine D3. Aucun mécanisme de chélation intestinale ni de potentialisation sédative, anticholinergique ou sérotoninergique n'est identifié entre les deux molécules.",
  "mechanism_en": "Opipramol is an atypical tricyclic compound lacking serotonin or noradrenaline reuptake inhibition; it acts as a sigma-1/sigma-2 ligand and D2, 5-HT2, and H1 antagonist, undergoing extensive hepatic metabolism primarily via CYP2D6. Vitamin D3 is a fat-soluble secosteroid activated via CYP2R1/CYP27A1 and CYP27B1 and catabolized by enzymes including CYP24A1 and CYP3A4. Active calcitriol (1,25-(OH)2D3) can transcriptionally induce CYP3A4/CYP3A5 via VDR/RXRalpha signaling (predominantly intestinal in experimental models), but clinically meaningful CYP2D6 inhibition or induction by vitamin D3 has not been demonstrated. No luminal chelation mechanism and no additive sedative, anticholinergic, or serotonergic toxicity pathway links these two agents.",
  "clinical_evidence_fr": "Aucune étude PubMed n'évalue directement l'association vitamine D3 + opipramol (0 résultat). Pour l'opipramol seul, deux essais contrôlés contre placebo montrent une efficacité à 200 mg/j dans les troubles somatoformes (n = 200, 6 semaines) et le trouble anxieux généralisé (TAG ; n = 307, 28 jours, amélioration globale 63 % vs 47 % placebo), avec baisse légère de la vigilance et effets anticholinergiques. Côté vitamine D3, un petit essai (n = 30) chez des patients TAG carencés rapportait une baisse du score GAD-7 avec 50 000 UI/semaine. En revanche, une méta-analyse de 31 essais randomisés (n = 24 189) ne trouve aucun effet significatif sur les symptômes anxieux (effet modeste sur la dépression), et les recommandations WFSBP/CANMAT jugent les preuves insuffisantes dans l'anxiété.",
  "clinical_evidence_en": "A direct PubMed search yields zero publications evaluating concomitant vitamin D3 and opipramol (0 hits). For opipramol monotherapy, two placebo-controlled trials support efficacy at 200 mg/day in somatoform disorders (n = 200, 6 weeks) and generalized anxiety disorder (GAD; n = 307, 28 days, 63% global improvement vs 47% placebo), with mild vigilance disturbance and anticholinergic events predominating. For vitamin D3, one small trial (n = 30) in vitamin D-deficient GAD patients reported lower GAD-7 scores after 50,000 IU/week plus standard care. However, a 2024 dose-response meta-analysis of 31 RCTs (n = 24,189) found no significant effect on anxiety symptoms (despite a modest reduction in depressive symptoms), and WFSBP/CANMAT clinician guidelines found insufficient Grade A evidence for vitamin D in anxiety-related disorders.",
  "guidance_fr": "Avant d'associer de la vitamine D3 à l'opipramol, demandez l'avis de votre médecin ou pharmacien afin de vérifier l'utilité d'une supplémentation (notamment selon un dosage sanguin de 25-OH-vitamine D), la fonction hépatique et l'ensemble des co-médications susceptibles d'inhiber le CYP2D6. Ce contenu ne constitue pas un avis de posologie personnalisé. Ne dépassez pas sans encadrement médical la limite supérieure de sécurité européenne de référence (EFSA) chez l'adulte fixée à 100 µg/jour (4 000 UI/jour), un excès chronique exposant à une hypercalcémie et une hypercalciurie. N'arrêtez ni ne modifiez jamais votre opipramol sans suivi médical. Signalez tout symptôme inhabituel (somnolence marquée, bouche sèche sévère, palpitations, nausées persistantes ou fatigue inhabituelle).",
  "guidance_en": "Before combining OTC vitamin D3 with prescription opipramol, consult your physician or pharmacist to review whether supplementation is appropriate (ideally guided by serum 25(OH)D testing), hepatic status, and any concurrent medications affecting CYP2D6. This summary provides educational framing only, not personal dosing advice. Without medical supervision, avoid exceeding the established EFSA adult Tolerable Upper Intake Level of 100 µg/day (4,000 IU/day), as chronic excess risks hypercalcemia and hypercalciuria. Never start, stop, or alter prescription opipramol without clinician oversight. Report any unexpected symptoms (marked sedation, severe dry mouth, palpitations, persistent nausea, or unusual fatigue) to your healthcare professional.",
  "pmids": [
    "10793324",
    "11199949",
    "28320023",
    "31867158",
    "39552387",
    "35311615",
    "31478182",
    "38868108"
  ],
  "refs": [
    {
      "label": "Gahr et al. (2017) — Update Opipramol (CYP2D6, safety)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28320023/"
    },
    {
      "label": "Volz et al. (2000) — Opipramol RCT in somatoform disorders",
      "url": "https://pubmed.ncbi.nlm.nih.gov/10793324/"
    },
    {
      "label": "Möller et al. (2001) — Opipramol RCT in GAD",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11199949/"
    },
    {
      "label": "Qin et al. (2019) — VDR regulation of CYP3A gene expression",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31867158/"
    },
    {
      "label": "Ghaemi et al. (2024) — Vitamin D3 meta-analysis (31 RCTs)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39552387/"
    },
    {
      "label": "Sarris et al. (2022) — WFSBP/CANMAT nutraceutical guidelines",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35311615/"
    }
  ]
}
```