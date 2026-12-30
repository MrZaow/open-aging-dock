<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_montelukast | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit — Vitamin D3 + Montelukast (`NEUTRAL`, Severity 1/4)

### 1. Verdict Summary
Co-administration of **Vitamin D3 (cholecalciferol, OTC)** and **Montelukast (CysLTR1 antagonist, Rx)** is classified as **NEUTRAL (severity 1/4)**. No documented pharmacokinetic (PK) interaction, shared major clearance bottleneck, or additive clinical toxicity signal exists. Conversely, human clinical trials do **not** confirm reproducible respiratory synergy, precluding a `SYNERGY` classification.

### 2. Pharmacokinetic & Transporter Assessment
- **Montelukast clearance**: Although older labels list CYP3A4, CYP2C9, and CYP2C8, human DDI studies establish **CYP2C8 as the dominant enzyme (~80% of metabolism)** while **CYP3A4 forms only minor metabolites (M5a/b)**. In a crossover trial (`n = 11`, PMID 21838784), gemfibrozil (CYP2C8 inhibitor) raised montelukast AUC0–∞ 4.3-fold, whereas itraconazole (CYP3A4 inhibitor) had no significant effect.
- **Glucuronidation**: A pharmacogenomic study (`n = 191`, PMID 28940478) established an important role for **UGT1A3** (`UGT1A3*2` lowered montelukast AUC0–∞ by 18% per minor allele copy, P = 1.83 × 10⁻¹⁰).
- **Perpetrator potential**: Despite potent *in vitro* CYP2C8 inhibition, montelukast did **not** inhibit CYP2C8 *in vivo* with pioglitazone (`n = 12`, AUC ratio 101%, range 71–143%; PMID 16670899).
- **Vitamin D3 crosstalk**: Cholecalciferol undergoes activation via CYP2R1/CYP27B1. Active vitamin D (via VDR) regulates *intestinal* CYP3A4 transcription and is catabolized by CYP3A4 (PMID 22985909), but because CYP3A4 is clinically minor for montelukast clearance and cholecalciferol has no known effect on CYP2C8 or UGT1A3, no relevant PK interaction is expected.
- **Absorption & binding**: No chelation or competitive uptake mechanism links cholecalciferol and montelukast.

### 3. Pharmacodynamic & Human Clinical Evidence
- **Airway remodeling (*in vitro* only)**: In HFL1 lung fibroblasts exposed to LTD4/TGF-β (PMID 36361588), calcitriol pre-treatment enhanced suppression of `ACTA2` (p = 0.0072), `Vimentin` (p = 0.0002), and `CysLTR1` (p = 0.0204) mRNA and ACTA2 protein (p = 0.0191) by montelukast plus beclomethasone. This model used active calcitriol with an inhaled corticosteroid and cannot prove clinical synergy in humans.
- **Chronic urticaria RCT**: In a 12-week double-blind trial (`n = 42`, NCT01371877, PMID 24507460), vitamin D3 4,000 IU/d vs 600 IU/d was added to triple therapy (cetirizine, ranitidine, montelukast). Total USS score dropped 40% within-group on high-dose vitamin D3, but the between-group comparison was non-significant (`P = 0.052`), 25(OH)D did not correlate with USS, allergy medication use was unchanged, and no adverse events occurred. Triple-drug therapy precludes isolating a montelukast-specific synergy.
- **Asthma meta-analysis**: The 2023 Cochrane review (20 RCTs, `n = 2,225` children and adults; mainly cholecalciferol; PMID 36744416) found **no reduction** in exacerbations requiring systemic corticosteroids (`OR 1.04`, 95% CI `0.81–1.34`, I² = 0%, high-quality evidence), no benefit on symptom control or FEV1, and no rise in serious adverse events (`OR 0.89`, 95% CI `0.56–1.41`). Subgroup analyses showed no modification by baseline 25(OH)D, dose, or age (severe asthma and 25(OH)D < 25 nmol/L were underrepresented).

### 4. Clinical & Safety Framing (Physician/Pharmacist Discussion Only)
- **Interaction management**: Current evidence indicates no need to avoid co-administration or separate dosing times.
- **Independent Rx safety context**: Montelukast carries a 2020 FDA boxed warning for serious neuropsychiatric events. A systematic review of 59 studies (PMID 37758273) found no significant link to suicide-related events in 6 observational studies, while noting possible signals for anxiety/sleep disorders in adults (2 large cohorts) and antidepressant prescriptions (4 studies). Discuss montelukast therapy and vitamin D supplementation (including 25(OH)D testing and avoiding excess intake) with a physician or pharmacist.

### 5. Evidence Gaps
No dedicated human PK crossover trial has tested montelukast AUC with high-dose cholecalciferol, nor has a factorial RCT isolated vitamin D3 + montelukast in severe asthma or profound deficiency (25(OH)D < 25 nmol/L).

```json
{
  "id": "vitamin_d3_plus_montelukast",
  "pair_a": "Vitamin D3",
  "pair_b": "Montelukast",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Montélukast",
  "name_en": "Vitamin D3 + Montelukast",
  "subtitle_fr": "Aucune interaction pharmacocinétique pertinente ; preuve humaine insuffisante pour qualifier une synergie clinique",
  "subtitle_en": "No clinically relevant pharmacokinetic interaction; insufficient human evidence to classify as clinical synergy",
  "verdict_fr": "Association globalement neutre sur le plan pharmacologique (gravité 1/4). Aucune interaction pharmacocinétique cliniquement significative n'est documentée entre le cholécalciférol (vitamine D3) et le montélukast. Par ailleurs, malgré un signal préclinique in vitro et une tendance modeste dans l'urticaire chronique sous trithérapie, les preuves cliniques humaines ne confirment pas de synergie respiratoire reproductible. La vitamine D3 ne modifie pas non plus le profil de sécurité propre du montélukast, dont le suivi relève du médecin ou du pharmacien.",
  "verdict_en": "Overall pharmacologically neutral combination (severity 1/4). No clinically significant pharmacokinetic interaction is documented between cholecalciferol (vitamin D3) and montelukast. Despite a preclinical in vitro signal and a modest trend in chronic urticaria under triple therapy, human clinical evidence does not confirm reproducible respiratory synergy. Vitamin D3 also does not alter montelukast's independent safety profile, which should be reviewed with a prescribing physician or pharmacist.",
  "mechanism_fr": "Le montélukast est éliminé majoritairement par voie biliaire après biotransformation hépatique dominée par le CYP2C8 (~80 % du métabolisme chez l'humain) et conjugaison via UGT1A3 ; le CYP3A4 ne joue qu'un rôle mineur sur les métabolites secondaires M5a/b (un inhibiteur puissant du CYP3A4 comme l'itraconazole n'altère pas son exposition). Bien que le montélukast inhibe le CYP2C8 in vitro, il n'exerce pas d'inhibition cliniquement pertinente in vivo. À l'inverse, la vitamine D3 est activée par CYP2R1/CYP27B1 et peut moduler la transcription intestinale du CYP3A4 via le récepteur VDR, sans effet démontré sur CYP2C8 ni UGT1A3. Aucune compétition d'absorption ni chélation n'est attendue. Sur le plan pharmacodynamique, le calcitriol renforce in vitro l'effet anti-remodelage du montélukast associé à la béclométasone, mais cela ne prouve pas un effet clinique chez l'humain.",
  "mechanism_en": "Montelukast is cleared mainly via bile after hepatic biotransformation dominated by CYP2C8 (~80% of metabolism in humans) and glucuronidation via UGT1A3; CYP3A4 plays only a minor role forming secondary metabolites M5a/b (strong CYP3A4 inhibition with itraconazole does not alter exposure). Although montelukast potently inhibits CYP2C8 in vitro, it shows no clinically relevant CYP2C8 inhibition in vivo. Vitamin D3 is activated via CYP2R1/CYP27B1 and can transcriptionally modulate intestinal CYP3A4 via VDR, with no demonstrated effect on CYP2C8 or UGT1A3. No absorption interference or chelation is expected. Pharmacodynamically, calcitriol enhances anti-remodeling gene suppression by montelukast plus beclomethasone in human lung fibroblasts in vitro, but this remains strictly preclinical.",
  "clinical_evidence_fr": "La revue Cochrane 2023 (20 ECR, n = 2 225 enfants et adultes ; majoritairement cholécalciférol) conclut que la vitamine D ne réduit pas les exacerbations d'asthme nécessitant des corticoïdes systémiques (OR 1,04 ; IC 95 % 0,81–1,34 ; preuves de haute qualité) ni les événements indésirables graves (OR 0,89 ; IC 95 % 0,56–1,41), sans amélioration du contrôle ni du VEMS. Les données directes co-administrant vitamine D3 et montélukast se limitent à un ECR dans l'urticaire chronique (n = 42, 12 semaines) comparant 4 000 UI/j à 600 UI/j en ajout d'une trithérapie (cétirizine, ranitidine, montélukast) : baisse intra-groupe de 40 % du score USS sous forte dose, mais comparaison inter-groupes non significative (p = 0,052), absence d'effet sur la consommation médicamenteuse et aucun événement indésirable. Ce protocole ne permet pas d'isoler une synergie propre avec le montélukast.",
  "clinical_evidence_en": "The 2023 Cochrane review (20 RCTs, n = 2,225 children and adults; predominantly cholecalciferol) found that vitamin D does not reduce asthma exacerbations requiring systemic corticosteroids (OR 1.04, 95% CI 0.81–1.34; high-quality evidence) or serious adverse events (OR 0.89, 95% CI 0.56–1.41), with no improvement in asthma control or FEV1. Direct human co-administration data are limited to a 12-week chronic urticaria RCT (n = 42) comparing vitamin D3 4,000 IU/d versus 600 IU/d added to standardized triple therapy (cetirizine, ranitidine, and montelukast): a 40% within-group USS score decrease occurred with high-dose vitamin D3, but the between-group difference was non-significant (p = 0.052), allergy medication use was unchanged, and no adverse events occurred. This design cannot isolate a specific synergy with montelukast.",
  "guidance_fr": "Aucun ajustement systématique lié à une interaction entre vitamine D3 et montélukast n'est identifié par la littérature clinique. Toute décision concernant le montélukast (médicament sur ordonnance) et l'opportunité d'une supplémentation en vitamine D3 doit être discutée avec votre médecin ou votre pharmacien, notamment pour vérifier le statut 25(OH)D et éviter les apports excessifs en calcium ou vitamine D. Indépendamment de la vitamine D3, le montélukast fait l'objet d'un encadré de mise en garde de la FDA (2020) sur des effets indésirables neuropsychiatriques : signalez rapidement au prescripteur tout trouble du sommeil, anxiété ou changement d'humeur.",
  "guidance_en": "No systematic adjustment for an interaction between vitamin D3 and montelukast is warranted based on current clinical literature. Decisions regarding montelukast (a prescription medication) and whether vitamin D3 supplementation is appropriate should be discussed with your physician or pharmacist, including checking baseline 25(OH)D status and avoiding excessive calcium or vitamin D intake. Independent of vitamin D3, montelukast carries a 2020 FDA boxed warning regarding serious neuropsychiatric events: promptly discuss any new sleep disturbances, anxiety, or mood changes with your prescribing clinician.",
  "pmids": [
    "36744416",
    "24507460",
    "36361588",
    "21838784",
    "28940478",
    "16670899",
    "22985909",
    "37758273"
  ],
  "refs": [
    {
      "label": "Williamson et al. 2023 — Cochrane Review: Vitamin D for asthma (20 RCTs, n=2,225)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/36744416/"
    },
    {
      "label": "Rorie et al. 2014 — RCT: Vitamin D3 add-on to cetirizine, ranitidine, and montelukast",
      "url": "https://pubmed.ncbi.nlm.nih.gov/24507460/"
    },
    {
      "label": "Karonen et al. 2012 — CYP2C8 vs CYP3A4 in montelukast pharmacokinetics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21838784/"
    },
    {
      "label": "Hirvensalo et al. 2018 — UGT1A3 role in montelukast pharmacokinetics",
      "url": "https://pubmed.ncbi.nlm.nih.gov/28940478/"
    },
    {
      "label": "Wang et al. 2013 — Interplay between vitamin D and CYP3A4",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22985909/"
    },
    {
      "label": "Lo et al. 2023 — Systematic review: montelukast neuropsychiatric events",
      "url": "https://pubmed.ncbi.nlm.nih.gov/37758273/"
    }
  ]
}
```