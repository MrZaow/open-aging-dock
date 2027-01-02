<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_d_cycloserine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Vitamin D3 + D-Cycloserine

**Classification:** `NEUTRAL` | **Severity:** `1/4` (No established direct interaction at standard nutritional doses) | **Type:** OTC × Rx

### 1. Executive Summary
A targeted PubMed and label review found **no direct human clinical trial, pharmacokinetic study, or case report** showing an interaction between cholecalciferol (vitamin D3) and D-cycloserine. Absorption, metabolism, and elimination pathways do not meaningfully overlap at standard intakes. Two clinical caveats matter: (1) avoiding confusion with **cyclosporine** (immunosuppressant) and **vitamin B6/pyridoxine**, and (2) avoiding unmonitored vitamin D3 megadoses because hypercalcemic renal injury could theoretically slow D-cycloserine renal elimination.

### 2. Pharmacokinetic Evaluation (PK)
- **Absorption & Chelation:** Cholecalciferol is lipophilic (fat-assisted chylomicron absorption). D-cycloserine is a hydrophilic D-alanine analog (~70–90% oral bioavailability, negligible protein binding). No luminal chelation or absorption interference is expected.
- **Hepatic Metabolism (CYP/UGT/P-gp):** Vitamin D3 is activated by hepatic **CYP2R1** (secondary CYP27A1/CYP3A4) and renal **CYP27B1**, and catabolized by **CYP24A1** (Christakos et al., PMID `26681795`; Saponaro et al., PMID `32911795`). D-cycloserine undergoes minimal hepatic metabolism and is neither a major substrate nor a clinically relevant inhibitor/inducer of CYP3A4 or P-gp.
- **Renal Clearance:** D-cycloserine is excreted mainly unchanged via glomerular filtration (~65–70% within 72h); severe renal impairment is a labeling contraindication. Severe **vitamin D toxicity** (hypervitaminosis D; 25(OH)D >100 ng/mL / 250 nmol/L) causes hypercalcemia and secondary renal injury, which could theoretically reduce D-cycloserine clearance and raise neurotoxicity risk (Deshpande et al., PMID `30496460`).

### 3. Pharmacodynamic & Indirect Considerations (PD)
- **No Direct Toxicity Overlap:** Standard vitamin D3 doses show no established bleeding, serotonergic, QT-prolonging, hepatotoxic, or direct CNS synergy/antagonism with D-cycloserine.
- **TB Context & Weak Subgroup Signal:** In multidrug-resistant TB (MDR-TB), D-cycloserine is combined with other antimicrobials, while vitamin D3 has been studied as host-directed adjunct. In a double-blind RCT (n=199 randomized; n=192 culture-confirmed analyzed; Tukvadze et al., PMID `26399865`), high-dose vitamin D3 corrected deficiency without excess hypercalcemia but did **not** speed culture conversion (HR 0.86; 95% CI 0.63–1.18; p=0.33). A 2019 meta-analysis (5 RCTs, n=1,126; Zhang et al., PMID `31833904`) found null overall effects with a small MDR-TB subgroup signal (RR 2.40; 95% CI 1.11–5.18; p=0.03). A 2026 umbrella review (9 systematic reviews, 16 unique RCTs, CCA 37.5%; hypercalcemia <2%; Ballena-Caicedo et al., PMID `42389475`) concluded that evidence does not support routine adjunctive vitamin D3 in unselected TB; MDR-TB subgroup signals remain hypothesis-generating rather than proven synergy.
- **Neuropsychiatric Safety Context:** In a prospective MDR-TB cohort on terizidone, a structural cycloserine analogue (n=144; Court et al., PMID `33684562`), 38% developed neuropsychiatric toxicity (35% neuropathy, 10% depression, 8% psychosis). Incident neuropathy tracked lower cycloserine clearance (aHR 0.34; p=0.03) and higher pyridoxine doses (200 vs 150 mg/day; aHR 2.79; p=0.01).
- **Direct PubMed Pair Check:** The sole PubMed hit matching both terms (Minichino et al., PMID `32295752`) is a schizophrenia meta-analysis of 28 RCTs evaluating D-cycloserine (10 trials; null effect, SMD -0.16; p=0.20) and probiotics plus vitamin D (1 trial) *separately*, confirming no direct co-administration interaction data.

### 4. Practical Guidance (Physician/Pharmacist Discussion Only)
Because D-cycloserine is a narrow-therapeutic-index prescription agent, **all supplement decisions require review with the prescribing physician or pharmacist** (no personal dosing advice):
1. Verify exact drug name (**D-cycloserine** vs **cyclosporine**) and supplement (**vitamin D3** vs **vitamin B6/pyridoxine**).
2. Avoid unmonitored vitamin D3 intake above the adult NIH/FNB tolerable upper intake level (**4,000 IU / 100 mcg/day**) unless prescribed and monitored medically.
3. Ask whether serum 25(OH)D, calcium, and renal function monitoring is appropriate during D-cycloserine therapy.
4. Seek urgent clinical review for neuropathy, confusion, depression, psychosis, or seizures.

```json
{
  "id": "vitamin_d3_plus_d_cycloserine",
  "pair_a": "Vitamin D3",
  "pair_b": "D-Cycloserine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + D-Cyclosérine",
  "name_en": "Vitamin D3 + D-Cycloserine",
  "subtitle_fr": "Aucune interaction directe établie aux doses usuelles ; prudence indirecte face aux surdosages en vitamine D et à la confusion avec la cyclosporine",
  "subtitle_en": "No established direct interaction at standard doses; indirect caution for vitamin D excess and cyclosporine nomenclature confusion",
  "verdict_fr": "Neutre aux apports standards : aucune interaction pharmacocinétique ou pharmacodynamique directe cliniquement significative n'est documentée chez l'humain entre le cholécalciférol (vitamine D3) et la D-cyclosérine. Les signaux exploratoires de la vitamine D dans la tuberculose multirésistante restent générateurs d'hypothèses et ne démontrent pas de synergie spécifique avec la D-cyclosérine. La co-administration éventuelle s'évalue avec le médecin ou le pharmacien.",
  "verdict_en": "Neutral at standard intakes: no clinically significant direct pharmacokinetic or pharmacodynamic interaction is documented in humans between cholecalciferol (vitamin D3) and D-cycloserine. Exploratory vitamin D signals in multidrug-resistant tuberculosis remain hypothesis-generating and do not establish a specific synergy with D-cycloserine. Any concurrent use should be reviewed with the prescribing physician or pharmacist.",
  "mechanism_fr": "Les voies métaboliques divergent nettement. Le cholécalciférol est lipophile, activé via CYP2R1 (et de façon accessoire CYP27A1/CYP3A4) puis CYP27B1 rénale, et catabolisé par CYP24A1. La D-cyclosérine, petit analogue hydrophile de la D-alanine à faible liaison protéique, est surtout éliminée inchangée par le rein et ne dépend ni n'inhibe significativement le CYP3A4. Aucune chélation intestinale ni compétition enzymatique directe n'est donc attendue. Sur le plan pharmacodynamique, aucun antagonisme direct n'est établi. En revanche, un excès prolongé de vitamine D3 peut causer hypercalcémie et atteinte rénale secondaire, susceptibles de réduire la clairance rénale de la D-cyclosérine et d'accroître sa neurotoxicité (marge étroite). Ne pas confondre D-cyclosérine et cyclosporine (substrat CYP3A4/P-gp), ni vitamine D3 et vitamine B6 (pyridoxine).",
  "mechanism_en": "Their metabolic pathways diverge sharply. Cholecalciferol is lipophilic, activated via hepatic CYP2R1 (with minor CYP27A1/CYP3A4 contribution) and renal CYP27B1, and catabolized by CYP24A1. D-cycloserine, a small hydrophilic D-alanine analog with negligible protein binding, is predominantly excreted unchanged renally and does not rely on or clinically inhibit CYP3A4. Thus, neither luminal chelation nor direct CYP competition is expected. Pharmacodynamically, no direct antagonism or toxicity overlap is established at standard vitamin D3 intakes. However, sustained excess vitamin D3 can induce hypercalcemia and secondary renal impairment, which could theoretically reduce D-cycloserine renal clearance and raise its dose-dependent neurotoxicity risk given its narrow therapeutic index. Do not confuse D-cycloserine with cyclosporine (a CYP3A4/P-gp substrate) or vitamin D3 with vitamin B6 (pyridoxine).",
  "clinical_evidence_fr": "Aucun essai ni cas clinique n'évalue directement une interaction vitamine D3 × D-cyclosérine. L'unique résultat PubMed combinant les deux termes (PMID 32295752, 28 essais en schizophrénie) analyse séparément la D-cyclosérine (10 essais, SMD -0,16 ; p = 0,20) et probiotiques + vitamine D (1 essai). En tuberculose, la vitamine D3 adjuvante est globalement nulle dans un essai forte dose (n = 192 analysés ; HR 0,86 ; p = 0,33 ; PMID 26399865) et une revue parapluie de 9 revues (16 essais, CCA 37,5 % ; hypercalcémie < 2 % ; PMID 42389475). Un sous-groupe MDR-TB suggère un gain de conversion (RR 2,40 ; IC 95 % 1,11-5,18 ; PMID 31833904) sur de petits effectifs non spécifiques de la D-cyclosérine. Une cohorte térizidone (analogue de la cyclosérine, n = 144) lie les neuropathies à une clairance réduite (PMID 33684562).",
  "clinical_evidence_en": "No clinical trial or published case report directly evaluates a vitamin D3 × D-cycloserine drug interaction. The sole PubMed hit mentioning both terms (PMID 32295752, 28 schizophrenia RCTs) assessed D-cycloserine (10 trials; SMD -0.16; p = 0.20) and probiotics plus vitamin D (1 trial) separately. In tuberculosis, adjunctive vitamin D3 showed null primary outcomes in a high-dose RCT (n = 192 analyzed/199 randomized; HR 0.86; p = 0.33; PMID 26399865) and a 2026 umbrella review of 9 reviews (16 unique RCTs, CCA 37.5%; hypercalcemia <2%; PMID 42389475). An exploratory MDR-TB subgroup suggested higher culture conversion (RR 2.40; 95% CI 1.11-5.18; PMID 31833904) in small cohorts not specific to D-cycloserine. A prospective terizidone cohort (cycloserine analogue, n = 144) linked neuropathy to lower cycloserine clearance (PMID 33684562).",
  "guidance_fr": "La D-cyclosérine étant un médicament sur prescription à marge thérapeutique étroite, toute vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (aucun conseil posologique individuel). Les protocoles antituberculeux associent généralement la pyridoxine (vitamine B6), et non la vitamine D3, mais une dose élevée (200 vs 150 mg/j) était liée à plus de neuropathies sous térizidone (aHR 2,79 ; PMID 33684562). Vérifier aussi l'absence de confusion avec la cyclosporine. Éviter les mégadoses sans suivi (limite adulte FNB/NIH : 4 000 UI/j) et demander au clinicien si un suivi de la fonction rénale, de la calcémie ou du 25(OH)D est utile. Consulter sans délai en cas de neuropathie, confusion, dépression, psychose ou convulsions.",
  "guidance_en": "Because D-cycloserine is a narrow-therapeutic-index prescription medication, discuss any vitamin D3 supplementation with the prescribing physician or pharmacist (no personal dosing advice). TB guidelines routinely pair pyridoxine (vitamin B6)—not vitamin D3—with cycloserine, though higher pyridoxine doses (200 vs 150 mg/day) were associated with more neuropathy in a terizidone cohort (aHR 2.79; PMID 33684562). Confirm there is no name confusion with the immunosuppressant cyclosporine. Avoid unmonitored vitamin D3 exceeding the adult NIH/FNB tolerable upper intake level (4,000 IU / 100 mcg/day), and ask whether renal function, serum calcium, or 25(OH)D monitoring is warranted. Seek urgent review for new neuropathy, confusion, depression, psychosis, or seizures.",
  "pmids": [
    "30496460",
    "33684562",
    "42389475",
    "31833904",
    "26399865",
    "26681795",
    "32911795",
    "32295752"
  ],
  "refs": [
    {
      "label": "Deshpande et al., Clin Infect Dis 2018 (D-cycloserine PK/PD)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30496460/"
    },
    {
      "label": "Court et al., Int J Infect Dis 2021 (Cycloserine toxicity)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/33684562/"
    },
    {
      "label": "Ballena-Caicedo et al., 2026 (Vitamin D in TB umbrella review)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/42389475/"
    },
    {
      "label": "Zhang et al., Chin Med J 2019 (Vitamin D TB meta-analysis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31833904/"
    },
    {
      "label": "Christakos et al., Physiol Rev 2016 (Vitamin D metabolism)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/26681795/"
    },
    {
      "label": "NIH ODS — Vitamin D Fact Sheet for Health Professionals",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```