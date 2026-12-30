<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_clopidogrel_generic_plavix | type=interaction_evidence_audit | verdict=NEUTRAL | by=@MrZaow (gemini-pro) -->

### Clinical Verdict: **NEUTRAL** (Severity 1/4)

No clinically established pharmacokinetic or pharmacodynamic interaction exists between **vitamin D3 (cholecalciferol)** and **clopidogrel (generic Plavix)**. The FDA DailyMed Plavix label (June 2025) makes **zero mention** of vitamin D, cholecalciferol, ergocalciferol, or calcitriol. Routine vitamin D3 supplementation requires no clopidogrel dose adjustment or spacing, though any supplement change alongside a prescription antiplatelet should be reviewed with a physician or pharmacist.

### Pharmacokinetic Assessment (Esterases / CYP / VDR)

- **Clopidogrel activation (DailyMed SPL; CPIC 2022, PMID 35034351):** Esterases hydrolyze 85% of circulating metabolites into an inactive acid. Bioactivation depends primarily on **CYP2C19**, with secondary contributions from **CYP1A2, CYP2B6, and CYP3A**. Clinically relevant efficacy loss stems from CYP2C19 poor/intermediate metabolism or CYP2C19 inhibitors (e.g., omeprazole, esomeprazole), whereas strong CYP2C19 inducers (e.g., rifampin) increase active metabolite exposure.
- **Vitamin D3 and indirect CYP3A4 modulation:** Calcitriol binds VDR and can modulate CYP3A4 expression in humans:
  - **Schwartz 2009 (PMID 18754003, n=16):** Vitamin D 800 IU/day for 6 weeks lowered atorvastatin and active metabolite concentrations (p<0.001) while still lowering LDL- and total cholesterol (p<0.005).
  - **Tuey et al. 2022 (PMID 35678297, n=14 CKD, 5 controls):** Cholecalciferol repletion (up to 16 weeks) increased oral midazolam clearance in all 5 non-CKD controls (median +10.5 L/h, IQR 0.62–16.7 L/h), with no change in CKD.
- **Net PK relevance:** No human PK study evaluates cholecalciferol on clopidogrel active-metabolite exposure. Because CYP2C19 dominates activation and CYP3A induction would not mimic CYP2C19 blockade, a meaningful metabolic conflict is unsupported.

### Pharmacodynamic & Clinical Evidence

Human studies linking vitamin D to clopidogrel response are predominantly observational, confounded by comorbidities, and **inconsistent**:

- **Verdoia et al. 2016 (PMID 27540959, n=503 ACS/PCI DAPT):** Lower 25(OH)D quartiles correlated with ADP high-residual platelet reactivity (HRPR) overall (37.3% vs 20.2%, p=0.005; adj OR 1.23 [1.02–1.49], p=0.04); the clopidogrel subgroup trended borderline (adj OR 1.31 [0.99–1.75], p=0.06).
- **Lu et al. 2019 (PMID 30795966, n=230 stroke, ASA+clopidogrel):** Clopidogrel resistance (24.8%) correlated with lower 25(OH)D (8.96 ± 4.41 vs 13.9 ± 4.84 ng/mL, p=0.003; OR 0.832 [0.763–0.934], p=0.005).
- **Verdoia et al. 2019 (PMID 31176855, n=440 diabetic DAPT; 31 supplemented excluded):** Hypovitaminosis D predicted HRPR for newer ADP antagonists (ticagrelor/prasugrel, adj OR 3.12 [1.34–7.49], p=0.009) but **not** clopidogrel (p=0.85; adj OR 1.05 [0.49–2.24], p=0.89).
- **Aslanabadi et al. 2018 (PMID 28841229, n=99 elective PCI pilot RCT):** A single 300,000 IU oral vitamin D dose 12 h pre-PCI did not significantly reduce primary CK-MB (p=0.417) or cTnI (p=0.419) rises; minor secondary shifts in CK-MB delta (p=0.048) and hs-CRP (p=0.045) were exploratory.

Calling this pair **SYNERGY** would overstate confounded observational data without an outcome RCT on clopidogrel, whereas **CAUTION** would imply unsubstantiated direct harm.

### Practical Guidance (Physician/Pharmacist Discussion Only)

- Never alter or stop prescribed clopidogrel independently; discuss starting or adjusting vitamin D3 (especially high doses) with a physician or pharmacist.
- Review frequent co-medications: CYP2C19 inhibitors (e.g., omeprazole, esomeprazole), CYP3A4 statins such as atorvastatin (PMID 18754003), and calcium+vitamin D combinations with thiazide diuretics (hypercalcemia risk noted in Robien et al., PMID 23307906).
- Report unexpected bruising, bleeding, or hypercalcemia symptoms promptly to a clinician.

```json
{
  "id": "vitamin_d3_plus_clopidogrel_generic_plavix",
  "pair_a": "Vitamin D3",
  "pair_b": "Clopidogrel (generic Plavix)",
  "interaction_type": "NEUTRAL",
  "severity": 1,
  "name_fr": "Vitamine D3 + Clopidogrel (générique Plavix)",
  "name_en": "Vitamin D3 + Clopidogrel (generic Plavix)",
  "subtitle_fr": "Aucune interaction clinique directe démontrée ; données observationnelles sur le statut en 25(OH)D et signal CYP3A4 indirect",
  "subtitle_en": "No proven direct clinical interaction; mixed observational 25(OH)D data and indirect CYP3A4 signal",
  "verdict_fr": "Association classée NEUTRE (sévérité 1/4) : ni le RCP/étiquetage FDA du clopidogrel (Plavix) ni les synthèses pharmacologiques ne signalent d'interaction clinique directe entre la vitamine D3 (cholécalciférol) et le clopidogrel. Les deux molécules ne partagent pas d'inhibition CYP2C19 et aucun essai humain ne démontre de sur-risque hémorragique lors de leur co-administration. À l'inverse, bien qu'une hypovitaminose D soit parfois associée à une réactivité plaquettaire résiduelle élevée dans des études observationnelles, aucune preuve randomisée ne confirme de synergie thérapeutique de la supplémentation sur l'efficacité du clopidogrel. Toute décision sur le traitement ou la supplémentation relève d'un échange avec le médecin ou le pharmacien.",
  "verdict_en": "Classified as NEUTRAL (severity 1/4): neither the FDA Plavix (clopidogrel) label nor clinical pharmacology reviews identify a direct drug-drug interaction between vitamin D3 (cholecalciferol) and clopidogrel. Vitamin D3 does not inhibit CYP2C19, and no human trial demonstrates excess bleeding risk from co-administration. Conversely, although observational studies link low serum 25(OH)D status to higher residual platelet reactivity on dual antiplatelet therapy, no randomized trial proves that vitamin D3 supplementation synergistically enhances clopidogrel efficacy or prevents thrombotic events. Because clopidogrel is a prescription antiplatelet, any supplement decision should be reviewed with a physician or pharmacist.",
  "mechanism_fr": "Le clopidogrel est un promédicament : environ 85 % des métabolites circulants sont hydrolysés en acide inactif par des estérases, tandis que l'activation antiplaquettaire repose principalement sur le CYP2C19, avec une contribution secondaire des CYP1A2, CYP2B6 et CYP3A (étiquetage FDA DailyMed ; recommandation CPIC 2022). La vitamine D3 est hydroxylée en 25(OH)D puis en 1,25(OH)2D (calcitriol), qui se lie au récepteur VDR. Sur le plan théorique, le VDR peut moduler l'expression du CYP3A4 : des études humaines montrent une clairance accrue de substrats sondes du CYP3A4 après réplétion (atorvastatine ; midazolam oral chez des témoins sans maladie rénale). Même s'il existait une induction CYP3A mineure, elle n'est pas documentée avec le clopidogrel et diffère du blocage CYP2C19 redouté. Sur le plan pharmacodynamique, aucun effet antiplaquettaire additif hémorragique n'est démontré chez l'humain.",
  "mechanism_en": "Clopidogrel is a prodrug: esterases hydrolyze it into an inactive carboxylic acid derivative (85% of circulating metabolites), whereas bioactivation into the active antiplatelet thiol relies primarily on CYP2C19 with secondary contributions from CYP1A2, CYP2B6, and CYP3A (FDA DailyMed label; 2022 CPIC guideline). Vitamin D3 is activated via hydroxylation to 25(OH)D and 1,25(OH)2D (calcitriol), which activates the vitamin D receptor (VDR). Theoretically, VDR signaling can induce CYP3A4: human probe studies report lower atorvastatin concentrations and higher oral midazolam clearance (in non-CKD controls) after cholecalciferol repletion. However, any modest CYP3A modulation remains unproven for clopidogrel pharmacokinetics and is distinct from clinically important CYP2C19 inhibition. No additive antiplatelet or clinically verified bleeding interaction is established.",
  "clinical_evidence_fr": "Aucune étude pharmacocinétique humaine ni aucun essai randomisé n'a mesuré directement l'impact de la vitamine D3 sur l'exposition au métabolite actif du clopidogrel ou sur les saignements. Les données directes sont surtout observationnelles et contrastées : chez 503 patients sous bithérapie antiplaquettaire (aspirine + clopidogrel ou ticagrélor), une 25(OH)D basse était liée à davantage d'hyperréactivité plaquettaire globale (OR ajusté 1,23 ; p = 0,04), mais en limite de significativité sous clopidogrel (OR 1,31 ; p = 0,06). Chez 230 AVC ischémiques sous aspirine + clopidogrel, la 25(OH)D était plus basse en cas de résistance (8,96 vs 13,9 ng/mL ; p = 0,003). À l'opposé, chez 440 patients diabétiques, l'association n'était pas retrouvée sous clopidogrel (OR 1,05 ; p = 0,89). Un essai pilote (n = 99, 300 000 UI pré-angioplastie) n'a pas réduit les biomarqueurs myocardiques primaires.",
  "clinical_evidence_en": "No dedicated human pharmacokinetic study or randomized trial has directly tested vitamin D3 effects on clopidogrel active-metabolite exposure or bleeding events. Existing clopidogrel-specific data are observational and inconsistent: in 503 patients on dual antiplatelet therapy, lower 25(OH)D quartiles correlated with overall ADP high-residual platelet reactivity (adjusted OR 1.23, p=0.04), with a borderline clopidogrel subgroup trend (adjusted OR 1.31, p=0.06). In 230 ischemic stroke patients on aspirin plus clopidogrel, 25(OH)D was lower in clopidogrel-resistant cases (8.96 vs 13.9 ng/mL, p=0.003). Conversely, in 440 diabetic patients on DAPT, no clopidogrel-specific link was observed (adjusted OR 1.05, p=0.89). A pilot elective-PCI RCT (n=99, single 300,000 IU oral dose) showed no significant reduction in primary CK-MB or cTnI endpoints.",
  "guidance_fr": "Aucun ajustement systématique ni espacement de prise spécifique n'est recommandé par l'étiquetage officiel entre une supplémentation standard en vitamine D3 et le clopidogrel. Toutefois, le clopidogrel étant un antiplaquettaire sur prescription, toute introduction, modification ou forte dose de vitamine D3 doit être discutée avec le médecin prescripteur ou le pharmacien (sans jamais modifier soi-même le clopidogrel). L'entretien médical est particulièrement utile pour vérifier les traitements associés fréquents en cardiologie — notamment les inhibiteurs du CYP2C19 (oméprazole, ésoméprazole), les statines métabolisées par le CYP3A4 comme l'atorvastatine, ou les associations calcium + vitamine D avec des diurétiques thiazidiques (risque d'hypercalcémie) — et signaler tout saignement ou ecchymose inhabituel.",
  "guidance_en": "Official labeling requires no routine dose adjustment or dosing separation between standard vitamin D3 supplementation and clopidogrel. Because clopidogrel is a prescription antiplatelet agent, discuss initiating, stopping, or using high-dose vitamin D3 with the prescribing physician or pharmacist, and never alter clopidogrel therapy independently. Pharmacist or physician review is especially valuable to assess common cardiovascular co-medications—such as CYP2C19 inhibitors (e.g., omeprazole, esomeprazole), CYP3A4-metabolized statins like atorvastatin (concentrations lowered by vitamin D in a small human study), or combined calcium/vitamin D products taken with thiazide diuretics (hypercalcemia risk)—and to evaluate any unexpected bruising or bleeding.",
  "pmids": [
    "35034351",
    "27540959",
    "30795966",
    "31176855",
    "28841229",
    "18754003",
    "35678297",
    "23307906"
  ],
  "refs": [
    {
      "label": "DailyMed FDA Label: Plavix (clopidogrel), Sanofi-Aventis (2025)",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227"
    },
    {
      "label": "CPIC 2022 Guideline: CYP2C19 Genotype and Clopidogrel (PMID 35034351)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35034351/"
    },
    {
      "label": "Verdoia et al., Platelets 2016: Vitamin D and HRPR on DAPT (PMID 27540959)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/27540959/"
    },
    {
      "label": "Lu et al., J Stroke Cerebrovasc Dis 2019: Vitamin D & Clopidogrel Resistance (PMID 30795966)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30795966/"
    },
    {
      "label": "Verdoia et al., Vascul Pharmacol 2019: Diabetic DAPT Cohort (PMID 31176855)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31176855/"
    },
    {
      "label": "Tuey et al., J Clin Pharmacol 2022: Cholecalciferol & Oral Midazolam PK (PMID 35678297)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/35678297/"
    }
  ]
}
```