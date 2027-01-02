<!-- task_key=interaction_evidence_audit:creatine_monohydrate_plus_methylphenidate_apathy_in_alzheimer_di | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Clinical Pharmacology Audit: Creatine Monohydrate + Methylphenidate (Apathy in Alzheimer Disease)

**Classification:** `CAUTION` (Severity **2 / 4** — Mild-to-moderate indirect clinical caution; no established direct DDI or contraindication)

### 1. Direct Combination Evidence
A live NCBI PubMed search (`creatine` AND `methylphenidate`) returned **zero human clinical trials, pharmacokinetic drug-drug interaction studies, or clinical case reports** assessing co-administration in Alzheimer disease (AD) or other populations. Preclinical overlap is limited to a single rat study reporting increased brain creatine kinase (CK) activity across prefrontal cortex, hippocampus, striatum, and cerebral cortex after acute or 28-day methylphenidate dosing (PMID 18938183), which reflects cellular energy-demand adaptation rather than demonstrated clinical synergy.

### 2. Pharmacokinetic (PK) Assessment
- **Methylphenidate clearance:** Undergoes rapid, extensive hepatic de-esterification predominantly by **carboxylesterase 1 (CES1)** to pharmacologically inactive ritalinic acid, with minimal cytochrome P450 metabolism. A comprehensive CES1 review confirms ethanol as the primary nongenetic clinical inhibitor and `G143E` (`rs71647871`) as the key loss-of-function genetic variant (PMID 31871135).
- **Creatine monohydrate disposition:** Absorbed orally, distributed via the creatine transporter `SLC6A8`, and slowly non-enzymatically converted to creatinine for renal excretion. It is not known to meaningfully inhibit or induce CES1, CYP450 isoforms, UGTs, or P-gp, nor to chelate methylphenidate in the gut.
- **Conclusion:** Direct PK interaction risk is **very low / unlikely**.

### 3. Separate Human Clinical Evidence
- **Methylphenidate for apathy in AD:**
  - *ADMET 2* (Phase 3 multicenter RCT, n=200, 6 months, 10 mg twice daily; median age 76 y; PMID 34570180): Statistically significant NPI apathy reduction vs placebo (mean difference −1.25; 95% CI −2.03 to −0.47; P=0.002; HR for no apathy symptoms 2.16, P=0.01). ADCS-CGIC improvement showed OR 1.90 (P=0.07), while cognition and quality of life did not differ significantly. Seventeen serious adverse events occurred; none were judged drug-related.
  - *Older veterans RCT* (n=60, 12 weeks, mild AD; PMID 28945120): Significant apathy improvement alongside secondary gains in cognition, functional status, CGI, depression, and caregiver burden.
- **Creatine monohydrate in cognition and AD:**
  - *Adult cognition meta-analysis* (16 RCTs, n=492, ages 20.8–76.4 y; PMID 39070254): Modest gains in memory (SMD 0.31; moderate GRADE certainty), attention time (SMD −0.31), and processing speed (SMD −0.51), with no significant gain in global or executive function.
  - *Alzheimer disease pilot* (`NCT05383833`, single-arm open-label, n=20, 20 g/day × 8 weeks; PMID 40395689): 19/20 achieved ≥80% compliance; brain total creatine rose 11% (p<0.001) with exploratory NIH Toolbox gains. Follow-up bioenergetic data (PMID 41737290) showed higher lymphocyte ATP (p<0.001) and ADP (p<0.02), unchanged brain NAA/GSH, and female-only mitochondrial respiration increases. Because this pilot lacked a control group, efficacy remains preliminary.
- **Renal laboratory safety:** A 2025 systematic review and meta-analysis (21 studies; 12 in serum creatinine meta-analysis; PMID 41199218) reported a modest serum creatinine increase consistent with metabolic turnover without statistically significant changes in GFR.

### 4. Pharmacodynamic & Geriatric Safety Considerations (Why `CAUTION`, Not `NEUTRAL` or `SYNERGY`)
1. **Unstudied co-administration:** Biological plausibility does not substitute for human safety/efficacy trials; labeling this pair `SYNERGY` would be premature.
2. **Renal biomarker confounding:** High-dose creatine (such as 20 g/day piloted in AD) can transiently elevate serum creatinine and falsely lower creatinine-based eGFR, risking misdiagnosis of renal decline in older adults undergoing routine drug monitoring. Cystatin C provides a creatine-independent check if clinically indicated.
3. **Hydration, appetite, and fragility:** CNS stimulants frequently suppress appetite and fluid intake while increasing blood pressure, heart rate, insomnia, or agitation. Combining stimulant appetite suppression with creatine's osmotic/GI burden requires proactive hydration, weight, cardiovascular, and behavioral monitoring in dementia care.
4. **Medical oversight only:** Because methylphenidate is a controlled prescription medication (and commonly used off-label for AD apathy), all initiation, continuation, or discontinuation decisions must be managed strictly with the prescribing physician and pharmacist, avoiding multi-ingredient stimulant or caffeine blends.

```json
{
  "id": "creatine_monohydrate_plus_methylphenidate_apathy_in_alzheimer_di",
  "pair_a": "Creatine Monohydrate",
  "pair_b": "Methylphenidate (apathy in Alzheimer disease)",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Créatine monohydrate + Méthylphénidate (apathie Alzheimer)",
  "name_en": "Creatine Monohydrate + Methylphenidate (Alzheimer Apathy)",
  "subtitle_fr": "Aucune interaction pharmacocinétique directe établie, mais co-administration non étudiée en gériatrie ; prudence sur l'hydratation, la créatininémie et les effets stimulants.",
  "subtitle_en": "No established direct PK interaction, but unstudied in Alzheimer's disease; caution regarding hydration, serum creatinine confounding, and stimulant side effects.",
  "verdict_fr": "Prudence (sévérité 2/4) — Association non étudiée cliniquement chez l'humain. Aucune contre-indication ni interaction pharmacocinétique directe majeure n'est démontrée entre la créatine monohydrate et le méthylphénidate. Toutefois, chez une personne âgée atteinte de la maladie d'Alzheimer, le cumul d'un psychostimulant sur ordonnance (souvent hors AMM pour l'apathie) et de créatine (parfois testée à 20 g/j en pilote) expose à des risques indirects : confusion sur le DFGe par hausse bénigne de la créatininémie, hydratation insuffisante si l'appétit diminue, et tolérance cardiovasculaire ou neuropsychiatrique à surveiller. Toute co-prise relève exclusivement d'une discussion préalable avec le médecin prescripteur et le pharmacien.",
  "verdict_en": "Caution (severity 2/4) — Unstudied combination in human trials. No direct major pharmacokinetic interaction or contraindication is established between creatine monohydrate and methylphenidate. However, in older adults with Alzheimer disease receiving a prescription CNS stimulant (commonly off-label for apathy), adding creatine—especially high-dose regimens (e.g., 20 g/day piloted in AD)—creates practical indirect considerations: non-pathological serum creatinine elevation confounding creatinine-based eGFR, hydration risks if appetite or intake drops, and stimulant cardiovascular or neuropsychiatric tolerability. Any concurrent use should be discussed strictly with the prescribing physician and pharmacist.",
  "mechanism_fr": "Le méthylphénidate (inhibiteur de recapture de la dopamine et de la noradrénaline) est majoritairement hydrolysé au niveau hépatique par la carboxylestérase 1 (CES1) en acide ritalinique inactif, avec un rôle mineur des cytochromes P450 (l'alcool reste le principal inhibiteur non génétique clinique de CES1 ; le variant G143E est le principal facteur génétique). La créatine monohydrate, transportée par SLC6A8 puis convertie spontanément en créatinine éliminée par le rein, n'inhibe ni CES1, ni les CYP450, ni la P-gp de façon cliniquement significative. Une étude préclinique chez le rat rapporte une hausse de l'activité créatine kinase cérébrale sous méthylphénidate, ce qui suggère un recoupement bioénergétique théorique non confirmé chez l'humain.",
  "mechanism_en": "Methylphenidate (a dopamine/norepinephrine reuptake inhibitor) undergoes rapid, extensive hepatic hydrolysis primarily via carboxylesterase 1 (CES1) to inactive ritalinic acid, with minimal cytochrome P450 involvement (ethanol is the major nongenetic clinical CES1 inhibitor, and the G143E polymorphism is the key genetic variant). Creatine monohydrate is taken up via SLC6A8 and spontaneously converts to creatinine for renal clearance, without known clinically meaningful inhibition or induction of CES1, CYP450, or P-gp. Preclinical rat data show methylphenidate increases brain creatine kinase activity, suggesting only a theoretical bioenergetic overlap not validated in humans.",
  "clinical_evidence_fr": "Aucun essai clinique humain ni étude d'interaction n'a évalué l'association créatine + méthylphénidate. Les preuves disponibles sont distinctes : pour l'apathie liée à Alzheimer, l'essai randomisé ADMET 2 (n = 200, 6 mois, 10 mg × 2/j) montre une baisse modeste de l'apathie NPI (−1,25 point, p = 0,002) sans gain cognitif ni de qualité de vie significatif ; un essai antérieur (n = 60, 12 semaines) observait des améliorations plus larges chez des vétérans âgés. Pour la créatine, une méta-analyse de 16 ECR (n = 492) retrouve des effets positifs modestes sur la mémoire et l'attention, et un pilote ouvert non contrôlé dans Alzheimer (n = 20, 20 g/j, 8 semaines) rapporte +11 % de créatine cérébrale totale et une hausse de l'ATP lymphocytaire. Une méta-analyse rénale (2025) note une légère hausse de créatininémie liée au métabolisme sans altération du DFG.",
  "clinical_evidence_en": "No human clinical trial or drug-interaction study has evaluated co-administered creatine plus methylphenidate. Evidence derives from separate lines of research. For AD-related apathy, the phase 3 ADMET 2 RCT (n=200, 6 months, 10 mg twice daily) showed a modest NPI apathy reduction (mean difference -1.25, P=.002) without significant cognitive or quality-of-life gains; an earlier 12-week RCT in older veterans (n=60) reported broader benefits. For creatine, a 16-RCT meta-analysis (n=492) found modest benefits on memory (moderate GRADE certainty) and attention/processing speed. In AD specifically, only a single-arm open-label pilot (n=20, 20 g/day for 8 weeks) showed +11% brain total creatine and higher lymphocyte ATP/ADP. A 2025 meta-analysis found a modest serum creatinine rise from turnover without GFR impairment.",
  "guidance_fr": "Discuter impérativement de cette association avec le médecin prescripteur (neurologue, gériatre ou psychiatre) et le pharmacien avant tout ajout ou arrêt, le méthylphénidate étant un médicament soumis à prescription et souvent utilisé hors AMM dans l'apathie d'Alzheimer. En pratique clinique, les points habituellement vérifiés par l'équipe soignante incluent : l'absence de maladie rénale chronique et l'interprétation prudente du bilan rénal (la créatine pouvant abaisser faussement le DFGe basé sur la créatinine ; préférer la cystatine C si nécessaire), le maintien d'une hydratation et d'un poids stables malgré la baisse d'appétit potentielle du stimulant, ainsi que le suivi de la tension artérielle, de la fréquence cardiaque, du sommeil et d'éventuelle agitation. Éviter les formules « pré-entraînement » associant caféine ou autres stimulants.",
  "guidance_en": "Always discuss this combination with the prescribing physician (neurologist, geriatrician, or psychiatrist) and pharmacist before starting or changing either agent, since methylphenidate is a controlled prescription medication often used off-label for AD apathy. Clinicians typically review baseline kidney health and interpret renal panels cautiously (exogenous creatine can falsely lower creatinine-based eGFR; cystatin C offers a creatine-independent check if labs shift), monitor daily hydration and body weight given stimulant-related appetite suppression, and track blood pressure, heart rate, sleep quality, and agitation. Avoid multi-ingredient pre-workout blends containing caffeine or additional stimulants.",
  "pmids": [
    "34570180",
    "28945120",
    "40395689",
    "41737290",
    "31871135",
    "41199218",
    "39070254",
    "18938183"
  ],
  "refs": [
    {
      "label": "Mintzer et al. (2021) ADMET 2 RCT: Methylphenidate for apathy in AD (JAMA Neurol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/34570180/"
    },
    {
      "label": "Smith et al. (2025) Creatine monohydrate pilot in Alzheimer disease (Alzheimers Dement TRCI)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/40395689/"
    },
    {
      "label": "Taylor et al. (2026) Bioenergetic data from AD creatine pilot (Alzheimers Dement TRCI)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41737290/"
    },
    {
      "label": "Her & Zhu (2020) CES1 pharmacogenetics and nongenetic regulators (Drug Metab Dispos)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/31871135/"
    },
    {
      "label": "Naeini et al. (2025) Creatine supplementation and kidney function meta-analysis (BMC Nephrol)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/41199218/"
    },
    {
      "label": "Xu et al. (2024) Creatine and adult cognition meta-analysis (Front Nutr)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/39070254/"
    }
  ]
}
```