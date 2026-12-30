<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_cilostazol | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Evidence Audit: Vitamin D3 + Cilostazol (OTC×Rx)

### Classification
- **Verdict / Interaction Type:** `CAUTION`
- **Severity:** `1 / 4` (mild / theoretical pharmacokinetic precaution; no established clinical contraindication)
- **Direction of Evidence:** Indirect mechanistic and substrate-extrapolated human evidence; zero dedicated human drug–nutrient interaction trials testing supplemental cholecalciferol with cilostazol.

### 1. Pharmacokinetic Assessment
- **Cilostazol clearance:** Cilostazol is extensively metabolized in the liver primarily by **CYP3A4**, with major contributions from **CYP2C19** and **CYP3A5**, producing active metabolites OPC-13015 and OPC-13213 (Abbas et al., 2000, PMID 10889516; Lee et al., 2018, PMID 30039199). In DailyMed/FDA prescribing information, strong/moderate CYP3A4 inhibitors (e.g., ketoconazole, erythromycin, diltiazem, grapefruit juice) and CYP2C19 inhibitors (e.g., omeprazole) warrant prescriber consideration of reducing cilostazol to 50 mg twice daily; **vitamin D3 is not listed as an interacting or contraindicated agent**.
- **Vitamin D3 & CYP3A4 induction (theoretical):** In primary human hepatocytes, 1α,25-dihydroxyvitamin D3 binds the vitamin D receptor (VDR) and transcriptionally upregulates **CYP3A4** (and to a lesser extent CYP2B6 and CYP2C9) via responsive elements overlapping PXR/CAR motifs (Drocourt et al., 2002, PMID 11991950). Human observational/genomic data link VDR polymorphisms and seasonal UV/vitamin D shifts to intestinal CYP3A4 mRNA and oral **midazolam** exposure (Thirumaran et al., 2012, PMID 22484315). In a small clinical study of atorvastatin-treated patients (Schwartz, 2009, PMID 18754003; n=16), vitamin D 800 IU/day for 6 weeks significantly lowered plasma atorvastatin and active metabolite concentrations (p<0.001), consistent with CYP3A4 induction.
- **Shared catabolic pathway & transporters:** A gain-of-function CYP3A4 mutation (c.902T>C, p.I301T) accelerates 1,25-dihydroxyvitamin D inactivation and causes vitamin D-dependent rickets type 3 (*J Clin Invest*, 2018, PMID 29461981), confirming CYP3A4 as a shared enzymatic node. Regarding P-gp, rat/cell transport experiments indicate limited influence on cilostazol's high-permeability small-intestinal absorption (no evidence of clinically significant P-gp conflict).

### 2. Direct Clinical Literature
- A targeted PubMed search returned **one clinical trial mentioning both terms**: Hong et al. (2019, *Heart Vessels*, PMID 31056733), a 36-month open-label RCT comparing cilostazol (200 mg/day) versus aspirin (100 mg/day) in 415 patients with type 2 diabetes without macrovascular complications. As a secondary finding, cilostazol was associated with higher **25-hydroxyvitamin D** (p=0.001) and HDL-cholesterol (p=0.039) relative to aspirin. Because supplemental vitamin D3 was not administered as a study intervention and no causal mechanism was established, this finding does **not** prove therapeutic synergy between Vitamin D3 supplementation and cilostazol.
- The systematic review by Robien et al. (2013, *Nutr Clin Pract*, PMID 23307906; 109 included reports) highlighted reduced atorvastatin concentrations with concurrent vitamin D supplementation and concluded that larger, higher-quality studies are required—especially for **CYP3A4-metabolized drugs**.

### 3. Pharmacodynamic & Safety Considerations
- No direct additive antiplatelet/bleeding, serotonergic, hepatic, or renal toxicity interaction is documented between routine Vitamin D3 supplementation and cilostazol.
- Excess Vitamin D3 intake above the adult tolerable upper intake level established by both **EFSA and NIH ODS** (**100 µg / 4,000 IU per day** from all sources) increases risks of hypercalciuria and hypercalcemia, which is undesirable in patients receiving prescription cardiovascular therapy.
- Label safety reminder unrelated to vitamin D3: cilostazol carries a boxed contraindication in **heart failure of any severity** and requires physician/pharmacist review for concurrent CYP3A4/CYP2C19 inhibitors.

### 4. Clinical Framing (Physician/Pharmacist Discussion Only)
- Do **not** provide personalized dosing changes for either cilostazol or Vitamin D3. Current data do not justify discontinuing vitamin D3 or altering cilostazol pre-emptively, but patients taking cilostazol should disclose any vitamin D3 supplementation (especially prolonged high-dose regimens) to their prescribing physician or pharmacist. If vitamin D3 dosing changes substantially, clinicians may monitor stability of symptom control (e.g., walking distance in intermittent claudication) during routine follow-up.

```json
{
  "id": "vitamin_d3_plus_cilostazol",
  "pair_a": "Vitamin D3",
  "pair_b": "Cilostazol",
  "interaction_type": "CAUTION",
  "severity": 1,
  "name_fr": "Vitamine D3 + Cilostazol",
  "name_en": "Vitamin D3 + Cilostazol",
  "subtitle_fr": "Aucune contre-indication établie ; signal théorique d'induction du CYP3A4 via VDR justifiant un avis médical.",
  "subtitle_en": "No established contraindication; theoretical VDR-mediated CYP3A4 induction warrants clinician awareness.",
  "verdict_fr": "Prudence légère (niveau 1/4, interaction théorique). Aucune étude clinique humaine n'a évalué l'association directe vitamine D3 + cilostazol et les notices officielles ne signalent pas de contre-indication ni d'ajustement posologique requis avec la vitamine D3. Néanmoins, la vitamine D active pouvant induire le CYP3A4 (voie métabolique majeure du cilostazol), une baisse modeste de l'exposition au cilostazol reste théoriquement envisageable, surtout à fortes doses prolongées. Toute association doit être discutée avec le médecin ou le pharmacien.",
  "verdict_en": "Mild caution (severity 1/4, theoretical interaction). No human clinical trial has directly evaluated supplemental vitamin D3 coadministered with cilostazol, and official prescribing information lists no contraindication or dose-adjustment requirement for vitamin D3. However, because active vitamin D can transcriptionally induce CYP3A4—a primary metabolic pathway for cilostazol—a modest reduction in cilostazol exposure remains theoretically plausible, especially with prolonged high-dose use. Discuss any combination with a physician or pharmacist.",
  "mechanism_fr": "Le cilostazol est largement métabolisé au niveau hépatique par le CYP3A4 (voie prédominante), le CYP2C19 et le CYP3A5 en métabolites actifs (OPC-13015 et OPC-13213). Le métabolite actif de la vitamine D3 (1α,25-dihydroxyvitamine D3) active le récepteur VDR et stimule in vitro la transcription du CYP3A4 (et plus faiblement CYP2B6/CYP2C9) dans les hépatocytes et entérocytes humains, ce qui pourrait accélérer la clairance de substrats du CYP3A4. Le CYP3A4 participe aussi au catabolisme de la vitamine D, créant un carrefour enzymatique partagé. L'influence de la P-gp sur l'absorption intestinale du cilostazol est jugée limitée. Aucun risque hémorragique additif ou pharmacodynamique direct n'est démontré aux apports usuels.",
  "mechanism_en": "Cilostazol undergoes extensive hepatic metabolism primarily via CYP3A4, along with CYP2C19 and CYP3A5, forming active metabolites (OPC-13015 and OPC-13213). Active vitamin D3 (1α,25-dihydroxyvitamin D3) activates the vitamin D receptor (VDR) and transcriptionally upregulates CYP3A4 (and modestly CYP2B6/CYP2C9) in human hepatocytes and enterocytes, which could theoretically increase clearance of CYP3A4 substrates. CYP3A4 also participates in vitamin D metabolite inactivation, representing a shared metabolic node. P-glycoprotein appears to have limited impact on cilostazol's high-permeability intestinal absorption, and no direct additive bleeding or pharmacodynamic hazard is established at routine vitamin D3 intakes.",
  "clinical_evidence_fr": "Aucune étude pharmacocinétique humaine dédiée n'a testé la vitamine D3 avec le cilostazol. La seule étude clinique mentionnant les deux (Hong et al., 2019, Heart Vessels, n=415 diabétiques de type 2, cilostazol 200 mg/j vs aspirine 100 mg/j sur 36 mois) a observé, en critère secondaire, une hausse de la 25(OH)D sous cilostazol (p=0,001), sans co-administration de vitamine D3 ni mécanisme démontré : cela ne prouve pas de synergie thérapeutique. En revanche, une étude clinique sur l'atorvastatine, substrat du CYP3A4 (Schwartz, 2009, n=16, 800 UI/j pendant 6 semaines), a montré des concentrations plasmatiques réduites (p<0,001), et des données humaines relient polymorphisme VDR et variations saisonnières au CYP3A4 intestinal et au midazolam (Thirumaran et al., 2012). La revue systématique de Robien et al. (2013) conclut à la nécessité d'essais dédiés sur les substrats du CYP3A4.",
  "clinical_evidence_en": "No dedicated human pharmacokinetic study has evaluated vitamin D3 supplementation combined with cilostazol. The sole clinical trial referencing both (Hong et al., 2019, Heart Vessels; n=415 adults with type 2 diabetes, cilostazol 200 mg/day vs aspirin 100 mg/day for 36 months) noted higher 25(OH)D levels with cilostazol as a secondary finding (p=0.001), without testing supplemental vitamin D3 or proving causality—so it does not establish clinical synergy. Indirect human evidence shows vitamin D (800 IU/day for 6 weeks; Schwartz, 2009, n=16) lowered plasma atorvastatin and active metabolite concentrations (p<0.001), while VDR variants and season associate with intestinal CYP3A4 and oral midazolam exposure (Thirumaran et al., 2012). Robien et al. (2013) concluded stronger trials are needed for CYP3A4 substrates.",
  "guidance_fr": "Aucun arrêt ni ajustement automatique n'est préconisé sur la base des données actuelles, mais toute supplémentation en vitamine D3 doit être signalée et discutée avec le médecin prescripteur ou le pharmacien (sans automédication à forte dose au-delà de la limite supérieure adulte EFSA/NIH de 100 µg ou 4 000 UI/j, exposant à hypercalcémie/hypercalciurie). Si une vitamine D3 est instaurée ou fortement augmentée, surveiller en consultation l'efficacité clinique du cilostazol (par ex. périmètre de marche dans la claudication intermittente). Ne jamais modifier la dose de cilostazol sans avis médical. Rappel de sécurité : le cilostazol est contre-indiqué en cas d'insuffisance cardiaque et requiert une réévaluation médicale en cas d'inhibiteurs du CYP3A4/CYP2C19.",
  "guidance_en": "Current evidence does not support stopping vitamin D3 or pre-emptively altering cilostazol, but any vitamin D3 supplementation should be reviewed with the prescribing physician or pharmacist. Avoid unsupervised megadosing above the EFSA/NIH adult tolerable upper intake level (100 mcg / 4,000 IU/day) due to hypercalciuria/hypercalcemia risk. When starting or substantially increasing vitamin D3, clinicians may monitor whether cilostazol symptom control (e.g., walking distance in intermittent claudication) remains stable. Never alter prescription cilostazol dosing without medical guidance. Key drug label reminder: cilostazol is contraindicated in heart failure of any severity and requires prescriber review with CYP3A4/CYP2C19 inhibitors.",
  "pmids": [
    "31056733",
    "10889516",
    "30039199",
    "18754003",
    "23307906",
    "22484315",
    "11991950",
    "29461981"
  ],
  "refs": [
    {
      "label": "Hong et al. (2019), Heart Vessels — Cilostazol vs aspirin RCT (25-OH-D secondary finding)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31056733/"
    },
    {
      "label": "Schwartz (2009), Clin Pharmacol Ther — Vitamin D and atorvastatin (CYP3A4 substrate)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/18754003/"
    },
    {
      "label": "Robien et al. (2013), Nutr Clin Pract — Drug-vitamin D interactions systematic review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/23307906/"
    },
    {
      "label": "Lee et al. (2018), Eur J Clin Pharmacol — CYP2C19/CYP3A5 and cilostazol PK",
      "url": "https://pubmed.ncbi.nlm.nih.gov/30039199/"
    },
    {
      "label": "Thirumaran et al. (2012), Biochem Pharmacol — VDR, season, intestinal CYP3A4, midazolam",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22484315/"
    },
    {
      "label": "DailyMed / FDA — Cilostazol 100 mg tablet prescribing information",
      "url": "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=50fc64ac-7eb3-4bab-8de2-83cd5404d169"
    }
  ]
}
```