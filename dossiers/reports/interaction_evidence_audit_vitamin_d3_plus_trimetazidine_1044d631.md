<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_trimetazidine | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Pharmacology Audit: Vitamin D3 (Cholecalciferol) + Trimetazidine

**Classification:** `NEUTRAL` | **Severity:** `1 / 4` (no established direct clinical interaction)  
**Scope:** OTC micronutrient × Rx antianginal metabolic modulator (strictly physician/pharmacist discussion framing; no individual dosing advice).

#### 1. Direct Human Evidence
A targeted PubMed search yielded **no human clinical trials, pharmacokinetic interaction studies, or case reports** evaluating co-administration of vitamin D3 (cholecalciferol) with trimetazidine. The sole PubMed record co-mentioning both terms is a preclinical rat atherosclerosis study (PMID `30468686`, Zheng et al., *Med Sci Monit* 2018) in which a high-fat diet plus vitamin D injection was used experimentally to *induce* atherosclerotic lesions, and trimetazidine reduced aortic progression, foam cells, and reactive oxygen species (ROS). That model provides **no evidence** of clinical synergy or drug-supplement antagonism in humans.

#### 2. Pharmacokinetic Evaluation (CYP / Transporters / Renal / Absorption)
- **Trimetazidine (Rx):** In healthy volunteers given oral trimetazidine 80 mg/day for 4 days, LC-MS profiling showed **unchanged parent drug** as the major component in human plasma and urine, with 10 minor metabolites representing only 0.01% to 1.4% of the dose each (PMID `8868005`, Jackson et al., *Xenobiotica* 1996). Minimal hepatic biotransformation makes CYP450-mediated metabolic competition with vitamin D3 unlikely. Elimination is governed primarily by renal function and age: in a multiple-dose clinical trial (n = 73, PMID `32128844`, Nenchev et al., *Drug Dev Res* 2020), systemic exposure (AUC(0-tau),ss) rose significantly vs healthy adults aged 55–65 years in subjects aged >75 years (GMR 140.5%, 90% CI 115.9–170.3), moderate renal impairment even with once-daily dosing (213.0%, 90% CI 153.1–296.3), and severe non-dialysis renal impairment even with every-48-hour dosing (247.4%, 90% CI 197.8–309.6).
- **Vitamin D3 (cholecalciferol, OTC):** Fat-soluble secosteroid converted mainly by hepatic CYP2R1 to 25-hydroxyvitamin D [25(OH)D] and activated via CYP27B1 to 1,25(OH)2D3, with catabolism regulated by CYP24A1 (PMID `26681795`, Christakos et al., *Physiol Rev* 2016). No intestinal chelation or absorption competition with trimetazidine is documented.

#### 3. Pharmacodynamic Evaluation & Indirect Safety Considerations
- **Cardiovascular synergy absent:** Trimetazidine inhibits free fatty acid oxidation to favor glucose utilization without altering heart rate or blood pressure, though long-term mortality/morbidity RCT confirmation remains pending (PMID `31178223`, Marzilli et al., *Int J Cardiol* 2019). Meanwhile, the large VITAL trial (n = 25,871, NCT01169259, cholecalciferol 2,000 IU/day, median 5.3 years, PMID `30415629`, Manson et al., *N Engl J Med* 2019) found **no reduction in major cardiovascular events** (HR 0.97, 95% CI 0.85–1.12, P = 0.69) and no excess hypercalcemia or adverse events. Thus, additive cardiovascular synergy is unsupported.
- **Indirect renal/hypercalcemia nuance:** Excessive vitamin D intake (supraphysiological dosing) or impaired CYP24A1 degradation can induce hypercalcemia, hypercalciuria, nephrocalcinosis, or nephrolithiasis (PMID `27588937`, Tebben et al., *Endocr Rev* 2016). Because renal dysfunction markedly elevates trimetazidine exposure (PMID `32128844`), avoiding excessive vitamin D regimens and reviewing kidney function matters as part of general medical oversight rather than a direct drug-supplement interaction.
- **Independent Rx vigilance:** Trimetazidine itself can induce reversible, predominantly symmetrical akinetic-rigid/PIGD parkinsonism or unmask underlying Parkinson's disease (complete remission in 11/33 affected patients after withdrawal; normal DaTSCAN in reversible cases, PMID `30638818`, Pintér et al., *Parkinsonism Relat Disord* 2019). This risk is independent of vitamin D3.

#### 4. Practical Guidance (Physician/Pharmacist Framing)
No direct interaction prevents co-administration when both are clinically indicated. Because trimetazidine is a prescription cardiac agent with renal-dependent clearance and neurological contraindications, patients should discuss any vitamin D3 supplementation—especially high-dose regimens, concomitant calcium, chronic kidney disease, or granulomatous/stone history—with their prescribing physician or pharmacist. Report any new tremor, stiffness, or gait instability promptly to a clinician.

```json
{
  "id": "vitamin_d3_plus_trimetazidine",
  "pair_a": "Vitamin D3",
  "pair_b": "Trimetazidine",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Trimétazidine",
  "name_en": "Vitamin D3 + Trimetazidine",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; élimination rénale et métabolismes distincts.",
  "subtitle_en": "No established direct clinical interaction; distinct metabolic and renal clearance pathways.",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4). Aucune étude clinique humaine ni aucun cas documenté ne montre d'interaction pharmacocinétique ou pharmacodynamique directe entre la vitamine D3 (cholécalciférol) et la trimétazidine. Aucun bénéfice cardiovasculaire synergique n'est non plus établi chez l'humain. Comme la trimétazidine est un médicament de prescription à élimination rénale et aux contre-indications spécifiques, toute prise associée reste à valider avec le médecin ou le pharmacien.",
  "verdict_en": "Classified NEUTRAL (severity 1/4). No human clinical studies or documented case reports establish a direct pharmacokinetic or pharmacodynamic interaction between vitamin D3 (cholecalciferol) and trimetazidine. Likewise, no synergistic cardiovascular benefit is demonstrated in humans. Because trimetazidine is a prescription drug with renal-dependent clearance and specific contraindications, routine co-use should still be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Les voies de devenir de ces deux composés ne se recoupent pas de façon cliniquement significative. La trimétazidine est surtout retrouvée inchangée dans le plasma et les urines chez l'humain, avec seulement dix métabolites urinaires mineurs (0,01 % à 1,4 % de la dose), limitant fortement tout risque de compétition enzymatique CYP450. Son exposition augmente nettement avec l'âge (>75 ans) et l'insuffisance rénale. La vitamine D3 suit des hydroxylations via CYP2R1, CYP27B1 et une dégradation par CYP24A1. Aucune chélation digestive ni interférence d'absorption n'est décrite. Seul un excès massif de vitamine D peut induire hypercalcémie et atteinte rénale, impactant indirectement la clairance de la trimétazidine.",
  "mechanism_en": "Their disposition pathways do not meaningfully overlap. In humans, trimetazidine circulates and is excreted predominantly as unchanged parent drug, with ten minor urinary metabolites representing only 0.01% to 1.4% of dose each, making CYP450 metabolic competition unlikely. Systemic exposure depends mainly on age (>75 years) and renal function. Vitamin D3 undergoes CYP2R1 25-hydroxylation, CYP27B1 activation, and CYP24A1 catabolism, with no documented gut chelation or absorption interference with trimetazidine. Only excessive vitamin D exposure causes hypercalcemia or nephrocalcinosis that could indirectly affect renal drug clearance.",
  "clinical_evidence_fr": "Aucun essai clinique humain ni aucune étude d'interaction dédiée ne porte sur l'association vitamine D3 + trimétazidine. Le seul résultat PubMed réunissant les deux termes (PMID 30468686) est un modèle murin d'athérosclérose où une injection de vitamine D et un régime gras servent à induire les lésions, atténuées par la trimétazidine : cela ne démontre aucune synergie humaine. Chez l'humain, l'exposition à la trimétazidine augmente de 2,13× (insuffisance rénale modérée) et 2,47× (sévère) malgré des prises espacées (PMID 32128844), tandis que VITAL (n=25 871, 2 000 UI/j de D3, PMID 30415629) ne montre aucun gain cardiovasculaire majeur (HR 0,97 ; IC95 % 0,85–1,12 ; P=0,69) ni excès d'hypercalcémie.",
  "clinical_evidence_en": "No human clinical trials or dedicated interaction studies evaluate combined vitamin D3 and trimetazidine. The sole PubMed record mentioning both terms (PMID 30468686) is a rat atherosclerosis model where high-fat diet plus vitamin D injection induces lesions that trimetazidine attenuates; it does not demonstrate human synergy. Human PK data show trimetazidine AUC(0-tau),ss rising 2.13-fold in moderate and 2.47-fold in severe renal impairment despite reduced dosing frequency (PMID 32128844), while VITAL (n=25,871, cholecalciferol 2,000 IU/day, PMID 30415629) showed no major CV benefit (HR 0.97; 95% CI 0.85–1.12; P=0.69) or excess hypercalcemia.",
  "guidance_fr": "Parlez systématiquement de tout complément en vitamine D3 à votre médecin prescripteur ou votre pharmacien avant ajout ou modification, en particulier si vous prenez de la trimétazidine sur ordonnance. Une surveillance médicale est utile en cas de fortes doses de vitamine D, d'association au calcium, d'insuffisance rénale, de lithiase ou de pathologie granulomateuse exposant à l'hypercalcémie. Ne modifiez jamais votre traitement cardiaque seul et signalez rapidement tout symptôme neurologique nouveau (raideur, tremblement, troubles de la marche) lié au profil propre de la trimétazidine.",
  "guidance_en": "Always discuss adding or changing vitamin D3 supplementation with your prescribing physician or pharmacist when taking prescription trimetazidine. Medical review is particularly important with high-dose vitamin D, concomitant calcium, chronic kidney disease, kidney stones, or granulomatous disorders that increase hypercalcemia risk. Never adjust your prescribed cardiac therapy on your own, and promptly report any new stiffness, tremor, or gait instability, which reflects trimetazidine's own neurological safety profile rather than a vitamin D3 interaction.",
  "pmids": [
    "30468686",
    "8868005",
    "32128844",
    "31178223",
    "30638818",
    "26681795",
    "30415629",
    "27588937"
  ],
  "refs": [
    {
      "label": "Zheng et al. 2018 - Trimetazidine rat atherosclerosis model (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30468686/"
    },
    {
      "label": "Jackson et al. 1996 - Human trimetazidine urinary metabolites (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/8868005/"
    },
    {
      "label": "Nenchev et al. 2020 - Trimetazidine PK in age/renal impairment (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/32128844/"
    },
    {
      "label": "Manson et al. 2019 - VITAL vitamin D3 CV outcomes RCT (PubMed)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30415629/"
    },
    {
      "label": "PubChem Compound Summary - Trimetazidine",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Trimetazidine"
    },
    {
      "label": "PubChem Compound Summary - Cholecalciferol (Vitamin D3)",
      "url": "https://pubchem.ncbi.nlm.nih.gov/compound/Cholecalciferol"
    }
  ]
}
```